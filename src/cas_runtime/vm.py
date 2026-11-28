"""Semantics-blind ANF virtual machine with atomic per-cell staging and rollback."""

from __future__ import annotations

import json

from pydantic import JsonValue

from cas_runtime.leaf_client import LeafBackendPool
from cas_runtime.models import (
    AnfAssertBoolExpr,
    AnfAssertEqExpr,
    AnfCallExpr,
    AnfFormalBoolExpr,
    AnfImplementedExpr,
    AnfProgram,
    AnfProjectExpr,
    AnfStep,
    AnfValueExpr,
    BindingExport,
    CasRuntimeError,
    CellExecutionResult,
)


def _canonical_json(value: JsonValue) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _unwrap_bool(value: JsonValue) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, dict) and value.get("ctor") == "some":
        args = value.get("args")
        if isinstance(args, list) and len(args) == 1 and isinstance(args[0], dict):
            inner_ctor = args[0].get("ctor")
            if inner_ctor == "true":
                return True
            if inner_ctor == "false":
                return False
    raise CasRuntimeError("malformed", f"expected boolean or Option Bool decision, got {value!r}")


class AnfVirtualMachine:
    """Executes closed ANF programs against live BindingId handles."""

    def __init__(self, pool: LeafBackendPool) -> None:
        self._pool = pool
        self._handles: dict[str, JsonValue] = {}
        self._exports: list[BindingExport] = []
        self._next_counter: int = 1

    @property
    def exports(self) -> list[BindingExport]:
        return list(self._exports)

    @property
    def next_counter(self) -> int:
        return self._next_counter

    def _substitute_refs(
        self,
        template: JsonValue,
        staged: dict[str, JsonValue],
    ) -> JsonValue:
        if isinstance(template, dict):
            if set(template.keys()) == {"$ref"} and isinstance(template["$ref"], str):
                ref_id = template["$ref"]
                if ref_id in staged:
                    return staged[ref_id]
                if ref_id in self._handles:
                    return self._handles[ref_id]
                raise CasRuntimeError("malformed", f"unresolved ANF reference {ref_id}")
            return {k: self._substitute_refs(v, staged) for k, v in template.items()}
        if isinstance(template, list):
            return [self._substitute_refs(item, staged) for item in template]
        return template

    def execute_program(self, program: AnfProgram) -> CellExecutionResult:
        staged: dict[str, JsonValue] = {}
        step_by_id: dict[str, AnfStep] = {s.id: s for s in program.steps}
        deferred_probes: set[str] = {
            s.expr.target for s in program.steps if isinstance(s.expr, AnfImplementedExpr)
        }
        passed_assertions = 0

        for step in program.steps:
            expr = step.expr
            if isinstance(expr, AnfValueExpr):
                staged[step.id] = self._substitute_refs(expr.descriptor, staged)
            elif isinstance(expr, AnfFormalBoolExpr):
                staged[step.id] = expr.truth
            elif isinstance(expr, AnfCallExpr):
                if step.id in deferred_probes:
                    continue
                resolved_args = self._substitute_refs(expr.args, staged)
                staged[step.id] = self._pool.call(expr.operation, expr.inputs, resolved_args)
            elif isinstance(expr, AnfProjectExpr):
                container = self._substitute_refs({"$ref": expr.source}, staged)
                if isinstance(container, dict):
                    items = container.get("args")
                    if isinstance(items, list) and 0 <= expr.index < len(items):
                        staged[step.id] = items[expr.index]
                    else:
                        raise CasRuntimeError("malformed", f"projection index {expr.index} out of range")
                elif isinstance(container, list) and 0 <= expr.index < len(container):
                    staged[step.id] = container[expr.index]
                else:
                    raise CasRuntimeError("malformed", f"cannot project index {expr.index} from {container!r}")
            elif isinstance(expr, AnfImplementedExpr):
                target_step = step_by_id.get(expr.target)
                if target_step is None or not isinstance(target_step.expr, AnfCallExpr):
                    staged[step.id] = True
                else:
                    call_expr = target_step.expr
                    if not self._pool.has_implementation(call_expr.operation, call_expr.inputs):
                        staged[step.id] = False
                    else:
                        try:
                            resolved_args = self._substitute_refs(call_expr.args, staged)
                            self._pool.call(call_expr.operation, call_expr.inputs, resolved_args)
                            staged[step.id] = True
                        except CasRuntimeError:
                            staged[step.id] = False
            elif isinstance(expr, AnfAssertEqExpr):
                lhs_val = self._substitute_refs({"$ref": expr.lhs}, staged)
                rhs_val = self._substitute_refs({"$ref": expr.rhs}, staged)
                if _canonical_json(lhs_val) != _canonical_json(rhs_val):
                    tag = f" [{expr.label}]" if expr.label else ""
                    raise CasRuntimeError(
                        "assertion_failed",
                        f"assertion failed{tag}: {lhs_val!r} != {rhs_val!r}",
                    )
                staged[step.id] = True
                passed_assertions += 1
            elif isinstance(expr, AnfAssertBoolExpr):
                raw_target = self._substitute_refs({"$ref": expr.target}, staged)
                actual_bool = _unwrap_bool(raw_target)
                if actual_bool != expr.expected:
                    tag = f" [{expr.label}]" if expr.label else ""
                    raise CasRuntimeError(
                        "assertion_failed",
                        f"assertion failed{tag}: got {actual_bool}, expected {expr.expected}",
                    )
                staged[step.id] = True
                passed_assertions += 1

        self._handles.update(staged)
        self._exports.extend(program.exports)
        self._next_counter = program.next_counter
        return CellExecutionResult(
            passed=passed_assertions,
            exported_names=[e.name for e in program.exports],
        )

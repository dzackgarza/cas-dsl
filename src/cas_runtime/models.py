"""Strict Pydantic wire contracts for ANF programs, worker messages, and leaf manifests."""

from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, JsonValue

type Stratum = Literal[
    "syntax",
    "elaboration",
    "admission",
    "ambiguous_route",
    "no_implementation",
    "unavailable",
    "malformed",
    "assertion_failed",
]


class CasRuntimeError(Exception):
    """Structured CAS failure carrying its diagnostic stratum."""

    def __init__(self, stratum: Stratum, message: str) -> None:
        super().__init__(message)
        self.stratum: Stratum = stratum
        self.detail: str = message


class _WireModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class AnfValueExpr(_WireModel):
    op: Literal["value"]
    descriptor: JsonValue


class AnfFormalBoolExpr(_WireModel):
    op: Literal["formal_bool"]
    truth: bool


class AnfCallExpr(_WireModel):
    op: Literal["call"]
    operation: str
    inputs: list[str]
    args: JsonValue


class AnfProjectExpr(_WireModel):
    op: Literal["project"]
    source: str
    index: int


class AnfImplementedExpr(_WireModel):
    op: Literal["implemented"]
    target: str


class AnfAssertEqExpr(_WireModel):
    op: Literal["assert_eq"]
    lhs: str
    rhs: str
    label: str | None = None


class AnfAssertBoolExpr(_WireModel):
    op: Literal["assert_bool"]
    target: str
    expected: bool
    label: str | None = None


type AnfExpr = Annotated[
    AnfValueExpr
    | AnfFormalBoolExpr
    | AnfCallExpr
    | AnfProjectExpr
    | AnfImplementedExpr
    | AnfAssertEqExpr
    | AnfAssertBoolExpr,
    Field(discriminator="op"),
]


class AnfStep(_WireModel):
    id: str
    name: str | None = None
    category: str
    expr: AnfExpr


class BindingExport(_WireModel):
    binding: str
    name: str
    category: str
    object_id: str
    descriptor: JsonValue
    refinements: list[str] = Field(default_factory=list)


class AnfProgram(_WireModel):
    steps: list[AnfStep]
    exports: list[BindingExport]
    next_counter: int


class WorkerOkResponse(_WireModel):
    status: Literal["ok"]
    program: AnfProgram


class WorkerPingResponse(_WireModel):
    status: Literal["ok"]
    objects: int = 0
    categories: int = 0


class WorkerErrorResponse(_WireModel):
    status: Literal["error"]
    stratum: Stratum
    message: str


class LeafBackendSpec(_WireModel):
    name: str
    command: str
    args: list[str]


class LeafRegistration(_WireModel):
    operation: str
    input: str
    backend: str
    preferredRoutes: list[list[str]] | None = None


class LeafManifest(_WireModel):
    backends: list[LeafBackendSpec]
    registrations: list[LeafRegistration]


class CellExecutionResult(_WireModel):
    passed: int
    exported_names: list[str]

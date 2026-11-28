"""High-level CAS session joining CasElaborator, LeafBackendPool, and AnfVirtualMachine."""

from __future__ import annotations

from pathlib import Path
from types import TracebackType
from typing import Self

from cas_runtime.elaborator_client import ElaboratorClient
from cas_runtime.leaf_client import LeafBackendPool
from cas_runtime.models import CellExecutionResult
from cas_runtime.vm import AnfVirtualMachine


class CasSession:
    """Stateful multi-cell CAS session with atomic cell commit/rollback."""

    def __init__(
        self,
        leaves_manifest: Path,
        extra_imports: list[str] | None = None,
        shared_elaborator: ElaboratorClient | None = None,
    ) -> None:
        self._owns_elaborator = shared_elaborator is None
        self.elaborator = (
            shared_elaborator
            if shared_elaborator is not None
            else ElaboratorClient(extra_imports=extra_imports)
        )
        self._pool = LeafBackendPool(leaves_manifest)
        self._vm = AnfVirtualMachine(self._pool)

    def run_cell(self, source: str) -> CellExecutionResult:
        program = self.elaborator.elaborate_cell(
            source=source,
            context=self._vm.exports,
            next_counter=self._vm.next_counter,
        )
        return self._vm.execute_program(program)

    def run_file(self, path: Path) -> CellExecutionResult:
        text = path.read_text(encoding="utf-8")
        return self.run_cell(text)

    def check_unagreed_diamond_probe(self) -> None:
        self.elaborator.check_unagreed_diamond()

    def close(self) -> None:
        self._pool.close()
        if self._owns_elaborator:
            self.elaborator.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()

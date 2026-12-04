"""The persisted byte offset of a host span file's egress (bd-ib-xkwdap).

Every dispatch arms a fresh `EnrichStage` over the same journal-sibling span
files. An offset held only in memory made each one re-export the whole file, so
Honeycomb billed one event per old line per dispatch: on 2026-11-03
`livespec-dispatcher` took 1.8M events from a few hundred distinct spans. The
offset therefore lives in a `<span file>.cursor` sibling.

Fail-open like the rest of the egress plane: a missing or unreadable cursor reads
as zero, which costs a re-export and never loses a span. The caller records an
offset only after its export succeeded.
"""

from __future__ import annotations

from pathlib import Path

from livespec_orchestrator_beads_fabro.commands._otel_enrich_tail import TailResult, tail_spans
from livespec_orchestrator_beads_fabro.effects import AttemptFailure, attempt

__all__: list[str] = ["record", "tail_unexported"]

_SUFFIX = ".cursor"


def tail_unexported(*, spans_path: Path, offset: int) -> TailResult:
    """Tail a span file from the further of the caller's offset and the recorded one."""
    return tail_spans(spans_path=spans_path, offset=max(offset, _read(spans_path=spans_path)))


def record(*, spans_path: Path, tail: TailResult, exported: bool) -> None:
    """Persist a tail's offset once its spans exported; a write failure is swallowed."""
    if not exported or not tail.spans:
        return
    path = _cursor_path(spans_path=spans_path)
    _ = attempt(action=lambda: _replace(path=path, offset=tail.offset), exceptions=(OSError,))


def _read(*, spans_path: Path) -> int:
    """Return the recorded offset for a span file, or zero when none is readable."""
    path = _cursor_path(spans_path=spans_path)
    value = attempt(
        action=lambda: int(path.read_text(encoding="utf-8").strip()),
        exceptions=(OSError, ValueError),
    )
    if isinstance(value, AttemptFailure):
        return 0
    return max(value, 0)


def _cursor_path(*, spans_path: Path) -> Path:
    return spans_path.with_name(spans_path.name + _SUFFIX)


def _replace(*, path: Path, offset: int) -> None:
    staged = path.with_name(path.name + ".tmp")
    _ = staged.write_text(f"{offset}\n", encoding="utf-8")
    _ = staged.replace(path)

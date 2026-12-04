"""The span-file cursor survives the process that wrote it (bd-ib-xkwdap).

Every dispatch arms a fresh `EnrichStage`. With the offset held only in memory,
each one re-exported the whole span file: 792,652 `reflection.finding` events
from 195 distinct span ids on 2026-11-03.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from livespec_orchestrator_beads_fabro.commands._otel_enrich import EnrichStage


@dataclass(kw_only=True)
class _Exporter:
    succeed: bool = True
    names: list[str] = field(default_factory=list)

    def export(self, *, spans: tuple[dict[str, object], ...], dataset: str) -> bool:
        _ = dataset
        self.names.extend(str(span["name"]) for span in spans)
        return self.succeed


def _append(*, path: Path, name: str) -> None:
    line = {"resourceSpans": [{"scopeSpans": [{"spans": [{"name": name, "attributes": []}]}]}]}
    with path.open("a", encoding="utf-8") as handle:
        _ = handle.write(json.dumps(line) + "\n")


def _forward(*, path: Path, succeed: bool = True) -> list[str]:
    exporter = _Exporter(succeed=succeed)
    _ = EnrichStage(spans_path=path, exporter=exporter).forward_once()
    return exporter.names


def test_a_new_stage_exports_only_lines_not_yet_exported(tmp_path: Path) -> None:
    path = tmp_path / "spans.jsonl"
    _append(path=path, name="first")
    assert _forward(path=path) == ["first"]

    _append(path=path, name="second")

    assert _forward(path=path) == ["second"]


def test_a_failed_export_is_offered_to_the_next_stage(tmp_path: Path) -> None:
    path = tmp_path / "spans.jsonl"
    _append(path=path, name="first")
    assert _forward(path=path, succeed=False) == ["first"]

    assert _forward(path=path) == ["first"]


def test_a_running_stage_skips_what_another_stage_already_exported(tmp_path: Path) -> None:
    path = tmp_path / "spans.jsonl"
    exporter = _Exporter()
    running = EnrichStage(spans_path=path, exporter=exporter)
    _append(path=path, name="first")
    assert _forward(path=path) == ["first"]

    _ = running.forward_once()

    assert exporter.names == []


def test_a_replaced_shorter_file_is_read_from_its_start(tmp_path: Path) -> None:
    path = tmp_path / "spans.jsonl"
    _append(path=path, name="a-rather-long-first-name")
    _ = _forward(path=path)

    path.unlink()
    _append(path=path, name="b")

    assert _forward(path=path) == ["b"]


def test_an_unreadable_cursor_reads_the_file_from_its_start(tmp_path: Path) -> None:
    path = tmp_path / "spans.jsonl"
    _append(path=path, name="first")
    _ = (tmp_path / "spans.jsonl.cursor").write_text("not-a-number", encoding="utf-8")

    assert _forward(path=path) == ["first"]

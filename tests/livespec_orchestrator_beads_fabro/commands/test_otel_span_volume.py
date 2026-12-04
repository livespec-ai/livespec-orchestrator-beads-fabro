"""Tests for `_otel_span_volume` — which spans the receiver spends an event on.

Factory Codex exports every internal tracing span; only the spans carrying
token or usage counts are read by any consumer (bd-ib-xkwdap).
"""

from __future__ import annotations

import pytest
from livespec_orchestrator_beads_fabro.commands._otel_span_volume import is_exported_span

_CODEX = "codex-app-server"


def _span(*, keys: tuple[str, ...]) -> dict[str, object]:
    return {
        "name": "handle_responses",
        "attributes": [{"key": key, "value": {"intValue": "1"}} for key in keys],
    }


def test_codex_span_without_counts_is_not_exported() -> None:
    span = _span(keys=("work.item.id", "auth.env_refresh_token_url_override_present"))

    assert is_exported_span(dataset=_CODEX, span=span) is False


@pytest.mark.parametrize(
    "key",
    [
        "gen_ai.usage.input_tokens",
        "gen_ai.usage.output_tokens",
        "gen_ai.usage.cache_read.input_tokens",
        "gen_ai.usage.cache_write.input_tokens",
        "input_tokens",
        "acp.usage.tokens.input",
        "input_token_count",
        "cost_usd",
    ],
)
def test_codex_span_carrying_a_count_is_exported(key: str) -> None:
    assert is_exported_span(dataset=_CODEX, span=_span(keys=("work.item.id", key))) is True


@pytest.mark.parametrize(
    "span",
    [{}, {"attributes": "not-a-list"}, {"attributes": ["not-a-dict", {"key": 7}]}],
)
def test_codex_span_with_unreadable_attributes_is_not_exported(span: dict[str, object]) -> None:
    assert is_exported_span(dataset=_CODEX, span=span) is False


def test_another_services_span_is_exported_without_counts() -> None:
    assert is_exported_span(dataset="fabro", span=_span(keys=())) is True

"""Which ingested spans are worth their Honeycomb event (bd-ib-xkwdap).

Honeycomb bills one event per exported span. The factory's `codex-app-server`
service traces every internal step (`receiving`, `append_items`, `auth`, ...),
and over November that was 124.9M of the livespec environment's 146.1M events.
Of the 12.8M spans on 2026-11-12, 26,067 carried token counts, and those are the
only ones any reader uses: the spend emitter, the board and the staleness
trigger all read `handle_responses` spans bearing `gen_ai.usage.*`. Summing the
four count columns over every span or over only the spans that carry one gave
identical totals on 2026-11-12 and 2026-11-22.

The receiver's cost sink sees every span BEFORE this filter, so the per-dispatch
spend cap is unaffected; only the Honeycomb egress is thinned.
"""

from __future__ import annotations

from typing import cast

__all__: list[str] = ["is_exported_span"]

_CODEX_DATASET = "codex-app-server"

_COUNT_KEYS = frozenset(
    {
        "input_tokens",
        "output_tokens",
        "input_token_count",
        "output_token_count",
        "cost_usd",
    }
)
_COUNT_KEY_PREFIXES = ("gen_ai.usage.", "acp.usage", "livespec.cost.")


def is_exported_span(*, dataset: str, span: dict[str, object]) -> bool:
    """Return whether this span earns an export; only factory Codex spans are thinned."""
    if dataset != _CODEX_DATASET:
        return True
    attributes = span.get("attributes")
    if not isinstance(attributes, list):
        return False
    for raw in cast("list[object]", attributes):
        if not isinstance(raw, dict):
            continue
        key = cast("dict[str, object]", raw).get("key")
        if isinstance(key, str) and _is_count_key(key=key):
            return True
    return False


def _is_count_key(*, key: str) -> bool:
    return key in _COUNT_KEYS or key.startswith(_COUNT_KEY_PREFIXES)

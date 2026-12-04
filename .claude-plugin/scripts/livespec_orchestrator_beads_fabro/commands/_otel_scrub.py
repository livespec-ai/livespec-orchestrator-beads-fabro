"""Shared fail-closed credential-scrub + OTLP attribute discipline (29f E1).

Single source of truth for the family's OTel egress hygiene, lifted out
of `_dispatcher_reflection` so the SAME policy is reused by the reflection
emitter AND the host-local enrich/scrub stage (`_otel_enrich`). Per
`loop-reflection-gate/telemetry-pipeline-architecture.md` §3.4
(decision 9) and `cc-otel-gap-analysis.md` §3.6, every span that egresses
toward Honeycomb passes through this discipline:

1. **Allowlist, not denylist.** Only named scalar attributes
   (ids / counts / statuses / durations / token + cost numbers) are
   forwarded — never "everything minus a denylist". `is_allowed_attr`
   is the single allowlist gate; `ATTRIBUTE_ALLOWLIST` is the named set
   (including the efj rider's `cost_usd` + token-count keys so a
   downstream cap can sum per-run cost — they are scalar numbers and
   scrub-safe).
2. **Fail-CLOSED on credential shape.** Any attribute value matching the
   credential-bearing-URL shape `scheme://user:secret@host` is REJECTED
   wholesale (replaced with a redaction marker), never partially shipped
   — a scrub miss must fail closed. Truncation is NOT scrubbing.
3. **No env values, no remote URLs.** Git remote URLs in this fleet embed
   PATs (`https://x-access-token:<PAT>@github.com/...`); the allowlist
   excludes URL-bearing attributes and the regex is the second line of
   defense.

This module is PURE (no I/O, no env reads) and stdlib-only — `scrub`,
`attr`, and `is_allowed_attr` are deterministic functions over their
inputs, amenable to direct + property-based testing.
"""

from __future__ import annotations

import re
from math import isfinite
from typing import cast

__all__: list[str] = [
    "ATTRIBUTE_ALLOWLIST",
    "ATTR_MAX_LEN",
    "CREDENTIAL_URL_RE",
    "REDACTION_MARKER",
    "attr",
    "is_allowed_attr",
    "measured_attr",
    "scrub",
]

# Max forwarded length for a string attribute value (defense against an
# unexpectedly large scalar). Truncation applies ONLY after the
# credential-shape check has passed — truncation is not scrubbing.
ATTR_MAX_LEN = 300

REDACTION_MARKER = "[redacted-credential-shaped-value]"

# Defense-in-depth: reject any attribute value that looks like a
# credential-bearing URL (`scheme://user:secret@host`) rather than
# redacting a substring — a scrub miss must fail closed
# (cc-otel-gap-analysis.md §3.6).
CREDENTIAL_URL_RE = re.compile(r"[a-zA-Z0-9_-]+:[^@\s/]+@")

# The forwarded-attribute allowlist (NOT a denylist). Every key here is a
# scalar id / count / status / duration / token+cost number that is safe
# to egress. A correlation triple (work.item.id / livespec.dispatch.id /
# fabro.run_id), plus the CC-native cost + token scalars the efj spend-cap
# reads THROUGH this pipeline (per the user-ratified 2026-06-13 rider).
# Anything not named here is DROPPED by the enrich stage before egress.
ATTRIBUTE_ALLOWLIST: frozenset[str] = frozenset(
    {
        # Correlation triple (§3.3) — stamped uniformly on every forwarded span.
        "work.item.id",
        "livespec.dispatch.id",
        "fabro.run_id",
        "livespec.dispatch.factory",
        # Terminal dispatch and ACP-fallback-attempt scalars.  These are emitted
        # by the host after a dispatch has reached its final disposition; every
        # value is an identifier, bounded enum, count, bool, or omitted-field
        # name, and is therefore safe for the same fail-closed egress path.
        "livespec.dispatch.outcome",
        "livespec.dispatch.attempt_count",
        "livespec.dispatch.attempt.index",
        "livespec.dispatch.attempt.fallback",
        "livespec.dispatch.unavailable_fields",
        "acp.model",
        # CC session correlation (native; backfilled by the join map).
        "session.id",
        # Reflection stage scalars (already shipped by _dispatcher_reflection).
        "livespec.reflection.mode",
        "livespec.reflection.item_count",
        "livespec.reflection.green_count",
        "livespec.reflection.failed_count",
        "livespec.reflection.blocked_count",
        "livespec.reflection.green_streak",
        "livespec.reflection.finding_count",
        "livespec.reflection.stall_count",
        "livespec.reflection.finding.category",
        "livespec.reflection.finding.severity",
        "livespec.reflection.finding.count",
        "livespec.reflection.finding.subject",
        # Stall-watchdog cancellation: the incident's own cause key. The rest
        # of a `reflection.stall` span reuses the correlation / host-truth keys
        # already named here (`work.item.id`, `fabro.run_id`, `livespec.stage`,
        # `livespec.outcome`) so the incident joins its dispatch rather than
        # landing in a private namespace. Bounded string scalar, forwarded
        # through the same credential-shape scrub + truncation as the rest.
        "livespec.stall.cause",
        # Dispatcher / stage host-truth scalars (ids, statuses, exit codes).
        "livespec.stage",
        "livespec.outcome",
        "exit_code",
        "pr_number",
        "git.commit.sha",
        "git.branch",
        "repo",
        "agent.id",
        "ci.run_id",
        # CC-native per-API-call cost + token scalars (efj rider 2026-06-13):
        # scalar numbers, scrub-safe; kept so the efj cost sink sums
        # per-dispatch token usage by the correlation key and DERIVES the
        # per-run cost (`cost_usd` is corroboration when present; CC emits
        # cost only as a metric, so the host prices the tokens). `model`
        # selects the price table row; `request_id` is the per-API-call
        # dedup key the cost sink counts each call once by (efj wiring).
        "cost_usd",
        "input_tokens",
        "gen_ai.usage.input_tokens",
        "output_tokens",
        "gen_ai.usage.output_tokens",
        # Codex emits these measured cache-token counts on `handle_responses`.
        # Keep the OpenTelemetry semantic-convention keys intact so factory
        # cost queries use the observed cache distribution rather than a
        # fixed cached-input share.
        "gen_ai.usage.cache_read.input_tokens",
        "gen_ai.usage.cache_write.input_tokens",
        "cache_read_tokens",
        "cache_creation_tokens",
        "cache_creation_5m_tokens",
        "cache_creation_1h_tokens",
        "duration_ms",
        "model",
        "request_id",
        # Report-mode derived per-dispatch cost span (LIVESPEC_COST_MODE=report):
        # the API-equivalent cost observability signal the dispatcher emits at
        # loop exit so Honeycomb can query per-dispatch spend WITHOUT enforcing
        # it. All scalar numbers / a stable model-basis label, scrub-safe.
        "livespec.cost.usd_micros",
        "livespec.cost.usd",
        "livespec.cost.input_tokens",
        "livespec.cost.output_tokens",
        "livespec.cost.cache_creation_tokens",
        "livespec.cost.cache_read_tokens",
        "livespec.cost.model_basis",
        "livespec.cost.model_resolved",
        "livespec.cost.mode",
        "livespec.cost.observable",
        "livespec.cost.session_usd_micros",
        # Review-gate verdict scalars derived from `fabro events --json`:
        # direct query keys for ship-on-cap frequency. All are scalar
        # verdict/count/bool values, scrub-safe.
        "review.verdict",
        "review.fix_rounds",
        "review.hit_cap",
        "pr.shipped_on_cap",
        # Dispatcher-side Fabro failure detail read from `fabro inspect --json`.
        # These are bounded string scalars forwarded through the same
        # credential-shape scrub + ATTR_MAX_LEN truncation as every other
        # allowlisted string.
        "fabro.failure.cause",
        "fabro.failure.category",
        "fabro.failure.signature",
        # Reconciliation ownership and termination evidence. These are all
        # bounded identifiers, enums, counts, or booleans; no goal text or
        # other free-form run content is forwarded.
        "livespec.tenant",
        "fabro.status.kind",
        "reconcile.factories_surveyed",
        "reconcile.orphans_found",
        "reconcile.orphans_reconciled",
        "reconcile.dry_run",
        "reconcile.errors",
        "reconcile.orphan_reason",
        "reconcile.termination_route",
        "reconcile.termination_succeeded",
        "reconcile.attribution_source",
        "reconcile.cancelling_actor",
        # Dispatcher calibration scalars, emitted as `dispatcher.calibration`
        # spans so the calibration journal record has a Honeycomb egress leg.
        "converged",
        "fix_loop_count",
        "outcome_class",
        "wall_clock_seconds",
        "token_cost_micros",
        "bounced_to_regroom",
        "acceptance_count",
        "merged_pr_diff_size",
        # Plan slice S4's repaired sizing fields (`bd-ib-tbgxm4`). All bounded
        # scalars: the resolved criteria SOURCE is one of three ratified enum
        # values, the PR-open churn is a count, and the bounce cap is a setting
        # NAME plus the value that cap observed. Without these entries the span
        # lands in Honeycomb with each repaired field silently dropped, which is
        # the failure the `run_turn` scalars above were measured hitting.
        "acceptance_count_source",
        "pr_open_diff_size",
        "bounce_cap",
        "bounce_cap_observed",
        "dependency_fan_out",
        "spec_surface_touched",
        "dispatch_context_size",
        "archetype",
        # O4 (bd-ib-98c.7) fabro-side `run_turn` SPAN scalars — which command an
        # ACP agent turn ran, under which config, on which visit, and how it
        # ended. Span EVENTS (e.g. "Stage started/completed") bypass this
        # allowlist, so this gap only appeared once O4 added fabro-workflow's
        # first real span. All non-secret: `command` is argv-only (ACP
        # credentials are env-injected, never argv) and is additionally covered
        # by the credential-URL scrub + ATTR_MAX_LEN truncation below;
        # `stop_reason` is a bounded protocol enum; `visit` is a counter.
        "command",
        "config_name",
        "visit",
        "stop_reason",
        "node_id",
        # The PETRI-ERA `run_turn` emitter's own names (`bd-ib-dtk7qh`), from
        # fork branch `carrier-petri-v0.382` commit 231f9c7de,
        # `lib/components/fabro-petri/src/run_turn.rs`. The Petri re-platform
        # RENAMED every attribute the 0.254 emitter above carried, so of its
        # whole set only `fabro.run_id` was already named here and the receiver
        # dropped the rest — silently, because an unnamed attribute is rebuilt
        # out of the span rather than refused. The 0.254 names are KEPT beside
        # these: an older engine is still a reachable pin, and nothing in a
        # span says which emitter wrote it.
        #
        # `run_turn.command` is the rename of `command` and inherits its
        # discipline unchanged — argv-only (ACP credentials are env-injected,
        # never argv), and still covered by the fail-closed credential-URL
        # scrub plus the `ATTR_MAX_LEN` truncation below. `run_turn.env.keys`
        # carries environment variable NAMES only and never their values, so a
        # credential-NAMED variable is safe to forward while its value is not.
        "run_turn.command",
        "run_turn.command.digest",
        "run_turn.env.keys",
        "run_turn.status",
        # The ACP turn / usage / context scalars. `acp.stop_reason` is the
        # rename of the 0.254 bare `stop_reason` protocol enum; the other five
        # are per-turn measurements the Petri emitter added, so without them a
        # `run_turn` span records how a turn ended but nothing about what it
        # cost. All bounded enums, counts and token numbers.
        "acp.stop_reason",
        "acp.turns",
        "acp.usage",
        "acp.usage.tokens.input",
        "acp.context",
        "acp.context.size",
        # The graph-position scalars. `fabro.node` is the rename of the 0.254
        # `node_id`; `fabro.firing` and `fabro.attempt` are the Petri engine's
        # own position counters, which is what lets a query tell one node's
        # retries apart. The group's fourth member, `fabro.run_id`, is already
        # named above as part of the correlation triple.
        "fabro.node",
        "fabro.firing",
        "fabro.attempt",
        # Factory build-phase telemetry (livespec-console-beads-fabro plan
        # optimize-console-builds; console item -elt9). The fabro-sandbox
        # `cargo` shim (livespec-dev-tooling otel_cargo_phase.py) POSTs one
        # `build.cargo-<subcmd>` span per cargo invocation through THIS
        # receiver, carrying the shared build-telemetry attribute scheme
        # (`plan/optimize-console-builds/telemetry-attribute-scheme.md`).
        # Measured 2026-09-01/02: `repo` + `git.commit.sha` arrived in
        # Honeycomb (already named above) while `build.env` / `build.phase`
        # were silently dropped here — so every factory before/after query
        # had to key on the span NAME instead of the scheme. All are bounded
        # enum / version / id scalars, scrub-safe.
        "build.env",
        "build.phase",
        "toolchain.version",
        "cargo.subcommand",
        "work_item_id",
        "build.cache.tier",
        "build.cache.hit",
        # Per-cache-tier build telemetry from the same shim's sccache leg
        # (livespec-dev-tooling npsqeu). 44ca04f5 admitted only the two
        # `build.cache.tier` / `build.cache.hit` keys above, so every attribute
        # below was scrubbed on receipt and the factory `build.cargo-*` span
        # arrived carrying no cache signal at all. Bounded scalars: a bool
        # enablement flag, three counters, a ratio, and two bounded labels
        # (the sccache storage backend and its read/write mode), plus the
        # registry leg's own bool hit. Scrub-safe.
        "build.cache.sccache.enabled",
        "build.cache.sccache.hits",
        "build.cache.sccache.misses",
        "build.cache.sccache.errors",
        "build.cache.sccache.hit_ratio",
        "build.cache.sccache.backend",
        "build.cache.sccache.rw_mode",
        "build.cache.registry.hit",
        # Test-first order decisions from the sandbox-side TDD order guard
        # (`.claude/hooks/livespec_tdd_order_span.py`). Admitting them is what
        # makes the signal exist at all: this stage rebuilds attributes from
        # the allowlist, so an unnamed key arrives and is dropped with no
        # error, exactly as the sccache keys above were. All five are bounded
        # labels — an allow/refuse enum, a repo-relative path, a three-value
        # head-state enum, a reason enum, and a tool name. Scrub-safe.
        "tdd.decision",
        "tdd.path",
        "tdd.head_state",
        "tdd.reason",
        "tdd.tool",
        # Per-dispatch TDD ORDER AGGREGATES on the terminal
        # `dispatcher.calibration` span (plan slice S3, `bd-ib-3h5vfq`), plus
        # the implement node's adapter as the second dimension the Honeycomb
        # board groups by. Admitting them is what makes the signal exist at
        # all, exactly as for the five per-decision keys above: this stage
        # rebuilds attributes from the allowlist, so an unnamed key arrives
        # and is dropped with no error. Four counts, one whole-second median,
        # one bool, one assertion count and one bounded registry agent id —
        # all scalar, all scrub-safe, and none of them free-form run content.
        # Source semantics for each live in `_dispatcher_tdd_signals`.
        "tdd.red_commit_count",
        "tdd.green_commit_count",
        "tdd.suite_green_count",
        "tdd.red_green_gap_seconds_median",
        "tdd.first_product_write_before_red",
        "tdd.order_refusals",
        "tdd.assertion_count",
        "tdd.verified_pair_count",
        "tdd.verified_pair_unobserved_reason",
        "tdd.size_justified",
        "livespec.implement.adapter",
        "livespec.implement.selected_index",
        # Host-session wait and recovery telemetry (plan
        # `agent-session-stall-prevention`, `bd-ib-4mcuty`). Two producers share
        # this vocabulary under the versioned `livespec.orchestrator.session_wait`
        # scope: the wait command's closed wait-family catalog and its
        # recovery-family catalog. The sibling overseer's
        # `livespec.overseer.recovery` and `livespec.overseer.daemon` scopes
        # spell the producer-specific `session.recovery.observed_at` and
        # `session.recovery.coverage_state` beside the orchestrator's
        # `session.observation.time` and `session.coverage.state`, so both
        # spellings are named. Identities are opaque strings (the obligation
        # epoch is passed through as a string, never coerced to a counter);
        # measurements are typed numbers; `*.unavailable` is an array of omitted
        # attribute NAMES. No key here can carry a command, prompt, transcript or
        # environment value.
        "session.repository",
        "session.wait.id",
        "session.wait.target.kind",
        "session.wait.target.id",
        "session.wait.target_count",
        "session.wait.return_reason",
        "session.wait.trigger_exit_code",
        "session.wait.acknowledged",
        "session.wait.waiter_alive",
        "session.wait.elapsed_seconds",
        "session.wait.remaining_seconds",
        "session.wait.budget_seconds",
        "session.wait.overdue_seconds",
        "session.observation.id",
        "session.observation.sequence",
        "session.observation.time",
        "session.observation.state",
        "session.observation.fresh",
        "session.observation.age_seconds",
        "session.observation.unavailable",
        "session.inventory.wait_count",
        "session.inventory.active_count",
        "session.inventory.unacknowledged_count",
        "session.export.dropped_count",
        "session.export.rejected_count",
        "session.export.failed_count",
        "session.obligation.id",
        "session.obligation.epoch",
        "session.obligation.deadline",
        "session.obligation.overdue_seconds",
        "session.coverage.state",
        "session.recovery.attempt_id",
        "session.recovery.state",
        "session.recovery.latency_seconds",
        "session.recovery.duplicate_count",
        "session.recovery.fenced_count",
        "session.recovery.observed_at",
        "session.recovery.deferral_reason",
        "session.recovery.next_action",
        "session.recovery.unavailable",
        "session.recovery.coverage_state",
        "overseer.alert.condition",
    }
)


def is_allowed_attr(*, key: str) -> bool:
    """True iff `key` is an allowlisted scalar attribute safe to forward.

    The enrich stage drops any attribute whose key is not named in
    `ATTRIBUTE_ALLOWLIST` — allowlist, never denylist (§3.4 rule 1).
    """
    return key in ATTRIBUTE_ALLOWLIST


def scrub(*, value: str) -> str:
    """Fail-closed credential scrub: reject (do not redact) a token-URL value.

    A value matching the credential-URL shape is replaced WHOLESALE with
    `REDACTION_MARKER` rather than shipped partially (§3.4 rule 2). A
    plain value is passed through, truncated to `ATTR_MAX_LEN` — and that
    truncation runs ONLY on a value that already cleared the credential
    check, since truncation is not scrubbing.
    """
    if CREDENTIAL_URL_RE.search(value) is not None:
        return REDACTION_MARKER
    return value[:ATTR_MAX_LEN]


def attr(*, key: str, value: object) -> dict[str, object]:
    """Build one OTLP/HTTP-JSON attribute entry, scrubbing string values.

    Booleans and ints ship as `boolValue` / `intValue` (scalar, no scrub
    needed); everything else is stringified and run through `scrub`. The
    `bool` branch precedes `int` because `bool` is an `int` subclass in
    Python and must NOT be coerced to `intValue`.
    """
    if isinstance(value, bool):
        return {"key": key, "value": {"boolValue": value}}
    if isinstance(value, int):
        return {"key": key, "value": {"intValue": str(value)}}
    text = scrub(value=str(value))
    return {"key": key, "value": {"stringValue": text}}


def measured_attr(*, key: str, value: object) -> dict[str, object]:
    """Build one attribute entry that keeps a measurement a queryable number.

    `attr` stringifies a float, which every pre-existing emitter relies on, so
    the typed forms live beside it rather than inside it: a finite float ships
    as `doubleValue` and a list or tuple as an `arrayValue` of scrubbed
    strings. Anything else is exactly what `attr` builds.
    """
    if isinstance(value, float) and isfinite(value):
        return {"key": key, "value": {"doubleValue": value}}
    if isinstance(value, list | tuple):
        items = cast("list[object] | tuple[object, ...]", value)
        return {
            "key": key,
            "value": {
                "arrayValue": {
                    "values": [{"stringValue": scrub(value=str(item))} for item in items]
                }
            },
        }
    return attr(key=key, value=value)

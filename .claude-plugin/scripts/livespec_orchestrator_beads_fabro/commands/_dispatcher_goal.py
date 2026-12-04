"""Per-item goal-brief assembly for the Dispatcher.

Assembles the natural-language brief delivered to the Fabro phase graph
from a work-item's fields, its ledger comments, and any ratified
lessons, then routes the whole assembled brief through
`escape_minijinja_literal` (hosted in `_dispatcher_minijinja_escape`) so Fabro's
MiniJinja goal templating renders the untrusted prose verbatim.

A recovery-placed dispatch's own section — the interrupted prior attempt a
seeded sandbox starts on — is rendered by `_dispatcher_goal_recovery` and handed
in, for the cohesion reason that module's docstring gives: it is authored by the
Dispatcher from the invocation's resume attributes rather than read off the item,
so it shares neither input nor provenance with anything assembled here.

WHICH COMMENTS ARE BRIEF, WHICH ARE RECEIPTS, AND WHICH ARE LEFT OUT. A ledger
comment other than the Dispatcher's own Definition-of-Done judgement records
(`contracts.md`'s one-rubric-one-subject clause excludes those from the node's
rendered goal for the same reason it excludes them from the subject the host
takings grade) is a rider, and the goal carries the riders `_dispatcher_rider_bound`
says are CARRIED: those appended after the item's previous dispatch claim, the
`STANDING RIDER:` ones and the `FOR <stage> ONLY:` ones. A rider that is not carried
stays on the ledger and is counted in one left-out line instead (bd-ib-l2poch).

A receipt is what the Dispatcher wrote ABOUT the brief, so a node that read one
would grade a brief growing by a paragraph every time a verdict was recorded.
The receipt predicate is `_dispatcher_dod_judgement_markers.is_receipt_comment`,
the same one the subject uses, and the carried-rider predicate is likewise the
subject's: two spellings would make the subject and the goal disagree about which
comments the item's brief consists of, which is the disagreement between host and
in-run takings that the clause exists to close.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from livespec_orchestrator_beads_fabro.commands._dispatcher_definition_of_done import (
    definition_of_done_source,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_dod_governing_reuse import (
    reusable_governing_heading_verdict,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_dod_judgement_record import (
    recorded_governing_heading,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_dod_spec_identity import (
    spec_identity_block,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_dod_spec_identity_record import (
    recorded_spec_identity,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_goal_recovery import (
    InterruptedAttempt,
    interrupted_attempt_section,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_minijinja_escape import (
    escape_minijinja_literal,
    rewrite_minijinja_openers_for_goal,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_rider_bound import (
    bound_riders,
    left_out_line,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_workflow_guard import (
    FACTORY_WORKFLOW_BOUNDARY_TEXT,
)
from livespec_orchestrator_beads_fabro.commands._dod_governing_heading import (
    governing_heading_block,
)
from livespec_orchestrator_beads_fabro.commands._plan_anchor import is_spec_commitment
from livespec_orchestrator_beads_fabro.commands._spec_tier_attested_verdict import (
    attested_governing_heading,
)
from livespec_orchestrator_beads_fabro.types import WorkItem

if TYPE_CHECKING:
    from livespec_orchestrator_beads_fabro.store import WorkItemComment

__all__: list[str] = [
    "GoalBriefMiniJinjaFinding",
    "minijinja_findings_detail",
    "minijinja_openers_in_goal_sources",
    "minijinja_openers_in_item_fields",
    "minijinja_openers_in_text",
    "render_goal",
]

_MINIJINJA_OPEN_DELIMITER_RE = re.compile(r"\{\{|\{%|\{#")

_DEFINITION_OF_DONE_BEGIN_MARK = (
    "--- BEGIN ITEM DEFINITION OF DONE (the item's own section; ledger comments are outside it) ---"
)
_DEFINITION_OF_DONE_END_MARK = "--- END ITEM DEFINITION OF DONE ---"


@dataclass(frozen=True, kw_only=True)
class GoalBriefMiniJinjaFinding:
    """One MiniJinja opener found before goal-brief escaping."""

    source: str
    opener: str
    offset: int


def minijinja_openers_in_item_fields(*, item: WorkItem) -> tuple[GoalBriefMiniJinjaFinding, ...]:
    """Find goal-template openers in the item's editable goal-source fields."""
    fields: list[tuple[str, str | None]] = [
        ("title", item.title),
        ("description", item.description),
        ("acceptance criteria", item.acceptance_criteria),
        ("notes", item.notes),
    ]
    findings: list[GoalBriefMiniJinjaFinding] = []
    for source, text in fields:
        findings.extend(minijinja_openers_in_text(source=source, text=text)[:1])
    return tuple(findings)


def minijinja_openers_in_goal_sources(
    *,
    item: WorkItem,
    comments: tuple[WorkItemComment, ...],
    lessons: str,
) -> tuple[GoalBriefMiniJinjaFinding, ...]:
    """Find refusal-worthy openers in editable item fields only.

    Comments and lessons are immutable sources; `render_goal` rewrites their
    openers in place rather than refusing an otherwise repairable dispatch.
    """
    _ = (comments, lessons)
    return minijinja_openers_in_item_fields(item=item)


def minijinja_openers_in_text(
    *,
    source: str,
    text: str | None,
) -> tuple[GoalBriefMiniJinjaFinding, ...]:
    """Find MiniJinja openers in ONE untrusted text bound for the goal brief.

    The whole-brief preflight above grades every source at once, which is the
    right shape at dispatch time — by then every source is already on the
    record. A writer that is about to APPEND a new one needs the same detector
    a single text at a time and BEFORE its write, because a ledger comment is
    append-only and cannot be repaired afterwards. Sharing one function is what
    keeps the two from drifting: an opener the dispatch preflight would refuse
    can never be admitted by a writer that feeds it.
    """
    if text is None or text == "":
        return ()
    return tuple(
        GoalBriefMiniJinjaFinding(
            source=source,
            opener=match.group(0),
            offset=match.start(),
        )
        for match in _MINIJINJA_OPEN_DELIMITER_RE.finditer(text)
    )


def minijinja_findings_detail(
    *,
    findings: tuple[GoalBriefMiniJinjaFinding, ...],
) -> str:
    """Render a safe refusal detail without copying an opener to the ledger."""
    sources = ", ".join(
        f"{finding.source} at 0-based character offset {finding.offset}" for finding in findings
    )
    return f"goal-template opening delimiter in editable field(s): {sources}; edit that field"


def render_goal(  # noqa: PLR0913 — kw-only brief inputs; `interrupted` and `repayment` are the two Dispatcher-authored sections handed in beside the item's own fields.
    *,
    item: WorkItem,
    repo: Path,
    branch: str,
    comments: tuple[WorkItemComment, ...] = (),
    lessons: str = "",
    interrupted: InterruptedAttempt | None = None,
    repayment: str = "",
    claim_at: str | None = None,
    include_riders: bool = True,
) -> str:
    """Render the per-item brief delivered to the phase graph.

    Item fields, ledger comments, and ratified lessons are assembled, then
    MiniJinja open delimiters are escaped so Fabro renders the prose verbatim.

    `interrupted` is the recovery placement a seeded dispatch was given, absent
    for every other route. It defaults to absent because every entry point that
    is not a recovery launch has no placement to narrate — and that default is
    also why the call site's own keyword is bound by a test: an omission here
    renders the plain brief and says nothing about the section it dropped.

    `repayment` is the marker-removal section an incident's normal repayment
    dispatch carries (`_dispatcher_goal_repayment`), empty for every other item.

    THE GOVERNING-HEADING VERDICT IS READ OUT OF `comments`, not taken again.
    The `dod_gate` node's check 6 reads it instead of searching the scenario
    file from its own recollection, and the verdict it must read is the one the
    pre-dispatch judgement already took and RECORDED — the same comments this
    renderer is already filtering receipts out of. Taking it again here would
    be a second model call over a prompt carrying the whole ratified tree, on
    EVERY dispatch including a groom-variant one the judgement exempts, and a
    second taking can disagree with the first, which would brief the node with
    a verdict no host taking ever used. An item with no record renders the
    block's explicit absence, and the node keeps its own search.
    """
    gap_line = f"Gap id: {item.gap_id}\n" if item.gap_id is not None else ""
    # PRESENCE IS THE WRONG QUESTION HERE, and this site is the one where
    # getting it wrong contaminates the BRIEF rather than a routing decision.
    # `spec_commitment_hint` is overloaded: it also carries the `plan:<slug>`
    # anchor marker, so a presence test told every plan-stamped item's
    # implementing agent it was working under a commitment to ratified spec
    # text. Ask the discriminating question instead (`_plan_anchor`).
    spec_line = (
        f"Spec id: {item.spec_commitment_hint}\n"
        if is_spec_commitment(spec_id=item.spec_commitment_hint)
        else ""
    )
    acceptance_line = (
        f"\nAcceptance criteria:\n{item.acceptance_criteria}\n"
        if item.acceptance_criteria is not None
        else ""
    )
    notes_line = f"\nNotes:\n{item.notes}\n" if item.notes is not None else ""
    base = (
        f"Work-item: {item.id}\n"
        # The agent runs inside the Fabro sandbox's OWN fresh clone (cwd),
        # NOT this path: `repo` is the Dispatcher's host-side checkout (e.g.
        # /workspace/dispatch-target) and does not exist in the sandbox. A
        # bare `Repo: <path>` line let the PR-stage agent cd to the missing
        # host path and report "no committed work" (livespec-vtxt). Keep the
        # path for provenance but frame it unmistakably as NOT a cd target.
        f"Repo (target repository; you are ALREADY inside its isolated Fabro "
        f"sandbox clone — run every git/gh command in your CURRENT WORKING "
        f"DIRECTORY and NEVER cd to this path: it is the dispatcher's "
        f"host-side checkout and does NOT exist inside your sandbox): {repo}\n"
        f"Publish branch (only this run's publish_draft, pr_refresh and pr stages push this "
        f"ref; an agent stage never pushes it or opens, changes or merges its pull request): "
        f"{branch}\n"
        f"Rank: {item.rank}  Type: {item.type}\n"
        f"{gap_line}"
        f"{spec_line}"
        f"Title: {item.title}\n"
        "\n"
        "Factory branch boundary:\n"
        f"{FACTORY_WORKFLOW_BOUNDARY_TEXT}\n"
        "\n"
        "Description:\n"
        f"{_description_with_marked_definition_of_done(description=item.description)}\n"
        f"{acceptance_line}"
        f"{notes_line}"
    )
    # Ratified lessons (the S1 read side) inject in a clearly delimited
    # section BEFORE escaping, so escape_minijinja_literal neutralizes the
    # human-merged lesson text like every other interpolated field. Empty
    # lessons leave the brief byte-identical (no heading or placeholder
    # bleed-through), matching the fail-open contract.
    # The recovery placement rides immediately after the item's own fields and
    # BEFORE the lessons and the riders, because it is a fact about the tree the
    # agent is already standing on: a brief that names it after the standing
    # guidance has the agent read the whole brief before learning that its
    # working tree is somebody else's unfinished work.
    body = base + interrupted_attempt_section(attempt=interrupted) + repayment
    if lessons:
        body += (
            "\nRatified lessons (human-merged via loop-reflection-gate/"
            "lessons.md; treat as standing guidance for this dispatch):\n"
            f"{rewrite_minijinja_openers_for_goal(text=lessons)}\n"
        )
    # Escape AFTER assembly so EVERY interpolated field (title, description,
    # lessons, comments, repo path) is neutralized in one place: the whole
    # rendered goal is what flows into fabro's MiniJinja-templated graph
    # `goal` attribute and prompts (work-item livespec-impl-beads-ajv).
    # The RIDERS, which is every comment but the Dispatcher's own judgement
    # receipts. An item whose comments are ALL receipts renders no section at
    # all, exactly as one with no comment does: a heading with nothing under it
    # would tell the node riders exist.
    bounded = bound_riders(comments=comments, claim_at=claim_at)
    riders = bounded.carried
    if not include_riders:
        riders = ()
    # The governing-heading verdict rides AFTER the riders for the same reason
    # the recovery placement rides before them: a rider is part of the brief the
    # verdict was taken about, so a block standing ahead of them would describe
    # assertions the node has not finished reading. It is rendered on every
    # dispatch, absence included, because the `dod_gate` node's check 6 reads
    # this block and must be able to tell a verdict of "nothing governs" from a
    # judgement nobody took — the first forecloses its finding and the second
    # leaves it its own search.
    bodies = tuple(comment.text for comment in comments)
    governing = reusable_governing_heading_verdict(item=item, repo=repo, comments=bodies)
    # A standing human attestation is the verdict when one exists: the `dod_gate`
    # node "MUST use the attested `stated` verdict", and the receipt the pre-dispatch
    # taking recorded may predate the attestation.
    attested = attested_governing_heading(item=item, repo=repo, comments=bodies)
    verdict = (
        governing
        if governing is not None
        else recorded_governing_heading(comments=bodies)
        if attested is None
        else attested
    )
    verdict_block = "\n" + governing_heading_block(verdict=verdict) + "\n"
    # The SPEC IDENTITY the pre-dispatch taking used rides beside the verdict it
    # was derived from, so the run's `dod_gate` node compares on the taking's own
    # digest. A run whose item records none is supplied none and falls back on the
    # whole-tree digest, so no block stands in for the absent identity.
    supplied = recorded_spec_identity(comments=bodies)
    if supplied is not None:
        verdict_block += "\n" + spec_identity_block(identity=supplied) + "\n"
    # THE JUDGEMENT SUBJECT IS NOT APPENDED HERE (bd-ib-tzvtgc). Fabro injects this
    # goal into EVERY ACP node, and only `dod_gate` grades the subject, so
    # appending it made each request of each node carry the item's referenced
    # spec sections (bd-ib-qshcwc: 24,910 to 136,040 characters). The node reads
    # the same subject from the file `_dispatcher_dod_gate_subject` materializes.
    if not riders and (bounded.left_out == 0 or not include_riders):
        return escape_minijinja_literal(text=body + verdict_block)
    lines = [
        "",
        "Ledger comments (operator riders appended after filing; treat them as part of the brief):",
    ]
    if bounded.left_out:
        lines.append(left_out_line(item_id=item.id, riders=bounded))
    # Numbered over the RIDERS rather than over the comments, so the brief
    # carries no gap where a receipt was dropped — a gap reads as a comment the
    # renderer lost rather than one it deliberately omitted.
    for index, comment in enumerate(riders, start=1):
        lines.append(
            f"[{index}] {rewrite_minijinja_openers_for_goal(text=_comment_entry(comment=comment))}"
        )
    return escape_minijinja_literal(text=body + "\n".join(lines) + "\n" + verdict_block)


def _description_with_marked_definition_of_done(*, description: str) -> str:
    """The description, with its own Definition of Done section fenced by two marks.

    A `dod_gate` refusal is recorded as a ledger comment quoting the reference
    line as it stood, and the brief carries every comment, so a repaired item's
    goal holds the corrected line in the description and the stale one in that
    comment. The marks tell the node which text is the item's own section; the
    section is the verbatim slice `definition_of_done_source` reads, so the marks
    and the host-side grading agree on its extent. A description with no section
    is returned unchanged.
    """
    section = definition_of_done_source(description=description)
    if section == "":
        return description
    lines = description.splitlines(keepends=True)
    extent = len(section.splitlines(keepends=True))
    start = next(
        index for index in range(len(lines)) if "".join(lines[index : index + extent]) == section
    )
    before = "".join(lines[:start])
    after = "".join(lines[start + extent :])
    marked = f"{_DEFINITION_OF_DONE_BEGIN_MARK}\n{section}\n{_DEFINITION_OF_DONE_END_MARK}\n"
    return f"{before}{marked}{after}"


def _comment_entry(*, comment: WorkItemComment) -> str:
    """Format one rider as `(author, created_at) text`, dropping absent parts."""
    provenance = ", ".join(
        part for part in (comment.author, comment.created_at) if part is not None
    )
    if provenance == "":
        return comment.text
    return f"({provenance}) {comment.text}"

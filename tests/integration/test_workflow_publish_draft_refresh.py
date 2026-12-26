"""Draft publication refreshes its base without claiming workflow ownership.

Binds work-item ``bd-ib-qustjx``.  GitHub compares a new branch's workflow
files with the default branch at push time, so a run based on an older default
tip can look like it changed a workflow even when none of its commits did.  The
cases here execute the committed ``publish_draft`` shell body against a real
throwaway origin; the forge itself is the only doubled boundary.
"""

from __future__ import annotations

import hashlib
import os
import re
import shlex
import shutil
import stat
import subprocess
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path

import pytest
from livespec_orchestrator_beads_fabro.commands._dispatcher_publication_head import (
    PROOF_HEAD_PROGRAM_FILENAME,
    proof_head_program_source,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_record_file_merge import (
    RECORD_FILE_MERGE_PROGRAM_FILENAME,
    record_file_merge_program_source,
)
from livespec_orchestrator_beads_fabro.commands._dispatcher_record_file_regeneration import (
    RECORD_FILE_PROGRAM_FILENAME,
    record_file_program_source,
)

_REPO_ROOT = Path(__file__).resolve().parents[2]
_WORKFLOW = (
    _REPO_ROOT
    / ".claude-plugin"
    / ".fabro"
    / "workflows"
    / "implement-work-item"
    / "workflow.fabro"
)
_PUBLISH_BRANCH = "feat/bd-ib-qustjx"
_CALL_END = "--end-of-call--"
_NODE = re.compile(
    r"^\s*publish_draft\s*\[(?P<body>.*?)^\s*\]",
    re.DOTALL | re.MULTILINE,
)
_SCRIPT = re.compile(r'script="(?P<value>(?:[^"\\]|\\.)*)"')


@dataclass(frozen=True, kw_only=True)
class _Published:
    result: subprocess.CompletedProcess[str]
    calls: tuple[tuple[str, ...], ...]
    draft_created: bool
    sleep_calls: tuple[str, ...]


def _git(cwd: Path, *argv: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *argv],
        cwd=str(cwd),
        check=True,
        text=True,
        capture_output=True,
    )


def _configure(*, repo: Path) -> None:
    _git(repo, "config", "user.name", "publish-draft-test")
    _git(repo, "config", "user.email", "publish-draft-test@example.invalid")


def _commit(*, repo: Path, path: str, content: str, message: str) -> str:
    target = repo / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    _git(repo, "add", path)
    _git(repo, "commit", "-m", message)
    return _git(repo, "rev-parse", "HEAD").stdout.strip()


def _stale_run(*, tmp_path: Path) -> tuple[Path, str, str]:
    """A run with ordinary work, while master advances a workflow file."""
    origin = tmp_path / "origin.git"
    _git(tmp_path, "init", "--bare", "-b", "master", str(origin))

    seed = tmp_path / "seed"
    seed.mkdir()
    _git(seed, "init", "-b", "master")
    _configure(repo=seed)
    base = _commit(
        repo=seed,
        path=".github/workflows/ci.yml",
        content="name: old\n",
        message="initial workflow",
    )
    _git(seed, "remote", "add", "origin", str(origin))
    _git(seed, "push", "-u", "origin", "master")

    run = tmp_path / "run"
    _git(tmp_path, "clone", str(origin), str(run))
    _configure(repo=run)
    _git(run, "switch", "-c", "fabro/run/test")
    _commit(repo=run, path="src/change.txt", content="run work\n", message="run work")

    default = tmp_path / "default"
    _git(tmp_path, "clone", str(origin), str(default))
    _configure(repo=default)
    current = _commit(
        repo=default,
        path=".github/workflows/ci.yml",
        content="name: current\n",
        message="advance workflow",
    )
    _git(default, "push", "origin", "master")
    return run, base, current


def _publish_script(*, check_suite: str = "true") -> str:
    block = _NODE.search(_WORKFLOW.read_text(encoding="utf-8"))
    assert block is not None
    attr = _SCRIPT.search(block.group("body"))
    assert attr is not None
    return (
        attr.group("value")
        .replace(r"\"", '"')
        .replace("{{ inputs.default_branch }}", "master")
        .replace("{{ inputs.sandbox_check_suite }}", check_suite)
        .replace("{{ inputs.conformance_hook_install }}", "")
    )


def _forge_double(*, tmp_path: Path, push_refusal: str | None = None) -> Path:
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    gh = bin_dir / "gh"
    gh.write_text(
        "#!/bin/sh\n"
        'for arg in "$@"; do printf \'%s\\n\' "$arg" >> "$GH_CALLS"; done\n'
        f"printf '%s\\n' '{_CALL_END}' >> \"$GH_CALLS\"\n"
        'if test "$1" = pr && test "$2" = list && test "${LIVESPEC_LANDED_PR:-}" != ""; then\n'
        '  for arg in "$@"; do test "$arg" = "merged" && printf \'%s\\n\' "$LIVESPEC_LANDED_PR" && exit 0; done\n'
        "fi\n"
        'if test "$1 $2" = "pr view"; then printf \'%s\\n\' \'{"comments": []}\'; exit 0; fi\n'
        'if test "$1 $2" = "pr list" && test -f "$GH_CREATE_REFUSED" '
        '&& test "${LIVESPEC_OPEN_PRS_AFTER_CREATE:-}" != ""; then\n'
        "  printf '%s\\n' \"$LIVESPEC_OPEN_PRS_AFTER_CREATE\" "
        '| sed "s/__PUSHED_HEAD__/$(git rev-parse HEAD)/g"\n'
        "  exit 0\n"
        "fi\n"
        'if test "$1 $2" = "pr list" && test "${LIVESPEC_LATE_LANDED_PR:-}" != "" '
        '&& test -f "$GH_CREATE_REFUSED"; then\n'
        '  for arg in "$@"; do test "$arg" = "merged" && printf \'%s\\n\' "$LIVESPEC_LATE_LANDED_PR" && exit 0; done\n'
        "fi\n"
        'if test "$1 $2" = "pr create" && test "${LIVESPEC_LATE_LANDED_PR:-}" != ""; then\n'
        '  : > "$GH_CREATE_REFUSED"\n'
        '  echo "pull request create failed: No commits between master and $LIVESPEC_PUBLISH_BRANCH" >&2\n'
        "  exit 1\n"
        "fi\n"
        'if test "$1 $2" = "pr create" && test "${LIVESPEC_CREATE_FAILURE:-}" != ""; then\n'
        '  : > "$GH_CREATE_REFUSED"\n'
        "  printf '%s\\n' \"$LIVESPEC_CREATE_FAILURE\" >&2\n"
        "  exit 1\n"
        "fi\n"
        'if test "$1 $2" = "pr create"; then : > "$GH_DRAFT_CREATED"; fi\n'
        "exit 0\n",
        encoding="utf-8",
    )
    gh.chmod(gh.stat().st_mode | stat.S_IXUSR)
    sleep = bin_dir / "sleep"
    sleep.write_text(
        "#!/bin/sh\n" 'printf \'%s\\n\' "$1" >> "$SLEEP_CALLS"\n',
        encoding="utf-8",
    )
    sleep.chmod(sleep.stat().st_mode | stat.S_IXUSR)
    if push_refusal is not None:
        real_git = shutil.which("git")
        assert real_git is not None
        git = bin_dir / "git"
        git.write_text(
            "#!/bin/sh\n"
            'if test "$1" = push; then\n'
            f"  printf '%s\\n' {shlex.quote(push_refusal)} >&2\n"
            "  exit 1\n"
            "fi\n"
            f'exec {shlex.quote(real_git)} "$@"\n',
            encoding="utf-8",
        )
        git.chmod(git.stat().st_mode | stat.S_IXUSR)
    return bin_dir


def _calls(*, path: Path) -> tuple[tuple[str, ...], ...]:
    if not path.exists():
        return ()
    calls: list[tuple[str, ...]] = []
    current: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line == _CALL_END:
            calls.append(tuple(current))
            current = []
        else:
            current.append(line)
    return tuple(calls)


def _publish(
    *,
    tmp_path: Path,
    run: Path,
    landed_pr: str | None = None,
    late_landed_pr: str | None = None,
    dispatch_pull_requests: str | None = None,
    check_suite: str = "true",
    push_refusal: str | None = None,
    create_failure: str | None = None,
    open_prs_after_create: str | None = None,
) -> _Published:
    calls = tmp_path / "gh-calls"
    created = tmp_path / "draft-created"
    sleep_calls = tmp_path / "sleep-calls"
    bin_dir = _forge_double(tmp_path=tmp_path, push_refusal=push_refusal)
    plugins_root = tmp_path / "plugins"
    plugins_root.mkdir()
    _ = (plugins_root / PROOF_HEAD_PROGRAM_FILENAME).write_text(
        proof_head_program_source(), encoding="utf-8"
    )
    _ = (plugins_root / RECORD_FILE_MERGE_PROGRAM_FILENAME).write_text(
        record_file_merge_program_source(), encoding="utf-8"
    )
    _ = (plugins_root / RECORD_FILE_PROGRAM_FILENAME).write_text(
        record_file_program_source(), encoding="utf-8"
    )
    env = {
        key: value
        for key, value in os.environ.items()
        if key != "COVERAGE_PROCESS_START" and not key.startswith("COV_CORE")
    }
    env.update(
        {
            "PATH": f"{bin_dir}{os.pathsep}{env.get('PATH', '')}",
            "GH_CALLS": str(calls),
            "GH_DRAFT_CREATED": str(created),
            "LIVESPEC_PUBLISH_BRANCH": _PUBLISH_BRANCH,
            "LIVESPEC_LANDED_PR": landed_pr or "",
            "LIVESPEC_LATE_LANDED_PR": late_landed_pr or "",
            "LIVESPEC_CREATE_FAILURE": create_failure or "",
            "LIVESPEC_OPEN_PRS_AFTER_CREATE": open_prs_after_create or "",
            "LIVESPEC_DISPATCH_PULL_REQUESTS": dispatch_pull_requests or "",
            "GH_CREATE_REFUSED": str(tmp_path / "create-refused"),
            "SLEEP_CALLS": str(sleep_calls),
            "LIVESPEC_SANDBOX_CLAUDE_PLUGINS_ROOT": str(plugins_root),
        }
    )
    result = subprocess.run(
        ["sh", "-c", _publish_script(check_suite=check_suite)],
        cwd=str(run),
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    return _Published(
        result=result,
        calls=_calls(path=calls),
        draft_created=created.is_file(),
        sleep_calls=tuple(sleep_calls.read_text(encoding="utf-8").splitlines())
        if sleep_calls.exists()
        else (),
    )


def _record_conflicted_run(*, tmp_path: Path) -> Path:
    """A draft whose JSON record conflict removes distinct base entries."""
    origin = tmp_path / "record-origin.git"
    _git(tmp_path, "init", "--bare", "-b", "master", str(origin))

    seed = tmp_path / "record-seed"
    seed.mkdir()
    _git(seed, "init", "-b", "master")
    _configure(repo=seed)
    _commit(
        repo=seed,
        path=".livespec.jsonc",
        content=(
            "{\n"
            '  "livespec-orchestrator-beads-fabro": {\n'
            '    "dispatcher": {\n'
            '      "record_files": [\n'
            '        {"path": "record.json", "format": "json-array", "key": ["id"]}\n'
            "      ]\n"
            "    }\n"
            "  }\n"
            "}\n"
        ),
        message="declare record",
    )
    _commit(
        repo=seed,
        path=".gitattributes",
        content="record.json merge=record-conflict\n",
        message="configure record conflict",
    )
    _commit(
        repo=seed,
        path="record.json",
        content='[{"id": "seed"}, {"id": "removed-by-run"}, {"id": "removed-by-default"}]\n',
        message="seed record",
    )
    _git(seed, "remote", "add", "origin", str(origin))
    _git(seed, "push", "-u", "origin", "master")

    run = tmp_path / "record-run"
    _git(tmp_path, "clone", str(origin), str(run))
    _configure(repo=run)
    _git(run, "config", "merge.record-conflict.driver", "false")
    _git(run, "switch", "-c", "fabro/run/record")
    _commit(
        repo=run,
        path="record.json",
        content='[{"id": "seed"}, {"id": "removed-by-default"}]\n',
        message="run record",
    )

    default = tmp_path / "record-default"
    _git(tmp_path, "clone", str(origin), str(default))
    _configure(repo=default)
    _commit(
        repo=default,
        path="record.json",
        content='[{"id": "seed"}, {"id": "removed-by-run"}]\n',
        message="default record",
    )
    _git(default, "push", "origin", "master")
    return run


def test_stale_base_is_refreshed_before_a_workflow_clean_branch_is_published(
    tmp_path: Path,
) -> None:
    run, stale_base, current_base = _stale_run(tmp_path=tmp_path)

    published = _publish(tmp_path=tmp_path, run=run)
    _git(run, "fetch", "origin", "master")

    assert published.result.returncode == 0, published.result.stderr
    assert _git(run, "merge-base", "HEAD", "origin/master").stdout.strip() == current_base
    assert _git(run, "merge-base", "--is-ancestor", stale_base, "HEAD").returncode == 0
    remote_head = _git(run, "ls-remote", "origin", f"refs/heads/{_PUBLISH_BRANCH}").stdout.split()[
        0
    ]
    assert remote_head == _git(run, "rev-parse", "HEAD").stdout.strip()
    assert published.draft_created is True
    create = next(call for call in published.calls if call[:2] == ("pr", "create"))
    assert "--draft" in create
    assert create[create.index("--base") + 1] == "master"
    assert create[create.index("--head") + 1] == _PUBLISH_BRANCH


def test_declared_record_conflict_is_merged_before_draft_publication(tmp_path: Path) -> None:
    """Scenario 200 preserves independent removals before draft publication."""
    run = _record_conflicted_run(tmp_path=tmp_path)
    trace = tmp_path / "publication-trace"
    gate = tmp_path / "gate"
    gate.write_text(
        "#!/bin/sh\n"
        f"printf 'gate:%s\\n' \"$(git rev-parse HEAD)\" >> {shlex.quote(str(trace))}\n",
        encoding="utf-8",
    )
    gate.chmod(gate.stat().st_mode | stat.S_IXUSR)
    pre_push = run / ".git" / "hooks" / "pre-push"
    pre_push.write_text(
        "#!/bin/sh\n"
        f"printf 'push:%s\\n' \"$(git rev-parse HEAD)\" >> {shlex.quote(str(trace))}\n",
        encoding="utf-8",
    )
    pre_push.chmod(pre_push.stat().st_mode | stat.S_IXUSR)

    published = _publish(tmp_path=tmp_path, run=run, check_suite=f"sh {shlex.quote(str(gate))}")

    assert published.result.returncode == 0, published.result.stderr
    assert (
        "LIVESPEC_RECORD_FILE_MERGED: path=record.json format=json-array" in published.result.stderr
    )
    assert (run / "record.json").read_text(encoding="utf-8") == (
        "[\n" "  {\n" '    "id": "seed"\n' "  }\n" "]\n"
    )
    refreshed_head = _git(run, "rev-parse", "HEAD").stdout.strip()
    assert trace.read_text(encoding="utf-8").splitlines() == [
        f"gate:{refreshed_head}",
        f"push:{refreshed_head}",
    ]
    assert published.draft_created is True


def test_reentry_after_master_advances_preserves_the_published_tip(
    tmp_path: Path,
) -> None:
    run, _, _ = _stale_run(tmp_path=tmp_path)
    first_call = tmp_path / "first-call"
    first_call.mkdir()

    first = _publish(tmp_path=first_call, run=run)

    assert first.result.returncode == 0, first.result.stderr
    published_tip = _git(run, "rev-parse", "HEAD").stdout.strip()

    origin = Path(_git(run, "remote", "get-url", "origin").stdout.strip())
    default = tmp_path / "later-default"
    _git(tmp_path, "clone", str(origin), str(default))
    _configure(repo=default)
    current_base = _commit(
        repo=default,
        path=".github/workflows/ci.yml",
        content="name: later\n",
        message="advance workflow again",
    )
    _git(default, "push", "origin", "master")

    second_call = tmp_path / "second-call"
    second_call.mkdir()
    second = _publish(tmp_path=second_call, run=run)
    _git(run, "fetch", "origin", "master")

    assert second.result.returncode == 0, second.result.stderr
    refreshed_tip = _git(run, "rev-parse", "HEAD").stdout.strip()
    assert refreshed_tip != published_tip
    assert _git(run, "merge-base", "HEAD", "origin/master").stdout.strip() == current_base
    assert _git(run, "merge-base", "--is-ancestor", published_tip, "HEAD").returncode == 0
    remote_head = _git(run, "ls-remote", "origin", f"refs/heads/{_PUBLISH_BRANCH}").stdout
    assert remote_head.split()[0] == refreshed_tip


def test_history_fold_replays_red_checksum_after_a_fix_changes_the_red_test(
    tmp_path: Path,
) -> None:
    """A folded publication must not retain a Red checksum for stale test bytes."""
    origin = tmp_path / "origin.git"
    _git(tmp_path, "init", "--bare", "-b", "master", str(origin))

    seed = tmp_path / "seed"
    seed.mkdir()
    _git(seed, "init", "-b", "master")
    _configure(repo=seed)
    _commit(repo=seed, path="README.md", content="seed\n", message="initial commit")
    _git(seed, "remote", "add", "origin", str(origin))
    _git(seed, "push", "-u", "origin", "master")

    run = tmp_path / "run"
    _git(tmp_path, "clone", str(origin), str(run))
    _configure(repo=run)
    _git(run, "switch", "-c", "fabro/run/checksum")
    red_test = "tests/test_subject.py"
    red_bytes = "def test_subject() -> None:\n    assert False\n"
    red_checksum = hashlib.sha256(red_bytes.encode()).hexdigest()
    _commit(
        repo=run,
        path=red_test,
        content=red_bytes,
        message=(
            "fix: implement subject\n\n"
            f"TDD-Red-Test-File-Checksum: sha256:{red_checksum}\n"
            "TDD-Green-Verified-At: 2026-11-21T00:00:00Z"
        ),
    )
    _commit(
        repo=run,
        path=".fabro/checkpoint",
        content="janitor\n",
        message="fabro(run): janitor (success)",
    )
    fixed_bytes = "def test_subject() -> None:\n    assert True\n"
    _commit(
        repo=run,
        path=red_test,
        content=fixed_bytes,
        message="fix: repair subject test",
    )
    _commit(
        repo=run,
        path=".fabro/publish-checkpoint",
        content="publish\n",
        message="fabro(run): publish_draft (success)",
    )

    published = _publish(tmp_path=tmp_path, run=run)

    assert published.result.returncode == 0, published.result.stderr
    folded_message = _git(run, "log", "-1", "--format=%B").stdout
    recorded = re.search(
        r"^TDD-Red-Test-File-Checksum: sha256:([0-9a-f]{64})$",
        folded_message,
        re.MULTILINE,
    )
    assert recorded is not None
    assert recorded.group(1) == hashlib.sha256((run / red_test).read_bytes()).hexdigest()


def test_a_landed_publication_ends_before_push_or_draft_creation(tmp_path: Path) -> None:
    """Scenario 256: a merge already in master does not need republication."""
    run, _, merged_head = _stale_run(tmp_path=tmp_path)
    _git(run, "fetch", "origin", "master")
    _git(run, "reset", "--hard", "origin/master")

    published = _publish(
        tmp_path=tmp_path,
        run=run,
        landed_pr=f"73\t{merged_head}\t{merged_head}",
        dispatch_pull_requests="12 73",
    )

    assert published.result.returncode == 0, published.result.stderr
    assert "LIVESPEC_MERGED_RECONCILE" in published.result.stderr
    assert published.draft_created is False
    assert not any(call[:2] == ("pr", "create") for call in published.calls)
    remote = _git(run, "ls-remote", "origin", f"refs/heads/{_PUBLISH_BRANCH}").stdout
    assert remote == ""
    marker = run / ".git" / "livespec-publication" / "livespec-merged-reconcile"
    marker_text = marker.read_text(encoding="utf-8")
    assert "pull_request=73" in marker_text
    assert f"merge_commit={merged_head}" in marker_text
    assert f"merged_head={merged_head}" in marker_text
    assert "proof_head=none" in marker_text
    assert "heads_equal=false" in marker_text


def test_a_publication_that_lands_before_draft_creation_is_refused_ends_as_landed(
    tmp_path: Path,
) -> None:
    """Scenario 256: a refused creation re-asks whether the publication already landed."""
    run, _, merged_head = _stale_run(tmp_path=tmp_path)
    _git(run, "fetch", "origin", "master")
    _git(run, "reset", "--hard", "origin/master")

    published = _publish(
        tmp_path=tmp_path,
        run=run,
        late_landed_pr=f"73\t{merged_head}\t{merged_head}",
        dispatch_pull_requests="73",
    )

    assert published.result.returncode == 0, published.result.stderr
    assert "LIVESPEC_PUBLISH_DRAFT_CREATE_FAILED" not in published.result.stderr
    assert "LIVESPEC_MERGED_RECONCILE" in published.result.stderr
    assert published.draft_created is False
    marker = run / ".git" / "livespec-publication" / "livespec-merged-reconcile"
    assert "pull_request=73" in marker.read_text(encoding="utf-8")


def test_a_refused_draft_creation_with_nothing_landed_still_fails_closed(
    tmp_path: Path,
) -> None:
    """Scenario 256: with no landed publication the creation refusal is unchanged."""
    run, _, _ = _stale_run(tmp_path=tmp_path)

    published = _publish(tmp_path=tmp_path, run=run, late_landed_pr="73\tnull\tnull")

    assert published.result.returncode != 0
    assert "LIVESPEC_PUBLISH_DRAFT_CREATE_FAILED" in published.result.stderr
    assert "LIVESPEC_MERGED_RECONCILE" not in published.result.stderr


def test_a_failed_draft_creation_adopts_an_open_pull_request_at_the_pushed_head(
    tmp_path: Path,
) -> None:
    """Scenario 369: the forge can create a draft before reporting its 5xx."""
    run, _, _ = _stale_run(tmp_path=tmp_path)

    published = _publish(
        tmp_path=tmp_path,
        run=run,
        create_failure="HTTP 502 Bad Gateway",
        open_prs_after_create="811\t__PUSHED_HEAD__",
    )

    assert published.result.returncode == 0, published.result.stderr
    assert "LIVESPEC_PUBLISH_DRAFT_PUBLISHED" in published.result.stderr
    assert "pull_request=#811" in published.result.stderr
    assert published.draft_created is False


def _reread_delays() -> tuple[int, ...]:
    """The script's own fixed re-read schedule, read off the committed bytes."""
    loop = re.search(r"for retry_delay in (?P<delays>[0-9 ]+); do", _publish_script())
    assert loop is not None
    return tuple(int(delay) for delay in loop.group("delays").split())


def test_a_failed_draft_creation_with_no_pull_request_at_the_pushed_head_fails_closed_naming_rereads(
    tmp_path: Path,
) -> None:
    """Scenario 369: the 5xx with nothing created fails closed and counts its re-reads."""
    run, _, _ = _stale_run(tmp_path=tmp_path)

    published = _publish(tmp_path=tmp_path, run=run, create_failure="HTTP 502 Bad Gateway")

    assert published.result.returncode != 0
    assert "LIVESPEC_PUBLISH_DRAFT_CREATE_FAILED" in published.result.stderr
    assert f"made {len(_reread_delays())} re-reads" in published.result.stderr
    assert "LIVESPEC_PUBLISH_DRAFT_PUBLISHED" not in published.result.stderr
    assert published.draft_created is False


def test_a_failed_draft_creation_rereads_the_forge_at_increasing_intervals_up_to_a_fixed_cap(
    tmp_path: Path,
) -> None:
    """Scenario 369: the re-read intervals strictly increase and their count is the cap."""
    run, _, _ = _stale_run(tmp_path=tmp_path)

    published = _publish(tmp_path=tmp_path, run=run, create_failure="HTTP 503 Service Unavailable")

    delays = _reread_delays()
    rereads = [
        call
        for call in published.calls
        if call[:2] == ("pr", "list")
        and "--state" in call
        and call[call.index("--state") + 1] == "open"
    ]
    # The lookup before creation is the first open-state list; the rest are re-reads.
    assert len(rereads) - 1 == len(delays)
    recorded = tuple(int(call) for call in published.sleep_calls[-len(delays) :])
    assert recorded == delays
    assert all(later > earlier for earlier, later in pairwise(recorded))
    assert len(delays) == 3


def test_a_failed_draft_creation_does_not_adopt_an_open_pull_request_at_a_different_head(
    tmp_path: Path,
) -> None:
    """Scenario 369: an open pull request for the branch at another head is not adopted."""
    run, _, _ = _stale_run(tmp_path=tmp_path)

    published = _publish(
        tmp_path=tmp_path,
        run=run,
        create_failure="HTTP 502 Bad Gateway",
        open_prs_after_create="811\t" + "0" * 40,
    )

    assert published.result.returncode != 0
    assert "LIVESPEC_PUBLISH_DRAFT_PUBLISHED" not in published.result.stderr
    assert "LIVESPEC_PUBLISH_DRAFT_CREATE_FAILED" in published.result.stderr
    assert "observed open pull request #811 at " + "0" * 40 in published.result.stderr


@pytest.mark.parametrize("dispatch_pull_requests", ["", "12 730", "7"])
@pytest.mark.parametrize("phase", ["before_push", "after_refused_creation"])
def test_a_merged_pull_request_no_dispatch_record_names_is_not_a_landed_publication(
    tmp_path: Path, dispatch_pull_requests: str, phase: str
) -> None:
    """Scenario 256: a reused branch name's merged pull request is not this item's."""
    run, _, merged_head = _stale_run(tmp_path=tmp_path)
    _git(run, "fetch", "origin", "master")
    _git(run, "reset", "--hard", "origin/master")
    merged = f"73\t{merged_head}\t{merged_head}"

    published = _publish(
        tmp_path=tmp_path,
        run=run,
        landed_pr=merged if phase == "before_push" else None,
        late_landed_pr=merged if phase == "after_refused_creation" else None,
        dispatch_pull_requests=dispatch_pull_requests,
    )

    assert "LIVESPEC_MERGED_RECONCILE" not in published.result.stderr
    marker = run / ".git" / "livespec-publication" / "livespec-merged-reconcile"
    assert not marker.exists()
    if phase == "before_push":
        assert published.result.returncode == 0, published.result.stderr
        assert published.draft_created is True
    else:
        assert published.result.returncode != 0
        assert "LIVESPEC_PUBLISH_DRAFT_CREATE_FAILED" in published.result.stderr


@pytest.mark.parametrize("rendered_merge_commit", ["", "null"])
def test_a_merged_pull_request_with_no_merge_commit_is_not_a_landed_publication(
    tmp_path: Path, rendered_merge_commit: str
) -> None:
    """Scenario 256: a merged pull request without a full merge commit name is not landed."""
    run, _, merged_head = _stale_run(tmp_path=tmp_path)
    _git(run, "fetch", "origin", "master")
    _git(run, "reset", "--hard", "origin/master")

    published = _publish(
        tmp_path=tmp_path,
        run=run,
        landed_pr=f"73\t{rendered_merge_commit}\t{merged_head}",
        dispatch_pull_requests="73",
    )

    assert "LIVESPEC_MERGED_RECONCILE" not in published.result.stderr
    marker = run / ".git" / "livespec-publication" / "livespec-merged-reconcile"
    assert not marker.exists()


def test_divergent_prior_run_branch_is_refused_without_mutating_this_run(
    tmp_path: Path,
) -> None:
    run, _, _ = _stale_run(tmp_path=tmp_path)
    local_tip = _git(run, "rev-parse", "HEAD").stdout.strip()
    origin = Path(_git(run, "remote", "get-url", "origin").stdout.strip())

    prior = tmp_path / "prior-run"
    _git(tmp_path, "clone", str(origin), str(prior))
    _configure(repo=prior)
    _git(prior, "switch", "-c", "prior-run")
    prior_tip = _commit(
        repo=prior,
        path="src/prior.txt",
        content="prior run\n",
        message="prior run work",
    )
    _git(prior, "push", "origin", f"HEAD:refs/heads/{_PUBLISH_BRANCH}")

    call = tmp_path / "divergent-call"
    call.mkdir()
    refused = _publish(tmp_path=call, run=run)

    assert refused.result.returncode != 0
    assert "LIVESPEC_PUBLISH_DRAFT_PUSH_FAILED" in refused.result.stderr
    assert _git(run, "rev-parse", "HEAD").stdout.strip() == local_tip
    remote = _git(run, "ls-remote", "origin", f"refs/heads/{_PUBLISH_BRANCH}").stdout
    assert remote.split()[0] == prior_tip
    assert refused.calls == ()
    assert refused.draft_created is False


def test_a_pre_push_hook_refusal_names_its_failed_targets_in_the_refresh_repair_brief(
    tmp_path: Path,
) -> None:
    """Scenario 224 attributes a refused push to the hook that refused it."""
    run, _, _ = _stale_run(tmp_path=tmp_path)
    pre_push = run / ".git" / "hooks" / "pre-push"
    pre_push.write_text(
        "#!/bin/sh\n"
        "printf '%s\\n' 'Failed targets (2):' >&2\n"
        "printf '%s\\n' '  - check-per-file-coverage' >&2\n"
        "printf '%s\\n' '  - check-coverage' >&2\n"
        "exit 1\n",
        encoding="utf-8",
    )
    pre_push.chmod(pre_push.stat().st_mode | stat.S_IXUSR)

    refused = _publish(tmp_path=tmp_path, run=run)

    assert refused.result.returncode != 0
    assert "LIVESPEC_PUBLISH_DRAFT_GATE_REJECTED" in refused.result.stderr
    brief = run / ".git" / "livespec-publication" / "livespec-refresh-repair-brief"
    assert "failed-gate-targets: check-per-file-coverage, check-coverage" in brief.read_text(
        encoding="utf-8"
    )
    assert refused.draft_created is False


def test_a_non_fast_forward_push_refusal_names_the_stale_publish_branch(
    tmp_path: Path,
) -> None:
    """Scenario 224 directs the operator to reconcile an actually stale branch."""
    run, _, _ = _stale_run(tmp_path=tmp_path)
    gate_trace = tmp_path / "declared-gate-ran"

    refused = _publish(
        tmp_path=tmp_path,
        run=run,
        check_suite=f"sh -c 'printf declared-gate-ran > {shlex.quote(str(gate_trace))}'",
        push_refusal="! [rejected] HEAD -> feat/bd-ib-qustjx (non-fast-forward)",
    )

    assert refused.result.returncode != 0
    assert (
        gate_trace.exists()
    ), "a refusal without a hook target summary still runs the declared gate"
    message = refused.result.stderr.split("LIVESPEC_PUBLISH_DRAFT_PUSH_FAILED: ", 1)[1]
    assert "origin rejected the push as non-fast-forward" in message
    assert "reconcile the stale publish branch" in message
    assert refused.draft_created is False


def test_an_unreachable_origin_is_named_after_the_push_marker(tmp_path: Path) -> None:
    """Scenario 224 keeps a dead origin distinct from a stale branch."""
    run, _, _ = _stale_run(tmp_path=tmp_path)

    refused = _publish(
        tmp_path=tmp_path,
        run=run,
        push_refusal="fatal: Could not resolve host: origin.example.invalid",
    )

    assert refused.result.returncode != 0
    message = refused.result.stderr.split("LIVESPEC_PUBLISH_DRAFT_PUSH_FAILED: ", 1)[1]
    assert "origin could not be reached" in message
    assert "stale publish branch" not in message
    assert refused.draft_created is False


def test_an_authentication_push_refusal_from_the_path_stub_stays_fail_closed(
    tmp_path: Path,
) -> None:
    """A recorded authentication refusal is never mistaken for a repairable gate failure."""
    run, _, _ = _stale_run(tmp_path=tmp_path)

    refused = _publish(
        tmp_path=tmp_path,
        run=run,
        push_refusal="fatal: Authentication failed for 'https://example.invalid/repo.git'",
    )

    assert refused.result.returncode != 0
    assert "LIVESPEC_PUBLISH_DRAFT_PUSH_FAILED" in refused.result.stderr
    assert "LIVESPEC_REFRESH_REPAIR" not in refused.result.stderr
    brief = run / ".git" / "livespec-publication" / "livespec-refresh-repair-brief"
    assert not brief.exists()
    assert refused.draft_created is False


def test_a_landed_publication_whose_pr_head_is_not_the_tip_still_ends_as_landed(
    tmp_path: Path,
) -> None:
    """Scenario 256: containment and emptiness are judged against the tip, not the PR head."""
    run, _, tip = _stale_run(tmp_path=tmp_path)
    _git(run, "fetch", "origin", "master")
    _git(run, "reset", "--hard", "origin/master")
    absent_pr_head = "b" * 40

    published = _publish(
        tmp_path=tmp_path,
        run=run,
        landed_pr=f"73\t{tip}\t{absent_pr_head}",
        dispatch_pull_requests="73",
    )

    assert published.result.returncode == 0, published.result.stderr
    assert "LIVESPEC_MERGED_RECONCILE" in published.result.stderr
    assert published.draft_created is False
    marker = run / ".git" / "livespec-publication" / "livespec-merged-reconcile"
    assert f"merged_head={absent_pr_head}" in marker.read_text(encoding="utf-8")


def test_verify_pr_accepts_a_recorded_merged_reconcile_ending(tmp_path: Path) -> None:
    """A recorded merged-reconcile ending passes verify_pr without a head ancestry test."""
    run, _, _ = _stale_run(tmp_path=tmp_path)
    state = run / ".git" / "livespec-publication"
    state.mkdir(parents=True, exist_ok=True)
    (state / "livespec-merged-reconcile").write_text("pull_request=73\n", encoding="utf-8")
    block = re.search(
        r"^\s*verify_pr\s*\[(?P<body>.*?)^\s*\]",
        _WORKFLOW.read_text(encoding="utf-8"),
        re.DOTALL | re.MULTILINE,
    )
    assert block is not None
    attr = _SCRIPT.search(block.group("body"))
    assert attr is not None
    script = attr.group("value").replace(r"\"", '"')

    result = subprocess.run(
        ["bash", "-c", script], cwd=str(run), text=True, capture_output=True, check=False
    )

    assert result.returncode == 0, result.stderr
    assert "LIVESPEC_PR_MERGED_BEFORE_VERIFY" in result.stderr

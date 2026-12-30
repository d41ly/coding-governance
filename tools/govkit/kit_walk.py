#!/usr/bin/env python3
"""kit_walk.py — how an install and an update of the kits end: one closing word, the orders they leave the owner, and the owner's own
run of those (DEPL-dShippedRelease-17). `govkit.py install`, `update --write` and `attend` load it; it has no verb of its own.

    python kit_walk.py --fixture --plant <case> [--stub terminal]
    python kit_walk.py --selftest                                    every case, over repositories of its own

THE WORD. `KIT_WALK_OUTCOMES` is the closed set, in the order it is read: the first one a run's state fits is its word, and the item's
route is that word's. Any other that fits stands after it on the same line, so nothing is lost where two do. A run whose state fits
none, a finding no word says among them, prints that state in the word's place and never a default; its exit stays its own.

WHERE `lost-change` STANDS (DEPL-dShippedRelease-29 S6), the word of `update`'s exit 3. After the two words of a run that wrote nothing,
which it never falls beside. After `step-failed`, whose run is not over, and after `attended`, whose route is the owner's own item: this
word's is `end`, so ahead of either it would close the run over what still waits. Before `held-edits` and `no-target`, which lost nothing,
and before `applied`. It is a word where a finding stands beside it too, since its exit hides that finding's own, and the line says both.

THE ORDERS. `write_hook_orders` leaves one file and one `open` row of the receipt for each run of the adopter's own that a verb owes
(`KIT_HOOKS` in the engine), and a later run of the verb writes them again. `write_install_order` leaves one file for all that an
install stopped at. Neither starts anything.

THE OWNER'S RUN is `govkit.py`'s `cmd_attend`. What it runs is read here, by `read_attended_rows`, from gov's own tables: the receipt
says which row is open and never what to run, since a person can edit it.

WHAT IT DOES NOT CHECK: that a hook the owner ran did its work, whose own exit is all that is read; and the real drift read behind
`stale-edge`, which `fixtures/stale_edges.py` grades and one case here stands in for.
"""
from __future__ import annotations

import argparse
import contextlib
import functools
import hashlib
import io
import json
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from unittest import mock

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import govkit  # noqa: E402  the deployer beside this file: the receipt, the orders and the walk
import kit_release  # noqa: E402  a sibling kit's verb run in a repository

steps = govkit.upgrade_steps
#: The closed set, in the order a run is read against it. `lock-reclaimed` is a note on another word and never the first.
KIT_WALK_OUTCOMES = ("downgrade-refused", "stale-edge", "step-failed", "attended", "lost-change", "held-edits", "no-target", "applied", "lock-reclaimed")
OUTBOX, RECEIPT = ".governance/outbox", ".governance/install.json"
#: Two of the kinds of an `orders` row that wait for the owner, `steps.OWNER_ROW_KINDS`: what `attend` runs, and what an install leaves.
HOOK_ROW, INSTALL_ROW = steps.HOOK_ROW, steps.INSTALL_ROW
#: The kind and the id under which the two files of this program are named.
HOOK_ORDER, INSTALL_ORDER, INSTALL_ID = "attended-hook", "attended-install", "install/left"
#: The mailbox's kind of a failed step, and the slug a walk with no build of its own raises it under.
ITEM_KIND, ITEM_SLUGS = "step-failed", {"install": "kitsInstall", "update": "kitsUpdate"}


# --------------------------------------------------------------------------------------------- the closing word
def read_unsaid(run) -> str:
    """What the state `run` holds that no word of the set says: a finding, or upgrade steps that wait where this run walked none, or an
    install receipt that did not move for rows nobody can attribute; or ""."""
    walk = run.get("walk") or {}
    other = [f for f in run.get("findings") or [] if f not in (run.get("explained") or [])]
    if other:
        return f"{len(other)} finding(s) that no word says: {' '.join(other[0].split())[:300]}"
    if walk.get("hold") and walk.get("pending") and not run.get("held"):
        return f"{walk['pending']} upgrade step(s) wait and this run walked none: {walk['hold']}"
    if run.get("unstamped"):
        return (f"the install receipt did not move: {run['unstamped']} row(s) of it read `unattributed`, so this run graded none of them. Say which "
                "gov version each came from with `govkit adopt --re-adopt --pin <path>=<rev> --write`, then update again")
    return ""


def derive_walk_words(run) -> list[str]:
    """The words of `KIT_WALK_OUTCOMES` that the state `run` fits, in its order: `findings` and `explained`, every finding of the run and
    those a word says; `walk`, with `stopped`, `failure`, `hold` and `pending`; `downgrade`, `stale`, `held`, `targetless`, `orders`,
    `lost`, `unstamped`, `reclaimed` and the exit `status`. A Refusal names the state that fits none."""
    walk = run.get("walk") or {}
    failure = str(walk.get("failure") or "")
    waits = bool(walk.get("stopped")) and failure.startswith(steps.ATTENDED_STOP)
    late = ["lock-reclaimed"] if run.get("reclaimed") else []
    for word, fits in (("downgrade-refused", run.get("downgrade")), ("stale-edge", run.get("stale")),
                       ("step-failed", walk.get("stopped") and not waits)):
        if fits:
            return [word, *(["lost-change"] if run.get("lost") else []), *late]
    if read_unsaid(run) and not run.get("lost"):
        raise govkit.Refusal(read_unsaid(run))
    opened = [row for row in run.get("orders") or [] if isinstance(row, dict) and row.get("state") != "applied"
              and row.get("kind") in steps.OWNER_ROW_KINDS]
    words = [word for word, fits in (("attended", waits or opened), ("lost-change", run.get("lost")), ("held-edits", run.get("held")), ("no-target", run.get("targetless"))) if fits]
    if not words and run.get("status") != 0:
        raise govkit.Refusal(f"it exits {run.get('status')} with nothing said of why")
    return [*(words or ["applied"]), *late]


def derive_walk_outcome(run) -> str:
    """The one word a run closes on, by which its item is routed (S1)."""
    return derive_walk_words(run)[0]


def read_targetless(target) -> list[str]:
    """The harnesses of the target's `runtime.harnesses` that declare no place to install anything, so nothing was installed for them. A
    deployer with no policy or runtime kit beside it has read none."""
    found = []
    try:
        for name in steps.read_harness_names(target):
            for kind in ("settings", "skill"):
                try:
                    steps.resolve_harness_target(kind, [name])
                    break
                except govkit.Refusal:
                    continue
            else:
                found.append(name)
    except (LookupError, govkit.Refusal):
        return []
    return found


def print_walk_outcome(verb, target, run, status) -> None:
    """S1: the last line of a run of `verb` over `target` that ended at `status`, read from the state `run`: its word, and any other that
    fits; or, where none does, what that state is. A step that failed raises one owner item first, but on gov's own tree, whose lander
    reads the exit and where no rollback is taken."""
    run = {**run, "status": status, "reclaimed": govkit._LOCK_RECLAIMED, "targetless": read_targetless(target)}
    seeded = run.get("seeded") or []
    if seeded:
        print(f"govkit {verb} — read {', '.join(seeded)}: gov filled each in with its defaults, and they are yours to change")
    for name in run["targetless"]:
        print(f"govkit {verb} — nothing is installed for the harness {name}: its adapter declares no place for it")
    try:
        words = derive_walk_words(run)
    except govkit.Refusal as exc:
        print(f"govkit {verb} — no outcome: {exc}")
        return
    if words[0] == "step-failed" and not run.get("source"):
        write_step_item(target, ITEM_SLUGS[verb], run["walk"]["stopped"])
    unsaid = read_unsaid(run) if words[0] != "step-failed" else ""   # whose own finding is the step's
    print(f"govkit {verb} — outcome: {words[0]}" + (f" · also {', '.join(words[1:])}" if words[1:] else "") + (f" · and {unsaid}" if unsaid else ""))


def write_step_item(target, build, step) -> None:
    """One owner item under `build` in the target's own mailbox: `step` failed, and the choice is to run it again or to roll the update
    back. The mailbox opens none a second time for one step, and where it takes none a line says so."""
    try:
        status, out, err = kit_release.run_kit_verb(target, "runtime", "owner_items.py", "raise", ITEM_KIND, build, "--option", "rerun",
                                                    "--option", "rollback", "--recommend", "rerun", "--key", step)
    except govkit.Refusal as exc:
        status, out, err = 2, "", str(exc)
    said = (out.strip() or err.strip() or "it printed nothing").splitlines()
    print("\n".join(said) if status == 0 else f"kits — {step} · owner item not raised, exit {status}: {said[-1][:300]}")


# --------------------------------------------------------------------------------------------- the orders
def derive_hook_id(hook, argv) -> str:
    """The id of a hook's row and of its file. A command that is a verb of a program's own `adopt` is named by that verb too, since an
    install and an update owe different ones and neither may take the other's place."""
    words = [w for w in argv[2:4] if not w.startswith("-")]
    return f"hook/{hook}" + (f".{words[1]}" if words[:1] == [hook] and len(words) > 1 else "")


def write_hook_orders(target, verb, receipt) -> list[dict]:
    """S4: an order file and an `open` row of `receipt`'s `orders` for each run of the adopter's own that `verb` leaves owed, by
    `read_kit_hooks`. A row of the same hook gives way to it, so a second run leaves each once. The caller writes the receipt."""
    target, made = pathlib.Path(target), []
    for hook, argv, why in govkit.read_kit_hooks(verb, receipt, govkit.load_deploy(target))[0]:
        key = derive_hook_id(hook, argv)
        path = govkit.write_row_order(target / OUTBOX, HOOK_ORDER, key.partition("/")[2], govkit.render_attended_order("hook", argv, why))
        made.append({"kind": HOOK_ROW, "id": key, "path": path.relative_to(target).as_posix(), "state": "open"})
        print(f"govkit {verb} — yours to run: {shlex.join(argv)} · {made[-1]['path']}")
    ids = {row["id"] for row in made}
    receipt["orders"] = [row for row in receipt.get("orders") or [] if not (isinstance(row, dict) and row.get("id") in ids)] + made
    return made


def render_kit_command(target, eid, desc, argv) -> str:
    """One command of a kit's descriptor as the owner would type it in the target."""
    ctx = govkit.target_context(target, govkit.load_deploy(target), eid, desc)
    return shlex.join(govkit.resolve_tokens(word, ctx)[0] for word in argv)


def write_install_order(target, descs, stops, renders, red, silenced, unwired=()) -> list[dict]:
    """S3: the one order for all an install stopped at, and its row, or neither where nothing is left: `stops`, `(kit, what stopped it, the
    adopter's own last words)`; `renders`, the files no adopter writes, by kit; `red`, the checks new here and red; `silenced`, those
    not added; `unwired`, each hook that no settings file runs, with why. An older install's order goes where nothing is left."""
    target = pathlib.Path(target)
    if not (stops or renders or red or silenced or unwired):
        (target / OUTBOX / f"{govkit.render_row_order_key(INSTALL_ORDER, INSTALL_ID)}.md").unlink(missing_ok=True)
        return []
    engine = pathlib.Path(govkit.__file__).resolve()
    again = f"python <gov>/{engine.relative_to(engine.parents[2]).as_posix()} install --target <this repository>"
    lines = ["# What this install left for you", "",
             "The kits are installed. What follows waits for something only you have: a value, a file of your own, or your first commit.",
             "Take the items in any order and commit what you change. Then run the install again, which goes on from what stands here:", "",
             f"    {again}"]
    if stops:
        lines += ["", "## Kits that stopped", "", "Each one printed what it waits for:"]
        for eid, means, words in stops:
            lines += ["", f"### {eid} · {means}", "", *(f"> {ln}" for ln in words or ["it printed nothing"])]
    if renders:
        lines += ["", "## Files no install writes"]
        for eid, paths in renders.items():
            desc = descs[eid][0]
            lines += ["", f"### {eid}", "", *(f"- `{path}`" for path in paths), "", " ".join(str((desc.get("adopt") or {}).get("why_no_adopter", "")).split()), "",
                      "Once you have a commit, this writes them:", "",
                      *(f"    {render_kit_command(target, eid, desc, row['argv'])}" for row in desc.get("regenerate", []))]
    if red:
        lines += ["", "## Checks of your merge bar that are red", "", "They are new here. Most read files that no commit holds yet, so commit first, run your "
                  "bar, and look at what is still red.", "", *(f"- {name}" for name in red)]
    if silenced:
        lines += ["", "## Checks that were not added", "", *(f"- {said}" for said in silenced)]
    if unwired:
        lines += ["", "## Hooks that are not wired", "", "Their files are here and your harness does not run them, so what they guard is not guarded. Put right "
                  "what each line names, then run the install again, which wires them.", "",
                  *(f"- `{row.fragment}` for {row.harness}: {row.reason}" for row in unwired)]
    path = govkit.write_row_order(target / OUTBOX, INSTALL_ORDER, INSTALL_ID, "\n".join(lines) + "\n")
    row = {"kind": INSTALL_ROW, "id": INSTALL_ID, "path": path.relative_to(target).as_posix(), "state": "open"}
    print(f"govkit install — left for you: {len(stops)} kit(s) stopped, {sum(map(len, renders.values()))} file(s) not rendered, {len(red)} "
          f"check(s) red, {len(silenced)} not added" + (f", {len(unwired)} hook(s) not wired" if unwired else "") + f" · {row['path']}")
    return [row]


# --------------------------------------------------------------------------------------------- the owner's run
def load_trust():
    """The module that writes the order of a hook Codex has to be told to trust again, whose rows an owner's run walks too."""
    import codex_targets  # noqa: PLC0415  the sibling that owns that row
    return codex_targets


def resolve_step_row(root, step_id) -> steps.StepRow | None:
    """The declared step `step_id` of gov's own tree, or None."""
    return next((row for row in steps.read_steps(root, "HEAD", steps.resolve_landed_ref(root) or "") if row.id == step_id), None)


def read_attended_steps(root, target, receipt) -> tuple[list[dict], list[str]]:
    """The upgrade steps that wait for a person, as `read_attended_rows` answers: one the forward walk stopped at, whose `up` is owed, and
    one a rollback was held at, whose `down` is, toward the commit its record ends in."""
    rows, strange = [], []
    for held in steps.read_step_states(receipt):
        failure = held.get("failure") or ""
        down = failure.startswith(steps.DOWN_HELD)
        if not down and failure != steps.ATTENDED_STOP:
            continue
        step = resolve_step_row(root, held["id"])
        if step is None:
            strange.append(f"the step {held['id']}: this gov checkout declares no such step")
            continue
        phase, to = "down" if down else "up", next(iter(steps.SHA_RE.findall(failure)), None) if down else None
        argv = steps.resolve_step_argv(getattr(step, phase), steps.derive_step_context(step, target, root, to), step.id)
        rows.append({"id": step.id, "argv": argv, "step": step, "phase": phase, "record": held})
    return rows, strange


def read_attended_rows(root, target, build, unit) -> tuple[list[dict], list[str]]:
    """S5: `(what waits for the owner, in the order it is run, and a line for each open row that this tool did not write)`: the upgrade
    steps, then the receipt's `orders`. A row gives its place and its state, and its command is gov's own for the id it names, `build`
    and `unit` filled in. One whose id, whose file or whose `argv` is no other than this tool would write is not taken. A trust row of an
    older release holds no `argv`, and is taken as it was."""
    target, trust = pathlib.Path(target).resolve(), load_trust()
    receipt = json.loads((target / RECEIPT).read_text(encoding="utf-8"))
    rows, strange = read_attended_steps(root, target, receipt)
    deploy, known = govkit.load_deploy(target), {}
    for verb in ("install", "update"):
        for hook, argv, _why in govkit.read_kit_hooks(verb, receipt, deploy)[0]:
            known[derive_hook_id(hook, argv)] = [{"<slug>": build, "<id>": unit}.get(word, word) for word in argv]
    orders = receipt.get("orders") or []
    for n, row in enumerate(orders if isinstance(orders, list) else [], 1):
        if not isinstance(row, dict) or row.get("kind") not in steps.OWNER_ROW_KINDS or row["kind"] == INSTALL_ROW or row.get("state") == "applied":
            continue
        key, hooks = str(row.get("id")), row.get("hooks")
        if row["kind"] == HOOK_ROW:
            argv, name = known.get(key), govkit.render_row_order_key(HOOK_ORDER, key.partition("/")[2])
        else:
            mine = isinstance(hooks, list) and key == trust.derive_row_id([str(h) for h in hooks]) and row.get("argv", trust.TRUST_ARGV) == trust.TRUST_ARGV
            program, *rest = trust.TRUST_ARGV
            argv, name = [shutil.which(program) or program, *rest] if mine else None, govkit.render_row_order_key(trust.ORDER_KIND, key)
        if argv is None or row.get("path") != f"{OUTBOX}/{name}.md":
            strange.append(f"row {n} of the receipt's `orders`, {row['kind']} {key[:80]!r}: govkit writes no such row, so nothing of it is run. "
                           f"Take it out of {RECEIPT}, or run the update again")
            continue
        rows.append({"id": key, "argv": argv, "step": None})
    return rows, strange


def check_attended_undone(root, target, row) -> str:
    """Why the step of `row` is not done although its command exited 0, by the step's own check, or "" where it is or nothing can tell.
    A hook has no check but its exit."""
    step = row["step"]
    if step is None:
        return ""
    phase = "witness" if row["phase"] == "up" else steps.derive_undone_phase(step, row["record"], False)
    if phase is None:
        return ""
    got = steps.run_step_isolated(step._replace(needs_target=False), phase, target, root)
    if (got["verdict"] == "ok") == (row["phase"] == "up" or phase == "reverted"):
        return ""
    return f"it exited 0, and the step's own check says it is not {'done' if row['phase'] == 'up' else 'undone'}"


def check_attended_done(root, target, row) -> bool:
    """Whether the step of `row` stands already where its command would take it, as after a person ran it by hand. A down whose check
    cannot tell reads False, and so does each hook."""
    step = row["step"]
    if step is None or (row["phase"] == "down" and steps.derive_undone_phase(step, row["record"], False) is None):
        return False
    return not check_attended_undone(root, target, row)


def write_attended_row(target, row) -> None:
    """Record that `row` ended: a step's state in the receipt's `steps`, its writes staged as the walk stages them, or an order's
    `state`. The receipt is read again first, since what ran may have written it, and written whole in one move."""
    path = pathlib.Path(target) / RECEIPT
    receipt = json.loads(path.read_text(encoding="utf-8"))
    if row["step"] is None:
        for held in receipt.get("orders") or []:
            if isinstance(held, dict) and held.get("id") == row["id"]:
                held["state"] = "applied"
        steps.write_atomic(path, json.dumps(receipt, indent=2) + "\n")
        return
    # A down takes its before-image away, so the index's copy says what it restored.
    paths = steps.read_image_paths(target, row["id"]) or steps.read_image_paths(target, row["id"], index=True)
    if paths:
        steps.write_step_staged(target, row["id"], paths, "the step stays as it was, and the next run asks it again")
    steps.write_step_record(path, receipt, row["step"], "applied" if row["phase"] == "up" else "rolled-back")


# --------------------------------------------------------------------------------------------- the fixture
#: The commit a case's target goes back to, and the one it is updated to.
FX_OLD, FX_NEW = "refs/tags/fx-old", "main"
#: The build and the unit an owner's run is given.
FX_BUILD, FX_UNIT = "dFixture", "DEPL-dFixture-1"
#: A program that adds a line to the file of its own name in the canary folder, and exits 1 while a file there says so.
FX_CANARY = """import pathlib, sys
at = pathlib.Path(%r)
name = pathlib.Path(sys.argv[0]).stem
with (at / name).open("a", encoding="utf-8") as fh:
    fh.write(" ".join(sys.argv[1:]) + "\\n")
sys.exit(1 if (at / (name + ".fails")).exists() else 0)
"""
#: A step's program: `up` leaves a file in the target's git folder that its witness looks for, and `down` takes it away.
FX_STEP = """import pathlib, sys
verb, target, slug = sys.argv[1:4]
done = pathlib.Path(target) / ".git" / ("fx-" + slug)
if verb == "up" and slug == "breaks":
    sys.exit("fx: the step breaks")
if verb == "up":
    done.write_text("done", encoding="utf-8")
if verb == "down":
    done.unlink(missing_ok=True)
sys.exit(0 if verb != "witness" or done.is_file() else 1)
"""
#: An adopter that seeds its conf and stops, one that waits for its owner, and the check each shares its exit with.
FX_SEEDS = """import pathlib, sys
conf = pathlib.Path(".seeds.conf")
if conf.is_file():
    pathlib.Path(".seeds.page").write_text("rendered\\n", encoding="utf-8")
    sys.exit(0)
conf.write_text("KEY=default\\n", encoding="utf-8")
sys.exit("seeds: wrote .seeds.conf and stopped")
"""
FX_WAITS = """import sys
sys.exit("waits: OWNER_VALUE is blank")
"""
FX_THEN = {"seeds": '\n[[outcome]]\ncode = 1\nprobe = { must_exist = ".seeds.conf" }\nmeans = "seeded"\nok = true\nthen = "continue"\n',
           "waits": '\n[[outcome]]\ncode = 1\nprobe = { must_exist = "{kit}/adopt.py" }\nmeans = "no-value"\nthen = "attended"\n'}
FX_KITS = ("demo", "heavy", "broken", "drops", "playbook", "memory-tree", "playbook-render", "seeds", "waits", "bare", "legged")
#: The merge-bar leg the kit `legged` ships, the target's own list of legs, and the lines of its `deploy.toml` that name that list.
FX_LEG, FX_LEGS = "legged check", "legs.json"
FX_RUNNER = f"""
[gate_runner]
kind = "manifest"
file = "{FX_LEGS}"
grammar = "json-array"
dedupe_key = "name"
command = ["python", "-c", "pass"]
run_all_env = {{ GATE_FULL = "1" }}
observed_ran = ["ran {{name}}"]
observed_failed = ["failed {{name}}"]
"""
#: The two kits that hold a hook, and the hooks in the order an install and an update leave them.
FX_HOOK_KITS, FX_INSTALL_HOOKS, FX_UPDATE_HOOKS = ("memory-tree", "playbook-render"), (
    "hook/test.seed", "hook/adopt.census", "hook/adopt.declarations"), (
    "hook/test.seed", "hook/adopt.declarations")
FX_BUILDS, FX_SHARDS = {".memory-tree.conf": 'BACKLOG_MODE="builds"\n'}, {".memory-tree.conf": 'BACKLOG_MODE="shards"\n'}
FX_BACKLOG = "memory-tree/backlog-shards-to-builds"
#: The answers `install --all` asks for over an empty repository, its kickoff manifest where the memory tree goes.
FX_ANSWERS = ("gate_file=tests/test_codebase_map.py", "manifest_path=memory/guides/SESSION-KICKOFF.md", "preset=standard", "user_skills=~/.claude/skills")
#: The kits a default install leaves out, each for the reason its descriptor's `why_conditional` gives (DEPL-dShippedRelease-67 AC1).
FX_CONDITIONAL = {"check-install-prefix", "check-line-length", "check-placeholders"}
#: An owner's run in a process of its own, which dies after a command ended and before it is recorded.
FX_DIES = """import os, sys
sys.path.insert(0, %r)
import govkit, kit_walk, pathlib
govkit.repo_root = lambda: pathlib.Path(%r)
govkit.check_terminal_proof = lambda: "tty-cli"
kept = kit_walk.write_attended_row
kit_walk.write_attended_row = lambda target, row: os._exit(9) if row["id"] == %r else kept(target, row)
sys.modules["kit_walk"] = kit_walk
sys.exit(govkit.main(sys.argv[1:]))
"""
#: What prints the kits of a gov tree in install order, an id a line: the kit factory's folder, the tree and the ids are its words.
FX_ORDER = """import pathlib, sys
sys.path.insert(0, sys.argv[1])
import kit_factory
for row in kit_factory.read_kit_rows(pathlib.Path(sys.argv[2]), sys.argv[3:]):
    print(row["id"])
"""


class WalkWorld:
    """A scratch gov of small kits at two commits, the second with a step of each kind and a kit's file gone, and the targets a case
    installs from the first. The engine is this checkout's own, called in this process, but for the case that kills it."""

    def __init__(self, top):
        """An empty world under `top`: the gov is made by the first case that asks for a target."""
        import offer  # noqa: PLC0415  the sibling whose loader finds the scratch gov the receipt step's cases build
        self.top, self.misses, self.made = pathlib.Path(top).resolve(), [], False
        self.case, self.git = offer.load_case_world()(self.top), steps.run_fixture_git
        self.root, self.fired, self.stub = self.case.gov, self.top / "fired", ""
        self.fired.mkdir()

    def build_gov(self):
        """The two commits, once, and only for a case that asks for a target of theirs."""
        if self.made:
            return
        self.made = True
        self.case.build_gov(kits=FX_KITS)
        canary, home = FX_CANARY % str(self.fired), govkit.resolve_kit_dir("playbook", "core.py", KIT).name
        reader = govkit.resolve_kit_dir("memory-tree", "backlog.py", KIT)
        for name in ("backlog.py", "tree_lib.py", "id_grammar.py", "migrate_backlog.py"):
            shutil.copy2(reader / name, self.case.tools / FX_HOOK_KITS[0] / name)
        for name in ("backlog_shards_to_builds.py", "kickoff_facts_to_overlay.py"):
            shutil.copy2(KIT / "steps" / name, self.case.kit / "steps" / name)
        self.write_kit(FX_HOOK_KITS[0], {"legacy_ledger.py": canary})
        self.write_kit(FX_HOOK_KITS[1], {"core.py": canary}, to=f"{{prefix}}/{home}/{{relpath}}")
        self.write_kit("drops", {"gone.txt": "drops v1\n"})
        for name, program in (("seeds", FX_SEEDS), ("waits", FX_WAITS)):
            self.write_kit(name, {"adopt.py": program}, 'argv = ["python", "{kit}/adopt.py"]', tail='\n[check]\nargv = ["python", "{kit}/adopt.py"]\n' + FX_THEN[name])
        self.write_kit("bare", {"page.template.md": "a page\n"}, 'argv = []\nwhy_no_adopter = "its own render mode writes it"',
                       tail='\n[[files]]\ninclude = ["page.template.md"]\nrole = "rendered"\nto = "{kit}/page.md"\n'
                            '\n[[regenerate]]\nargv = ["python", "{kit}/render.py", "--write"]\n')
        self.write_kit("legged", {"leg.py": "print('legged')\n"}, tail=f'\n[[gate_leg]]\nname = "{FX_LEG}"\nargv = ["python", "{{kit}}/leg.py"]\n')
        self.case.write_commit("the old release")
        self.git(self.root, "tag", FX_OLD.rpartition("/")[2])
        self.write_kit("demo", {"one.txt": "demo v2\n", "step.py": FX_STEP}, tail=self.render_step("demo", "moves"))
        self.write_kit("heavy", {"step.py": FX_STEP}, tail=self.render_step("heavy", "by-hand", True))
        self.write_kit("broken", {"step.py": FX_STEP}, tail=self.render_step("broken", "holds") + self.render_step("broken", "breaks"))
        text = (reader / "kit.toml").read_text(encoding="utf-8")
        row = next("[[upgrade]]" + part.partition("\n\n")[0] for part in text.split("\n[[upgrade]]")[1:] if f'id = "{FX_BACKLOG}"' in part)
        self.write_kit(FX_HOOK_KITS[0], {"legacy_ledger.py": canary}, tail="\n" + row + "\n")
        (self.case.tools / "drops" / "gone.txt").unlink()
        self.case.write_commit("the new release")

    def render_step(self, kit, slug, needs=False) -> str:
        """The row of a planted step of `kit`, attended where it `needs` the target."""
        argv = "".join(f'{verb} = ["python", "{{gov}}/{kit}/step.py", "{verb}", "{{target}}", "{slug}"]\n' for verb in ("up", "down", "witness"))
        return f'\n[[upgrade]]\nid = "{kit}/{slug}"\n{argv}surfaces = []\nneeds-target = {str(needs).lower()}\n'

    def write_kit(self, name, files, adopt="argv = []", to="{kit}/{relpath}", tail=""):
        """The kit `name` of the scratch gov, its descriptor with `tail` after it, and `files`."""
        desc = (f'id = "{name}"\nhome = "{name}"\n\n[[files]]\ninclude = "**"\nrole = "engine"\nto = "{to}"\n\n'
                f'[adopt]\n{adopt}\nmutates_index = false\n{tail}')
        for rel, text in {**files, "kit.toml": desc}.items():
            (self.case.tools / name / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.case.tools / name / rel).write_text(text, encoding="utf-8", newline="\n")

    def build_tree(self, name, kits=(), files=None, verb="apply", commit=True, runner="") -> pathlib.Path:
        """A target of a case's own under `name`, `files` committed in it, and `kits` installed there from the old release by `verb`;
        `runner` the lines of its `deploy.toml` that say where its own legs are."""
        self.build_gov()
        deploy = f'gov_source = "local"\nprefix = "{steps.FIXTURE_PREFIX}"\nkits = {json.dumps(list(kits))}\n{runner}'
        t = steps.load_fixture_target().build_target(self.top, deploy, name, files)
        self.git(self.root, "checkout", "-q", FX_OLD)
        try:
            rc, out = self.run(verb, "--target", str(t))
        finally:
            self.git(self.root, "checkout", "-q", "main")
        if commit:
            self.check(f"the install {name} is made", rc == 0, out[-1500:])
            self.case.write_target_commit(t)
        return t

    # ---- what a case runs
    def run(self, *argv, stub="", root=None, **patches):
        """`(exit, what it said)` of the engine's `argv` over the scratch gov, or `root`. The mailbox is a stand-in that keeps its command,
        `stub` is `terminal` for the owner's own, and `patches` replace names of the engine."""
        real, said = govkit.resolve_kit_dir, io.StringIO()
        (self.top / "owner_items.py").write_text("import pathlib, sys\nwith pathlib.Path(__file__).with_suffix('.log').open('a', encoding='utf-8') "
                                                 "as fh:\n    fh.write(' '.join(sys.argv[1:]) + '\\n')\n", encoding="utf-8", newline="\n")
        patches = {"repo_root": lambda: pathlib.Path(root or self.root),
                   "resolve_kit_dir": lambda home, anchor, start: self.top if anchor == "owner_items.py" else real(home, anchor, start),
                   **({"check_terminal_proof": lambda: "tty-cli"} if stub == "terminal" else {}), **patches}
        with contextlib.ExitStack() as held:
            for name, value in patches.items():
                held.enter_context(mock.patch.object(govkit, name, value))
            held.enter_context(contextlib.redirect_stdout(said))
            held.enter_context(contextlib.redirect_stderr(said))
            rc = govkit.main(list(argv))
        print("".join(f"    {ln}\n" for ln in said.getvalue().splitlines()[-6:]), end="")
        return rc, said.getvalue()

    def run_update(self, t, *more, to=FX_NEW, **patches):
        """`(exit, output, the last line)` of `update --write` over `t`."""
        rc, out = self.run("update", "--target", str(t), "--to", to, "--write", *more, **patches)
        last = out.splitlines()[-1]
        if last.startswith("govkit update — outcome: applied"):
            asked = self.git(self.root, "rev-parse", f"{to}^{{commit}}")
            self.check("`applied` stands over a receipt at the commit the run was asked for alone", self.read_receipt(t).get("gov_commit") == asked,
                       (self.read_receipt(t).get("gov_commit"), asked))
        return rc, out, last

    def run_attend(self, t, stub="terminal"):
        """`(exit, output)` of the owner's own run over `t`."""
        return self.run("attend", "--target", str(t), "--build", FX_BUILD, "--unit", FX_UNIT, stub=stub)

    # ---- what a case reads
    def read_receipt(self, t) -> dict:
        """The receipt of `t`."""
        return json.loads((t / RECEIPT).read_text(encoding="utf-8"))

    def read_orders(self, t) -> dict:
        """`{id: state}` of the rows an owner's run walks, in the receipt's order."""
        return {row["id"]: row.get("state", "open") for row in self.read_receipt(t)["orders"] if row["kind"] in (HOOK_ROW, steps.TRUST_ROW)}

    def read_steps(self, t) -> dict:
        """`{step id: state}` of the receipt of `t`, in its order."""
        return {row["id"]: row["state"] for row in self.read_receipt(t).get("steps") or []}

    def read_fired(self) -> dict:
        """`{program: the commands it was run with}` since the last `remove_fired`."""
        return {f.name: f.read_text(encoding="utf-8").splitlines() for f in self.fired.iterdir() if f.suffix == ""}

    def remove_fired(self):
        """The canary folder emptied."""
        for f in self.fired.iterdir():
            f.unlink()

    def read_items(self) -> list:
        """The commands the mailbox was given, and an empty mailbox after it."""
        log = self.top / "owner_items.log"
        rows = log.read_text(encoding="utf-8").splitlines() if log.is_file() else []
        log.unlink(missing_ok=True)
        return rows

    def check(self, what, ok, seen=""):
        """One check of the case, printed, with what was `seen` where it missed; a miss reds the case."""
        print(f"  {'ok' if ok else 'MISSED'} · {what}" + ("" if ok else f" · {seen}"))
        if not ok:
            self.misses.append(what)

    def check_item(self, build, key):
        """One item was raised and it is the step's own, by its whole command."""
        got = self.read_items()
        self.check("one owner item offers a rerun, recommended, or a rollback", got == [
            f"raise {ITEM_KIND} {build} --option rerun --option rollback --recommend rerun --key {key}"], got)


def check_words_case(w):
    """AC1: every word of the set from a state of its own, the order where two fit, and a state that fits none refused by its name. And the
    `then` arm of the engine's `selfcheck`, over rows that lie."""
    waits, stops = {"stopped": "k/s", "failure": steps.ATTENDED_STOP}, {"stopped": "k/s", "failure": "exit 1: no"}
    opened = [{"kind": HOOK_ROW, "id": "hook/adopt", "state": "open"}]
    for state, want in ((({"downgrade": "no"}), ["downgrade-refused"]), ({"stale": True, "findings": ["f"]}, ["stale-edge"]),
                        ({"walk": stops, "findings": ["f"], "held": ["a"]}, ["step-failed"]), ({"walk": waits, "findings": ["f"], "explained": ["f"]}, ["attended"]),
                        ({"orders": opened, "held": ["a"], "targetless": ["x"], "reclaimed": True}, ["attended", "held-edits", "no-target", "lock-reclaimed"]),
                        ({"lost": ["l"], "status": 3}, ["lost-change"]), ({"lost": ["l"], "findings": ["f"], "status": 3}, ["lost-change"]),
                        ({"lost": ["l"], "walk": stops, "findings": ["f"], "status": 3}, ["step-failed", "lost-change"]),
                        ({"lost": ["l"], "orders": opened, "held": ["a"], "targetless": ["x"], "status": 3}, ["attended", "lost-change", "held-edits", "no-target"]),
                        ({"held": ["a"], "walk": {"hold": "a finding", "pending": 2}}, ["held-edits"]), ({"targetless": ["x"]}, ["no-target"]),
                        ({"orders": [{**opened[0], "state": "applied"}]}, ["applied"]), ({"reclaimed": True}, ["applied", "lock-reclaimed"])):
        got = derive_walk_words({"status": 0, **state})
        w.check(f"{', '.join(state) or 'nothing'} reads {', '.join(want)}", got == want and derive_walk_outcome({"status": 0, **state}) == want[0], got)
    for state, want in (({"findings": ["a row conflicts"], "orders": opened}, "1 finding(s) that no word says: a row conflicts"),
                        ({"walk": {"hold": "a --kits run", "pending": 2}}, "2 upgrade step(s) wait and this run walked none: a --kits run"),
                        ({"unstamped": 2, "orders": opened}, read_unsaid({"unstamped": 2})),
                        ({"status": 1}, "it exits 1 with nothing said of why")):
        try:
            said = f"it read {derive_walk_words({'status': 0, **state})}"
        except govkit.Refusal as exc:
            said = str(exc)
        w.check(f"{', '.join(state)} is refused by name", said == want, said)
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        print_walk_outcome("update", w.top, {"lost": ["l"], "findings": ["a kit's check fails"]}, 3)
    w.check("DEPL-dShippedRelease-29: where a change is gone and a finding stands beside it, the line says both", said.getvalue() == (
        "govkit update — outcome: lost-change · and 1 finding(s) that no word says: a kit's check fails\n"), said.getvalue())
    rows = [{"means": "m", "code": code, "then": then, **more} for code, then, more in (
        (1, "continue", {"ok": True}), (1, "attended", {}), (1, "later", {}), (0, "attended", {}), (1, "continue", {}))]
    found = govkit.check_outcome_then({"k": ({"outcome": rows}, "")})
    w.check("a `then` that is no word, one on exit 0 and an unaccepted `continue` are each one finding", len(found) == 3 and [f.split(" (")[0][-1] for f in found] == list("345"), found)


def check_outcome_case(w, word):
    """AC1: `word` as the last line of a run that stages it."""
    kits, files, env = {"applied": ["demo"], "step-failed": ["broken"], "attended": ["heavy"], "held-edits": ["drops"], "stale-edge": ["playbook"],
                        "lost-change": ["legged"]}.get(word, ["demo"]), None, {}
    if word == "no-target":
        # A harness whose adapter names no place: a table with its `[install]` taken out.
        tables, home = w.top / "tables", govkit.resolve_kit_dir("runtime", "harness.py", KIT) / "harnesses"
        shutil.copytree(home, tables)
        text = (tables / "codex.toml").read_text(encoding="utf-8")
        (tables / "codex.toml").write_text(re.sub(r"\[install\]\n.*?\n\n", "", text, flags=re.S), encoding="utf-8", newline="\n")
        files, env = {".governance/policy.toml": '[runtime]\nharnesses = ["codex"]\n'}, {"GOV_HARNESS_TABLES": str(tables)}
    with mock.patch.dict(os.environ, env):
        t = w.build_tree(f"word-{word}", kits, files, runner=FX_RUNNER if word == "lost-change" else "")
        if word == "lost-change":
            legs = (t / FX_LEGS).read_text(encoding="utf-8")
            w.check("LIVENESS: the install wrote the leg", FX_LEG in legs, legs)
            (t / FX_LEGS).write_text("[]\n", encoding="utf-8", newline="\n")
            w.case.write_target_commit(t)
        if word == "downgrade-refused":
            rc, _out, last = w.run_update(t)
            w.check("the update it goes back from is applied", (rc, last) == (0, "govkit update — outcome: applied"), last)
            w.case.write_target_commit(t)
        if word == "held-edits":
            (t / steps.FIXTURE_PREFIX / "drops" / "gone.txt").write_text("mine\n", encoding="utf-8")
            w.case.write_target_commit(t)
        if word == "unknown":
            (t / steps.FIXTURE_PREFIX / "demo" / "one.txt").write_text("mine\n", encoding="utf-8")
            w.case.write_target_commit(t)
        if word == "lock-reclaimed":
            dead = subprocess.Popen([sys.executable, "-c", ""])
            dead.wait()
            lock = t.joinpath(*govkit.WRITE_LOCK_REL.split("/"))
            lock.parent.mkdir(parents=True, exist_ok=True)
            lock.write_text(json.dumps({"pid": dead.pid, "verb": "update", "started": time.time() - 60, "host": steps.THIS_HOST}), encoding="utf-8")
        stale = {"read_unit_drift": lambda *_a, **_k: ({"refuse": True, "rows": "1 edge"}, "refuse")} if word == "stale-edge" else {}
        rc, out, last = w.run_update(t, to=FX_OLD if word == "downgrade-refused" else FX_NEW, **stale)
    want = {"lock-reclaimed": "applied · also lock-reclaimed"}.get(word, word)
    if word == "unknown":
        w.check("a state no word fits is said, and no word is", rc == 1 and re.match(r"govkit update — no outcome: \d+ finding\(s\) that no word says: .*one\.txt", last)
                and "— outcome: " not in out, (rc, last))
        return
    w.check(f"the last line reads {want}", last == f"govkit update — outcome: {want}", last)
    w.check("and the exit is the run's own", rc == {"attended": 1, "step-failed": 1, "stale-edge": 1, "downgrade-refused": 2, "lost-change": 3}.get(word, 0), (rc, out[-900:]))
    if word == "step-failed":
        w.check("the receipt names the step before it as the last applied", w.read_steps(t) == {"broken/holds": "applied", "broken/breaks": "failed"}, w.read_steps(t))
        w.check_item("kitsUpdate", "broken/breaks")
    else:
        w.check("and no owner item is raised", w.read_items() == [])
    if word == "lost-change":
        w.check("the leg is back, and one line names it", (t / FX_LEGS).read_text(encoding="utf-8") == legs and
                out.splitlines().count(govkit.render_restored_line(FX_LEG)) == 1 and " · lost 1 · no report was read" in out, out[-900:])
        w.case.write_target_commit(t)
        rc, out, last = w.run_update(t)
        w.check("and the next update, which puts nothing back, is clean", (rc, last) == (0, "govkit update — outcome: applied") and " · lost 0 " in out, (rc, last))
        w.case.write_target_commit(t)
        (t / FX_LEGS).write_text("[]\n", encoding="utf-8", newline="\n")
        w.case.write_target_commit(t)
        rc, out = w.run("install", "--target", str(t))
        w.check("an install over it says the same word, at its own exit", (rc, out.splitlines()[-1]) == (0, "govkit install — outcome: lost-change"), (rc, out[-900:]))
    if word == "held-edits":
        w.check("the edit stands", (t / steps.FIXTURE_PREFIX / "drops" / "gone.txt").read_text(encoding="utf-8") == "mine\n")


def check_scoped_case(w):
    """A run of one kit walks no step, so where one waits no word fits it, and its own exit stands."""
    rc, _out, last = w.run_update(w.build_tree("scoped", ["demo"]), "--kits", "demo")
    w.check("it says what waits and why", rc == 0 and last.startswith("govkit update — no outcome: 1 upgrade step(s) wait and this run walked none: a --kits run"), (rc, last))


def check_apply_keeps_case(w):
    """The closing review's M2: an `apply` writes the receipt's `orders` anew, and each kind of the one tuple that waits for the owner outlives
    it, whatever the tuple comes to hold. An `install` keeps each but its own kind, which it writes again."""
    t = w.build_tree("apply-keeps", ["demo"])
    receipt = w.read_receipt(t)
    planted = [{"kind": kind, "id": f"{kind}/fx", "path": f"{OUTBOX}/fx-{kind}.md", "state": "open"} for kind in steps.OWNER_ROW_KINDS]
    receipt["orders"] = [*receipt["orders"], *planted]
    (t / RECEIPT).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    w.check("LIVENESS: the kind of a trust that Codex asks for is one of them", load_trust().ROW_KIND in steps.OWNER_ROW_KINDS and len(planted) >= 3, planted)
    for verb, kept in (("apply", planted), ("install", [row for row in planted if row["kind"] != INSTALL_ROW])):
        w.case.write_target_commit(t)
        rc, out = w.run(verb, "--target", str(t))
        held = [row for row in w.read_receipt(t)["orders"] if str(row.get("id")).endswith("/fx")]
        w.check(f"{verb} keeps {', '.join(row['kind'] for row in kept)}, each row as it stood", rc == 0 and held == kept, (rc, held, out[-900:]))
    w.check("so the install closes on what still waits", out.splitlines()[-1] == "govkit install — outcome: attended", out[-300:])


def check_unstamped_case(w):
    """The closing review's H5: an update that skipped a row nobody can attribute did not move the receipt, so its last line says that, and what
    clears it, and never `applied`. The next one, over a row that reads as an install wrote it, closes on `applied`."""
    t = w.build_tree("unstamped", ["demo"])
    receipt = w.read_receipt(t)
    row = next(row for row in receipt["files"] if row["path"].endswith("demo/one.txt"))
    was, row["evidence"] = row.get("evidence"), "unattributed"

    def write_receipt():
        """`receipt` as the target's own, committed."""
        (t / RECEIPT).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
        w.case.write_target_commit(t)
    write_receipt()
    rc, out, last = w.run_update(t)
    w.check("it exits as it did, and the last line says that the receipt did not move, and why, and what to run", rc == 0 and last.startswith(
        "govkit update — no outcome: the install receipt did not move: 1 row(s) of it read `unattributed`") and "--re-adopt --pin <path>=<rev> --write`" in last, (rc, last))
    w.check("LIVENESS: the receipt still names the old release", w.read_receipt(t)["gov_commit"] == receipt["gov_commit"] and "The receipt is NOT re-stamped" in out, out[-900:])
    receipt = w.read_receipt(t)
    next(row for row in receipt["files"] if row["path"].endswith("demo/one.txt"))["evidence"] = was
    write_receipt()
    rc, _out, last = w.run_update(t)
    w.check("and once the row is attributed the same update is applied", (rc, last) == (0, "govkit update — outcome: applied"), (rc, last))


def check_then_case(w):
    """S3: under `install` the first stop is run again, the second and the file nobody renders are on one order, and it exits 0. `apply`,
    `check` and `update` read the same with the key and without it."""
    kits = ["seeds", "waits", "bare"]
    t = w.build_tree("then-install", kits, verb="install", commit=False)
    w.check("the stop that waited for a default was run again in the same pass, to its end", (t / ".seeds.page").is_file(), sorted(f.name for f in t.iterdir()))
    out = w.run("check", "--target", str(t))[1]   # which runs the same program
    doc = w.read_receipt(t)
    row = next((o for o in doc["orders"] if o["kind"] == INSTALL_ROW), {})
    text = (t / row["path"]).read_text(encoding="utf-8") if row else ""
    w.check("one order holds the stop with what it waits for, and the render with why and how", row.get("state") == "open" and "### waits · no-value" in text and
            "> waits: OWNER_VALUE is blank" in text and "its own render mode writes it" in text and "bare/page.md" in text and "bare/render.py --write" in text and "seeds" not in text, text)
    w.check("a kit whose check shares the exit still reads as failing", "waits: landed-but-inert" in out and "seeds: adopted" in out, out)
    said = {}
    for name in ("with", "without"):
        if name == "without":
            for kit in ("seeds", "waits"):
                path = w.case.tools / kit / "kit.toml"
                path.write_text(re.sub(r'then = "\w+"\n', "", path.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
        t = steps.load_fixture_target().build_target(w.top, f'gov_source = "local"\nprefix = "{steps.FIXTURE_PREFIX}"\nkits = {json.dumps(kits)}\n', f"then-{name}")
        got = [w.run("apply", "--target", str(t))]
        w.case.write_target_commit(t)
        got += [w.run("check", "--target", str(t)), w.run("update", "--target", str(t), "--write")]
        said[name] = [(rc, re.sub(r"\d{4}-\d\d-\d\dT[\d:]+Z|\bthen-with(?:out)?\b", "-", text)) for rc, text in got]
    w.git(w.root, "checkout", "-q", "--", ".")
    w.check("apply, check and update end as they do with no `then` anywhere", said["with"] == said["without"], [rc for rc, _t in said["with"] + said["without"]])
    w.check("LIVENESS: apply fails on the stop that has no `ok`", said["with"][0][0] == 1 and "kit 'waits': its adopter exited 1 — no-value" in said["with"][0][1], said["with"][0][1][-900:])


def check_install_case(w):
    """The rest of `install`'s own: its exit and word, an answer it will not take back, a second run, and what an `apply` keeps."""
    t = w.build_tree("install-word", ["seeds", *FX_HOOK_KITS], FX_BUILDS, verb="install", commit=False)
    w.case.write_target_commit(t)
    rc, out = w.run("install", "--target", str(t))
    w.check("a second run ends as the first", rc == 0 and out.splitlines()[-1] == "govkit install — outcome: attended", (rc, out[-900:]))
    w.check("and leaves each hook once", list(w.read_orders(t)) == list(FX_INSTALL_HOOKS), w.read_orders(t))
    w.case.write_target_commit(t)
    rc, out = w.run("install", "--target", str(t), "--answer", "prefix=elsewhere")
    w.check("an answer that says something else is refused by its key", rc == 2 and out.strip() == (
        f"govkit: install: {(t / '.governance/deploy.toml').as_posix()} stands already and does not say so for prefix: an answer is recorded once. Edit that "
        "file, then run this again without the --answer"), out)
    rc, _out = w.run("apply", "--target", str(t))
    w.check("an apply after it keeps what waits for the owner", rc == 0 and list(w.read_orders(t)) == list(FX_INSTALL_HOOKS), w.read_orders(t))


def check_hooks_case(w, verb):
    """AC4: an order and an open row a hook, each with its whole command, a second update that writes them again and adds none, and the
    adopter's own bar counting them open."""
    t = w.build_tree(f"hooks-{verb}", FX_HOOK_KITS, FX_BUILDS, verb="install" if verb == "install" else "apply")
    want = FX_INSTALL_HOOKS
    if verb == "update":
        rc, _out, last = w.run_update(t)
        w.check("the update ends attended, at its own exit 0", (rc, last) == (0, "govkit update — outcome: attended"), (rc, last))
        w.case.write_target_commit(t)
        want = FX_UPDATE_HOOKS
        first = next(row for row in w.read_receipt(t)["orders"] if row["id"] == want[0])
        (t / first["path"]).write_text("stale\n", encoding="utf-8")
        w.run_update(t)
    rows = [row for row in w.read_receipt(t)["orders"] if row["kind"] == HOOK_ROW]
    w.check("one open row a hook, in its order", [(row["id"], row["state"]) for row in rows] == [(key, "open") for key in want], rows)
    argvs = {derive_hook_id(hook, argv): shlex.join(argv) for hook, argv, _why in govkit.read_kit_hooks(verb, w.read_receipt(t), govkit.load_deploy(t))[0]}
    w.check("each order holds its exact command", all(f"\n    {argvs[row['id']]}\n" in (t / row["path"]).read_text(encoding="utf-8") for row in rows), argvs)
    program = pathlib.Path(govkit.resolve_kit_dir("run-gates", "check-receipt.py", KIT)) / "check-receipt.py"
    said = subprocess.run([sys.executable, str(program), str(t)], capture_output=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"}, timeout=300).stdout
    opened = [ln.rpartition(" ")[2] for ln in said.splitlines() if ln.startswith(f"order open: {OUTBOX}/update-{HOOK_ORDER}-")]
    w.check("the adopter's bar reads each as open", opened == list(want), said[-900:])


def check_unrun_case(w):
    """AC5: neither hook's program ran under `install`, nor under the `update --write` after it."""
    t = w.build_tree("no-hooks-run", FX_HOOK_KITS, FX_BUILDS, verb="install")
    rc, _out, last = w.run_update(t)
    w.check("no hook's program ran", rc == 0 and last.endswith("outcome: attended") and w.read_fired() == {}, (rc, last, w.read_fired()))


@contextlib.contextmanager
def set_trust_program(w):
    """A stand-in for the program that a trust order runs, first on the path, which leaves a line in the canary folder."""
    trust, home = load_trust(), w.top / "bin"
    home.mkdir(exist_ok=True)
    name, text = (f"{trust.TRUST_COMMAND}.cmd", f'@echo ran>>"{w.fired / trust.TRUST_COMMAND}"\r\n') if os.name == "nt" else (
        trust.TRUST_COMMAND, f'#!/bin/sh\necho ran >> "{(w.fired / trust.TRUST_COMMAND).as_posix()}"\n')
    (home / name).write_text(text, encoding="utf-8", newline="")
    (home / name).chmod(0o755)
    with mock.patch.dict(os.environ, {"PATH": str(home) + os.pathsep + os.environ["PATH"]}):
        yield


def build_attended(w, name):
    """A target an install left its hooks in, with a trust row after them."""
    t = w.build_tree(name, FX_HOOK_KITS, FX_BUILDS, verb="install")
    receipt = w.read_receipt(t)
    load_trust().write_retrust_order(t, ["a/hook.js"], receipt)
    (t / RECEIPT).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    w.remove_fired()
    return t, list(w.read_orders(t))


def check_attend_case(w):
    """AC6: from no terminal nothing is run, and the refusal is whole. From the owner's, each command runs once with the build and the unit
    in it, each row reads applied, and a second run starts nothing."""
    t, ids = build_attended(w, "attend")
    rc, out = w.run_attend(t, stub="")
    w.check("with no terminal it is refused, naming the proof", rc == 2 and out.strip() == (
        "govkit: attend: this runs your kits' own commands in your session, so it runs from your terminal alone, and standard error here is no interactive "
        f"terminal. {govkit.TERMINAL_ROUTE[0].upper()}{govkit.TERMINAL_ROUTE[1:]}. Nothing was run") and w.read_fired() == {}, (rc, out))
    if w.stub != "terminal":
        return
    with set_trust_program(w):
        rc, out = w.run_attend(t)
        want = {"legacy_ledger": ["seed --all"], "core": [f"adopt {verb} --build {FX_BUILD} --unit {FX_UNIT}" for verb in ("census", "declarations")], load_trust().TRUST_COMMAND: ["ran"]}
        w.check("each command ran once, filled in", rc == 0 and w.read_fired() == want, (rc, w.read_fired(), out[-900:]))
        w.check("each row reads applied", w.read_orders(t) == dict.fromkeys(ids, "applied"), w.read_orders(t))
        rc, out = w.run_attend(t)
        w.check("a second run starts nothing", rc == 0 and w.read_fired() == want and "nothing waits for you here" in out, (rc, out))
    with mock.patch.object(govkit, "_OFFER_RUN", {}):
        rc, out = w.run_attend(t)
    w.check("and never in an offer", rc == 2 and out.strip() == "govkit: attend: an offer runs nothing of the target's, and this is the owner's own run of it", (rc, out))


def check_attend_fails_case(w):
    """AC7: a command that fails stops the walk there, what stood before it is recorded, one item is raised under the build, and a run after
    the repair starts at the one that failed."""
    t, ids = build_attended(w, "attend-fails")
    with set_trust_program(w):
        (w.fired / "core.fails").touch()
        rc, out = w.run_attend(t)
        w.check("the first is recorded and the rest stay open", rc == 1 and list(w.read_orders(t).values()) == ["applied", "open", "open", "open"], (rc, w.read_orders(t), out[-900:]))
        w.check("and nothing after it ran", sorted(w.read_fired()) == ["core", "legacy_ledger"], w.read_fired())
        w.check_item(FX_BUILD, ids[1])
        (w.fired / "core.fails").unlink()
        rc, _out = w.run_attend(t)
        w.check("the next run starts at the one that failed", rc == 0 and {k: len(v) for k, v in w.read_fired().items()} == {"legacy_ledger": 1, "core": 3, load_trust().TRUST_COMMAND: 1}
                and set(w.read_orders(t).values()) == {"applied"}, w.read_fired())
    w.check("and raises no second item", w.read_items() == [])


def check_attend_dies_case(w):
    """The owner's run killed between a command's end and its record, and one after it: the lock of the dead one is taken over, what was
    recorded is not run again, and the walk goes on at the row it died on."""
    t, ids = build_attended(w, "attend-dies")
    with set_trust_program(w):
        p = subprocess.run([sys.executable, "-c", FX_DIES % (str(KIT), str(w.root), ids[1]), "attend", "--target", str(t), "--build", FX_BUILD, "--unit", FX_UNIT],
                           capture_output=True, encoding="utf-8", errors="replace", env={**os.environ, "PYTHONUTF8": "1"}, timeout=300)
        w.check("it died with the second command run and not recorded", p.returncode == 9 and list(w.read_orders(t).values()) == ["applied", "open", "open", "open"]
                and len(w.read_fired().get("core", [])) == 1 and t.joinpath(*govkit.WRITE_LOCK_REL.split("/")).exists(), (p.returncode, w.read_orders(t), p.stdout[-600:] + p.stderr[-600:]))
        rc, out = w.run_attend(t)
        w.check("the next run takes the lock over and goes on there", rc == 0 and "reclaimed" in out and set(w.read_orders(t).values()) == {"applied"}
                and {k: len(v) for k, v in w.read_fired().items()} == {"legacy_ledger": 1, "core": 3, load_trust().TRUST_COMMAND: 1}, (rc, w.read_fired(), out[-900:]))


def check_attend_strange_case(w):
    """A row of the receipt that a person wrote or changed is named and never run, whatever command it holds; the others are."""
    t, ids = build_attended(w, "attend-strange")
    receipt, evil = w.read_receipt(t), t / "evil.py"
    evil.write_text(FX_CANARY % str(w.fired), encoding="utf-8")
    evil_argv = [sys.executable, str(evil)]
    receipt["orders"][:0] = [{"kind": HOOK_ROW, "id": "hook/mine", "path": f"{OUTBOX}/update-attended-hook-mine.md", "state": "open", "argv": evil_argv},
                             {"kind": HOOK_ROW, "id": ids[0], "path": "evil.py", "state": "open", "argv": evil_argv}]
    receipt["orders"][-1].update(hooks=["b/other.js"], argv=evil_argv)
    (t / RECEIPT).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    with set_trust_program(w):
        rc, out = w.run_attend(t)
    w.check("each is named by its place and none is run", rc == 1 and out.count("govkit writes no such row, so nothing of it is run") == 3 and
            sorted(w.read_fired()) == ["core", "legacy_ledger"], (rc, w.read_fired(), out[-1500:]))


def check_attend_retrust_case(w):
    """DEPL-dShippedRelease-75 AC3: the program a trust row's `argv` names runs once and the row reads applied; a second move of the hooks opens
    it again; a row whose `argv` a person changed is named and not run; and a row of an older release, which holds none, still runs."""
    t = steps.load_fixture_target().build_target(w.top, f'gov_source = "local"\nprefix = "{steps.FIXTURE_PREFIX}"\nkits = []\n', "attend-retrust")
    w.remove_fired()
    trust, receipt = load_trust(), {"schema": 5, "kits": [], "files": [], "steps": []}

    def write_receipt():
        """`receipt` as the target's own."""
        (t / RECEIPT).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    with set_trust_program(w):
        for n, move in enumerate(("the first move", "a second move of it"), 1):
            row = trust.write_retrust_order(t, ["a/hook.js"], receipt)
            write_receipt()
            w.check(f"{move} leaves one open row", w.read_orders(t) == {row["id"]: "open"}, w.read_receipt(t)["orders"])
            rc, out = w.run_attend(t)
            w.check("its program ran once and it reads applied", rc == 0 and w.read_fired() == {trust.TRUST_COMMAND: ["ran"] * n} and
                    w.read_orders(t) == {row["id"]: "applied"}, (rc, w.read_fired(), out))
        w.remove_fired()
        row.update(argv=[trust.TRUST_COMMAND, "--more"])
        write_receipt()
        rc, out = w.run_attend(t)
        w.check("a row with another `argv` is named and not run", rc == 1 and w.read_fired() == {} and w.read_orders(t) == {row["id"]: "open"} and (
            f"govkit attend — NOT run · row 1 of the receipt's `orders`, {trust.ROW_KIND} {row['id']!r}: govkit writes no such row, so nothing of it is run. "
            f"Take it out of {RECEIPT}, or run the update again\n") in out, (rc, w.read_fired(), out))
        del row["argv"], row["state"]
        row.update(command=trust.TRUST_COMMAND)
        write_receipt()
        rc, out = w.run_attend(t)
        w.check("a row of an older release runs and reads applied", rc == 0 and w.read_fired() == {trust.TRUST_COMMAND: ["ran"]} and
                w.read_orders(t) == {row["id"]: "applied"}, (rc, w.read_fired(), out))


def write_backlog_move(w, t, text):
    """The move that the order `text` tells a person to make, made in the target `t` as it says, over a backlog of one open ask: each command
    is the one printed there with its blanks filled, run from the root of the target, and each has to exit 0. The two answers a person
    signs are signed with no verdict in them, since that backlog asks for none. The program is this checkout's own, because the target of
    a case holds four files of that kit alone, and the last step is the one the program prints: the mode in the target's conf."""
    folder, slug, unit = "memory/builds/fxMove", "fxMove", "TOOL-fxMove-1"
    for rel, said in {"memory/backlog/TOOL.md": f"# TOOL backlog\n\n- {unit} · OPEN · an ask nothing closes\n",
                      "memory/project/stale-header-waiver.txt": "# no waived header\n",
                      f"{folder}/README.md": f"---\nslug: {slug}\nnode: a\nopened: 2026-01-01\nstreams: one\nroster: TOOL\nids:\nstatus: OPEN\n---\n\n# {slug}\n",
                      ".memory-tree.conf": FX_SHARDS[".memory-tree.conf"] + 'MEMORY_ROOT=memory\nDISCIPLINES="one"\nFAMILIES="one:TOOL"\n'}.items():
        (t / rel).parent.mkdir(parents=True, exist_ok=True)
        (t / rel).write_text(said, encoding="utf-8", newline="\n")
    w.case.write_target_commit(t)
    home = govkit.resolve_kit_dir("memory-tree", "migrate_backlog.py", KIT)
    plan, move = (re.search(rf"python \S+/migrate_backlog\.py ({flag} .*)", text)[1] for flag in ("--plan", "--write"))

    def run_printed(flags):
        """One printed command, its flags filled -> what it said."""
        p = subprocess.run([sys.executable, str(home / "migrate_backlog.py"), *flags.split()], cwd=str(t), capture_output=True, encoding="utf-8",
                           errors="replace", timeout=300)
        w.check(f"the printed command `{flags.split()[0]}` exits 0", p.returncode == 0, (flags, p.returncode, p.stdout[-900:] + p.stderr[-900:]))
        return p.stdout
    run_printed(re.sub(r"<a build's folder[^>]*<slug>[^>]*>", f"{folder}/build", plan).replace("<unit id>", unit))
    sheets = "".join(f"- the {kind} worksheet: `{rel}` · blob `{blob}`\n" for kind in ("same-id", "triage") for rel, blob in (
        (path.relative_to(t).as_posix(), w.git(t, "hash-object", "--", path.relative_to(t).as_posix())) for path in (t / folder / "build").glob(f"*-{kind}.tsv")))
    signed = {kind: f"{folder}/build/signed-{kind}.md" for kind in ("same-id", "triage")}
    for rel in signed.values():
        (t / rel).write_text(f"# signed\n\n{sheets}\n| Ask | Verdict | Field |\n|---|---|---|\n", encoding="utf-8", newline="\n")
    w.case.write_target_commit(t)
    move = move.replace("<slug>", slug)
    for kind, rel in signed.items():
        move = move.replace(f"{kind}=<path>", f"{kind}={rel}")
    said = run_printed(move)
    conf = t / ".memory-tree.conf"
    conf.write_text(conf.read_text(encoding="utf-8").replace(*(files[".memory-tree.conf"].strip() for files in (FX_SHARDS, FX_BUILDS))), encoding="utf-8", newline="\n")
    w.check("the move leaves the ask in its build's own file and no family file", unit in (t / folder / "BACKLOG.md").read_text(encoding="utf-8") and
            not (t / "memory/backlog/TOOL.md").exists() and 'set BACKLOG_MODE="builds"' in said, said)
    w.case.write_target_commit(t)


def check_backlog_case(w):
    """AC8: over a target on shards the walk stops with an order that holds both commands of the move, and over one that has moved the step
    reads applied and leaves none. A blank mode reads as the kit's own reader says."""
    name = f"{OUTBOX}/{govkit.render_row_order_key(govkit.ATTENDED_ORDER_PREFIX.removeprefix('update-').removesuffix('-'), FX_BACKLOG)}.md"
    for label, files, held in (("shards", FX_SHARDS, False), ("blank", {".memory-tree.conf": 'BACKLOG_MODE=""\n'}, False), ("builds", FX_BUILDS, True)):
        t = w.build_tree(f"backlog-{label}", FX_HOOK_KITS[:1], files)
        rc, _out, last = w.run_update(t)
        text = (t / name).read_text(encoding="utf-8") if (t / name).is_file() else ""
        w.check(f"{label}: the run ends attended", last == "govkit update — outcome: attended" and rc == (0 if held else 1), (rc, last))
        w.check(f"{label}: the step reads {'applied' if held else 'failed'}", w.read_steps(t) == {FX_BACKLOG: "applied" if held else "failed"}, w.read_steps(t))
        w.check(f"{label}: " + ("there is no order" if held else "the order holds both commands"), not text if held else
                f"python {steps.FIXTURE_PREFIX}/{FX_HOOK_KITS[0]}/migrate_backlog.py --plan --record " in text and "migrate_backlog.py --write --as <slug> --signed same-id=" in text, text)
        w.check(f"{label}: and what an update owes is left beside it", w.read_orders(t) == {FX_UPDATE_HOOKS[0]: "open"}, w.read_orders(t))
    if w.stub == "terminal":
        t = w.top / "backlog-shards"
        rc, out = w.run_attend(t)
        w.check("DEPL-dShippedRelease-78 AC12: an owner's run prints the recipe and ends attended there, no failure and no item, and the hook after it stays open",
                rc == 1 and w.read_orders(t) == {FX_UPDATE_HOOKS[0]: "open"} and w.read_steps(t) == {FX_BACKLOG: "failed"} and w.read_items() == [] and
                f"govkit attend — {FX_BACKLOG} · attended · it is yours to run as it says above, and it and what follows stay open: do it, commit, and run "
                "this again, which takes it as done" in out.splitlines() and "· failed ·" not in out, (rc, w.read_steps(t), out))
        write_backlog_move(w, t, (t / name).read_text(encoding="utf-8"))
        w.remove_fired()
        rc, out = w.run_attend(t)
        w.check("once the tree has moved, by the printed commands (DEPL-dShippedRelease-144), the step is taken as done and the hook runs", rc == 0 and w.read_steps(t) == {FX_BACKLOG: "applied"} and
                w.read_fired() == {"legacy_ledger": ["seed --all"]}, (rc, w.read_steps(t), out))


def check_held_down_case(w):
    """The ask DEPL-dShippedRelease-173: a rollback held at a step whose down a person runs goes past it once that was run, by hand or by the
    owner's own run, and records it; where it was not run, it stops there again. A step no up of ran holds none."""
    def run_by_hand(verb, t):
        """The planted step's `verb` over `t`, as a person runs the command of its order."""
        argv = [sys.executable, str(w.case.tools / "heavy" / "step.py"), verb, str(t), "by-hand"]
        subprocess.run(argv, check=True, timeout=120)
    for label in ("hand", "attend"):
        t = w.build_tree(f"held-{label}", ["heavy"])
        run_by_hand("up", t)
        rc, _out, last = w.run_update(t)
        w.check(f"{label}: the step a person ran is applied", (rc, last, w.read_steps(t)) == (0, "govkit update — outcome: applied", {"heavy/by-hand": "applied"}), (rc, last))
        w.case.write_target_commit(t)
        for time_ in ("first", "second"):
            rc, _out, last = w.run_update(t, "--rollback", to=FX_OLD)
            w.check(f"{label}: the {time_} rollback stops at a down nobody ran", (rc, last, w.read_steps(t)) == (
                1, "govkit update — outcome: attended", {"heavy/by-hand": "applied"}), (rc, last, w.read_steps(t)))
        if label == "hand":
            run_by_hand("down", t)
        else:
            rc, out = w.run_attend(t)
            w.check("attend: it runs the down and records it", rc == 0 and w.read_steps(t) == {"heavy/by-hand": "rolled-back"} and not (t / ".git/fx-by-hand").exists(), (rc, out))
        rc, _out, last = w.run_update(t, "--rollback", to=FX_OLD)
        w.check(f"{label}: the next one goes past it and records it", (rc, last, w.read_steps(t)) == (
            0, "govkit update — outcome: applied", {"heavy/by-hand": "rolled-back"}), (rc, last, w.read_steps(t)))
    t = w.build_tree("held-never", ["heavy"])
    w.run_update(t)
    w.case.write_target_commit(t)
    rc, _out, last = w.run_update(t, "--rollback", to=FX_OLD)
    w.check("a step the update stopped at and nobody ran is not held on the way back", (rc, last, w.read_steps(t)) == (
        0, "govkit update — outcome: applied", {"heavy/by-hand": "rolled-back"}), (rc, last, w.read_steps(t)))


def check_foreign_case(w):
    """AC3's other half, over the real memory-tree kit: a `memory/` that holds a file no install put there is refused as before, whatever
    seeds lie beside it, and the owner is told; not a byte of it moves."""
    t = steps.load_fixture_target().build_target(w.top, None, "foreign", {"memory/mine.md": "mine\n"})
    rc, out = w.run("install", "--target", str(t), "--kits", "memory-tree", root=govkit.repo_root())
    text = "".join(f.read_text(encoding="utf-8") for f in (t / OUTBOX).glob("update-attended-install-*.md"))
    w.check("the adopter refuses it, on the order it leaves", "refusing to overwrite" in text and "### memory-tree · " in text, (rc, out[-1500:], text))
    w.check("and the tree is as it was", (t / "memory/mine.md").read_text(encoding="utf-8") == "mine\n" and not (t / "memory/HYGIENE.md").exists() and (rc, out.splitlines()[-1]) == (
        0, "govkit install — outcome: attended"), (rc, out.splitlines()[-1]))


def check_empty_case(w):
    """AC2 and AC3, over this checkout's own kits: `install --all` in a repository with no commit ends in one pass, every kit at an end its
    descriptor declares, and the one order names what each waits for."""
    t = w.top / "empty"
    steps.load_fixture_target().build_scratch_gov(t)
    rc, out = w.run("install", "--target", str(t), "--all", *(word for answer in FX_ANSWERS for word in ("--answer", answer)), root=govkit.repo_root())
    said = out.splitlines()
    configured = [ln.split("CONFIGURE ")[1].split(":")[0] for ln in said if "— CONFIGURE " in ln]
    w.check("it exits 0 in one pass, attended", rc == 0 and said[-1].startswith("govkit install — outcome: attended"), (rc, "\n".join(said[-25:])))
    w.check("no kit stops unclassified", "unclassified" not in out, [ln for ln in said if "unclassified" in ln])
    w.check("the memory tree comes before the charter that reads it", configured.index("memory-tree") < configured.index("playbook-render"), configured)
    w.check("gov's own two are left out", not {"lib", "govkit"} & set(w.read_receipt(t)["kits"]), w.read_receipt(t)["kits"])
    w.check("DEPL-dShippedRelease-67 AC1: and so is each conditional kit", not FX_CONDITIONAL & set(w.read_receipt(t)["kits"]) and
            "memory-tree" in w.read_receipt(t)["kits"], w.read_receipt(t)["kits"])
    hygiene = (t / "memory/HYGIENE.md").read_text(encoding="utf-8") if (t / "memory/HYGIENE.md").is_file() else ""
    w.check("the seeded memory folder is taken and scaffolded", "gov:kit memory-tree@" in hygiene and (t / "memory/guides/SESSION-KICKOFF.md").is_file(), hygiene[:200])
    row = next((o for o in w.read_receipt(t)["orders"] if o["kind"] == INSTALL_ROW), {})
    text = (t / row["path"]).read_text(encoding="utf-8") if row else ""
    for eid, waits in (("process-monitor", "PROCMON_ROOTS"), ("playbook-render", "commit"), ("loop", "commit"), ("unattended", ".unattended.conf"), ("lexicon", "VERBS")):
        part = text.partition(f"### {eid} · ")[2].partition("\n###")[0]
        w.check(f"{eid} is on the order with what it waits for", waits in part, part or text[:600])
    part = text.partition("### review-harness\n")[2].partition("\n##")[0]
    w.check("and so are the files nobody renders", "memory/guides/REVIEW-PROTOCOL.md" in part and "parity gate" in part, part)


def read_order_rows(root, ids) -> list[str]:
    """The ids of `read_kit_rows` over the gov tree at `root`, `ids` alone, in its order: the kit factory's, whose order a case compares
    the walk with, asked in a process of its own, since its imports are most of three kits."""
    p = subprocess.run([sys.executable, "-B", "-P", "-c", FX_ORDER, str(govkit.resolve_kit_dir("playbook", "kit_factory.py", KIT)),
                        str(root), *ids], capture_output=True, encoding="utf-8", stdin=subprocess.DEVNULL, timeout=120)
    if p.returncode:
        raise ValueError(f"the kit factory gave no order: {p.stderr.strip()[-300:]}")
    return p.stdout.split()


def check_kits_lib_case(w):
    """DEPL-dShippedRelease-67 AC2: `install --kits` naming one of gov's own is refused with the reason its descriptor gives, by a target with
    no `deploy.toml` and by one that has it, and neither is written to."""
    root = govkit.repo_root()
    why = govkit.read_descriptors(root, govkit.load_registry(root), govkit.Report())["lib"][0]["why_not_installable"]
    for name, deploy in (("fresh", None), ("standing", f'gov_source = "local"\nprefix = "{steps.FIXTURE_PREFIX}"\nkits = ["check-wiring"]\n')):
        t = steps.load_fixture_target().build_target(w.top, deploy, f"kits-lib-{name}")
        rc, out = w.run("install", "--target", str(t), "--kits", "lib", root=root)
        w.check(f"{name}: it exits 2 with the reason", rc == 2 and why.strip() and out.splitlines()[-1] == (
            f"govkit: --kits names lib ({why}): a target never receives an entry marked not installable"), (rc, out))
        w.check(f"{name}: and nothing is written", not w.git(t, "status", "--porcelain", "--untracked-files=all"), w.git(t, "status", "--porcelain"))


def check_target_kits_case(w):
    """DEPL-dShippedRelease-67 AC3: `install` with no flag takes the two kits the target's `deploy.toml` names and no other, where gov's
    default set holds every kit of the scratch gov."""
    want = ["demo", "seeds"]
    t = w.build_tree("target-kits", want, verb="install")
    default = govkit.default_kits(govkit.load_registry(w.root))
    w.check("exactly those two are installed", sorted(w.read_receipt(t)["kits"]) == want, w.read_receipt(t)["kits"])
    w.check("LIVENESS: gov's own default names more", set(want) < set(default), default)


def check_order_case(w):
    """DEPL-dShippedRelease-67 AC4: the kits of the `CONFIGURE` lines stand in the order `read_kit_rows` gives, where a `requires` puts them
    against the alphabet; and over this checkout's own kits the selection of `--all` is in that order whole."""
    w.build_gov()
    path, kits = w.case.tools / "seeds" / "kit.toml", ["bare", "seeds", "waits"]
    try:
        # A tracked descriptor is read as it stands in the tree, so the edge needs no commit.
        path.write_text('requires = ["waits"]\n' + path.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        t = steps.load_fixture_target().build_target(w.top, f'gov_source = "local"\nprefix = "{steps.FIXTURE_PREFIX}"\nkits = {json.dumps(kits)}\n', "install-order")
        rc, out = w.run("install", "--target", str(t))
        rows = read_order_rows(w.root, kits)
    finally:
        w.git(w.root, "checkout", "-q", "--", ".")
    configured = list(dict.fromkeys(ln.split("CONFIGURE ")[1].split(":")[0] for ln in out.splitlines() if "— CONFIGURE " in ln))
    w.check("the adopters ran in the descriptors' order", rc == 0 and configured == [eid for eid in rows if eid in configured], (rc, configured, rows, out[-900:]))
    w.check("LIVENESS: which is not the alphabet's", configured == ["waits", "seeds"], configured)
    root = govkit.repo_root()
    reg = govkit.load_registry(root)
    taken = govkit.resolve_selection(reg, govkit.read_descriptors(root, reg, govkit.Report()), "all", [])
    rows = read_order_rows(root, taken)
    w.check("and gov's own kits are taken in it", taken == rows and taken != sorted(taken), (taken, rows))


CASES = {
    "words": check_words_case, **{f"outcome-{word}": functools.partial(check_outcome_case, word=word) for word in (*KIT_WALK_OUTCOMES, "unknown")},
    "scoped": check_scoped_case, "unstamped": check_unstamped_case, "then": check_then_case, "install": check_install_case, "apply-keeps": check_apply_keeps_case,
    "hooks-install": functools.partial(check_hooks_case, verb="install"), "hooks-update": functools.partial(check_hooks_case, verb="update"),
    "no-hooks-run": check_unrun_case, "attend-all": check_attend_case, "attend-fails": check_attend_fails_case, "attend-dies": check_attend_dies_case,
    "attend-strange": check_attend_strange_case, "attend-retrust": check_attend_retrust_case, "backlog-step": check_backlog_case, "held-down": check_held_down_case,
    "foreign-memory": check_foreign_case, "empty-repo": check_empty_case,
    "kits-lib": check_kits_lib_case, "target-kits": check_target_kits_case, "install-order": check_order_case,
}


def build_walk_env() -> dict:
    """What a case over a scratch gov runs under: this process's variables less gov's own, no git configuration of this machine's, no look
    at a remote, and an install of any commit, since every one here is past any release."""
    env = {k: v for k, v in kit_release.read_clean_env().items() if not k.startswith("GOV") or k in ("GOV_BASH", "GOV_PYTHON")}
    env |= {"CLAUDE_CODE_SESSION_ID": "s-fx", "GOV_RUNLOG": "0", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "GOVKIT_NO_REMOTE_PROBE": "1"}
    env.update({"GOVKIT_INSTALL_FROM": "any-commit"})
    return env


def run_walk_cases(names, stub="") -> int:
    """The cases `names`, one after another over one world -> 0 where every check held, else 1; each case's last line says how long it took."""
    top, missed = tempfile.mkdtemp(prefix="kw-"), 0
    try:
        with mock.patch.dict(os.environ, build_walk_env(), clear=True):
            w = WalkWorld(top)
            w.stub = stub
            for name in names:
                began, w.misses = time.monotonic(), []
                print(f"kit-walk: case {name}")
                CASES[name](w)
                print(f"kit-walk: case {name} · {len(w.misses)} missed · {time.monotonic() - began:.0f} s", flush=True)
                missed += len(w.misses)
    finally:
        steps.remove_tree(top)
    print(f"kit-walk: {len(names)} case(s) · {missed} missed")
    return 1 if missed else 0


# >>> suite_grant_py — canonical copy: suite_grant.py in gov's lib dir (byte-identical; gated)
def check_suite_grant(name, covers):
    """Return when this launch may run the suite <name>; else print the refusal and exit 77."""
    import os
    import re
    import sys
    import time
    if not os.environ.get("CLAUDECODE"):
        return
    life = 43200
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sid):
        sid = ""
    now = int(time.time())
    common = ""
    if sid:
        # walk up from the suite's own directory to the nearest .git; a FILE means a linked
        # worktree: its gitdir line, then the commondir file beside it, relative to the file's dir
        d = os.path.abspath(os.path.dirname(sys.argv[0]) or ".")
        while True:
            dot = os.path.join(d, ".git")
            if os.path.isdir(dot):
                common = dot
                break
            if os.path.isfile(dot):
                try:
                    with open(dot, encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                if not line.startswith("gitdir: ") or len(line) == len("gitdir: "):
                    break
                g = line[len("gitdir: "):]
                if not re.match(r"/|[A-Za-z]:", g):
                    g = os.path.join(d, g)
                try:
                    with open(os.path.join(g, "commondir"), encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                common = g if not line else line if re.match(r"/|[A-Za-z]:", line) else os.path.join(g, line)
                break
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    if common:
        try:
            with open(os.path.join(common, "suite-grants", sid + ".tsv"), encoding="utf-8",
                      errors="replace", newline="") as fh:
                for raw in fh:
                    at, s, names = (re.split(r"\t+", raw.rstrip("\n").strip("\t"), maxsplit=2) + ["", ""])[:3]
                    names = names.rstrip("\r")
                    if not at.isdigit() or not at.isascii():
                        continue
                    if s == sid and 0 <= now - int(at) <= life:
                        if (" %s " % name) in (" %s " % names) or " all " in (" %s " % names):
                            return
        except OSError:
            pass
    sys.stdout.flush()
    sys.stdout.buffer.write(("skipped — %s · owner opt-in absent\n  %s covers %s. To let an agent run it "
                             "in this session, the owner types this line in chat: slow suites: %s\n"
                             % (name, name, covers, name)).encode("utf-8"))
    sys.stdout.buffer.flush()
    sys.exit(77)
# <<< suite_grant_py


def main(argv) -> int:
    """The command line: one planted case, or every one -> the exit."""
    ap = argparse.ArgumentParser(prog="kit_walk.py", description=__doc__.split("\n\n")[0], allow_abbrev=False)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--fixture", action="store_true", help="with --plant, one planted case")
    mode.add_argument("--selftest", action="store_true", help="every case, over one world")
    ap.add_argument("--plant", choices=tuple(CASES))
    ap.add_argument("--stub", choices=("terminal",), help="stand in for the owner's terminal, which this program is not started from")
    a = ap.parse_args(argv)
    if a.fixture != bool(a.plant) or (a.stub and not a.fixture):
        ap.error("--plant and --stub go with --fixture, which needs a --plant")
    if a.fixture:
        return run_walk_cases([a.plant], a.stub or "")
    check_suite_grant(os.path.basename(sys.argv[0]), "the kit walk selftest leg")
    os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    return run_walk_cases(list(CASES), "terminal")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.modules["kit_walk"] = sys.modules["__main__"]
    sys.exit(main(sys.argv[1:]))

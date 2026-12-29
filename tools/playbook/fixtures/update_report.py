#!/usr/bin/env python3
"""update_report.py — the plants of the update's report (DEPL-dShippedRelease-29): one scratch adopter, one release, one run each.

    python update_report.py --plant <case>

A plant commits the tree `row_kind.py` builds, gov's rows of its fixture kind with a repository's rows over them, and stages gov's next
release over it as `govkit update` does, committing nothing. Then it renders the charter through `render_playbook.main`, whose output is
the report, or, where its line below says `update`, installs the first release into a scratch adopter from a scratch gov and runs
`govkit update --write` to the second, whose exit is the plant's.

    states          each of the six states under its word, the tally, and a second kind registered in the tree's own files
    repository-rows one repository row of each of two kinds; then an `update` whose release moves no file of the renderer's kit
    upstream-new    a new gov row two `needs` away from a repository row, and one that nothing reaches; the adopter's repository after
    killed          the composing of the index, killed inside; the adopter's repository after
    drop-add, drop-remove, drop-raise   a report that drops one widening, the render's exit 1
    invented        a report that prints a widening no patch makes, the render's exit 1
    all-three       the same release with nothing dropped
    lost-once       a held patch and an ended row each lost once, and one that HEAD had said already not at all
    head-refused    HEAD's own composition does not read: each loss prints, saying that it may be older
    refused         a kinds register that names no kind with a schema, then an index git makes no tree of, each the render's exit 1
    lost-orphaned   `update`: a gov row a patch names ended, a refusing kit beside it, exit 3
    lost-restored   `update`: a leg taken out of the adopter's own list put back, exit 3
    unrelated-hole  `update`: that refusing kit alone, exit 1

The exit is the run's under test, and 9 where a check missed or 2 where a plant could not be built; each check prints. An `update` needs
the deployer's kit, which no adopter receives, so without it those plants say `unarmed` and exit 2.

WHAT IT DOES NOT CHECK: that gov's change records reach an adopter, since each plant commits its own; and the kinds gov ships, whose own
kits grade their rows.
"""
from __future__ import annotations

import argparse
import contextlib
import os
import pathlib
import re
import subprocess
import sys
import tempfile
from unittest import mock

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
for home in (HERE.parent, HERE):
    sys.path.insert(0, str(home))
import composition as cp  # noqa: E402
import instruction_units as iu  # noqa: E402
import render_playbook as rp  # noqa: E402
import row_checks as rc  # noqa: E402
import row_kind as rk  # noqa: E402
from policy_value import resolve_kit_dir  # noqa: E402

SAY = "update-report"
MISSED = 9
#: The second kind a tree registers in its own files, its one gov row, and the repository's row of it.
KIND2, SCHEMA2 = "sample", '[kind]\nname = "sample"\nowner-seat = 1\n\n[[field]]\nname = "steps"\nshape = "set"\nwidens = "add"\n'
ROW2, OWN2 = '[[sample]]\ntag = "sample.one"\nsteps = ["a"]\n', '[[sample]]\ntag = "sample.adopter.own"\nsteps = ["b"]\n'
ETA, THETA = ({"tag": f"fixture.{t}", "grants": ["read"], "needs": [], "ceiling": "low"} for t in ("eta", "theta"))
WIDE = "\n".join([rk.render_patch("fixture.adopter.alpha-tuned", rk.GOV[0], add='{ grants = ["write", "admin"] }', remove='{ needs = ["fixture.beta"] }'),
                  rk.render_patch("fixture.adopter.beta-tuned", rk.GOV[1], ceiling="high")])
#: The operation each `drop-` plant's report loses, and the widening its refusal names.
DROPS = {"drop-add": ("add", "fixture.adopter.alpha-tuned grants add write"), "drop-remove": ("remove", "fixture.adopter.alpha-tuned needs remove fixture.beta"),
         "drop-raise": ("set", "fixture.adopter.beta-tuned ceiling set high")}
#: A program of the scratch renderer's kit that runs this checkout's engine over the tree it stands in.
RENDER = "import sys\nsys.path.insert(0, %r)\nimport render_playbook\nsys.exit(render_playbook.main(sys.argv[1:]))\n" % str(HERE.parent)
#: The scratch gov's kits: the one that ships the fixture kind's rows, the renderer's, and the one that never got its value. The first and the
#: last go by an id of gov's registry, since the renderer refuses a selection naming any other.
ROWS_KIT, RENDER_KIT, HOLED_KIT = UPDATE_KITS = ("lexicon", "playbook-render", "drift-audit")
#: That last kit: an undischarged hole, and a render that refuses on it.
HOLED = """
[[hole]]
id = "fx-hole"
kind = "authoring"
blocks_adopt = false
blocks_gate = false
why = "nobody filled it in"
discharge = { command = ["python", "-c", "raise SystemExit(3)"] }

[[regenerate]]
argv = ["python", "{kit}/render.py"]
"""


class Case(iu.Case):
    """One plant's scratch adopter at `top`, and what its checks found."""

    def write_release(self, gov=rk.GOV, overlay="", files=None, **more):
        """The first release, committed: `row_kind.py`'s tree with a charter to render, `files` over it."""
        rk.build_tree(self.top, gov=list(gov), overlay=overlay, more={
            iu.derive_template_rel(): cp.SLOT.format(filler=""), ".governance/deploy.toml": cp.DEPLOY, **(files or {})}, **more)

    def write_staged(self, gov, changes=(), files=None):
        """Gov's next release over it, staged and not committed: its rows, a change record per `(tag, action, before, afters, successor)`,
        and `files`."""
        rk.write_files(self.top, {rk.PACK: rk.render_rows(gov), **(files or {})})
        for tag, action, before, afters, successor, *mark in changes:
            rk.write_change(self.top, tag, action, before, afters, successor, *mark)

    def run_report(self) -> tuple[int, list[str], str]:
        """`(exit, the report's lines, all it printed)` of one render."""
        rc_, said = iu.run_render(self.top)
        lines = [ln for ln in said.splitlines() if re.match(r"  \S+ +\[", ln)]
        self.out += [f"{SAY}:   {ln}" for ln in lines or said.splitlines()]
        return rc_, lines, said

    def check_tally(self, said, **counts):
        """The one tally line counts each word of `counts`, and prints every other word too."""
        tally = [ln for ln in said.splitlines() if ln.startswith("composition — ")]
        got = dict(p.rsplit(" ", 1) for p in tally[0].removeprefix("composition — ").split(" · ")) if len(tally) == 1 else {}
        self.check("one tally names every word, its zeros too", tuple(got) == rp.REPORT_WORDS, str(tally))
        self.check("and counts them", all(got.get(k) == str(v) for k, v in counts.items()), f"{counts} · {got}")


def derive_words(lines, word) -> list[str]:
    """What each of `lines` under the state `word` says after its origin."""
    return [ln.partition("] ")[2] for ln in lines if ln.split()[0] == word]


def derive_second_kind() -> dict:
    """The tree's own files with the second kind registered, its schema and its pack."""
    folder = iu.derive_tool_rel(KIND2)
    names, kinds = (iu.derive_kit_file(".", name).as_posix() for name in ("namespaces.toml", "kinds.toml"))
    return {names: f'[[namespace]]\nns = "{rk.KIND}"\nowner = "{rk.BUILD}"\nsource = "{rk.PACK}"\n\n'
                   f'[[namespace]]\nns = "{KIND2}"\nowner = "{rk.BUILD}"\nsource = "{folder}/rows.toml"\n',
            kinds: "".join(f'[[kind]]\ntag = "kind.{k}"\nowner = "{rk.BUILD}"\nschema = "{{prefix}}/{k}/schema.toml"\n\n' for k in (rk.KIND, KIND2)),
            f"{folder}/schema.toml": SCHEMA2, f"{folder}/rows.toml": ROW2}


def check_states_plant(c):
    delta, zeta = rk.STATE_GOV[3], rk.STATE_GOV[5]
    over = "\n".join([rk.render_amend(), rk.render_replace(), rk.render_patch("fixture.adopter.delta-tuned", delta, ceiling="high"),
                      rk.render_patch("fixture.adopter.zeta-tuned", zeta, ceiling="high")])
    c.write_release(rk.STATE_GOV, over, exclude="fixture.beta")
    new = {**delta, "grants": ["read", "write"]}
    c.write_staged(rk.STATE_GOV[:3] + [new, rk.STATE_GOV[4]], [(delta["tag"], "edit", delta, [new], None),
                                                               (zeta["tag"], "remove", zeta, [], "none", "editorial")])
    exit_, lines, said = c.run_report()
    want = {"amended": "alpha", "excluded": "beta", "replaced": "gamma", "stale": "delta", "unchanged": "epsilon", "orphaned": "zeta"}
    c.check("each state holds its one row", {w: derive_words(lines, w) for w in want} == {w: [f"fixture.{t}"] for w, t in want.items()}, str(lines))
    words = list(dict.fromkeys(ln.split()[0] for ln in lines))
    c.check("the repository's rows stand after the states, then each widening, then what is lost", words[-3:] == [rp.REPOSITORY, rp.WIDENING, rp.LOST], str(words))
    c.check_tally(said, **dict.fromkeys(want, 1), repository=4, lost=1)
    rk.write_files(c.top, derive_second_kind())
    _exit, lines, said = c.run_report()
    c.check("a kind the tree registers reports with no code of its own", "sample.one" in derive_words(lines, "unchanged"), str(lines))
    return exit_


def check_repository_rows_plant(c):
    c.write_release(overlay=rk.EXTRA + "\n" + OWN2, files=derive_second_kind())
    exit_, lines, said = c.run_report()
    c.check("each repository row names its kind and its tag", derive_words(lines, rp.REPOSITORY) == [
        f"fixture.adopter.extra · kind {rk.KIND}", f"sample.adopter.own · kind {KIND2}"], str(lines))
    c.check_tally(said, repository=2, unchanged=4, lost=0)
    if exit_:
        return exit_
    with build_update_world(c) as w:
        if w is None:
            return 2
        status, said = w.run_release(overlay=rk.EXTRA, gov=[*rk.GOV, ETA])
        at = next((i for i, ln in enumerate(said) if re.match(r"govkit update — composition: \d+ line\(s\)$", ln)), len(said))
        c.check("the release moved no file of the renderer's kit", not [ln for ln in said if re.match(rf"  updated .*/{iu.KIT_DIR.name}/", ln)], "\n".join(said[:40]))
        c.check("update relays the row under its heading", f"fixture.adopter.extra · kind {rk.KIND}" in derive_words(
            [ln for ln in said[at + 1:] if re.match(r"  \S+ +\[", ln)], rp.REPOSITORY), "\n".join(said[at:at + 12]))
        c.check("a row the release added is in the report, so it read what the update staged", f"  {'unchanged':<18} [{f'gov:{rk.KIND}':<13}] fixture.eta" in said)
        c.check("the tally follows, its zeros too", [ln for ln in said[at:] if ln.startswith("govkit update — composition — ")] == [
            "govkit update — composition — unchanged 4 · amended 0 · replaced 0 · excluded 0 · stale 0 · orphaned 0 · repository 1 · widening 0 · "
            "review 0 · lost 0"], "\n".join(said[at:]))
        return status


def read_repository(top) -> list[str]:
    """What an adopter's repository would show of a run in it: its refs, its worktrees, its objects and its index's bytes."""
    index = (top / ".git" / "index").read_bytes()
    return [iu.run_git(top, *q) for q in (("for-each-ref",), ("worktree", "list"), ("count-objects", "-v"), ("rev-parse", "HEAD"))] + [index.hex()[:64], str(len(index))]


def write_canaries(c):
    """A hook of each kind git may run here, and a filter over every file, each leaving a line in the case's own log."""
    log = c.top / ".git" / "fx-ran"
    for name in ("post-checkout", "post-index-change", "reference-transaction"):
        hook = c.top / ".git" / "hooks" / name
        hook.parent.mkdir(exist_ok=True)
        hook.write_text(f'#!/bin/sh\necho {name} >> "{log.as_posix()}"\n', encoding="utf-8", newline="\n")
        hook.chmod(0o755)
    (c.top / ".git" / "info").mkdir(exist_ok=True)
    (c.top / ".git" / "info" / "attributes").write_text("* filter=fx\n", encoding="utf-8", newline="\n")
    iu.run_git(c.top, "config", "filter.fx.smudge", f"sh -c 'echo smudge >> \"{log.as_posix()}\"; cat'")
    return log


def check_upstream_new_plant(c):
    """The repository row needs `fixture.alpha`, whose next release needs `fixture.eta` inside a list of its own; nothing needs `fixture.theta`."""
    own = rk.render_rows([{"tag": "fixture.adopter.deploy", "grants": ["read"], "needs": ["fixture.alpha"], "ceiling": "low"}])
    c.write_release(overlay=own)
    alpha = {**rk.GOV[0], "needs": ["fixture.beta", ["fixture.eta", "fixture.gamma"]]}
    c.write_staged([alpha, *rk.GOV[1:], ETA, THETA])
    log = write_canaries(c)
    before = read_repository(c.top)
    exit_, lines, said = c.run_report()
    c.check("the new row two needs away is up for review, naming the row that reaches it",
            derive_words(lines, rp.REVIEW) == ["fixture.eta · upstream of fixture.adopter.deploy"], str(lines))
    c.check("both new rows print a state", {"fixture.eta", "fixture.theta"} <= set(derive_words(lines, "unchanged")), str(lines))
    c.check_tally(said, review=1, unchanged=5)
    c.check("the adopter's repository is as it was, one worktree in it", read_repository(c.top) == before and
            len(before[1].splitlines()) == 1, f"{before} · {read_repository(c.top)}")
    c.check("no hook and no filter of it ran", not log.exists(), log.read_text(encoding="utf-8") if log.exists() else "")
    iu.run_git(c.top, "worktree", "add", "-q", "--detach", str(c.top / "wt"))
    ran = set(log.read_text(encoding="utf-8").split()) if log.exists() else set()
    c.check("LIVENESS: a worktree of that repository runs them", {"post-checkout", "smudge"} <= ran, str(ran))
    return exit_


def check_killed_plant(c):
    """The process is gone inside the block, so nothing after it runs: what it leaves is a folder of the temp directory and no more."""
    c.write_release()
    c.write_staged([*rk.GOV, ETA])
    before, temp = read_repository(c.top), c.top.parent / f"{c.top.name}-tmp"
    temp.mkdir()
    code = (f"import sys, os, pathlib\nsys.path.insert(0, {str(HERE.parent)!r})\nimport render_playbook as rp\n"
            f"with rp.write_index_worktree(pathlib.Path({str(c.top)!r})) as tree:\n    print(tree / {rk.PACK!r}, (tree / {rk.PACK!r}).is_file(), flush=True)\n    os._exit(7)\n")
    try:
        p = subprocess.run([sys.executable, "-c", code], capture_output=True, encoding="utf-8", timeout=120,
                           env={**os.environ, "TMP": str(temp), "TEMP": str(temp), "TMPDIR": str(temp)})
        c.check("LIVENESS: it died with the release on disk", p.returncode == 7 and p.stdout.strip().endswith("True") and any(temp.iterdir()), p.stdout + p.stderr)
        c.check("the adopter's repository is as it was", read_repository(c.top) == before, f"{before} · {read_repository(c.top)}")
        exit_, lines, _said = c.run_report()
        c.check("and the next run reports the release", "fixture.eta" in derive_words(lines, "unchanged"), str(lines))
        return exit_
    finally:
        cp.remove_tree(temp)


def check_widenings_plant(c, drop=None, invent=False):
    """The list the report prints from loses each widening of one operation, or gains one; the classifier is as shipped."""
    c.write_release(overlay=WIDE)
    c.write_staged([*rk.GOV, ETA])
    real = rc.derive_widenings

    def derive_broken(checks):
        got = [op for op in real(checks) if op["op"] != (drop or ("",))[0]]
        return got + ([{**got[0], "field": "reach", "op": "set", "value": 9, "gov": None}] if invent else [])
    with mock.patch.object(rc, "derive_widenings", derive_broken):
        exit_, lines, said = c.run_report()
    if drop:
        c.check("the render is refused naming what is missing", exit_ == 1 and f"report — missing widening {drop[1]}" in said, said)
    elif invent:
        c.check("the render is refused naming what no patch makes", exit_ == 1 and "report — invented widening fixture.adopter.alpha-tuned on fixture.alpha · reach set 9" in said, said)
    if drop or invent:
        c.check("and no charter is written", not (c.top / rp.CANON).exists())
        return exit_
    c.check("each value of each patch is a line of its own", derive_words(lines, rp.WIDENING) == [
        "fixture.adopter.alpha-tuned on fixture.alpha · grants add write (gov: read)",
        "fixture.adopter.alpha-tuned on fixture.alpha · grants add admin (gov: read)",
        "fixture.adopter.alpha-tuned on fixture.alpha · needs remove fixture.beta (gov: fixture.beta, fixture.gamma)",
        "fixture.adopter.beta-tuned on fixture.beta · ceiling set high (gov: low)"], str(lines))
    c.check_tally(said, widening=4)
    return exit_


def check_lost_once_plant(c):
    delta, epsilon, zeta = rk.STATE_GOV[3:]
    gamma = {k: v for k, v in rk.GOV[2].items() if k != "ceiling"}
    over = "\n".join([rk.render_patch("fixture.adopter.zeta-tuned", zeta, ceiling="mid"), rk.render_patch("fixture.adopter.delta-own", delta, "supersedes", **rk.REPLACE),
                      rk.render_patch("fixture.adopter.gamma-tuned", rk.GOV[2], ceiling="low")])
    c.write_release(rk.STATE_GOV, over)
    c.write_staged(rk.STATE_GOV[:5], [(zeta["tag"], "remove", zeta, [], "none", "editorial")])
    _exit, lines, _said = c.run_report()
    c.check("the first release loses its one", derive_words(lines, rp.LOST) == ["fixture.adopter.zeta-tuned · patch orphaned, its gov row fixture.zeta ended"], str(lines))
    iu.run_commit(c.top, "release 2, landed")
    c.write_staged([*rk.GOV[:2], gamma, epsilon], [(delta["tag"], "remove", delta, [], "none", "editorial"), ("fixture.gamma", "edit", rk.GOV[2], [gamma], None)])
    exit_, lines, said = c.run_report()
    c.check("the next loses a row and a patch once each, and says nothing of the one HEAD had said", derive_words(lines, rp.LOST) == [
        "fixture.adopter.delta-own · its row runs on its own, its gov row fixture.delta ended",
        "fixture.adopter.gamma-tuned · patch held, gov's row fixture.gamma ships no `ceiling`"], str(lines))
    c.check_tally(said, lost=2, orphaned=2)
    iu.run_commit(c.top, "release 3, landed")
    _exit, lines, said = c.run_report()
    c.check("once it is landed nothing is new", not derive_words(lines, rp.LOST) and "orphaned" in said, str(lines))
    return exit_


def check_head_refused_plant(c):
    """HEAD excludes a tag that no gov row holds, which the staged policy file no longer lists."""
    zeta = rk.STATE_GOV[5]
    c.write_release(rk.STATE_GOV, rk.render_patch("fixture.adopter.zeta-tuned", zeta, ceiling="mid"), exclude="fixture.nobody")
    c.write_staged(rk.STATE_GOV[:5], [(zeta["tag"], "remove", zeta, [], "none", "editorial")], {".governance/policy.toml": "\n"})
    exit_, lines, _said = c.run_report()
    c.check("the loss prints, saying what it was not compared with", derive_words(lines, rp.LOST) == [
        "fixture.adopter.zeta-tuned · patch orphaned, its gov row fixture.zeta ended · HEAD's own composition does not read, so this may be older than "
        "the update"], str(lines))
    return exit_


def check_refused_plant(c):
    c.write_release()
    kinds = iu.derive_kit_file(".", "kinds.toml").as_posix()
    rk.write_files(c.top, {kinds: f'[[kind]]\ntag = "kind.{rk.KIND}"\n'})
    exit_, _lines, said = c.run_report()
    c.check("a report over no kind is refused in its whole words", exit_ == 1 and said.splitlines()[-1] == (
        f"render-playbook: REFUSED — the delta report is unreadable: {kinds} lists no kind with a `schema`, so it covers none"), said)
    iu.run_git(c.top, "reset", "-q", "--hard")
    blob = iu.run_git(c.top, "rev-parse", f"HEAD:{rk.PACK}").strip()
    subprocess.run(["git", "-C", str(c.top), "update-index", "--index-info"], input=f"100644 {blob} 1\tz\n100644 {blob} 2\tz\n".encode(), check=True)
    exit_, _lines, said = c.run_report()
    c.check("an index with a conflict in it is refused by what git says", exit_ == 1 and said.splitlines()[-1].startswith(
        "render-playbook: REFUSED — the delta report cannot compose the index: git write-tree exited 128: "), said)
    c.check("and no charter is written", not (c.top / rp.CANON).exists())
    return exit_


class UpdateWorld:
    """A scratch gov at one release and a scratch adopter of it, over the deployer's own case world `w`."""

    def __init__(self, case, walk, w):
        self.case, self.walk, self.w = case, walk, w

    def write_gov(self, tree, holed="v1\n"):
        """The scratch gov's kits from a tree of `row_kind.py`'s: the fixture kind's, the renderer's and one that has a hole."""
        own = f"{iu.derive_kit_file('.', 'kinds.toml').parent.as_posix()}/"
        held = {p: (tree / p).read_text(encoding="utf-8") for p in iu.run_git(tree, "ls-files", "-z").split("\0") if p}
        rows = pathlib.PurePosixPath(rk.PACK).parent.as_posix() + "/"
        self.w.write_kit(ROWS_KIT, {p.removeprefix(rows): t for p, t in held.items() if p.startswith(rows)} | {"leg.py": "print('a leg')\n"},
                         to=f"{{prefix}}/{rk.KIND}/{{relpath}}",
                         tail=f'\n[[gate_leg]]\nname = "{self.walk.FX_LEG}"\nargv = ["python", "{{prefix}}/{rk.KIND}/leg.py"]\n')
        render = f'["python", "{{prefix}}/{iu.KIT_DIR.name}/render.py", "--target", "."]'
        self.w.write_kit(RENDER_KIT, {p.removeprefix(own): t for p, t in held.items() if p.startswith(own)} | {"render.py": RENDER},
                         to=f"{{prefix}}/{iu.KIT_DIR.name}/{{relpath}}", tail=f"\n[[regenerate]]\nargv = {render}\n")
        self.w.write_kit(HOLED_KIT, {"one.txt": holed, "render.py": "raise SystemExit('holed: the value is blank')\n"}, tail=HOLED)

    def run_release(self, overlay, gov, changes=(), kits=2, runner="", act=None) -> tuple[int, list[str]]:
        """`(exit, its lines)` of `update --write` to a release whose rows are `gov`, over an adopter holding `overlay` and the first `kits`
        of the kits; `act` changes its tree before the update."""
        w, tree = self.w, self.w.top / "tree"
        tree.mkdir()
        iu.run_git(tree, "init", "-q", "-b", "main")
        iu.run_git(tree, "config", "core.autocrlf", "false")
        first = rk.STATE_GOV if changes else rk.GOV
        maker = Case(tree, [])
        maker.write_release(first, overlay)
        w.case.build_gov(kits=UPDATE_KITS)
        w.made = True
        self.write_gov(tree)
        w.case.write_commit("release 1")
        maker.write_staged(gov, changes)
        # What is the adopter's own: its overlay, its conf and the change records, which no kit ships.
        own = {p: (tree / p).read_text(encoding="utf-8") for p in iu.run_git(tree, "ls-files", "-z", "--", iu.OVERLAY, ".memory-tree.conf", "memory").split("\0") if p}
        deploy = f'gov_source = "local"\nprefix = "{iu.derive_kit_prefix()}"\nkits = {rk.render_value(list(UPDATE_KITS[:kits]))}\n{runner}'
        t = self.walk.steps.load_fixture_target().build_target(w.top, deploy, "adopter", own)
        status, said = w.run("apply", "--target", str(t))
        self.case.check("the first release is installed", status == 0, said[-900:])
        w.case.write_target_commit(t)
        if act:
            act(t)
            w.case.write_target_commit(t)
        self.write_gov(tree, "v2\n")
        w.case.write_commit("release 2")
        status, said, last = w.run_update(t)
        self.case.out += [f"{SAY}:   {ln}" for ln in said.splitlines() if re.match(r"  lost +\[|govkit update — composition", ln)] + [f"{SAY}:   {last}", f"{SAY}: update exit {status}"]
        self.target = t
        return status, said.splitlines()


@contextlib.contextmanager
def build_update_world(c):
    """An `UpdateWorld` for the block, or None, said, where the deployer's kit is not in this install."""
    try:
        kit = resolve_kit_dir("govkit", "kit_walk.py", HERE.parent)
    except LookupError as exc:
        c.out.append(f"{SAY}: unarmed · no update runs here · {exc}")
        yield None
        return
    sys.path.insert(0, str(kit))
    import kit_walk
    top = tempfile.mkdtemp(prefix="ur-")
    try:
        # Every gov here is past any release, so each install says it may come from any commit (DEPL-dShippedRelease-61 S2).
        env = {**kit_walk.build_walk_env(), "GOVKIT_INSTALL_FROM": "any-commit"}
        with mock.patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(sys.stderr):
            yield UpdateWorld(c, kit_walk, kit_walk.WalkWorld(top))
    finally:
        cp.remove_tree(top)


def check_lost_orphaned_plant(c):
    zeta = rk.STATE_GOV[5]
    with build_update_world(c) as w:
        if w is None:
            return 2
        status, said = w.run_release(rk.render_patch("fixture.adopter.zeta-tuned", zeta, ceiling="mid"), rk.STATE_GOV[:5],
                                     [(zeta["tag"], "remove", zeta, [], "none", "editorial")], kits=3)
        c.check("one line says the patch is lost", derive_words([ln for ln in said if ln.startswith("  lost ")], rp.LOST) == [
            "fixture.adopter.zeta-tuned · patch orphaned, its gov row fixture.zeta ended"], "\n".join(said[-30:]))
        c.check("the finding beside it still prints", any(f"kit '{HOLED_KIT}': the declared re-render/regenerate argv exited 1" in ln for ln in said), "\n".join(said[-30:]))
        c.check("and the exit is 3", status == 3, str(status))
        return status


def check_lost_restored_plant(c):
    with build_update_world(c) as w:
        if w is None:
            return 2
        legs = w.walk.FX_LEGS
        status, said = w.run_release(rk.EXTRA, [*rk.GOV, ETA], runner=w.walk.FX_RUNNER,
                                     act=lambda t: (t / legs).write_text("[]\n", encoding="utf-8", newline="\n"))
        line = f"  {'lost':<18} [{'repository':<13}] restored leg '{w.walk.FX_LEG}' — a gov leg leaves a repository only through instructions.exclude"
        c.check("one line says the leg is back", [ln for ln in said if ln.startswith("  lost ")] == [line], "\n".join(said[-30:]))
        c.check("the tally counts it with the report's own", any(ln.startswith("govkit update — composition — unchanged 4 ") and ln.endswith(" · lost 1") for ln in said))
        c.check("LIVENESS: it is", w.walk.FX_LEG in (w.target / legs).read_text(encoding="utf-8"))
        c.check("and the exit is 3", status == 3, str(status))
        return status


def check_unrelated_hole_plant(c):
    """The holed kit's own render refuses, so this `update` has to re-render: no `GOVKIT_RERENDER=0` of the caller's reaches it."""
    with build_update_world(c) as w:
        if w is None:
            return 2
        status, said = w.run_release(rk.EXTRA, [*rk.GOV, ETA], kits=3)
        c.check("the hole and its finding print", any(f"HOLE {HOLED_KIT}: 'fx-hole' is undischarged" in ln for ln in said) and
                any(f"kit '{HOLED_KIT}': the declared re-render/regenerate argv exited 1" in ln for ln in said), "\n".join(said[-30:]))
        c.check("no line says a change is lost, and the report was read", not [ln for ln in said if ln.startswith("  lost ")] and any(
            ln.startswith("govkit update — composition — ") and ln.endswith(" · lost 0") for ln in said), "\n".join(said[-30:]))
        c.check("and the exit is 1", status == 1, str(status))
        return status


PLANTS = {"states": check_states_plant, "repository-rows": check_repository_rows_plant, "upstream-new": check_upstream_new_plant, "killed": check_killed_plant,
          **{name: (lambda c, drop=drop: check_widenings_plant(c, drop)) for name, drop in DROPS.items()},
          "invented": lambda c: check_widenings_plant(c, invent=True), "all-three": check_widenings_plant, "lost-once": check_lost_once_plant, "head-refused": check_head_refused_plant, "refused": check_refused_plant,
          "lost-orphaned": check_lost_orphaned_plant, "lost-restored": check_lost_restored_plant, "unrelated-hole": check_unrelated_hole_plant}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="update_report.py")
    ap.add_argument("--plant", required=True, choices=list(PLANTS))
    ap.add_argument("--fixture", action="store_true", help="what the kit's suite passes each of its plants; nothing changes")
    a = ap.parse_args(argv)
    iu.load_memory_tree_path()
    from deviation_join import set_env_aside
    from tree_lib import GIT_ENV_LEAKS
    out = [f"{SAY}: plant {a.plant}"]
    top = pathlib.Path(tempfile.mkdtemp(prefix="report-"))
    case = Case(top, out)
    try:
        with set_env_aside(GIT_ENV_LEAKS):
            iu.run_git(top, "init", "-q", "-b", "main")
            iu.run_git(top, "config", "core.autocrlf", "false")
            try:
                status = PLANTS[a.plant](case)
            except (ValueError, OSError, RuntimeError, rp.Refusal, iu.LevelError) as exc:
                out.append(f"{SAY}: plant {a.plant} could not be built: {type(exc).__name__}: {exc}")
                status = 2
    finally:
        cp.remove_tree(top)
    status = MISSED if case.failed else status
    out.append(f"{SAY}: {a.plant} · {'MISSED' if case.failed else 'held' if status != 2 else 'not run'} · exit {status}")
    sys.stdout.buffer.write("".join(f"{ln}\n" for ln in out).encode("utf-8"))
    return status


if __name__ == "__main__":
    sys.exit(main())

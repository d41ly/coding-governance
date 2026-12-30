#!/usr/bin/env python3
"""The acceptance matrix — the deployer driven against repo SHAPES, not against kits.

WHAT THIS IS NOT. `selftest.py` grades MECHANISMS, one fixture per behaviour, and unit 3's
deployability leg grades every registry ENTRY. This grades the repo shapes the contract names,
and it CITES those two rather than re-asserting what they already assert: plan-equals-apply and
apply-twice stay with the deployability leg, and the per-mechanism arms stay in the selftest.

SHAPE 5 IS THE ONE THAT EXECUTES WHAT WAS INSTALLED. The first four grade the install; the fifth
grades the installed thing running. A Tier-2 review found all three of one build's newly shipped
gates broken in a scratch install — two dying with an uncaught traceback where their own docstrings
promised a Refusal — while gov's bar was green, because gov's bar runs every leg from gov's own root
where every default resolves. A leg that has only ever executed in gov is an untested leg.

EVERY ARM'S EXPECTED OUTCOME IS STATED HERE, in the table below, rather than read off the
implementation. An arm with no stated expectation is a test written after the fact against itself,
which is the shape the contract refuses by name. Each asserts a MESSAGE or an on-disk effect and
never an exit code alone — an exit code shared by six unrelated outcomes is the ambiguity the
descriptors' outcome probes exist to resolve.

`--case <name>` runs one entry of `MINT_CASES` alone, the cases of gov's own landing step, which no adopter has
(DEPL-dShippedRelease-122). With no argument every one of them runs beside the shapes, `mint-regenerate-kits` too, which
takes minutes: no other case sees a kit whose own regenerate stops a landing (DEPL-dShippedRelease-145). `--case mint-all`
runs them all without the shapes, over the one clone. `--case mint-descriptors` is a leg of its own with no guard, since
a row of any kit's descriptor, or an answer of gov's own, can red it (DEPL-dShippedRelease-144).
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import pathlib
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib


def derive_install_prefix() -> str:
    """The install prefix WITH its trailing slash, derived from where this file sits and empty at a
    root install. Every fixture and host path the self-test builds is spelled through it, never
    through a literal prefix (TOOL-aRepatriatedFork-28)."""
    import pathlib
    here = pathlib.Path(__file__).resolve().parent
    for anc in here.parents:
        if (anc / ".git").exists():
            rel = here.parent.relative_to(anc).as_posix()
            return "" if rel == "." else rel + "/"
    raise SystemExit(f"{pathlib.Path(__file__).name}: not inside a git repository, so there is no "
                     "install prefix to derive")


def derive_target_prefix(pfx: str) -> str:
    """The prefix, WITH its trailing slash, `apply` lands the kits under in a target whose descriptor is
    written from the host prefix `pfx`: an empty deploy `prefix` means `tools`, so at a root install the
    two differ. A path of the host or of a fixture gov stays on `PFX` (TOOL-dFurnishedOrders-61 S11)."""
    return pfx or "tools/"


PFX = derive_install_prefix()
TARGET_PREFIX = derive_target_prefix(PFX)


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import govkit  # noqa: E402 — the deployer's OWN descriptor reader and token resolver. A second copy
               # here would be a second answer to "what argv does this leg actually get", which is
               # precisely the question shape 5 exists to settle.

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
GOVKIT = HERE / "govkit.py"
# TOOL-aRepatriatedFork-46: this kit is named by the NAME its directory has in this install, never typed.
KIT_NAMES = {"govkit": HERE.name}
NL = chr(10)
FAILURES: list[str] = []

# ---------------------------------------------------------------------------------------- shape 5
#: The selection, STATED with its reason: the playbook template, its renderer and the two gates that
#: grade what the renderer produces. They are the entries whose legs run against a DEPLOYED artifact
#: rather than against a kit's own fixtures, which is where a gov-only default strands an adopter.
#: Widening this to the whole registry is a matter of supplying each entry's answers; every other
#: entry's legs stay unexecuted here and that is a known ceiling, not an assertion about them.
#: The install itself is this list's REQUIREMENT CLOSURE, derived from the descriptors' `requires`
#: (PLAY-dOrderedCharter-78 S2): the kits it adds, the renderer's memory-tree and policy, ride along
#: with their legs unexecuted, by the same ceiling, and the leg loop and SCRATCH_EXPECT stay over
#: this list alone.
# ponytail: four entries, not the registry — widen when another entry's leg reads a deployed path.
SCRATCH_KITS = ["playbook", "playbook-render", "check-microformats", "check-line-length"]

#: EVERY DECLARED LEG'S EXPECTED VERDICT, stated here and never read off a run. They are not all
#: "green": `line length` is an opt-in gate whose install-day answer is NOT ADOPTED rather than a
#: measurement, and demanding green from it would be demanding that a gate certify a population it
#: was never given. The leg POPULATION is derived from the descriptors and asserted against these
#: keys in both directions, so a leg added to one of these entries reds until someone states what it
#: prints in a scratch install.
SCRATCH_EXPECT = {
    "kit conformance": "kit-factory: conform · green",
    # The arm COUNT is deliberately not stated: it moves every time the engine gains a predicate,
    # and a number here would make each new arm red this table for no reason it can name.
    "playbook render selftest": "render_playbook.selftest OK",
    # TOOL-dLinkedLibrary-23 S6: the legacy-capture selftest the playbook-render entry ships, its plant
    # count unstated for the reason the arm count above is.
    "adopt instructions selftest": "plant(s) · PASS",
    "micro-format definitions": "microformats OK —",
    "micro-format gate selftest": "PASS (",
    "line length": "NOT ADOPTED — no declaration at",
    # The install's HEAD is the governance commit, which tracks no code file, so the record has
    # nothing to read and says so rather than grading an empty population green (TOOL-dTotalRecall-8).
    "code record": "code-record: unarmed — the tree holds no code file the record reads",
    # `line-length gate selftest` USED to be here and its removal is the point. The suite it runs is
    # withheld from every target now: TOOL-aQuenchedHarness-6 ported it onto `<prefix>/lib/lib-selftest.sh`,
    # which is gov-internal and travels to nobody, so a shipped copy would red on arrival with
    # `build_fixture: command not found`. It is a leg on GOV's bar with an [[exempt_leg]] row, and
    # this table states what a SCRATCH INSTALL prints — a leg no install receives has no verdict to
    # state. The both-directions assertion below is what caught the mismatch rather than letting the
    # table quietly describe a leg that had stopped being emitted.
}

#: The deploy-tail factory, `INSTALL_ANSWERS`, `derive_bullet_placeholders` and `render_deploy_tail`,
#: lives in `fixture_target.py` beside `build_target` since its second consumer, the deployer
#: suite's recall closure (TOOL-dTotalRecall-21 S11).
from fixture_target import (INSTALL_ANSWERS, build_target, derive_bullet_placeholders,  # noqa: E402,F401 — re-exported
                            render_deploy_tail, set_backlog_moved)


def check(label: str, cond: bool, detail: str = "") -> None:
    if cond:
        print(f"ok   {label}")
    else:
        FAILURES.append(label)
        # TRUNCATED FROM THE HEAD, WHICH IS THE END THAT CARRIES THE ANSWER. `detail[:400]` kept the
        # first 400 bytes, and for an `apply` detail those 400 bytes are the numbered step trace —
        # `[1/BASELINE] ...`, `[2/ATTRIBUTES] ...` — while the refusal naming the cause is the LAST
        # line the verb prints. Measured on the post-merge bar of the aFusedCharter merge: two arms
        # reported `[1/BASELINE] this target's descriptor declares no [gate_runner] at all`, which is
        # a step announcement and not a failure at all, and the line that actually explained the red
        # sat just past the cut. A traceback's last line is its exception and a stated Refusal is its
        # last line too, so the tail is the right end for every detail this file passes.
        print(f"FAIL {label}" + (f" — {detail[-400:]}" if detail else ""))


def git(cwd: pathlib.Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(cwd), *args], capture_output=True,
                          encoding="utf-8", errors="replace")


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GOVKIT), *args], capture_output=True,
                          encoding="utf-8", errors="replace", env=CHILD_ENV)


DEPLOY = ('gov_source = "l"' + NL + f'prefix = "{TARGET_PREFIX[:-1]}"' + NL + 'kits = ["check-wiring"]' + NL
          + "[answers]" + NL + 'memory_root = "memory"' + NL)


def shape(tmp: pathlib.Path, name: str, *, lang: str = "none", hook: str | None = None,
          policy: str = "") -> pathlib.Path:
    g = tmp / name
    g.mkdir(parents=True, exist_ok=True)
    (g / ".governance").mkdir(exist_ok=True)
    (g / ".governance" / "deploy.toml").write_text(DEPLOY + policy, encoding="utf-8", newline=NL)
    (g / "README.md").write_text("t" + NL, encoding="utf-8", newline=NL)
    if lang == "python":
        (g / "app.py").write_text("x = 1" + NL, encoding="utf-8", newline=NL)
    git(g, "init", "-q", "-b", "main")
    git(g, "config", "user.email", "t@e")
    git(g, "config", "user.name", "t")
    if hook is not None:
        hd = g / ".githooks"
        hd.mkdir(exist_ok=True)
        (hd / "pre-commit").write_text(hook, encoding="utf-8", newline=NL)
        (hd / "pre-commit").chmod(0o755)
        # The trusted copy (TOOL-dWellOiledMachine-10 S13): the hook runs from <git-common-dir>/gov/hooks, a copy
        # of the tracked one, and never from the checkout, as check-wiring's session arm wires a real clone.
        td = g / ".git" / "gov" / "hooks"
        td.mkdir(parents=True, exist_ok=True)
        (td / "pre-commit").write_bytes((hd / "pre-commit").read_bytes())
        (td / "pre-commit").chmod(0o755)
        git(g, "config", "core.hooksPath", td.as_posix())
    git(g, "add", "-A")
    git(g, "commit", "-qm", "base")
    return g


def check_outcome_states(descs: dict, g: pathlib.Path, eid: str, rc: int,
                         rows: list[tuple]) -> None:
    """THE ENGINE'S OWN VERDICT on one entry's exit code, over states a row each.

    A row is `(label, present paths, expected verdict)`, with an optional fourth element
    (TOOL-dRedressedBar-11): a mapping from a target-relative path to text, written before the
    engine classifies and deleted after, which is how a row states a receipt. A three-element row
    still reads, because the fourth is optional. Every path any row names is made to exist
    or not before the engine is asked, so each state is exactly the one its row declares, and the
    verdict is `outcome_accepted` over `classify_outcome` as `apply` and `update` both read it.
    Extracted at the kind's second instance (TOOL-dRedressedBar-9): lexicon's code-1 stop was the
    first, settings-merge's code-2 stop the second, and two copies of this loop would be two answers
    to what "the engine agrees" means. `g` carries `.governance/deploy.toml`, read for the ctx.
    """
    d, _p = descs[eid]
    ctx = govkit.target_context(g, govkit.load_toml(g / ".governance" / "deploy.toml"), eid, d)
    named = sorted({rel for row in rows for rel in row[1]})
    for row in rows:
        label, present, want = row[:3]
        texts = row[3] if len(row) > 3 else {}
        for rel in named:
            f = g / rel
            if rel in present:
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text("x" + NL, encoding="utf-8", newline=NL)
            elif f.exists():
                f.unlink()
        for rel, text in texts.items():
            (g / rel).parent.mkdir(parents=True, exist_ok=True)
            (g / rel).write_text(text, encoding="utf-8", newline=NL)
        oc = govkit.classify_outcome(g, d, ctx, rc)
        got = govkit.outcome_accepted(rc, oc, govkit.declares_outcome_for(d, rc))
        for rel in texts:
            (g / rel).unlink()
        check("%s exit %d after %s is %s" % (eid, rc, label, "ACCEPTED" if want else "REFUSED"),
              got is want, "means=%r accepted=%s" % (oc.get("means") if oc else None, got))


def derive_probe_paths(block: dict, want: bool) -> set[str]:
    """The strings of one `[[outcome]]` block's probe under every key the engine reads as `want`: found, or not."""
    paths = set()
    for key, key_want in govkit.OUTCOME_PROBE_KEYS.items():
        spec = (block.get("probe") or {}).get(key) or []
        if key_want is want:
            paths |= set(spec if isinstance(spec, list) else [spec])
    return paths


def check_regenerate_tokens(descs: dict) -> list[tuple[str, str]]:
    """Each `(entry, token)` that a landing of a kit with a `[[regenerate]]` row would meet and nothing answers.

    `mint` resolves that kit's argvs and its `[[outcome]]` probes in `derive_home_ctx`. A miss in an argv is run with
    its brace still in it, and a miss in a probe fails the term, so the stop that the row accepts reads as a refusal
    (DEPL-dShippedRelease-128). A kit with no such row is not read: its tokens are a target's to answer.
    """
    kits = [eid for eid, (desc, _p) in descs.items() if desc.get("regenerate")]
    ctxs = {eid: govkit.derive_home_ctx(ROOT, eid, descs[eid][0]) for eid in kits}
    rows = {(eid, token) for eid, *_said, missing in govkit.scan_entry_argv(
        descs, kits, ROOT, {}, ("[[regenerate]]",), lambda eid, _desc: ctxs[eid]) for token in missing}
    for eid in kits:
        for oc in descs[eid][0].get("outcome", []):
            for text in derive_probe_paths(oc, True) | derive_probe_paths(oc, False):
                rows |= {(eid, token) for token in govkit.resolve_tokens(text, ctxs[eid])[1]}
    return sorted(rows)


def check_outcome_probes(tmp: pathlib.Path) -> None:
    """AN ACCEPTED NON-ZERO STOP MUST NAME SOMETHING THAT EXISTS — the class, then its instance.

    `[[outcome]] ok = true` says "this adopter exited non-zero ON PURPOSE". A block that declares
    that meaning through an ABSENCE alone is satisfied by every run that DIED BEFORE WRITING,
    because what an adopter was writing is exactly what is absent after it fails. Measured, not
    theorised: `DEPL-cMendedVintage-5` shipped lexicon's `must_not_exist = ".lexicon.conf"`, and the
    failed first scaffold that block could not tell from the posture is the conf's own writer. So an
    accepted stop declared by an absence must also declare a PRESENCE. The two other shipped blocks
    (memory-tree, codebase-map) already carried one; lexicon's is what this arm was written for.

    THE CLASS, NOT THE ENTRY. Naming lexicon in the assertion would certify the one block that
    exists and say nothing about the next kit to declare the same shape, which is the could-not-fail
    shape one level up. The second half then grades lexicon's own two states and settings-merge's
    four, because a class rule over descriptors cannot show the engine reaches the same verdict.

    WHAT IT DOES NOT CHECK: whether the entry's adopter actually WRITES the path its `must_not_exist`
    names — that would need a reading of a shell script, and no static rule gets it. The presence
    term is the cheap sufficient condition: with one declared, a run that wrote nothing cannot match.
    # ponytail: shape rule over the descriptors, not an argv analysis — widen only if a block ever
    # earns an exemption from it.
    """
    rep = govkit.Report()
    descs = govkit.read_descriptors(ROOT, govkit.load_toml(
        ROOT / PFX / KIT_NAMES["govkit"] / "registry.toml"), rep)
    stops = [(eid, b) for eid, (d, _p) in sorted(descs.items())
             for b in d.get("outcome", []) if b.get("ok")]
    # THE LIVENESS ASSERTION. Quantifying over an empty set prints nothing but ok lines, and a probe
    # that cannot move is not a green one.
    check("accepted stops: the registry declares at least one to grade", bool(stops),
          "no [[outcome]] carries ok = true, so the arm below graded nothing")
    for eid, b in stops:
        probe = b.get("probe") or {}
        check("accepted stops: '%s' %r names a file that must EXIST" % (eid, b.get("means")),
              bool(probe.get("must_exist")),
              "probe declares only %s, so a run that died before writing satisfies it"
              % sorted(probe))

    # TWO ACCEPTED STOPS IN ONE DESCRIPTOR MUST NOT CONTRADICT EACH OTHER ABOUT ONE PATH. Round 3's
    # H1: the exit-3 row was given `must_exist = "{memory_root}/HYGIENE.md"` while the sibling
    # `seed-and-stop` row pins `must_not_exist` on that same path, so the two `ok = true` blocks
    # disagreed and a target in the state one of them declares CORRECT matched neither. `update` then
    # found no accepted outcome for the adopter's exit, left its writes staged, and told the operator
    # to repair by hand a render that should never have run.
    #
    # THE CLASS, not the instance: a rule over every descriptor, so the next kit to declare a second
    # accepted stop cannot reintroduce it. Run over the 27 shipped descriptors before wiring, it
    # reported 0 hits and 1 near-miss pair, and it reds that same pair with the pre-fix probe staged
    # back in -- both measured. A descriptor that legitimately discriminates two accepted stops by
    # one file takes a named exemption here rather than a silent widening.
    #
    # BY `want`, never by typed key (TOOL-dRedressedBar-11): every key the engine's own mapping says
    # must be found is one side, every key it says must not be is the other, so a key added to
    # `OUTCOME_PROBE_KEYS` joins this rule without an edit here.
    _pairs = 0
    for eid, (d, _p) in sorted(descs.items()):
        _stops = [b for b in d.get("outcome", []) if b.get("ok")]
        for _i, _a in enumerate(_stops):
            for _b in _stops[_i + 1:]:
                _pairs += 1
                _clash = ((derive_probe_paths(_a, True) & derive_probe_paths(_b, False))
                          | (derive_probe_paths(_a, False) & derive_probe_paths(_b, True)))
                check("accepted stops: '%s' %r and %r agree about every path they both name"
                      % (eid, _a.get("means"), _b.get("means")),
                      not _clash,
                      "both are ok = true yet one requires and the other forbids %s, so a target in "
                      "the state one of them declares correct matches neither and its exit is "
                      "unclassified" % sorted(_clash))
    # The liveness half: over a corpus with no descriptor declaring two accepted stops, the loop
    # above quantifies over nothing and prints no row at all, which reads exactly like agreement.
    check("accepted stops: at least one descriptor declares two, so the agreement rule graded a pair",
          _pairs > 0,
          "no descriptor carries two ok = true blocks, so the contradiction rule above graded nothing")

    # EVERY PROBE KEY A SHIPPED BLOCK CARRIES IS ONE THE ENGINE EVALUATES (TOOL-dRedressedBar-11).
    # `classify_outcome` loops over `OUTCOME_PROBE_KEYS` and nothing else, so a misspelled key is not
    # refused at run time: it is SKIPPED, and the block matches on its remaining terms. A typo in an
    # absence term therefore widens an accepted stop with no message anywhere. THE CLASS, over every
    # `[[outcome]]` block of every descriptor, accepted or not, since an unaccepted block's key is
    # skipped just the same. Every label opens `outcome probe keys: `, the liveness one included, so
    # the rule reads as its own rule in the output, and a count of the labels that open with an
    # entry's id counts that entry's verdict rows alone (TOOL-dRedressedBar-13).
    _blocks = [(eid, b) for eid, (d, _p) in sorted(descs.items()) for b in d.get("outcome", [])]
    for eid, b in _blocks:
        _unknown = sorted(set(b.get("probe") or {}) - set(govkit.OUTCOME_PROBE_KEYS))
        check("outcome probe keys: '%s' code %s %r carries only keys the engine evaluates"
              % (eid, b.get("code"), b.get("means")),
              not _unknown,
              "%s is not in govkit.OUTCOME_PROBE_KEYS %s, so classify_outcome skips it and the block "
              "matches without it" % (_unknown, sorted(govkit.OUTCOME_PROBE_KEYS)))
    # The liveness half: over blocks that carry no probe key at all, every label above reads true.
    check("outcome probe keys: at least one shipped [[outcome]] block carries a key, so the rule "
          "graded one",
          any(b.get("probe") for _eid, b in _blocks),
          "%d block(s), none with a probe key, so the key rule above graded nothing" % len(_blocks))

    # AND THE ENGINE AGREES, over the shipped lexicon descriptor and the two states it has to
    # separate. Both have no `.lexicon.conf`; only one has the Skill the adopter renders beside it.
    g = tmp / "outcome-probe"
    (g / ".governance").mkdir(parents=True, exist_ok=True)
    (g / ".governance" / "deploy.toml").write_text(DEPLOY, encoding="utf-8", newline=NL)
    deploy = govkit.load_toml(g / ".governance" / "deploy.toml")
    skill = ".claude/skills/lexicon/SKILL.md"
    check_outcome_states(descs, g, "lexicon", 1,
                         [("a failed first scaffold", [], False),
                          ("a declaration removed after one", [skill], True)])

    # AND OVER settings-merge's CODE-2 STOP (TOOL-dRedressedBar-9): the bare adopter refuses to wire
    # a spawn guard the roles kit has not installed (TOOL-dBoundRoles-25 §8 F4), accepted only where the
    # adopter landed and the hook did not. Both paths are where the ENGINE lands them in this directory's
    # context, never typed: the adopter's version-carrying file, and the file the code-2 probe names in
    # the roles kit, so a probe naming a path that kit does not land at reds a row here.
    _sm_probe = next((b.get("probe") or {} for b in descs["settings-merge"][0].get("outcome", [])
                      if b.get("code") == 2), {})
    _hook_name = "/" + posixpath.basename(str(_sm_probe.get("must_not_resolve") or ""))
    engine, writes = {}, {}
    for _eid in ("roles", "settings-merge"):
        _d, _p = descs[_eid]
        _f = _hook_name if _eid == "roles" else "/" + str((_d.get("version_from") or {}).get("file") or "")
        writes[_eid] = govkit.resolve_entry(
            ROOT, _d, govkit.target_context(g, deploy, _eid, _d))["writes"]
        engine[_eid] = sorted(dest for dest, w in writes[_eid].items()
                              if w["src"] and ("/" + w["src"]).endswith(_f))
    check("settings-merge exit 2: the spawn guard and the adopter each land at exactly one path",
          all(len(v) == 1 for v in engine.values()), str(engine))
    if all(len(v) == 1 for v in engine.values()):
        hook, adopter = engine["roles"][0], engine["settings-merge"][0]
        # THE RESOLVER'S SECOND STATIC HOME (TOOL-dRedressedBar-10): settings-merge.py probes
        # `<here>/../hooks` after `<here>/hooks`, so a hook there is found and an exit 2 is a
        # failure. Derived from the hook's landed path, re-homed one level above settings-merge's
        # `{prefix}` and resolved by the marked canonical `govkit.resolve_prefix_token`, never typed
        # and never a hand replacement of the token (TOOL-dRedressedBar-13). The root it resolves
        # against climbs one level, so the path never equals `hook`.
        _sm = govkit.target_context(g, deploy, "settings-merge", descs["settings-merge"][0])["prefix"]
        parent = govkit.resolve_prefix_token("{prefix}/" + posixpath.relpath(hook, _sm),
                                             posixpath.normpath(posixpath.join(_sm, "..")))
        # A HOME ONLY THE RECEIPT RECORDS (TOOL-dRedressedBar-11): the adopter's resolver reads
        # `.governance/install.json` first, so a hook at a renamed home is found and an exit 2 is a
        # failure, where no static term sees it. The row's `source` is the roles kit's engine source as
        # `resolve_entry` gives it, never typed; the home is a fixture value, asserted to be neither
        # static path, so the REFUSED row cannot pass on a static home. The `.git` entry stops the
        # resolver's root walk HERE, so it never reads a receipt of a repository above the scratch.
        guard = "guard" + _hook_name
        check("settings-merge exit 2: the receipt-only home is neither static home the probe names",
              guard not in (hook, parent), "%s vs %s, %s" % (guard, hook, parent))
        (g / ".git").mkdir(exist_ok=True)
        receipt = {".governance/install.json": json.dumps({"files": [
            {"path": guard, "kit": "roles", "role": "engine",
             "source": writes["roles"][hook]["src"]}]}, indent=2) + NL}
        check_outcome_states(descs, g, "settings-merge", 2,
                             [("an install with no roles kit", [adopter], True),
                              ("an install with the hook beside it", [adopter, hook], False),
                              ("an install that landed neither", [], False),
                              ("an install with the hook at its prefix's parent home only",
                               [adopter, parent], False),
                              ("a hook only the receipt locates", [adopter, guard], False, receipt),
                              ("a receipt row whose path is absent", [adopter], True, receipt)])

    # AND OVER integrations' CODE-3 STOP (DEPL-dShippedRelease-125 S1): a project that asks for no workflow. The presence term is
    # what tells that stop from an emitter that is gone, and the absence term from a workflow a render left behind. The emitter's
    # path is the one it lands at here, and the workflow's the one the row itself forbids.
    _ci = descs["integrations"][0]
    emitter = [dest for dest, w in govkit.resolve_entry(ROOT, _ci, govkit.target_context(g, deploy, "integrations", _ci))["writes"].items()
               if str(w["src"]).endswith("/ci/ci_emit.py")]
    workflow = sorted(p for b in _ci.get("outcome", []) if b.get("code") == 3 for p in derive_probe_paths(b, False))
    check("integrations exit 3: the emitter lands at one path, and the row forbids one workflow",
          len(emitter) == len(workflow) == 1, "%s, %s" % (emitter, workflow))
    if len(emitter) == len(workflow) == 1:
        check_outcome_states(descs, g, "integrations", 3,
                             [("a project that asked for no workflow", emitter, True),
                              ("a run whose emitter is gone", [], False),
                              ("a run over a workflow a render left behind", emitter + workflow, False)])
        # AND ITS CODE-4 STOP (DEPL-dShippedRelease-138 S15): a workflow of the project's own under that name. Its row names the emitter
        # alone, since the row above forbids the workflow's path, so what tells this stop from a lost emitter is that one file.
        check_outcome_states(descs, g, "integrations", 4,
                             [("a project that keeps a workflow of its own", emitter + workflow, True),
                              ("the same run whose emitter is gone", workflow, False)])


#: The fixture kit, in two vintages. The FIRST is what the target installs from; the SECOND is the
#: same descriptor with one destination carved out as `project-owned`. Stated as data rather than
#: built by a parameterised function so the difference between them is one visible block.
ROLE_KIT = ('id = "demo"' + NL + 'home = "demo"' + NL
            + "version_from = { none = \"fixture\" }" + NL + NL
            + "[check]" + NL + 'none = "a fixture kit"' + NL + NL
            # NAMED, never `**`. A `**` pool also lands the descriptor itself, and editing the
            # descriptor is exactly what ages this fixture — so the arm would grade a second row
            # that legitimately moved bytes and the "nothing was written" assertion below could
            # never be read cleanly.
            + "[[files]]" + NL + 'include = ["kept.txt", "moved.txt", "gone.txt"]' + NL
            + 'role = "engine"' + NL + NL
            + "[adopt]" + NL + "argv = []" + NL + "mutates_index = false" + NL)
#: The carve-out is a LATER rule, because a `project-owned` rule removes its sources from every
#: EARLIER rule's contribution and a rule ahead of the pool would carve nothing.
ROLE_KIT_MOVED = ROLE_KIT + (NL + "[[files]]" + NL + 'include = ["moved.txt", "gone.txt"]' + NL
                             + 'role = "project-owned"' + NL)

#: THE SECOND AGED VINTAGE, and it moves the SAME destination the other way: out of the engine pool
#: and into a `rendered` rule served by this kit's own declared regenerate. Spelled by DROPPING the
#: file from the engine include rather than by adding a later rule, because a named include is not a
#: `**` pool and nothing removes a source from one — which is exactly the shape the review-harness
#: 1.8 vintage has, where a file that shipped as an engine copy became a render of a template.
#:
#: THE REGENERATE IS REAL AND IT WRITES THAT DESTINATION, which is the whole point of the pair: a row
#: that stands back here is not protected, it is only ungraded, and this argv then puts its own bytes
#: at the same path later in the same run. Python's own interpreter rather than a shell, so the
#: fixture needs no shell on the host and no quoting dialect.
REGEN_ARGV = (f"import pathlib; pathlib.Path('{TARGET_PREFIX}demo/moved.txt')"
              ".write_text('the regenerate output' + chr(10), newline=chr(10))")
ROLE_KIT_RENDERED = ('id = "demo"' + NL + 'home = "demo"' + NL
                     + "version_from = { none = \"fixture\" }" + NL + NL
                     + "[check]" + NL + 'none = "a fixture kit"' + NL + NL
                     + "[[files]]" + NL + 'include = ["kept.txt", "gone.txt"]' + NL
                     + 'role = "engine"' + NL + NL
                     + "[[files]]" + NL + 'include = ["moved.template.txt"]' + NL
                     + 'role = "rendered"' + NL + 'to = "{kit}/moved.txt"' + NL + NL
                     + "[adopt]" + NL + "argv = []" + NL + "mutates_index = false" + NL + NL
                     + "[[regenerate]]" + NL
                     + 'argv = ["' + sys.executable.replace(chr(92), "/") + '", "-c", "'
                     + REGEN_ARGV + '"]' + NL)

# The harness declares its children's locale rather than inheriting the host's: without this a
# python child writes the ANSI code page into the pipe that every capture here decodes as UTF-8
# (TOOL-aMendedFleet-4). It reaches the python grandchildren a bash leg spawns too.
os.environ["PYTHONIOENCODING"] = "utf-8"
# Every install here is from the commit under test, which is no release, so its children take any commit
# (DEPL-dShippedRelease-61 S2). Said to them alone: a fixture imports this module into its own process.
CHILD_ENV = dict(os.environ, GOVKIT_INSTALL_FROM="any-commit")
ROLE_ENV = dict(CHILD_ENV, GOVKIT_NO_REMOTE_PROBE="1")
#: The adopter's own copy, and the two gov vintages of a file whose bytes MOVE between them. The
#: project-owned pair needs no such movement — it grades a row gov must not touch at all — but the
#: rendered pair does: with gov's bytes equal at both vintages every verdict collapses to `current`
#: or `patched`, neither of which writes, and the arm would grade the branch it is about with a row
#: that could never have reached the three-way.
ROLE_OWN = "the adopter's own edit" + NL
ROLE_V1 = "gov's own bytes" + NL
ROLE_V2 = "gov's second vintage" + NL


def run_in_gov(g: pathlib.Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(g / PFX / KIT_NAMES["govkit"] / "govkit.py"), *args],
                          capture_output=True, encoding="utf-8", errors="replace", env=ROLE_ENV)


def read_verdict(out: str, path: str) -> str:
    """The verdict `update` printed for ONE row, keyed on the path the line ENDS with."""
    for ln in out.splitlines():
        if ln.startswith("  ") and ln.rstrip().endswith(" " + path):
            return ln[2:].split("[", 1)[0].strip()
    return "(no row)"


def build_role_pair(tmp: pathlib.Path, tag: str, *, schema: int, edits: dict[str, str | None],
                    aged_kit: str, aged_blobs: dict[str, str]) -> tuple[pathlib.Path, pathlib.Path]:
    """Install from one vintage, let the target edit its own copies, then AGE the descriptor under it.

    ONE builder for both transitions, taking the difference as DATA. The two pairs disagree about
    the aged descriptor, about which of gov's own blobs move with it, and about what the adopter did
    to its copy — and about nothing else. A second copy of this recipe would be a second answer to
    "what does an aged fixture look like", which is the question the arm below exists to settle once.

    THE FIXTURE IS AGED, NOT FRESH, and that is the whole arm. A fresh install and the descriptor it
    installed from agree by construction, so an arm built on one grades nothing and reports green —
    the shape that passes by finding nothing. The disagreement exists because the receipt is older
    than the rule, which is the only way it can exist at all.

    THE COPY OF THE ENGINE IS TAKEN HERE, at fixture-build time, so the arm runs the engine as this
    tree has it rather than whatever a later edit leaves behind.
    """
    g = tmp.resolve() / ("role-gov-" + tag)
    (g / PFX / KIT_NAMES["govkit"]).mkdir(parents=True, exist_ok=True)
    (g / PFX / "demo").mkdir(parents=True, exist_ok=True)
    shutil.copy2(GOVKIT, g / PFX / KIT_NAMES["govkit"] / "govkit.py")
    # govkit.py imports its Refusal from the step reader beside it (TOOL-dSafePassage-1).
    shutil.copy2(GOVKIT.parent / "upgrade_steps.py", g / PFX / KIT_NAMES["govkit"] / "upgrade_steps.py")
    (g / PFX / KIT_NAMES["govkit"] / "registry.toml").write_text(
        '[surface]' + NL + 'globs = ["{prefix}/*"]' + NL + NL
        + '[selection]' + NL + 'default = ["demo"]' + NL + NL
        + '[[entry]]' + NL + 'id = "demo"' + NL + 'descriptor = "{prefix}/demo/kit.toml"' + NL + NL
        + '[[exempt]]' + NL + 'path = "{prefix}/govkit"' + NL + 'why = "the deployer itself"' + NL,
        encoding="utf-8", newline=NL)
    (g / PFX / "demo" / "kit.toml").write_text(ROLE_KIT, encoding="utf-8", newline=NL)
    for _n in ("kept.txt", "moved.txt", "gone.txt"):
        (g / PFX / "demo" / _n).write_text(ROLE_V1, encoding="utf-8", newline=NL)
    git(g, "init", "-q", "-b", "main"); git(g, "config", "user.email", "t@e")
    git(g, "config", "user.name", "t"); git(g, "config", "core.autocrlf", "false")
    git(g, "add", "-A"); git(g, "commit", "-qm", "the vintage the target installs from")

    t = tmp.resolve() / ("role-target-" + tag)
    t.mkdir(parents=True, exist_ok=True)
    (t / "README.md").write_text("t" + NL, encoding="utf-8", newline=NL)
    (t / ".governance").mkdir(exist_ok=True)
    (t / ".governance" / "deploy.toml").write_text(
        'gov_source = "local"' + NL + f'prefix = "{TARGET_PREFIX[:-1]}"' + NL + 'kits = ["demo"]' + NL,
        encoding="utf-8", newline=NL)
    git(t, "init", "-q", "-b", "main"); git(t, "config", "user.email", "t@e")
    git(t, "config", "user.name", "t"); git(t, "config", "core.autocrlf", "false")
    git(t, "add", "-A"); git(t, "commit", "-qm", "base")
    ap = run_in_gov(g, "apply", "--target", str(t), "--kits", "demo")
    check("role move [%s]: the fixture installs at all" % tag,
          (t / ".governance" / "install.json").is_file(), ap.stdout + ap.stderr)
    # A `None` body is a destination the adopter RENAMED AWAY, which grids to `missing` — a
    # raw-write verdict, so at BASE gov puts its own bytes back at a path emptied on purpose. An
    # edit IN PLACE grids to `patched` against an unmoved gov blob, which writes nothing even at
    # BASE, so an arm built on that alone stays green over the very restore it was written to stop.
    for _n, _body in edits.items():
        if _body is None:
            (t / TARGET_PREFIX / "demo" / _n).unlink()
        else:
            (t / TARGET_PREFIX / "demo" / _n).write_text(_body, encoding="utf-8", newline=NL)
    if edits:
        git(t, "add", "-A"); git(t, "commit", "-qm", "the adopter works on its own copies")
    rec = t / ".governance" / "install.json"
    data = json.loads(rec.read_text(encoding="utf-8"))
    if schema != data.get("schema"):
        data["schema"] = schema
        if schema < 4:
            data.pop("steps", None)  # a receipt below schema 4 carries no `steps` (TOOL-dSafePassage-3)
        if schema < 5:  # nor one below schema 5 what schema 5 says of its source (DEPL-dShippedRelease-25)
            for k in govkit.upgrade_steps.SOURCE_RECEIPT_KEYS:
                data.pop(k, None)
        rec.write_text(json.dumps(data, indent=2) + NL, encoding="utf-8", newline=NL)
    # THE AGEING. The descriptor moves AFTER the receipt was written, which is the one ordering
    # that produces a disagreement at all.
    for _n, _body in aged_blobs.items():
        (g / PFX / "demo" / _n).write_text(_body, encoding="utf-8", newline=NL)
    (g / PFX / "demo" / "kit.toml").write_text(aged_kit, encoding="utf-8", newline=NL)
    git(g, "add", "-A"); git(g, "commit", "-qm", "gov's descriptor moves under the receipt")
    return g, t


def check_role_move(tmp: pathlib.Path) -> None:
    """A receipt row's role is RE-RESOLVED at every schema, and a disagreement is reported.

    THE FIXTURE IS AGED, NOT FRESH, and that is the whole arm. A fresh install and the descriptor it
    installed from agree by construction, so an arm built on one grades nothing and reports green —
    the shape that passes by finding nothing. So the target installs first, under a rule declaring
    its destination `engine`, edits its own copy, and only THEN does gov's descriptor claim that
    destination `project-owned`. The disagreement exists because the receipt is older than the rule,
    which is the only way it can exist at all.

    EXPECTED, stated here rather than read off a run. The untouched row reports `current`, exactly
    as it did before the re-resolution was un-gated. The moved row reports `role-moved` naming both
    roles, and its bytes do not move — where before it read `stale`, which is a RAW-WRITE verdict,
    so gov's copy went over the adopter's own edit. The receipt keeps recording `engine`, because
    recording the new role is `apply`'s job and not this verb's. And a schema-1 receipt carrying the
    SAME disagreement still REFUSES, because a schema-1 role is untrusted for a different reason and
    neither answer may be acted on there.

    TWO TRANSITIONS, AND THEY EXPECT OPPOSITE THINGS — DEPL-cMendedVintage-27. A move to
    `project-owned` stands back, because that role's disposition writes nothing and the file really
    is left alone. A move to `rendered` does NOT, because that role's disposition is this kit's own
    declared regenerate, which writes the same destination later in the same run: standing back
    there removes gov's reconciliation and leaves the overwrite, unreported. An arm carrying only
    the first would pass over a branch that had swallowed every row in the second.

    WHAT IT DOES NOT CHECK: any other pair of roles, and any real adopter's receipt. Two
    transitions, end to end, on fixtures built for them.
    """
    OWN = ROLE_OWN
    # ---- THE FIXTURE'S OWN PRECONDITION. A receipt that did not record `engine` for the moved row
    # ---- would make every assertion below pass for the wrong reason.
    g3, t3 = build_role_pair(tmp, "s3", schema=3, aged_kit=ROLE_KIT_MOVED, aged_blobs={},
                             edits={"moved.txt": OWN, "gone.txt": None})
    rows = {w["path"]: w for w in json.loads(
        (t3 / ".governance" / "install.json").read_text(encoding="utf-8")).get("files", [])}
    check("role move: the aged receipt really records the moved destination as `engine`",
          (rows.get(f"{TARGET_PREFIX}demo/moved.txt") or {}).get("role") == "engine",
          str(sorted(rows)))

    up = run_in_gov(g3, "update", "--target", str(t3), "--write")
    out = up.stdout + up.stderr
    check("role move: the run does not refuse over a descriptor transition",
          up.returncode == 0, out[-400:])
    # AC2 — the moved row is REPORTED, naming both roles and the path.
    check("role move: the moved row reports `role-moved`, not the recorded role's disposition",
          read_verdict(out, f"{TARGET_PREFIX}demo/moved.txt") == "role-moved", out[-800:])
    check("role move: ...and the line names the role it landed under AND the one gov declares now",
          any(ln.rstrip().endswith(f" {TARGET_PREFIX}demo/moved.txt")
              and "engine" in ln and "project-owned" in ln for ln in out.splitlines()),
          out[-800:])
    check("role move: ...and the bytes on disk are the adopter's, untouched",
          (t3 / TARGET_PREFIX / "demo" / "moved.txt").read_text(encoding="utf-8") == OWN,
          repr((t3 / TARGET_PREFIX / "demo" / "moved.txt").read_text(encoding="utf-8")))
    # THE RESTORE, which is the defect this whole unit exists to stop and the one an edited-in-place
    # row cannot reach. At BASE this path grades `missing` and gov writes its own bytes back over a
    # destination the adopter emptied on purpose.
    check("role move: the renamed-away destination also reports `role-moved`",
          read_verdict(out, f"{TARGET_PREFIX}demo/gone.txt") == "role-moved", out[-800:])
    check("role move: ...and gov does NOT put its bytes back at a path the adopter emptied",
          not (t3 / TARGET_PREFIX / "demo" / "gone.txt").exists(), "the file was restored")
    check("role move: ...and the run says what is now true rather than naming a disposition",
          # The remedy is `--accept-role-moves` since DEPL-aRepatriatedFork-17 S6 replaced `apply`.
          "NOTHING was written for them" in out and "--accept-role-moves" in out, out[-800:])
    # AC3 — the receipt is not rewritten, and the row counts as no change.
    after = {w["path"]: w for w in json.loads(
        (t3 / ".governance" / "install.json").read_text(encoding="utf-8")).get("files", [])}
    check("role move: the receipt row still records the role it landed under",
          (after.get(f"{TARGET_PREFIX}demo/moved.txt") or {}).get("role") == "engine",
          str(after.get(f"{TARGET_PREFIX}demo/moved.txt")))
    check("role move: ...and the run counted NO change at all — the write tally reads zero",
          "wrote 0, moved 0, deleted 0" in out, out[-800:])
    # THE ROW ITSELF, field for field, rather than a word-absence over the whole run. The verdict
    # names are ordinary English and this run prints several sentences containing them, so an
    # absence assertion over the output would be graded by the wrong text.
    check("role move: ...and not one field of the moved row was rewritten",
          after.get(f"{TARGET_PREFIX}demo/moved.txt") == rows.get(f"{TARGET_PREFIX}demo/moved.txt"),
          "%r -> %r" % (rows.get(f"{TARGET_PREFIX}demo/moved.txt"), after.get(f"{TARGET_PREFIX}demo/moved.txt")))
    # AC1 — the CONTROL. A row whose descriptor still resolves the role it landed under is graded
    # exactly as before, which is what makes the branch above a new path and not a new default.
    check("role move CONTROL: a row whose role did NOT move reports `current` as it always did",
          read_verdict(out, f"{TARGET_PREFIX}demo/kept.txt") == "current", out[-800:])

    # AC4 — the schema-1 branch SURVIVES. Same disagreement, untrusted role, still a refusal.
    g1, t1 = build_role_pair(tmp, "s1", schema=1, aged_kit=ROLE_KIT_MOVED, aged_blobs={},
                             edits={"moved.txt": OWN, "gone.txt": None})
    u1 = run_in_gov(g1, "update", "--target", str(t1))
    o1 = u1.stdout + u1.stderr
    check("role move: a schema-1 receipt carrying the same disagreement still REFUSES",
          "cannot be trusted about" in o1, o1[-800:])
    check("role move: ...and does NOT take the reporting path",
          read_verdict(o1, f"{TARGET_PREFIX}demo/moved.txt") != "role-moved", o1[-800:])

    # ---- DEPL-cMendedVintage-27. THE OTHER DIRECTION, which the arms above cannot reach: the same
    # ---- aged schema-3 receipt, but gov's descriptor now serves that destination from its own
    # ---- declared regenerate. `kept.txt` moves with the vintage in both fixtures so the kit is in
    # ---- the run's touched set on its own account — without that, the regenerate would fire only
    # ---- because the moved row acted, and the arm could not tell a restored reconciliation from a
    # ---- restored regenerate.
    _aged_rr = {"kept.txt": ROLE_V2, "moved.txt": ROLE_V2, "moved.template.txt": "<<BODY>>" + NL}
    gr, tr = build_role_pair(tmp, "rr-edited", schema=3, aged_kit=ROLE_KIT_RENDERED,
                             aged_blobs=_aged_rr, edits={"moved.txt": OWN})
    ur = run_in_gov(gr, "update", "--target", str(tr), "--write")
    orr = ur.stdout + ur.stderr
    check("role move to a rendered row: the run REFUSES rather than standing back",
          ur.returncode != 0, orr[-500:])
    check("role move to a rendered row: ...naming that path and the three-way conflict",
          any(f"{TARGET_PREFIX}demo/moved.txt" in ln and "diverged and the three-way conflicts" in ln
              for ln in orr.splitlines()), orr[-900:])
    # THE OPERATOR'S BYTES, IN THE GIT DIRECTORY AND NOT IN THE WORKTREE, and the distinction is the
    # measurement rather than a convenience. gov writes nothing for a conflicted row, so the index
    # entry is untouched — but this kit's regenerate runs afterwards under its own authority and
    # puts its render at the same path. That overwrite is a standing ceiling, unchanged by this
    # unit and refused as a non-goal by it; what changed is that the run now NAMES the row, refuses,
    # and leaves an order, where before it exited 0 saying nothing.
    _idx = git(tr, "show", f":{TARGET_PREFIX}demo/moved.txt")
    check("role move to a rendered row: ...and the adopter's bytes stand in the git directory",
          _idx.stdout == OWN, repr(_idx.stdout))
    _orders = sorted((tr / ".governance" / "outbox").glob("update-conflict-*.md"))
    check("role move to a rendered row: ...and one conflict order names the row",
          len(_orders) == 1 and f"{TARGET_PREFIX}demo/moved.txt" in _orders[0].read_text(encoding="utf-8"),
          str([o.name for o in _orders]))
    # THE CEILING THIS ARM USED TO RECORD IS CLOSED by DEPL-aHalvedInstall-4. A refused row now
    # holds its whole kit back, and a held kit's regenerate is DECLINED, so the render no longer
    # lands over the edit the merge could not place: the operator's bytes stand in the worktree as
    # well as the index, and the run names the hold.
    check("role move to a rendered row: the refused row HOLDS the kit back, so its regenerate is "
          "declined and the worktree copy keeps the adopter's bytes",
          (tr / TARGET_PREFIX / "demo" / "moved.txt").read_text(encoding="utf-8") == OWN
          and "HELD BACK demo" in orr and "DECLINED demo: a row of this kit was refused" in orr,
          repr((tr / TARGET_PREFIX / "demo" / "moved.txt").read_text(encoding="utf-8")) + orr[-900:])

    # DEPL-aRepatriatedFork-17 S6, closing review round 1 M2. THE SAME EDITED FIXTURE UNDER
    # `--accept-role-moves`. The flag's branch sat ABOVE the reconciliation this unit built, so for
    # a move into `rendered` it re-recorded the role, skipped the reconcile and exited 0 while the
    # regenerate destroyed the edit. The flag takes only a move whose new disposition writes
    # nothing in this run; this one falls through to the refusal above.
    ga, ta = build_role_pair(tmp, "rr-accept", schema=3, aged_kit=ROLE_KIT_RENDERED,
                             aged_blobs=_aged_rr, edits={"moved.txt": OWN})
    ua = run_in_gov(ga, "update", "--target", str(ta), "--write", "--accept-role-moves")
    oa = ua.stdout + ua.stderr
    check("role move to a rendered row under --accept-role-moves: the run still REFUSES, naming "
          "the three-way conflict, and records no role",
          ua.returncode != 0 and "role-recorded" not in oa
          and any(f"{TARGET_PREFIX}demo/moved.txt" in ln and "diverged and the three-way conflicts" in ln
                  for ln in oa.splitlines()), oa[-900:])
    check("role move to a rendered row under --accept-role-moves: ...and the adopter's bytes stand "
          "in the git directory",
          git(ta, "show", f":{TARGET_PREFIX}demo/moved.txt").stdout == OWN,
          repr(git(ta, "show", f":{TARGET_PREFIX}demo/moved.txt").stdout))

    # AND THE SAME FIXTURE WITH NO LOCAL EDIT, which is the half the migration runbook's block 1
    # depends on: the row takes the RECORDED role's raw write and gov's bytes are staged for it.
    gc, tc = build_role_pair(tmp, "rr-clean", schema=3, aged_kit=ROLE_KIT_RENDERED,
                             aged_blobs=_aged_rr, edits={})
    uc = run_in_gov(gc, "update", "--target", str(tc), "--write")
    oc = uc.stdout + uc.stderr
    check("role move to a rendered row, unedited: the row takes the recorded role's raw write",
          read_verdict(oc, f"{TARGET_PREFIX}demo/moved.txt") == "stale", oc[-900:])
    _idxc = git(tc, "show", f":{TARGET_PREFIX}demo/moved.txt")
    check("role move to a rendered row, unedited: ...and the target's INDEX holds gov's bytes",
          _idxc.stdout == ROLE_V2, repr(_idxc.stdout))
    # THE MOVE IS STILL SAID, and said ONCE, OFF the row channel. A second row line would shadow the
    # row's own verdict for every reader keying on the path suffix — `read_verdict` returns the
    # FIRST such line, and this is the arm that would not notice.
    check("role move to a rendered row: exactly one printed line opens with two spaces and ends "
          "with that row's path",
          sum(1 for ln in oc.splitlines()
              if ln.startswith("  ") and ln.rstrip().endswith(f" {TARGET_PREFIX}demo/moved.txt")) == 1,
          oc[-900:])
    check("role move to a rendered row: ...and a further line names both roles and the path",
          any("engine" in ln and "rendered" in ln and f"{TARGET_PREFIX}demo/moved.txt" in ln
              and not ln.startswith("  ") for ln in oc.splitlines()), oc[-900:])


# ------------------------------------------------------------------------------- gov's own landing step, `mint`
# >>> git_env_leaks_py -- canonical copy: git_env_leaks.py in the gov lib dir (byte-identical; gated)
# The eight location variables git EXPORTS to a hook, which reach any subprocess the hook starts and
# name another tree than the one a reader was pointed at; and the four pathspec-mode variables a
# caller can carry, which turn a `:(glob)` pathspec into a literal name that matches nothing.
GIT_ENV_LEAKS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_COMMON_DIR",
    "GIT_NAMESPACE",
    "GIT_PREFIX",
    "GIT_LITERAL_PATHSPECS",
    "GIT_GLOB_PATHSPECS",
    "GIT_NOGLOB_PATHSPECS",
    "GIT_ICASE_PATHSPECS",
)
# <<< git_env_leaks_py

#: What a mint case's git and children run under: no config of this machine, so an identity, a signing rule or a
#: hook path of the user's own cannot decide a case, and no variable by which a hook that started this run would
#: send a case's git to another repository (DEPL-dShippedRelease-144 S31).
MINT_ENV = {key: value for key, value in dict(ROLE_ENV, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull).items()
            if key not in GIT_ENV_LEAKS}
#: The kit that `mint-moved-kit` moves, and whose context `check_answers_armed` reads.
MINT_KIT = "integrations"
#: The one leg that runs every case of `mint`, whose guard `mint-descriptors` grades.
MATRIX_LEG = "govkit acceptance matrix"


def render_mint_plant(deploy: dict) -> str:
    """A table no verb reads, for the descriptor of each kit `mint` re-renders: it names every answer `deploy` holds.

    A target's context grades an answer only where the entry's descriptor names it, and gov's own file holds some that it
    refuses. So a `mint` that read an exit in that context would end there and not go on.
    """
    return NL + "[mint-plant]" + NL + "".join(f'{key} = "{{{key}}}"' + NL for key in deploy.get("answers") or {})


def run_in_clone(clone: pathlib.Path, *argv: str) -> subprocess.CompletedProcess:
    """One command of a mint case, run in `clone` under `MINT_ENV`, its output captured."""
    return subprocess.run(govkit.resolve_shell_argv(list(argv)), cwd=str(clone), capture_output=True, encoding="utf-8",
                          errors="replace", env=MINT_ENV)


def build_mint_clone(tmp: pathlib.Path) -> tuple[pathlib.Path, str]:
    """A clone of THIS repository that a case may mint in, and the commit it mints from: `(clone, rev)`.

    The tracked `.governance/deploy.toml` stays as cloned. Every path under the install prefix that differs from
    HEAD here is copied over the clone, so an uncommitted edit of `govkit.py` is what runs there, and each descriptor
    carrying a `[[regenerate]]` row gains `render_mint_plant`'s table. Both are committed, and that commit is `rev`. The objects are
    borrowed (`--shared`), which reaches across volumes where a hard link does not, and the build records stay out of
    the work tree, as in the aged shape below: they are most of its files. So does the process monitor's conf, which
    would start a watcher over the clone, and a push from the clone has nowhere to go. A git step that fails raises.

    ONE CLONE A RUN: a later case gets the same one, put back to `rev`, with whatever the case before it left removed; one
    that git still finds changed raises.
    """
    clone, mark = tmp.resolve() / "mint-clone", "refs/mint/base"

    def run_step(at: pathlib.Path, *args: str) -> str:
        """A git command the clone cannot be built without -> what it printed; a failure raises."""
        p = run_in_clone(at, "git", *args)
        if p.returncode:
            raise RuntimeError(f"git {args[0]} exited {p.returncode}: {p.stderr.strip()}")
        return p.stdout

    if clone.exists():
        run_step(clone, "reset", "-q", "--hard", mark)
        run_step(clone, "clean", "-fdxq")
        if left := run_step(clone, "status", "--porcelain"):
            raise RuntimeError(f"the clone still holds what a case left: {left.splitlines()[0]}")
        return clone, run_step(clone, "rev-parse", mark).strip()
    run_step(ROOT, "clone", "-q", "--shared", "--no-checkout", "-c", "core.autocrlf=false", "-c", "user.name=t",
             "-c", "user.email=t@e", str(ROOT), str(clone))
    for remote in run_step(clone, "remote").split():
        run_step(clone, "remote", "set-url", "--push", remote, "no-push")
    run_step(clone, "sparse-checkout", "set", "--no-cone", "/*", "!/memory/builds/", "!/.process-monitor.conf")
    run_step(clone, "checkout", "-q", "-b", "fx")
    moved = [row[3:] for row in run_step(ROOT, "status", "--porcelain", "-z", "--no-renames", "--untracked-files=all",
                                         "--", PFX or ".").split("\0") if row]
    for rel in moved:
        if (ROOT / rel).is_file():
            (clone / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / rel, clone / rel)
        else:
            (clone / rel).unlink(missing_ok=True)
    print(" · ".join([f"mint clone built · overlay · {len(moved)} path(s)", *moved]))
    plant = render_mint_plant(govkit.load_deploy(clone))
    for desc, rel in govkit.read_shipped_descriptors(clone).values():
        if desc.get("regenerate"):
            with open(clone / rel, "a", encoding="utf-8", newline=NL) as fh:
                fh.write(plant)
    run_step(clone, "add", "-A")
    run_step(clone, "commit", "-q", "-m", "the tree under test")
    run_step(clone, "update-ref", mark, "HEAD")
    return clone, run_step(clone, "rev-parse", mark).strip()


def run_mint_move(clone: pathlib.Path, rev: str, paths: list[str]) -> subprocess.CompletedProcess:
    """`mint` from `rev`, as the lander starts it, once each of `paths` gained a comment line and the lot is committed."""
    for rel in paths:
        with open(clone / rel, "a", encoding="utf-8", newline=NL) as fh:
            fh.write("# moved by a case" + NL)
    run_in_clone(clone, "git", "commit", "-q", "-am", "move " + str(len(paths)) + " file(s)")
    return run_in_clone(clone, sys.executable, str(clone / GOVKIT.relative_to(ROOT)), "mint", "--base", rev)


def read_mint_stop(p: subprocess.CompletedProcess) -> str:
    """The exit of a `mint` and what it said of a stop, from its head: a Refusal names the answer in its first words."""
    failed = NL.join(ln for ln in p.stdout.splitlines() if " · FAILED · " in ln)
    return f"exit {p.returncode} · {(failed or p.stderr)[:360]}"


def derive_move_path(clone: pathlib.Path, eid: str, desc: dict) -> str:
    """The first script `eid` ships that takes a `#` comment and does not hold its version, which a move must not touch."""
    held = "/".join(filter(None, [(desc.get("home") or "").rstrip("/"), desc["version_from"]["file"]]))
    return next(rel for rel in govkit.derive_measured_paths(clone, eid, desc)[0]
                if rel.endswith((".sh", ".py")) and rel != held)


def read_refused_answer(deploy: dict, descs: dict) -> tuple[str, str]:
    """`(answers.<key>, the Refusal)`: the first answer of `deploy` that a target's context refuses for `MINT_KIT`.

    The key is empty where the Refusal is of anything else, and both are where nothing is refused. An answer is graded
    only where the kit's descriptor in `descs` names it, as `render_mint_plant` makes it.
    """
    try:
        govkit.target_context(ROOT, deploy, MINT_KIT, descs[MINT_KIT][0])
    except govkit.Refusal as e:
        named = re.search(r"'(answers\.[\w-]+)'", str(e))
        return named[1] if named else "", str(e)
    return "", ""


def check_answers_armed(deploy: dict, descs: dict) -> bool:
    """Whether a target's context over `deploy` refuses an answer of it, by `read_refused_answer`, said on one line.

    False where nothing is refused, and where the refusal is of anything else: a `mint` that read a target's context
    would then go through, or end for another reason, and a green case would say nothing of the answers. EVERY ANSWER
    COUNTS (DEPL-dShippedRelease-144 S17): with one respelled the next that is refused is named, and `not armed` says that
    none is left.
    """
    key, said = read_refused_answer(deploy, descs)
    print(f"armed · deploy.toml refuses {key}" if key else f"not armed · {said or 'deploy.toml refuses nothing'}")
    return bool(key)


def check_moved_kit(tmp: pathlib.Path) -> None:
    """`mint-moved-kit` (DEPL-dShippedRelease-122 AC1): a move of the integrations kit lands.

    Gov asks for no emitted workflow, so the kit's one regenerate exits as the declared stop `ci-not-declared`. The
    file moved is the script that argv runs, and the child is `mint` as the lander starts it, in gov's own tree.
    Two rows come first (DEPL-dShippedRelease-127): the clone holds gov's own `deploy.toml` and no fixture's, and that
    file is one a target's context refuses. Without the second the case ends there, since `mint` would prove nothing.
    """
    eid, answers = MINT_KIT, ".governance/deploy.toml"
    clone, rev = build_mint_clone(tmp)
    descs = govkit.read_shipped_descriptors(clone)
    desc = descs[eid][0]
    held, ours = (run_in_clone(at, "git", "rev-parse", f"{ref}:{answers}").stdout for at, ref in ((clone, rev), (ROOT, "HEAD")))
    check("mint-moved-kit: the clone holds gov's own tracked `deploy.toml`", held == ours, f"{held}{ours}")
    armed = check_answers_armed(govkit.load_deploy(clone), descs)
    check("mint-moved-kit: ...and a target's context refuses an answer of it, for this kit", armed)
    if not armed:
        return
    was = govkit.derive_version_value(desc, govkit.entry_version(clone, desc))
    p = run_mint_move(clone, rev, [govkit.derive_regenerate_argvs(clone, eid, desc)[0][1]])
    lines = p.stdout.splitlines()
    now = govkit.derive_version_value(desc, govkit.entry_version(clone, desc))
    print(NL.join(ln for ln in lines if ln.startswith(f"mint: {eid} · ")))
    check("mint-moved-kit: `mint` goes on past the stop the kit declares, exit 0",
          p.returncode == 0 and f"mint: {eid} · ci-not-declared · regenerate stopped" in lines, p.stdout + p.stderr)
    check("mint-moved-kit: ...and the kit's version moved on its constant line",
          was != now and f"mint: {eid} · {was} -> {now}" in lines, f"{was} -> {now}{NL}{p.stdout}{p.stderr}")


def read_mint_refusal(call) -> tuple:
    """What `call` returned and what it printed, or 2 and the text of the Refusal it raised, as `main` ends on one."""
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            return call(), out.getvalue()
    except govkit.Refusal as e:
        return 2, out.getvalue() + str(e)


def check_answer_dash(tmp: pathlib.Path) -> None:
    """`mint-answer-dash` (DEPL-dShippedRelease-126 AC3): no answer of the root's `deploy.toml` reaches the mint.

    A scratch gov of one kit, whose `stream_ownership` holds an em dash and whose descriptor names it through
    `render_mint_plant`'s table. The kit's home is not its id, and both its regenerate argv and the probe of its accepted stop name a
    file by `{kit}`, so the two are read in one context or the stop is refused. `cmd_mint` runs in this process, and a
    Refusal is exit 2 here as it is from `main`. The first row says that the plant refuses at all.
    """
    eid, home, answers = "dash", f"{PFX}dash-home", {"stream_ownership": "a — b"}
    fx = build_target(tmp, "[answers]" + NL + f'stream_ownership = "{answers["stream_ownership"]}"' + NL, "mint-answer-dash", {
        f"{PFX}{KIT_NAMES['govkit']}/registry.toml":
            "[[entry]]" + NL + f'id = "{eid}"' + NL + 'descriptor = "{prefix}/dash-home/kit.toml"' + NL,
        f"{home}/kit.toml":
            f'id = "{eid}"' + NL + 'home = "dash-home"' + NL
            + 'version_from = { file = "dash.sh", pattern = "^KIT_DASH_VERSION=" }' + NL + NL
            + "[[files]]" + NL + 'include = ["dash.sh", "stop.py"]' + NL + 'role = "engine"' + NL + NL
            + "[[regenerate]]" + NL + f'argv = [{json.dumps(sys.executable)}, "{{kit}}/stop.py"]' + NL + NL
            + "[[outcome]]" + NL + "code = 3" + NL + 'probe = { must_exist = "{kit}/stop.py" }' + NL
            + 'means = "asked-nothing"' + NL + "ok = true" + NL + 'applies = "regenerate"' + NL + render_mint_plant({"answers": answers}),
        f"{home}/dash.sh": "KIT_DASH_VERSION=1.0" + NL,
        f"{home}/stop.py": "raise SystemExit(3)" + NL})
    base = git(fx, "rev-parse", "HEAD").stdout.strip()
    with open(fx / home / "stop.py", "a", encoding="utf-8", newline=NL) as fh:
        fh.write("# moved by a case" + NL)
    git(fx, "commit", "-qam", "move the kit")

    desc = govkit.read_shipped_descriptors(fx)[eid][0]
    rc, said = read_mint_refusal(lambda: govkit.target_context(fx, govkit.load_deploy(fx), eid, desc))
    check("mint-answer-dash: the answer is one that a target's context refuses, for this kit",
          rc == 2 and "answers.stream_ownership" in said, f"exit {rc} · {said[:360]}")
    rc, said = read_mint_refusal(lambda: govkit.cmd_mint(fx, base, None))
    check("mint-answer-dash: `mint` reads no answer, goes on past the kit's stop and exits 0",
          rc == 0 and said.splitlines() == [f"mint: {eid} · 1.0 -> 1.1", f"mint: {eid} · asked-nothing · regenerate stopped"],
          f"exit {rc} · {said[:360]}")


def check_no_descriptor(tmp: pathlib.Path) -> None:
    """`mint-no-descriptor` (DEPL-dShippedRelease-138 AC18): a root with no `.governance/deploy.toml` mints a kit that renders.

    A scratch gov of one kit with a `[[regenerate]]` row and no `[[outcome]]` row, so 0 alone is accepted. A `mint` that read the
    descriptor of a target would end on the file that is not there. The first row holds that it is not.
    """
    eid = "bare"
    home = f"{PFX}{eid}"
    fx = build_target(tmp, None, "mint-no-descriptor", {
        f"{PFX}{KIT_NAMES['govkit']}/registry.toml":
            "[[entry]]" + NL + f'id = "{eid}"' + NL + f'descriptor = "{{prefix}}/{eid}/kit.toml"' + NL,
        f"{home}/kit.toml":
            f'id = "{eid}"' + NL + f'home = "{eid}"' + NL
            + 'version_from = { file = "bare.sh", pattern = "^KIT_BARE_VERSION=" }' + NL + NL
            + "[[files]]" + NL + 'include = ["bare.sh", "render.py"]' + NL + 'role = "engine"' + NL + NL
            + "[[regenerate]]" + NL + f'argv = [{json.dumps(sys.executable)}, "{{kit}}/render.py"]' + NL,
        f"{home}/bare.sh": "KIT_BARE_VERSION=1.0" + NL,
        f"{home}/render.py": "import pathlib; pathlib.Path('rendered.txt').touch()" + NL})
    base = git(fx, "rev-parse", "HEAD").stdout.strip()
    with open(fx / home / "render.py", "a", encoding="utf-8", newline=NL) as fh:
        fh.write("# moved by a case" + NL)
    git(fx, "commit", "-qam", "move the kit")
    check("mint-no-descriptor: the root holds no `deploy.toml`", not (fx / ".governance/deploy.toml").exists())
    rc, said = read_mint_refusal(lambda: govkit.cmd_mint(fx, base, None))
    check("mint-no-descriptor: `mint` raises the kit, runs its regenerate and exits 0",
          rc == 0 and said.splitlines() == [f"mint: {eid} · 1.0 -> 1.1"] and (fx / "rendered.txt").is_file(),
          f"exit {rc} · {said[:360]}")


def check_keyed_stops(case: str, descs: dict) -> None:
    """One row of the registry carries `applies`, the key that lets `mint` by a stop of a regenerate, and it is the one `mint-moved-kit` lands
    over: any other would let a version up over a document nobody rendered. Read by `mint-descriptors` too, which every bar runs."""
    keyed = [(eid, row.get("means")) for eid, (desc, _p) in sorted(descs.items()) for row in desc.get("outcome", []) if row.get("applies")]
    check(f"{case}: one row of the registry says that its stop is a regenerate's", keyed == [(MINT_KIT, "ci-not-declared")], str(keyed))


def derive_unwatched_homes(descs: dict, guard: list[str]) -> list[str]:
    """The homes of the kits with a `[[regenerate]]` row that no path of `guard` covers: a change under one selects no leg that this guard
    is the only one of, so the cases that raise that kit read nothing of it on a scoped bar."""
    held = [path.replace("{prefix}/", PFX) for path in guard]
    homes = sorted({f"{desc['home'].rstrip('/')}/" for desc, _p in descs.values() if desc.get("regenerate")})
    return [home for home in homes if not any(home.startswith(path) for path in held if path.endswith("/"))]


def check_unrendered_stops(tmp: pathlib.Path) -> None:
    """`mint-memory-tree-stop` (DEPL-dShippedRelease-138 AC19): a kit whose render stops lands no version.

    The two kits whose accepted stop holds in gov's own tree each have their render stopped at that stop's code, over the clone, and
    `mint` has to end on the kit's `FAILED` line. The rows ahead of it hold that `update` would accept that stop there, by the same
    probe, or the case would say nothing of the key, and that one row of the registry carries it, which `mint-moved-kit` lets by.
    """
    descs = govkit.read_shipped_descriptors(build_mint_clone(tmp)[0])
    check_keyed_stops("mint-memory-tree-stop", descs)
    for eid, code, means in (("memory-tree", 3, "not-rendered-here"), ("roles", 3, "no-governing-doc")):
        clone, rev = build_mint_clone(tmp)
        desc = descs[eid][0]
        row = govkit.classify_outcome(clone, desc, govkit.derive_home_ctx(clone, eid, desc), code)
        check(f"mint-memory-tree-stop: exit {code} of '{eid}' is a stop that `update` accepts in gov's own root",
              bool(row) and row.get("means") == means and govkit.outcome_accepted(code, row, True), str(row))
        script = govkit.derive_regenerate_argvs(clone, eid, desc)[0][1]
        with open(clone / script, "r+", encoding="utf-8", newline="") as fh:
            head, _nl, rest = fh.read().partition(NL)
            fh.seek(0)
            fh.write(head + NL + f"exit {code}  # planted by a case" + NL + rest)
        p = run_mint_move(clone, rev, [script])
        check(f"mint-memory-tree-stop: `mint` over it exits 1 on the FAILED line of '{eid}', and calls it no stop",
              p.returncode == 1 and f"mint: {eid} · FAILED · regenerate exited {code}: " in p.stdout and
              f"{means} · regenerate stopped" not in p.stdout, read_mint_stop(p))


def check_mint_descriptors(_tmp: pathlib.Path) -> None:
    """`mint-descriptors` (DEPL-dShippedRelease-128 AC3): no kit with a `[[regenerate]]` row names a token nothing answers.

    One row an offender, over a population read from the registry. The two plants come after it, each a copy of one
    entry with one string added, since a walk that read argvs alone, or probes alone, would find the tree as clean.
    Then the guard of the leg that raises these kits, which has to hold the home of each, and the one row that carries `applies`: this case
    is on every bar, and that leg only where its guard is touched. Last, whether gov's own `deploy.toml` still holds an answer that a target's context refuses, without which no case of
    `mint` says anything of the answers (DEPL-dShippedRelease-144 S32), and that the line says `not armed` once each
    such answer is out.
    """
    descs = govkit.read_shipped_descriptors(ROOT)
    kits = sorted(eid for eid, (desc, _p) in descs.items() if desc.get("regenerate"))
    print(f"mint descriptors · {len(kits)} with a [[regenerate]] row · {', '.join(kits)}")
    check("mint-descriptors: at least one entry carries a [[regenerate]] row", bool(kits))
    if not kits:
        return
    missed = check_regenerate_tokens(descs)
    for eid, token in missed:
        check(f"mint-descriptors: '{eid}' names {{{token}}}, which gov's own landing cannot answer", False)
    check("mint-descriptors: every argv and probe string of each of them resolves", not missed, str(missed))
    eid, token = kits[0], "stream_ownership"
    desc, rel = descs[eid]
    for what, key, block in (
            ("an argv", "regenerate", {"argv": ["bash", f"{{{token}}}"]}),
            ("a must_exist", "outcome", {"code": 3, "probe": {"must_exist": [f"{{kit}}/{{{token}}}"]}})):
        got = check_regenerate_tokens({eid: ({**desc, key: [*desc.get(key, []), block]}, rel)})
        check(f"mint-descriptors: a token planted in {what} is returned with its entry", (eid, token) in got, str(got))
    check_keyed_stops("mint-descriptors", descs)
    guard = next((row.get("guard") or [] for row in govkit.load_registry(ROOT).get("exempt_leg", []) if row.get("name") == MATRIX_LEG), [])
    unwatched = derive_unwatched_homes(descs, guard)
    check(f"mint-descriptors: the guard of `{MATRIX_LEG}` holds the home of each of them", bool(guard) and not unwatched, ", ".join(unwatched))
    home = f"{descs[eid][0]['home'].rstrip('/')}/"
    cut = derive_unwatched_homes(descs, [path for path in guard if path.replace("{prefix}/", PFX) != home])
    check("mint-descriptors: a guard with one of them cut is named by that home", cut == [home], str(cut))
    deploy = govkit.load_deploy(ROOT)
    planted = {MINT_KIT: ({**descs[MINT_KIT][0], **tomllib.loads(render_mint_plant(deploy))}, descs[MINT_KIT][1])}
    check("mint-descriptors: a target's context refuses an answer of gov's own `deploy.toml`", check_answers_armed(deploy, planted))
    kept, dropped = dict(deploy.get("answers") or {}), []
    while key := read_refused_answer({**deploy, "answers": kept}, planted)[0]:
        dropped.append(key)
        del kept[key.partition(".")[2]]
    check(f"mint-descriptors: with the {len(dropped)} it refuses left out it refuses none, and the line says so",
          bool(dropped) and not check_answers_armed({**deploy, "answers": kept}, planted), ", ".join(dropped))


def check_mint_population(tmp: pathlib.Path) -> None:
    """`mint-regenerate-kits` (DEPL-dShippedRelease-145): one landing that moves every kit with a `[[regenerate]]` row.

    The entries are read from the registry of the clone and each has one script moved, so one `mint` raises them all
    and runs every regenerate they declare. `accepted` is a raise that a `mint` of exit 0 printed. One that ends
    otherwise lands nothing, since the lander drops its writes, so every entry reads `refused` then, and the row on
    the exit quotes the one it stopped at: `mint` goes no further than its first refusal. So the count is how many
    entries a break of `cmd_mint` can reach, and never a verdict on each.
    """
    clone, rev = build_mint_clone(tmp)
    kits = {eid: desc for eid, (desc, _p) in sorted(govkit.read_shipped_descriptors(clone).items())
            if desc.get("regenerate")}
    check("mint-regenerate-kits: at least one entry carries a [[regenerate]] row", bool(kits))
    if not kits:
        return
    p = run_mint_move(clone, rev, [derive_move_path(clone, eid, desc) for eid, desc in kits.items()])
    still = [eid for eid in kits
             if not any(ln.startswith(f"mint: {eid} · ") and " -> " in ln for ln in p.stdout.splitlines())]
    accepted = [eid for eid in kits if p.returncode == 0 and eid not in still]
    for eid in kits:
        print(f"{eid} · {'accepted' if eid in accepted else 'refused'}")
    print(f"mint-regenerate-kits · {len(accepted)} accepted of {len(kits)}")
    check("mint-regenerate-kits: `mint` over a move of every one of them exits 0 and prints no failure",
          p.returncode == 0 and " · FAILED · " not in p.stdout, read_mint_stop(p))
    check("mint-regenerate-kits: ...and raises each", not still, ", ".join(still))


def check_no_outcome_kit(tmp: pathlib.Path) -> None:
    """`mint-no-outcome-kit` (DEPL-dShippedRelease-128 AC2): a kit with a `[[regenerate]]` row and no `[[outcome]]` row lands.

    No row of its own says what an exit of its regenerate means, so 0 alone is accepted. The first row holds that the
    kit is still such a one.
    """
    eid = "review-harness"
    clone, rev = build_mint_clone(tmp)
    desc = govkit.read_shipped_descriptors(clone)[eid][0]
    check(f"mint-no-outcome-kit: '{eid}' declares a [[regenerate]] row and no [[outcome]] row",
          bool(desc.get("regenerate")) and not desc.get("outcome"))
    was = govkit.derive_version_value(desc, govkit.entry_version(clone, desc))
    p = run_mint_move(clone, rev, [derive_move_path(clone, eid, desc)])
    now = govkit.derive_version_value(desc, govkit.entry_version(clone, desc))
    check("mint-no-outcome-kit: `mint` over a move of it exits 0", p.returncode == 0, read_mint_stop(p))
    check("mint-no-outcome-kit: ...and its version moved on its constant line",
          was != now and f"mint: {eid} · {was} -> {now}" in p.stdout.splitlines(), f"{was} -> {now}{NL}{p.stdout}{p.stderr}")


def check_adopter_fixture(tmp: pathlib.Path) -> None:
    """`mint-not-shipped` (DEPL-dShippedRelease-140 AC4): at an adopter the integrations kit's own cases hold, none of `mint`.

    The project holds the files that an install of the kit and of all it requires lands, read from `resolve_entry` as
    `apply` reads them, and no adopter runs: the cases ask for none. The kit's emitter then runs its `--fixture` there,
    as that project's own bar does. The first row holds that no program of this kit is among what landed, and the last
    that the emitter found no deployer and said so. The playbook kit does take the descriptors that stand here, as data.
    """
    descs, install = govkit.read_shipped_descriptors(ROOT), [MINT_KIT]
    while gap := govkit.derive_unsatisfied_requires(install, descs, None):
        install += sorted({dep for _eid, dep in gap})
    deploy, landed = {"prefix": TARGET_PREFIX[:-1], "kits": install, "answers": INSTALL_ANSWERS}, {}
    for eid in install:
        ctx = govkit.target_context(tmp, deploy, eid, descs[eid][0])
        landed |= {dest: row["src"] for dest, row in govkit.resolve_entry(ROOT, descs[eid][0], ctx)["writes"].items()
                   if row["src"] and not dest.startswith("~")}
    own = [src for src in landed.values() if src.startswith(f"{PFX}{KIT_NAMES['govkit']}/") and src.endswith(".py")]
    check("mint-not-shipped: an install of the kit and of all it requires lands no program of the deployer",
          bool(landed) and not own, f"{len(landed)} file(s), {own}")
    fx = build_target(tmp, None, "mint-not-shipped", {dest: (ROOT / src).read_bytes() for dest, src in landed.items()})
    emitter = next(dest for dest in landed if dest.endswith("/ci_emit.py"))
    p = run_in_clone(fx, sys.executable, emitter, "--fixture")
    said = p.stdout + p.stderr
    check("mint-not-shipped: the emitter's own cases hold there, exit 0", p.returncode == 0, said)
    cases = re.findall(r"^[\w ]+: fixture · (\S+) · ", said, re.M)   # the emitter's own lines: its output spells this project's folder too
    check("mint-not-shipped: ...and none of them is a case of `mint`", bool(cases) and not [c for c in cases if c.startswith("mint-")], said)
    check("mint-not-shipped: ...and one that needs the deployer says that it was not driven",
          f" · NOT DRIVEN · no {KIT_NAMES['govkit']} kit is in this tree" in said, said)


#: The cases of `mint`, gov's alone, since this file travels nowhere: each over a clone of this repository, a scratch gov,
#: or the descriptors as they stand. The last holds that none of them reached an adopter.
MINT_CASES = {"mint-descriptors": check_mint_descriptors, "mint-moved-kit": check_moved_kit,
              "mint-answer-dash": check_answer_dash, "mint-no-descriptor": check_no_descriptor,
              "mint-memory-tree-stop": check_unrendered_stops, "mint-regenerate-kits": check_mint_population,
              "mint-no-outcome-kit": check_no_outcome_kit, "mint-not-shipped": check_adopter_fixture}
#: What `--case` takes for every one of them, over the one clone.
MINT_ALL = "mint-all"


def print_verdict() -> int:
    """The run's last line, off `FAILURES`, and the exit it stands for."""
    if FAILURES:
        print(f"govkit-matrix: {len(FAILURES)} FAILED — " + "; ".join(FAILURES[:3]))
        return 1
    print("govkit-matrix: all arms held")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="matrix.py", description="The deployer driven against repo shapes.")
    ap.add_argument("--case", choices=[*MINT_CASES, MINT_ALL], metavar="<name>", help=f"run one case of `mint` alone, or {MINT_ALL}")
    case = ap.parse_args().case
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td)
        if case:
            for run_case in MINT_CASES.values() if case == MINT_ALL else [MINT_CASES[case]]:
                run_case(tmp)
            return print_verdict()
        shapes = 0

        # The descriptor-shaped arms first: they need no install, so a registry that has re-opened
        # the accepted-stop hole says so in milliseconds rather than after five scratch installs.
        check_outcome_probes(tmp)
        check_role_move(tmp)
        for run_case in MINT_CASES.values():
            run_case(tmp)
        # TOOL-dFurnishedOrders-61 AC7. EXPECTED: an empty prefix is spelled `tools/`, a set one unchanged,
        # and the engine reads the same out of the descriptor each one writes.
        for pfx, want in (("", "tools/"), ("x/", "x/")):
            read = govkit.target_context(tmp, {"prefix": pfx[:-1]}, "demo", {})["prefix"] + "/"
            check(f"target prefix: a host prefix of {pfx!r} lands a target's kits under {want!r}",
                  derive_target_prefix(pfx) == want == read, f"{derive_target_prefix(pfx)!r}, the engine {read!r}")

        # SHAPE 1 — a fresh, empty repository.
        # EXPECTED: the install COMPLETES and the receipt exists. This is the base case and every
        # other shape is measured as a departure from it.
        shapes += 1
        g = shape(tmp, "empty")
        p = run("apply", "--target", str(g), "--kits", "check-wiring")
        check("empty repo: the install completes", p.returncode == 0, p.stdout + p.stderr)
        check("empty repo: a receipt exists",
              (g / ".governance" / "install.json").is_file(), "")
        check("empty repo: the landed file is on disk, not merely recorded",
              (g / TARGET_PREFIX / "check-wiring.sh").is_file(), "")

        # SHAPE 2 — a repository with no Python of its own.
        # EXPECTED: the DEPLOYER runs on the deployer's interpreter regardless; the target having no
        # Python is irrelevant to landing. Stated because the opposite is the natural assumption.
        shapes += 1
        g = shape(tmp, "nopython", lang="none")
        p = run("apply", "--target", str(g), "--kits", "check-wiring")
        check("no-python repo: the deployer runs on ITS OWN interpreter and lands anyway",
              p.returncode == 0 and (g / TARGET_PREFIX / "check-wiring.sh").is_file(),
              p.stdout + p.stderr)

        # SHAPE 3 — a repository whose pre-commit hook REFUSES.
        # EXPECTED: the install COMPLETES and the receipt exists, because `apply` never commits and
        # therefore no hook fires during the install itself; and an ORDER carries the hook's own
        # output, so the operator meets the refusal here rather than when they try to land.
        shapes += 1
        g = shape(tmp, "hookblock", hook="#!/usr/bin/env bash" + NL + "echo NOPE >&2" + NL +
                  "exit 1" + NL)
        p = run("apply", "--target", str(g), "--kits", "check-wiring")
        check("blocking-hook repo: the install COMPLETES anyway — apply never commits",
              (g / ".governance" / "install.json").is_file(), p.stdout + p.stderr)
        ob = g / ".governance" / "outbox" / "hook-block.md"
        check("blocking-hook repo: an order carries the hook's OWN output",
              ob.is_file() and "NOPE" in ob.read_text(encoding="utf-8"),
              ob.read_text(encoding="utf-8") if ob.is_file() else "absent")
        check("blocking-hook repo: the probe records the state by NAME, not by an exit code",
              json.loads((g / ".governance" / "install.json").read_text(
                  encoding="utf-8")).get("hook_block", {}).get("state") == "block", "")
        # And the NEGATIVE half, which is what makes the three-valued probe worth having: with NO
        # hook the probe must record `no-hook`, NOT `pass` — measured, git's hook runner exits
        # non-zero for both, so an exit-code reading would collapse them.
        g2 = shape(tmp, "nohook")
        run("apply", "--target", str(g2), "--kits", "check-wiring")
        check("no-hook repo: recorded as no-hook, a state distinct from a refusing hook",
              json.loads((g2 / ".governance" / "install.json").read_text(
                  encoding="utf-8")).get("hook_block", {}).get("state") == "no-hook", "")

        # SHAPE 4 — a repository carrying a gate leg of its own that is ALREADY red.
        # EXPECTED with the default policy: the install COMPLETES, the pre-existing red leg is
        # REPORTED and does not fail it. With the policy flipped to refuse: apply exits non-zero
        # and leaves NO receipt, because the refusal happens at the baseline, before any write.
        shapes += 1
        runner = ("import json, subprocess" + NL +
                  f"legs = json.load(open('{TARGET_PREFIX}legs.json'))" + NL +
                  "for l in legs:" + NL +
                  "    c = subprocess.run(l['argv'], capture_output=True).returncode" + NL +
                  "    print(('GATE ok    ' if c == 0 else 'GATE FAIL  ') + l['name'])" + NL)
        decl = (NL + "[gate_runner]" + NL + 'kind = "manifest"' + NL +
                f'file = "{TARGET_PREFIX}legs.json"' + NL + 'grammar = "json-array"' + NL +
                'dedupe_key = "name"' + NL +
                f'command = ["%s", "{TARGET_PREFIX}runner.py"]' % sys.executable.replace(chr(92), "/") + NL +
                'run_all_env = { GATE_FULL = "1" }' + NL +
                'observed_ran = ["GATE ok    {name}"]' + NL +
                'observed_failed = ["GATE FAIL  {name}"]' + NL)

        for policy_val, label in (("proceed", "default"), ("refuse", "refuse")):
            g = tmp / ("prered-" + policy_val)
            (g / TARGET_PREFIX).mkdir(parents=True, exist_ok=True)
            (g / TARGET_PREFIX / "runner.py").write_text(runner, encoding="utf-8", newline=NL)
            (g / TARGET_PREFIX / "legs.json").write_text(
                json.dumps([{"name": "theirs", "argv": ["false"]}], indent=2) + NL,
                encoding="utf-8", newline=NL)
            (g / ".governance").mkdir(exist_ok=True)
            (g / ".governance" / "deploy.toml").write_text(
                DEPLOY + NL + "[policy]" + NL + 'on_baseline_red = "%s"' % policy_val + NL + decl,
                encoding="utf-8", newline=NL)
            git(g, "init", "-q", "-b", "main"); git(g, "config", "user.email", "t@e")
            git(g, "config", "user.name", "t"); git(g, "add", "-A"); git(g, "commit", "-qm", "b")
            p = run("apply", "--target", str(g), "--kits", "check-wiring")
            if policy_val == "proceed":
                check("pre-existing-red repo: the install completes and REPORTS the red leg",
                      (g / ".governance" / "install.json").is_file()
                      and "ALREADY red" in p.stdout, p.stdout + p.stderr)
                # TOOL-dUnstalledConvoy-26 AC9: SUBJECT REACHES THE TARGET. Graded here rather than
                # in the selftest because this is the shape that matters — a real `apply` into a
                # real target, read back off the target's own manifest. Without the field the leg
                # arrives as an ordinary bar leg and the adopter runs the kit's self-test on every
                # push, which is the whole defect the unit exists to remove.
                _emitted = json.loads(
                    (g / TARGET_PREFIX / "legs.json").read_text(encoding="utf-8"))
                _by = {l.get("name"): l for l in _emitted}
                _wiring = _by.get("check-wiring self-test")
                check("AC9: the emitted leg reached the target's manifest at all",
                      _wiring is not None, str(sorted(_by)))
                check("AC9: and it carries subject = 'kit', so the target HOLDS it by default",
                      (_wiring or {}).get("subject") == "kit", str(_wiring))
                # ITS CONTROL: the target's OWN leg is untouched. govkit owning a NAME is not govkit
                # owning the ROW, and a deployer that stamped a subject onto a leg the target wrote
                # would be deciding that repository's bar for it.
                check("AC9 control: the target's own pre-existing leg gains no subject",
                      "subject" not in (_by.get("theirs") or {"subject": "leaked"}),
                      str(_by.get("theirs")))
            else:
                check("pre-existing-red repo, policy=refuse: apply refuses NAMING the leg",
                      "theirs" in p.stderr, p.stdout + p.stderr)
                check("pre-existing-red repo, policy=refuse: and leaves NO receipt — the refusal "
                      "is at the baseline, before any write",
                      not (g / ".governance" / "install.json").exists(), "")

        # SHAPE 5 — a scratch target that has just installed, running the legs it was GIVEN.
        # EXPECTED: `apply` renders the charter region into the target's own AGENTS.md, and every
        # gate leg the selected entries declare then runs THERE and prints the verdict stated in
        # SCRATCH_EXPECT. Each arm asserts that message plus the absence of a Python traceback —
        # never an exit code — because a traceback and a stated Refusal share rc=1, and telling them
        # apart is the whole point of the shape.
        shapes += 1
        # RESOLVED, not `tmp / ...`. `tempfile` hands back an 8.3 short path on Windows
        # (`C:\Users\DAILY-~1\...`), and one probe in the renderer echoes back whatever spelling the
        # caller used — so `apply` and the leg saw two names for one directory and the arm reported
        # a DRIFT that was the FIXTURE's, not the product's. The product's own sensitivity to that
        # spelling is real and recorded; this shape is not the place it gets measured, because a
        # fixture-induced red teaches the reader to distrust the arm.
        g = tmp.resolve() / "scratch-install"
        g.mkdir(parents=True, exist_ok=True)
        (g / "README.md").write_text("t" + NL, encoding="utf-8", newline=NL)
        git(g, "init", "-q", "-b", "main"); git(g, "config", "user.email", "t@e")
        git(g, "config", "user.name", "t"); git(g, "add", "-A"); git(g, "commit", "-qm", "base")

        # The answers are DERIVED from the descriptor's own placeholder rows by render_deploy_tail,
        # which shapes 6 and 7 call too (PLAY-dOrderedCharter-80 S7).
        # The install is SCRATCH_KITS widened to its requirement closure, through apply's own predicate,
        # so a requirement a descriptor gains moves this install with it rather than a typed list.
        rep = govkit.Report()
        descs = govkit.read_descriptors(ROOT, govkit.load_toml(
            ROOT / PFX / KIT_NAMES["govkit"] / "registry.toml"), rep)
        install = list(SCRATCH_KITS)
        while gap := govkit.derive_unsatisfied_requires(install, descs, None):
            install += sorted({dep for _eid, dep in gap})
        (g / ".governance").mkdir(exist_ok=True)
        (g / ".governance" / "deploy.toml").write_text(
            'gov_source = "."' + NL + f'prefix = "{TARGET_PREFIX[:-1]}"' + NL + "drop_blocks = []" + NL
            + render_deploy_tail(install, {"playbook_path": "docs/PARALLEL.md", "preset": "standard"}),
            encoding="utf-8", newline=NL)
        git(g, "add", "-A"); git(g, "commit", "-qm", "governance")

        p = run("apply", "--target", str(g), "--kits", ",".join(install))
        deploy = govkit.load_toml(g / ".governance" / "deploy.toml")
        # Beside the engine since PLAY-dOrderedCharter-31 retired the seeded copy at `playbook_path`. The
        # destination is READ off the renderer's own descriptor, its `to` resolved in this target's
        # context as the settings-merge arm resolves its prefix, never a kit path typed here
        # (PLAY-dOrderedCharter-80 S1).
        _tn = "coding-governance-agents.template.md"
        _pr = descs["playbook-render"][0]
        _pctx = govkit.target_context(g, deploy, "playbook-render", _pr)
        _tpl = [govkit.resolve_tokens(r["to"], _pctx)[0] for r in _pr.get("files") or []
                if _tn in (r.get("include") or []) and r.get("to")]
        check("scratch install: the charter template lands beside the renderer's engine",
              len(_tpl) == 1 and (g / _tpl[0]).is_file(), f"{_tpl} · " + p.stdout + p.stderr)
        check("scratch install: apply RENDERS the region into the target's own charter",
              (g / "AGENTS.md").is_file()
              and "<!-- gov:playbook -->" in (g / "AGENTS.md").read_text(encoding="utf-8"),
              p.stdout + p.stderr)

        legs: list[tuple[str, list[str]]] = []
        for eid in SCRATCH_KITS:
            d, _dp = descs[eid]
            ctx = govkit.target_context(g, deploy, eid, d)
            for leg in d.get("gate_leg", []):
                argv, miss = [], []
                for a in leg.get("argv", []):
                    s, m = govkit.resolve_tokens(a, ctx)
                    argv.append(s); miss += m
                check("scratch install: leg '%s' argv resolves every token" % leg.get("name"),
                      not miss, "unresolved: %s" % miss)
                legs.append((leg.get("name"), argv))

        # BOTH DIRECTIONS, so this table cannot drift from the descriptors it grades.
        check("scratch install: the declared leg set and the stated expectations are the same set",
              {n for n, _a in legs} == set(SCRATCH_EXPECT),
              "declared=%s stated=%s" % (sorted(n for n, _a in legs), sorted(SCRATCH_EXPECT)))

        for name, argv in legs:
            want = SCRATCH_EXPECT.get(name)
            if want is None:
                continue
            # Through govkit's own shell resolver, for the reason its docstring records: this
            # harness is a WINDOWS python running a leg whose argv names a bare `bash`, and the
            # Windows loader answers that with the System32 WSL launcher. A real operator's
            # runner is already inside bash and never sees it, so the harness has to ask for
            # the same shell the runner would have used, or it grades a leg nobody will run.
            lp = subprocess.run(govkit.resolve_shell_argv(argv), cwd=str(g), capture_output=True,
                                encoding="utf-8", errors="replace")
            out = (lp.stdout or "") + (lp.stderr or "")
            if "owner opt-in absent" in out:
                # Under an agent a slow suite's opt-in block skips it: no verdict was printed, so none
                # is graded, and the line says so rather than reading as a pass (KICK-aKeptRoute-1 red fix).
                print("skipped — scratch install: leg '%s' · the owner's opt-in block skipped it, "
                      "so its stated verdict was not graded" % name)
                continue
            check("scratch install: leg '%s' prints its stated verdict where it was installed"
                  % name, want in out, out)
            check("scratch install: leg '%s' answers with a message, not a traceback" % name,
                  "Traceback (most recent call last)" not in out, out)

        # SHAPE 6 — TOOL-aRoutedQuill-5 AC3: a fresh repository taking the REGISTRY DEFAULT, which
        # declines memory-recall's opt-in hook. EXPECTED: every gate, card and check-wiring fragment
        # the install lands is `wired`, the declined hook's fragment is `not wired` naming its hook,
        # nothing lands UNWIRED and nothing is REFUSED; then the target's own check-wiring reads
        # `ok` for the spawn guard, scratch and card. Before the unit the default carried no
        # settings-merge, so every fragment landed UNWIRED — the state this shape reds on. Its deploy
        # file names the registry's default as its `kits`, since the renderer refuses a target
        # declaring none, and stubs every placeholder (PLAY-dOrderedCharter-80 S7).
        shapes += 1
        g = tmp.resolve() / "default-install"
        g.mkdir(parents=True, exist_ok=True)
        (g / ".governance").mkdir(exist_ok=True)
        (g / ".governance" / "deploy.toml").write_text(
            'gov_source = "local"' + NL + f'prefix = "{TARGET_PREFIX[:-1]}"' + NL
            + render_deploy_tail(govkit.default_kits(govkit.load_toml(
                ROOT / PFX / KIT_NAMES["govkit"] / "registry.toml")), INSTALL_ANSWERS),
            encoding="utf-8", newline=NL)
        (g / "README.md").write_text("t" + NL, encoding="utf-8", newline=NL)
        git(g, "init", "-q", "-b", "main"); git(g, "config", "user.email", "t@e")
        git(g, "config", "user.name", "t"); git(g, "config", "core.autocrlf", "false")
        git(g, "add", "-A"); git(g, "commit", "-qm", "base")
        p = run("apply", "--target", str(g))
        out = p.stdout + p.stderr
        hooks = [ln for ln in out.splitlines() if " — hooks: " in ln]
        check("default install: apply completes", p.returncode == 0, out)
        for frag in ("scratch-guard.fragment.json", "scratch-guard-subagent.fragment.json",
                     "orientation-card.fragment.json", "orientation-replay.fragment.json",
                     "check-wiring.fragment.json"):
            check(f"default install: {frag} is wired",
                  any(frag in ln and ln.endswith(" wired") for ln in hooks), NL.join(hooks))
        check("default install: the declined opt-in hook's fragment is `not wired`, naming the hook",
              any("recall-opened.fragment.json not wired" in ln and "recall-opened.js" in ln
                  for ln in hooks), NL.join(hooks))
        check("default install: no fragment lands UNWIRED and none is REFUSED",
              hooks and not any("landed UNWIRED" in ln or "REFUSED" in ln for ln in hooks),
              NL.join(hooks))
        # Through govkit's shell resolver: a bare `bash` from a Windows python is the WSL launcher.
        cw = subprocess.run(govkit.resolve_shell_argv(["bash", f"{TARGET_PREFIX}check-wiring.sh", "--check"]),
                            cwd=str(g), capture_output=True, encoding="utf-8", errors="replace",
                            stdin=subprocess.DEVNULL)
        for arm in ("spawn", "scratch", "card"):
            check(f"default install: check-wiring reads `ok` for {arm}",
                  any(ln.startswith("ok ") and ln.split()[1] == arm for ln in cw.stdout.splitlines()),
                  cw.stdout + cw.stderr)

        # SHAPE 7 — TOOL-aRoutedQuill-12 S7 (TOOL-aRoutedQuill-5 AC4): an install from an AGED gov copy
        # whose registry default lacks the entries that unit added, then `update --write` once gov ages
        # forward. EXPECTED: one `default-gained` line per entry, the receipt and the target's declared
        # `kits` list claiming each, and every fragment the default lands wired; then a deliberate unwire
        # of the write gate's fragment survives a second update and the target's check-wiring names it
        # UNWIRED. build_role_pair's recipe at full scale: the receipt is older than the registry, which
        # is the only order in which a default can be gained at all.
        shapes += 1
        gained_ids = ["agent-cap", "settings-merge", "check-wiring"]
        # TOOL-dBoundRoles-25: `roles` requires `agent-cap`, so a default without the write gate's entries
        # predates the roles kit as well; the aged vintage drops it too, and the update gains it beside them.
        aged_ids = gained_ids + ["roles"]
        ga = tmp.resolve() / "gov-aged"
        # --shared (TOOL-dQuietDisk-8 S2): the clone reads gov's objects through objects/info/alternates
        # rather than hardlinking the store, and its two commits below land in its own; `tmp` removes it.
        # S3: sparse, leaving out memory/builds/, which this shape's apply and update --write printed the
        # same output without; so it clones --no-checkout and checks out HEAD itself, autocrlf pinned.
        cl = git(tmp.resolve(), "-c", "core.autocrlf=false", "clone", "-q", "--local", "--shared", "--no-checkout",
                 str(ROOT), str(ga))
        for _argv in (("sparse-checkout", "set", "--no-cone", "/*", "!/memory/builds/"),
                      ("-c", "core.autocrlf=false", "checkout", "-q", "HEAD")):
            cl = cl if cl.returncode else git(ga, *_argv)
        reg = ga / PFX / KIT_NAMES["govkit"] / "registry.toml"
        reg_now = reg.read_bytes() if reg.is_file() else b""
        aged = reg_now.decode("utf-8")
        for _e in aged_ids:
            aged = aged.replace(f'  "{_e}",' + NL, "", 1)
        check("aged gov: the clone builds and its registry default loses the three entries",
              cl.returncode == 0 and reg_now and all(f'"{_e}",' not in aged for _e in aged_ids),
              cl.stderr)
        reg.write_bytes(aged.encode("utf-8"))
        git(ga, "config", "user.email", "t@e"); git(ga, "config", "user.name", "t")
        git(ga, "commit", "-qam", "the aged vintage: a default without the write gate's entries")
        aged_default = govkit.default_kits(govkit.load_toml(reg))
        tg = tmp.resolve() / "aged-install"
        (tg / ".governance").mkdir(parents=True, exist_ok=True)
        (tg / ".governance" / "deploy.toml").write_text(
            'gov_source = "local"' + NL + f'prefix = "{TARGET_PREFIX[:-1]}"' + NL
            + render_deploy_tail(aged_default, INSTALL_ANSWERS), encoding="utf-8", newline=NL)
        (tg / "README.md").write_text("t" + NL, encoding="utf-8", newline=NL)
        git(tg, "init", "-q", "-b", "main"); git(tg, "config", "user.email", "t@e")
        git(tg, "config", "user.name", "t"); git(tg, "config", "core.autocrlf", "false")
        git(tg, "add", "-A"); git(tg, "commit", "-qm", "base")
        p = run_in_gov(ga, "apply", "--target", str(tg))
        check("aged install: apply from the aged vintage completes", p.returncode == 0, p.stdout + p.stderr)
        set_backlog_moved(tg)   # on shards the update below would stop for its owner ahead of what this shape reads
        git(tg, "add", "-A"); git(tg, "commit", "-qm", "the aged install")
        reg.write_bytes(reg_now)
        git(ga, "commit", "-qam", "gov ages forward: the default gains the write gate's entries")
        p = run_in_gov(ga, "update", "--target", str(tg), "--write")
        out = p.stdout + p.stderr
        for _e in gained_ids:
            check(f"aged update: prints default-gained {_e}",
                  f"govkit update — default-gained {_e}: the registry's default set holds it" in out, out)
        rcpt = json.loads((tg / ".governance" / "install.json").read_text(encoding="utf-8"))
        check("aged update: the receipt claims every gained entry",
              all(_e in (rcpt.get("kits") or []) for _e in gained_ids), str(rcpt.get("kits")))
        check("aged update: the target's declared kits list gains every entry",
              all(_e in (govkit.load_toml(tg / ".governance" / "deploy.toml").get("kits") or [])
                  for _e in gained_ids),
              (tg / ".governance" / "deploy.toml").read_text(encoding="utf-8"))
        hooks = [ln for ln in out.splitlines() if " — hooks: " in ln]
        for frag in ("scratch-guard.fragment.json", "scratch-guard-subagent.fragment.json",
                     "orientation-card.fragment.json", "orientation-replay.fragment.json",
                     "check-wiring.fragment.json"):
            check(f"aged update: the gained {frag} is wired",
                  any(frag in ln and ln.endswith(" wired") for ln in hooks), NL.join(hooks) or out)
        rows = [str(f.get("path")) for f in rcpt.get("files") or []]
        sm = next((r for r in rows if r.endswith("settings-merge.py")), "")
        gate = next((r for r in rows if r.endswith("/scratch-guard.fragment.json")), "")
        git(tg, "add", "-A"); git(tg, "commit", "-qm", "the update")
        uw = subprocess.run([sys.executable, sm, "--fragment", gate, "--unwire"], cwd=str(tg),
                            capture_output=True, encoding="utf-8", errors="replace")
        check("aged update: the adopter unwires the write gate's fragment",
              bool(sm and gate) and uw.returncode == 0 and "unwired" in uw.stdout, uw.stdout + uw.stderr)
        git(tg, "add", "-A"); git(tg, "commit", "-qm", "the adopter unwires the gate")
        p = run_in_gov(ga, "update", "--target", str(tg), "--write")
        out = p.stdout + p.stderr
        chk = subprocess.run([sys.executable, sm, "--fragment", gate, "--check"], cwd=str(tg),
                             capture_output=True, encoding="utf-8", errors="replace")
        check("aged update: a second update leaves the deliberate unwire alone",
              not any("scratch-guard.fragment.json" in ln and ln.endswith(" wired")
                      for ln in out.splitlines() if " — hooks: " in ln) and chk.returncode == 1,
              out + chk.stdout + chk.stderr)
        cw = subprocess.run(govkit.resolve_shell_argv(["bash", f"{TARGET_PREFIX}check-wiring.sh", "--check"]),
                            cwd=str(tg), capture_output=True, encoding="utf-8", errors="replace",
                            stdin=subprocess.DEVNULL)
        check("aged update: the target's check-wiring names the unwired gate UNWIRED",
              any(ln.startswith("UNWIRED  scratch") for ln in cw.stdout.splitlines()),
              cw.stdout + cw.stderr)

        print(f"govkit-matrix: {shapes} repo shape(s) exercised")
        if shapes == 0:
            print("govkit-matrix: NO shape ran — a matrix over nothing is not a matrix")
            return 1
    return print_verdict()


if __name__ == "__main__":
    raise SystemExit(main())

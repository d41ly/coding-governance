#!/usr/bin/env python3
"""review_pin.py — the stand-in for `review.pin`: the `preset`, `optIn`, `twin` and `unclassed` arguments of one review call.

  python <kit>/review_pin.py --subject <path> [--subject <path> ...]
                             [--opt-in none|'<json>'] [--design-record-preset unit-spec|design-audit|whole-design]
                             [--design-audit-runs 1|2|3] [--design-audit-seed reverted-escapes|synthetic|none]
                             [--twin never|design-records|design-and-landing|always]
                             [--unclassed refuse|reason|owner-rules]
  python <kit>/review_pin.py --landing <sha>
  # stdout: {"preset": "<literal>"} or {"preset": "<literal>", "optIn": {"<opt-in>": "<default>"}},
  #         plus "twin": "<value>" when --twin is given and "unclassed": "<value>" when --unclassed is;
  #         under whole-design ONE LINE PER RUN, each carrying
  #         "walk": {"runs": <runs>, "run": <1..runs>, "seed": "<seed>"}
  #         under --landing: {"kind": "diff-review", "base": "<sha>",
  #         "base-source": "recorded|prior-derived", "head": "<sha>", "reviewDir": "<dir>", "lenses": "<which>"}

It prints the arguments of ONE `tier2-review.js` spec-audit call and runs nothing. A subject is a SPEC
subject when the harness's own `SPEC_SUBJECT_PATH` matches its path, read from the `tier2-review.js`
beside this module so the predicate has one spelling; every other subject is a design record. A set
holding any spec subject maps to `unit-spec`; a set of design records alone maps to
`--design-record-preset`, whose default is `DESIGN_RECORD_PRESET`. `--opt-in` is `review.opt-in`:
`none`, the default, or a JSON object keyed by literal name whose values are `optIn` maps; `optIn` is
the entry for the chosen preset, omitted when there is none. `--twin` is `review.twin` (TOOL-dFairHearing-11),
passed through as the harness's `twin` argument and omitted when not given; its shape is the four values.
`--unclassed` is `review.unclassed` (TOOL-dFairHearing-8), passed through the same way as the harness's
`unclassed` argument; its shape is the three values.
`--design-audit-runs` and `--design-audit-seed` are `review.design-audit.runs` and `review.design-audit.seed`
(TOOL-dFairHearing-23), checked for shape only, defaults 2 and `reverted-escapes`. When the printed preset
is `whole-design` it prints one line per run, run 1 to `runs`, each with its `walk` of `runs`, `run` and
`seed`; the caller adds the design's items, scenarios and key hash. Under any other preset no line
carries `walk`. A `--subject` carrying a backslash is refused first, as the harness's `specsRule` refuses
it, so a backslashed spec path is never classed a design record.

`--landing` pins the review of one landing instead (DEPL-dShippedRelease-14), a diff review of the repository
it runs in: `read_landing_pin` gives the range, from the tip of the default branch before the landing, and where the
report goes, beside the run record the landing's newest close wrote. `read_landing_prior` reads that tip through
the loop kit's `deploy_items.py outcome`, and `base-source` says where it is from: `recorded` by the lander on this node
(DEPL-dShippedRelease-51), or `prior-derived` from the graph where this node holds no record (DEPL-dShippedRelease-52),
which is the landing's own prior tip or an older one, never a commit of the landing. The commit's own parent is no base: a
close commits its records on the prepared merge, so the range from that parent is the close's records alone. A landing the
graph answers no tip for is refused. A diff review
takes no `preset`, so its lenses are the diff kind's defaults until a row of `lenses.toml` names `landing`, and `lenses`
says which it is.

A refusal of `--landing` that says something of the landing opens on a class after the flag, one word and ` · `: `linear-history` where the
history holds no prepared merge to tell the tip before it by, `unlanded`, `no-tip` and `no-range` where the tip its record names is no commit
here or is that commit itself, `run-records` where its range writes no one run record, and `no-loop-kit`. The loop kit reads that word
(DEPL-dShippedRelease-125 S30). A refusal with none is a read that did not answer, and says nothing of the landing. In a
shallow clone the three that are read from the history, `linear-history`, `no-tip` and `run-records`, are refused with none: what the
clone lacks may say otherwise, and on a class a landing is let by with no range (DEPL-dShippedRelease-131).

Exit 0 = printed · 2 = refused, one stderr line naming the flag, the backslash or `SPEC_SUBJECT_PATH`.

WHAT IT DOES NOT CHECK: whether an `optIn` key is a shipped opt-in lens of the preset, or its value a
default of it. That membership is the harness's argument boundary, checked once there. And whether the commit
of `--landing` landed, where this node holds an outcome record of it: the base is the tip that record names, whatever class
it holds.
"""
import argparse
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True   # `read_landing_prior` imports a module beside this file

PRESETS = ("unit-spec", "design-audit", "whole-design")
RUNS = (1, 2, 3)  # review.design-audit.runs, the harness's walk.runs, by shape only
SEEDS = ("reverted-escapes", "synthetic", "none")  # review.design-audit.seed, the harness's WALK_SEEDS, by shape only
TWINS = ("never", "design-records", "design-and-landing", "always")  # the harness's TWINS, by shape only
UNCLASSED = ("refuse", "reason", "owner-rules")  # the harness's UNCLASSED, by shape only
DESIGN_RECORD_PRESET = "unit-spec"  # the replay's verdict edits this one value (shared interface S9)
LANDING_LENS, DEPLOY_LENSES, NO_DEPLOY_LENS = "landing", "Deploy", "diff defaults · no Deploy lens"
RECORDED, DERIVED = "recorded", "prior-derived"  # `base-source`: the lander's record, or the loop kit's reading of the graph
OUTCOME_BOUND_S = 300  # one read of an outcome record, which asks the remote where this node holds none
SPEC_LINE = re.compile(r"^const SPEC_SUBJECT_PATH = /(.+)/\s*$")


class Refused(Exception):
    pass


def read_spec_subject_path(harness):
    """The harness's compiled `SPEC_SUBJECT_PATH`, or Refused naming it."""
    try:
        with open(harness, "rb") as fh:
            lines = fh.read().decode("utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as e:
        raise Refused("SPEC_SUBJECT_PATH: %s could not be read: %s" % (harness, e))
    for line in lines:
        m = SPEC_LINE.match(line)
        if m:
            try:
                return re.compile(m.group(1))
            except re.error as e:
                raise Refused("SPEC_SUBJECT_PATH: the line in %s is no regex this module reads: %s" % (harness, e))
    raise Refused("SPEC_SUBJECT_PATH: %s carries no `const SPEC_SUBJECT_PATH = /.../` line, so no subject "
                  "can be classed; refusing rather than guessing" % harness)


def parse_opt_in(text):
    """`None` for `none`, else the JSON object of JSON objects of strings; Refused naming `--opt-in`."""
    if text == "none":
        return None
    try:
        v = json.loads(text)
    except ValueError as e:
        raise Refused("--opt-in: %r is neither none nor JSON: %s" % (text, e))
    if not isinstance(v, dict) or not all(
            isinstance(m, dict) and all(isinstance(x, str) for x in m.values()) for m in v.values()):
        raise Refused("--opt-in: %s is not a JSON object keyed by literal name whose values are objects of "
                      "strings" % json.dumps(v))
    return v


def derive_pin(subjects, spec_path, opt_in, design_preset):
    """The one call's arguments: `preset`, then `optIn` when `opt_in` has an entry for it."""
    preset = design_preset if not any(spec_path.search(s) for s in subjects) else "unit-spec"
    out = {"preset": preset}
    if opt_in is not None and preset in opt_in:
        out["optIn"] = opt_in[preset]
    return out


def read_git(root, *args):
    """The output of one git read in `root`, stripped; Refused naming the read git did not answer."""
    p = subprocess.run(["git", *args], cwd=root, stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace")
    if p.returncode != 0:
        raise Refused("--landing: git %s did not answer: %s" % (args[0], (p.stderr.strip().splitlines() or ["no reason"])[0]))
    return p.stdout.strip()


def derive_history_refusal(root, cls, why):
    """The Refused of a landing whose history in the repository at `root` says `why`, opened on the class `cls`; where that clone is
    shallow, one with no class that says so, since `why` is then a word on what the clone holds and not on the landing."""
    if read_git(root, "rev-parse", "--is-shallow-repository") == "true":
        return Refused("--landing: this clone is shallow, so what it lacks may say otherwise: git fetch --unshallow · %s" % why)
    return Refused("--landing: %s · %s" % (cls, why))


def read_landing_lenses(catalogue):
    """What reviews a landing by the lens rows of `catalogue`: `Deploy` once one names `LANDING_LENS` among its presets, the
    diff kind's defaults until then."""
    import tomllib
    try:
        with open(catalogue, "rb") as fh:
            rows = tomllib.load(fh).get("lens", [])
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise Refused("--landing: %s could not be read: %s" % (catalogue, e))
    return DEPLOY_LENSES if any(LANDING_LENS in r.get("presets", ()) for r in rows) else NO_DEPLOY_LENS


def read_landing_prior(sha, root):
    """`(tip, source)`: the tip of the default branch before the landing of the full `sha`, a commit the repository at `root`
    holds, and whether it is `RECORDED` or `DERIVED`, both as the loop kit's `deploy_items.py outcome` prints them. Refused
    where that kit does not resolve or answer, where the commit is no landing or its tip does not derive, with why, and where
    the tip names no commit here or is the commit itself (DEPL-dShippedRelease-106 S53)."""
    from replay_scorer import resolve_kit_dir
    anchor = "deploy_items.py"
    try:
        script = resolve_kit_dir("loop", anchor, os.path.dirname(os.path.abspath(__file__))) / anchor
        p = subprocess.run([sys.executable, str(script), "outcome", sha], cwd=root, stdin=subprocess.DEVNULL,
                           capture_output=True, encoding="utf-8", errors="replace", timeout=OUTCOME_BOUND_S)
    except LookupError as e:
        raise Refused("--landing: no-loop-kit · %s" % e)
    except subprocess.TimeoutExpired:
        raise Refused("--landing: %s outcome did not answer within %d s" % (anchor, OUTCOME_BOUND_S))
    said = dict(ln.split(": ", 1) for ln in p.stdout.splitlines() if ": " in ln)
    source = RECORDED if said.get("from") == "record" else said.get("prior-source", "")
    if said.get("from") == "remote" and source != DERIVED:
        why = "this node holds no outcome record of %s, and the tip before it is not derived: %s" % (
            sha[:8], source or "it is " + said.get("class", "of no class"))
        raise derive_history_refusal(root, "linear-history" if source else "unlanded", why)
    if p.returncode != 0 or source not in (RECORDED, DERIVED):
        raise Refused("--landing: %s outcome exited %d: %s" % (
            anchor, p.returncode, ((p.stdout + p.stderr).strip().splitlines() or ["no reason"])[-1]))
    tip = said.get("landing_prior_tip", "-")
    try:
        base = read_git(root, "rev-parse", "--verify", "--end-of-options", tip + "^{commit}")
    except Refused:
        raise derive_history_refusal(
            root, "no-tip", "the outcome record of %s names the tip before it as %s, which is no commit here" % (sha[:8], tip))
    if base == sha:   # a landing run again over a commit the default branch held already
        raise Refused("--landing: no-range · the outcome record of %s names that commit itself as the tip before it, so there is no range to review" % sha[:8])
    return base, source


def read_landing_pin(sha, root):
    """The arguments of one diff review of the landing of `sha` in the repository at `root`, and which lenses read it."""
    head = read_git(root, "rev-parse", "--verify", "--end-of-options", sha + "^{commit}")
    base, source = read_landing_prior(head, root)
    closed = set(read_git(root, "log", "-1", "--format=", "--name-only", "%s..%s" % (base, head), "--",
                          ":(top,glob)**/builds/*/RUN.md").splitlines())
    if len(closed) != 1:
        raise derive_history_refusal(root, "run-records", "the newest commit of %s..%s on a run record writes %d of them, so whose "
                                     "review this is stays unsaid" % (base[:8], head[:8], len(closed)))
    return {"kind": "diff-review", "base": base, "base-source": source, "head": head,
            "reviewDir": os.path.dirname(closed.pop()) + "/reviews",
            "lenses": read_landing_lenses(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lenses.toml"))}


def main(argv):
    p = argparse.ArgumentParser(prog="review_pin.py", description="the preset and optIn of one review call")
    what = p.add_mutually_exclusive_group(required=True)
    what.add_argument("--subject", action="append", help="a pinned subject's path; repeat per subject")
    what.add_argument("--landing", metavar="SHA", help="a landed commit: the arguments of its diff review, no other flag read")
    p.add_argument("--opt-in", default="none", help="none, or the review.opt-in JSON object")
    p.add_argument("--design-record-preset", choices=PRESETS, default=DESIGN_RECORD_PRESET)
    p.add_argument("--twin", choices=TWINS, help="the review.twin value, passed through as the `twin` argument")
    p.add_argument("--unclassed", choices=UNCLASSED,
                   help="the review.unclassed value, passed through as the `unclassed` argument")
    p.add_argument("--design-audit-runs", type=int, choices=RUNS, default=2,
                   help="the review.design-audit.runs value: a whole-design walk prints one line per run")
    p.add_argument("--design-audit-seed", choices=SEEDS, default="reverted-escapes",
                   help="the review.design-audit.seed value, each whole-design line's walk.seed")
    a = p.parse_args(argv[1:])
    try:
        if a.landing is not None:
            sys.stdout.buffer.write((json.dumps(read_landing_pin(a.landing, "."), ensure_ascii=False) + "\n").encode("utf-8"))
            return 0
        bad = next((s for s in a.subject if "\\" in s), None)
        if bad is not None:
            raise Refused("--subject %r carries a backslash, which the harness's specsRule refuses; "
                          "spell the path with forward slashes" % bad)
        opt_in = parse_opt_in(a.opt_in)
        spec_path = read_spec_subject_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tier2-review.js"))
    except Refused as e:
        sys.stderr.write("review_pin: REFUSED, %s\n" % e)
        return 2
    out = derive_pin(a.subject, spec_path, opt_in, a.design_record_preset)
    if a.twin is not None:
        out["twin"] = a.twin
    if a.unclassed is not None:
        out["unclassed"] = a.unclassed
    lines = [out] if out["preset"] != "whole-design" else [
        dict(out, walk={"runs": a.design_audit_runs, "run": r, "seed": a.design_audit_seed})
        for r in range(1, a.design_audit_runs + 1)]
    sys.stdout.buffer.write("".join(json.dumps(x) + "\n" for x in lines).encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

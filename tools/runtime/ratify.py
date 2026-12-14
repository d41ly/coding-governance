#!/usr/bin/env python3
"""ratify.py — Plan's ratification witness and a request's disposition, read from the intake record, with RC-9's
fallback drained per harness (TOOL-dWellOiledMachine-5).

    python ratify.py check --build <slug> --request <key>
                                        the witness line: `intake · <origin>` or an accepted `fallback · …`, exit 0;
                                        a refused `fallback refused · …` or `none`, exit 1
    python ratify.py disposition --build <slug> --request <key>
                                        the `disposition`, `build`, `playbook` and `reason` lines, exit 0;
                                        `disposition — <slug> · none`, exit 1
    python ratify.py fixture [--case <name>] [--plant <break>]
                                        the cases over scratch repositories

Every verb runs in the repository at the current directory; exit 2 is a usage error or a history git cannot read,
never an acceptance.

THE WITNESS, `check_ratification_witness`, in this order. `intake · <origin>` where the intake kind's
`check_intake_ratifies` admits a receipt of the request's intake record. Else the owner's disposition record that
releases the build's gate at `item.plan.exit`, named by the loop kit's `loop_lib.py disposition --hold
item.plan.exit --build <slug>`, run as a bounded subprocess (TOOL-dDeclaredLoop-56 S47), and C the first-parent
commit that adds the path it prints: `fallback · <A> undrained` where adapter A has no drain, `fallback · before
drain <D8>` where C does not descend from A's drain D, and `fallback refused · <A> drained at <D8>` where it does.
A verb that exits non-zero or prints no path finds no C, so the line is `none`: no record is parsed here
(TOOL-dDeclaredLoop-122 asks for the verb to print the record's path).

THE ADAPTER, `derive_witness_adapter`: `runtime.owner-harness` at C, read by the policy kit's `policy.py get --rev`
as a bounded subprocess, since a kit imports no sibling kit. A key that does not read refuses the fallback,
`fallback refused · runtime.owner-harness unreadable at <C8>`. Its default `auto` names no one adapter, so C is
judged against every registered adapter's drain: refused where any drain precedes it.

THE DRAIN, `derive_drain_commit`, derived and never typed: the oldest first-parent commit of the default branch, as
the remote ladder names it, else HEAD, at which this file exists and the adapter's `harnesses/<adapter>.toml` holds a
`prompt-submit` row whose value is `yes`. None where no commit does, which is every adapter whose table lacks the
event: such a harness keeps the fallback for good.

THE DISPOSITION, `read_build_disposition`: the newest passed placement block of the request's intake record, else the
build's claim commit as the loop kit's `claim.py read` prints it, where its `content-key` is the request's. The loop
kit's `placement.py record` reads its lines through the `disposition` verb.

THE HAND-OVER. While the loop definition carries the `[[stand-in]]` row `item.plan.exit` owned by dRankedPlan, the
loop kit's `breakpoints.py` reads `check` at the plan gate. dRankedPlan, landing second, arms `item.plan.exit` by
reading `check_ratification_witness` itself and deleting that row; landing first, its exit item calls the same
reader.

WHAT IT DOES NOT CHECK: that the disposition record's writer is the owner, the verb's own question; a witness on a
branch not yet merged, which reads as after a drain that is its ancestor; and the intake record of another node,
the record being node-local, where the claim commit carries the disposition instead.
"""
from __future__ import annotations

import contextlib
import io
import os
import pathlib
import re
import subprocess
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts  # noqa: E402  the remote ladder, under the remote_ladder_py parity row
import harness  # noqa: E402
import launch  # noqa: E402
from intake import KEY_RE, check_intake_ratifies, read_intake  # noqa: E402

SAY = "ratify"
SELF = pathlib.Path(__file__).name
PLAN_EXIT = "item.plan.exit"
AUTO = "auto"
#: A build slug and an adapter name, held before either reaches a path or an argv.
SLUG_RE = re.compile(r"[A-Za-z0-9_-]+")
ADAPTER_RE = re.compile(r"[a-z0-9][a-z0-9-]*")
#: The four lines a disposition carries, in the order `disposition` prints them.
DISPOSITION_KEYS = ("disposition", "build", "playbook", "reason")
NO_VALUE = "none"
#: The bounds on one git read, one policy read and one loop kit verb.
GIT_TIMEOUT_S = 60
POLICY_TIMEOUT_S = 60
VERB_TIMEOUT_S = 120


class HistoryUnread(ValueError):
    """A git read the drain rule needs did not answer: exit 2, never an acceptance."""


def read_git(repo, *args):
    """`(exit, stdout stripped)` of `git <args>` in `repo`; on a non-zero exit the stderr's tail instead."""
    try:
        p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, encoding="utf-8", errors="replace",
                           timeout=GIT_TIMEOUT_S, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return 124, f"git {args[0]} gave no answer within {GIT_TIMEOUT_S} s"
    return p.returncode, (p.stdout.strip() if p.returncode == 0 else p.stderr.strip()[-300:])


def derive_kit_rel(repo) -> str:
    """This kit's directory relative to `repo`'s top where the kit sits inside it; else the tool root's and the kit's
    own directory names, the layout a scratch repository mirrors."""
    rc, top = read_git(repo, "rev-parse", "--show-toplevel")
    if rc == 0:
        with contextlib.suppress(ValueError, OSError):
            return HERE.relative_to(pathlib.Path(top).resolve()).as_posix()
    return f"{HERE.parent.name}/{HERE.name}"


def derive_default_tip(repo) -> str:
    """The default branch's ref as the remote ladder names it, else HEAD where no remote names one."""
    remote, branch, _observed, refusal = facts.resolve_remote(repo)
    if refusal:
        raise HistoryUnread(refusal)
    ref = f"refs/remotes/{remote}/{branch}"
    if remote and branch and read_git(repo, "rev-parse", "--verify", "-q", ref)[0] == 0:
        return ref
    return "HEAD"


def check_prompt_submit(text) -> bool:
    """True where the adapter table `text` holds a `prompt-submit` row whose value is `yes`."""
    try:
        rows = tomllib.loads(text).get("capability") or []
    except tomllib.TOMLDecodeError:
        return False
    return any(isinstance(r, dict) and r.get("name") == "prompt-submit" and r.get("value") == "yes" for r in rows)


def derive_drain_commit(repo, adapter):
    """S1: the oldest first-parent commit of the default branch at which this file exists and `adapter`'s table
    reads `prompt-submit` `yes`, or None. HistoryUnread where git cannot list the history."""
    if not ADAPTER_RE.fullmatch(adapter or ""):
        raise ValueError(f"adapter {adapter!r} is not one name segment")
    tip, rel = derive_default_tip(repo), derive_kit_rel(repo)
    me, table = f"{rel}/{SELF}", f"{rel}/harnesses/{adapter}.toml"
    rc, out = read_git(repo, "rev-list", "--first-parent", "--reverse", tip, "--", me, table)
    if rc != 0:
        raise HistoryUnread(f"git rev-list {tip} did not answer: {out}")
    for commit in out.split():
        if read_git(repo, "cat-file", "-e", f"{commit}:{me}")[0] != 0:
            continue
        rc, text = read_git(repo, "show", f"{commit}:{table}")
        if rc == 0 and check_prompt_submit(text):
            return commit
    return None


def derive_witness_adapter(repo, rev):
    """S2: `runtime.owner-harness` at `rev`, through the policy kit's `get --rev`, or None where it does not read."""
    try:
        policy = launch.resolve_kit_dir("policy", "policy.py", HERE) / "policy.py"
        p = subprocess.run([sys.executable, str(policy), "get", "runtime.owner-harness", "--rev", rev], cwd=str(repo),
                           stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace",
                           timeout=POLICY_TIMEOUT_S)
    except (LookupError, OSError, subprocess.TimeoutExpired):
        return None
    value = p.stdout.strip()
    return value if p.returncode == 0 and ADAPTER_RE.fullmatch(value) else None


def check_is_ancestor(repo, older, newer) -> bool:
    """True where `older` is `newer` or one of its ancestors; HistoryUnread where git cannot say."""
    rc, out = read_git(repo, "merge-base", "--is-ancestor", older, newer)
    if rc not in (0, 1):
        raise HistoryUnread(f"git merge-base --is-ancestor {older[:8]} {newer[:8]} did not answer: {out}")
    return rc == 0


def read_disposition_path(repo, build):
    """The path the loop kit's `loop_lib.py disposition --hold item.plan.exit --build <build>` prints, or None
    where it exits non-zero or prints none, its reason on stderr (F3; TOOL-dDeclaredLoop-122)."""
    try:
        verb = launch.resolve_kit_dir("loop", "loop_lib.py", HERE) / "loop_lib.py"
        p = subprocess.run([sys.executable, str(verb), "disposition", "--hold", PLAN_EXIT, "--build", build],
                           cwd=str(repo), stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8",
                           errors="replace", timeout=VERB_TIMEOUT_S)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"{SAY} — no disposition record read · {type(exc).__name__}: {exc}", file=sys.stderr)
        return None
    lines = [ln.strip() for ln in p.stdout.replace("\r", "").splitlines() if ln.strip()]
    if p.returncode != 0 or not lines:
        said = (p.stderr.strip().splitlines() or lines or ["no output"])[0][:200]
        print(f"{SAY} — no disposition record read · loop_lib.py disposition exited {p.returncode}: {said}",
              file=sys.stderr)
        return None
    return lines[-1]


def read_witness_commit(repo, path):
    """C: the first-parent commit that adds `path`, or None."""
    rc, out = read_git(repo, "log", "--first-parent", "--diff-filter=A", "-1", "--format=%H", "--", path)
    return out if rc == 0 and re.fullmatch(r"[0-9a-f]{40}", out) else None


def check_fallback_witness(repo, commit):
    """S3's fallback branch over the disposition committed at `commit`: `(exit, line)`."""
    adapter = derive_witness_adapter(repo, commit)
    if adapter is None:
        return 1, f"fallback refused · runtime.owner-harness unreadable at {commit[:8]}"
    names = list(harness.read_adapter_rows()) if adapter == AUTO else [adapter]
    drains = [d for d in (derive_drain_commit(repo, n) for n in names) if d]
    if not drains:
        return 0, f"fallback · {adapter} undrained"
    for drain in drains:
        if check_is_ancestor(repo, drain, commit):
            return 1, f"fallback refused · {adapter} drained at {drain[:8]}"
    return 0, f"fallback · before drain {drains[0][:8]}"


def check_ratification_witness(repo, build, key):
    """S3: `(exit, line)` of the witness that ratifies `build`'s request `key` at Plan's exit."""
    held = read_intake(key, repo)
    for receipt in held[1] if held else []:
        if check_intake_ratifies(receipt, repo) is None:
            return 0, f"intake · {receipt.get('origin')}"
    path = read_disposition_path(repo, build)
    commit = read_witness_commit(repo, path) if path else None
    if commit is None:
        return 1, NO_VALUE
    return check_fallback_witness(repo, commit)


def read_claim_body(repo, build) -> dict:
    """`{key: value}` of `build`'s claim commit as the loop kit's `claim.py read --slug` prints it; {} where none reads."""
    try:
        verb = launch.resolve_kit_dir("loop", "claim.py", HERE) / "claim.py"
        p = subprocess.run([sys.executable, str(verb), "read", "--slug", build], cwd=str(repo),
                           stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace",
                           timeout=VERB_TIMEOUT_S)
    except (LookupError, OSError, subprocess.TimeoutExpired):
        return {}
    if p.returncode != 0:
        return {}
    return dict(ln.split(": ", 1) for ln in p.stdout.replace("\r", "").splitlines() if ": " in ln)


def read_build_disposition(repo, build, key):
    """S5: `{disposition, build, playbook, reason}` of request `key`: the newest passed placement of its intake
    record, else `build`'s claim commit where its `content-key` is `key`; None where neither holds one."""
    held = read_intake(key, repo)
    for block in reversed(held[2] if held else []):
        if block.get("check") == "pass" or block.get("check", "").startswith("recorded"):
            return {k: block.get(k, NO_VALUE) for k in DISPOSITION_KEYS}
    body = read_claim_body(repo, build)
    if body.get("content-key") == key and body.get("disposition"):
        return {"disposition": body["disposition"], "build": build, "playbook": body.get("playbook", NO_VALUE),
                "reason": body.get("reason", NO_VALUE)}
    return None


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):   # the fixture runs a verb under a captured stream
            stream.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["fixture"]:
        opts = dict(zip(argv[1::2], argv[2::2]))
        if len(argv) % 2 and set(opts) <= {"--case", "--plant"} and opts.get("--case") in (None, *CASE_RUNS) \
                and opts.get("--plant") in (None, *PLANTS):
            return run_fixture(opts.get("--case"), opts.get("--plant"))
    opts = dict(zip(argv[1::2], argv[2::2]))
    if argv[:1] in (["check"], ["disposition"]) and len(argv) == 5 and set(opts) == {"--build", "--request"}:
        build, key = opts["--build"], opts["--request"]
        if not SLUG_RE.fullmatch(build) or not KEY_RE.fullmatch(key):
            print(f"{SAY} — refused · --build is [A-Za-z0-9_-]+ and --request twelve hex digits", file=sys.stderr)
            return 2
        repo = os.getcwd()
        try:
            if argv[0] == "check":
                rc, line = check_ratification_witness(repo, build, key)
                print(line)
                return rc
            found = read_build_disposition(repo, build, key)
        except (HistoryUnread, ValueError, OSError) as exc:
            print(f"{SAY} — refused · {exc}", file=sys.stderr)
            return 2
        if found is None:
            print(f"disposition — {build} · none")
            return 1
        for k in DISPOSITION_KEYS:
            print(f"{k}: {found[k]}")
        return 0
    print(__doc__.split("\n\n")[1], file=sys.stderr)
    return 2


# ------------------------------------------------------------------------------------------ the fixture
FX_IDENT = ("-c", "user.name=fx", "-c", "user.email=fx@ratify.invalid")
FX_KEY = "0a1b2c3d4e5f"


def write_fixture_commit(fx, files, message):
    """Each `{repo path: text}` of `files` written into the scratch repository and committed -> the commit's sha."""
    for rel, text in files.items():
        path = fx.top / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
    fx.run_git("add", "-A")
    fx.run_git(*FX_IDENT, "commit", "-q", "--allow-empty", "-m", message)
    return fx.run_git("rev-parse", "HEAD")


def render_fixture_table(prompt_submit):
    """An adapter table, its `prompt-submit` row reading `prompt_submit`, or no row where None."""
    row = f'\n[[capability]]\nname = "prompt-submit"\nvalue = "{prompt_submit}"\n' if prompt_submit else ""
    return "[install]\n" + row


def render_fixture_base(fx, adapter, builds):
    """The base commit's files: the policy naming `adapter` and each build's README."""
    files = {".governance/policy.toml": f'[runtime]\nowner-harness = "{adapter}"\n'}
    for b in builds:
        files[f"memory/builds/{b}/README.md"] = f"---\nslug: {b}\nopened: 2026-12-14\nids:\n---\n\n# {b}\n"
    return files


def write_fixture_disposition(fx, build):
    """The owner's disposition record of `item.plan.exit`, written through the memory-tree kit's record door and
    committed -> its commit, the C the fallback branch reads."""
    kit = launch.resolve_kit_dir("memory-tree", "build_records.py", HERE)
    if str(kit) not in sys.path:
        sys.path.insert(0, str(kit))
    from build_records import write_disposition  # noqa: E402  the record door, imported where a fixture writes one
    write_disposition(fx.top, build, f"TOOL-{build}-1", PLAN_EXIT, "ratified", "terminal")
    return write_fixture_commit(fx, {}, f"records({build}): the owner's plan-gate disposition")


def write_fixture_claim(fx, build, key, disposition="new", reason="the owner asked for it"):
    """`build`'s claim commit at this node's cache ref, its `content-key` `key`."""
    body = (f"gov-claim claims/{build}\n\nclaimant-key: a:s1\nsession: s1\ncontent-key: {key}\n"
            f"disposition: {disposition}\nreason: {reason}\nscenarios: none\nfacts: none\n")
    tip = fx.run_git(*FX_IDENT, "commit-tree", fx.run_git("mktree", stdin=""), "-F", "-", stdin=body)
    fx.run_git("update-ref", f"refs/gov/remote/claims/{build}", tip)


def run_fixture_verb(fx, *argv):
    """`ratify.py <argv>` in this process, from the scratch repository -> (exit, stdout)."""
    out, err, cwd = io.StringIO(), io.StringIO(), os.getcwd()
    os.chdir(fx.top)
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = main(list(argv))
    finally:
        os.chdir(cwd)
    fx.err = err.getvalue()
    return rc, out.getvalue()


def read_plan_gate(fx, build):
    """The plan gate's line of the loop kit's `breakpoints.py list --build <build>`, run in the scratch repository."""
    script = launch.resolve_kit_dir("loop", "breakpoints.py", HERE) / "breakpoints.py"
    p = subprocess.run([sys.executable, str(script), "list", "--build", build], cwd=str(fx.top),
                       stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace", timeout=600,
                       env={k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_"))})
    lines = p.stdout.replace("\r", "").splitlines()
    gate = next((ln for ln in lines if ln.startswith(f"breakpoint: owner gate · at {PLAN_EXIT} · ")), "")
    return gate, (p.returncode, lines, p.stderr[-300:])


def check_disposition_verb():
    """True where the loop kit's `disposition` verb answers a call, rather than its usage line: until it lands a
    fallback's own command is owed to TOOL-dDeclaredLoop-122, never passed."""
    verb = launch.resolve_kit_dir("loop", "loop_lib.py", HERE) / "loop_lib.py"
    p = subprocess.run([sys.executable, str(verb), "disposition", "--hold", PLAN_EXIT, "--build", "tNone"],
                       stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace",
                       timeout=VERB_TIMEOUT_S)
    return not (p.returncode == 2 and "usage: python loop_lib.py" in p.stderr + p.stdout)


def check_owed(ok, verb_landed):
    """A fallback command's result: itself once the verb lands, else None, owed."""
    return ok if verb_landed or ok else None


def build_fixture():
    import intake  # noqa: E402  the intake kind's scratch repository and its git
    return intake.Fixture(None)


def run_case_codex(plant):
    """AC1: claude-code drained, the build's policy naming codex, whose table has no `prompt-submit` row, and the
    owner's disposition committed after the drain: `fallback · codex undrained`, the gate released."""
    fx = build_fixture()
    try:
        kit = derive_kit_rel(fx.top)
        base = render_fixture_base(fx, "codex", ["tCodex"])
        base.update({f"{kit}/harnesses/claude-code.toml": render_fixture_table("unmeasured"),
                     f"{kit}/harnesses/codex.toml": render_fixture_table(None)})
        write_fixture_commit(fx, base, "the base")
        drain = write_fixture_commit(fx, {f"{kit}/{SELF}": "# the reader lands\n",
                                          f"{kit}/harnesses/claude-code.toml": render_fixture_table("yes")},
                                     "claude-code's drain")
        commit = write_fixture_disposition(fx, "tCodex")
        write_fixture_claim(fx, "tCodex", FX_KEY)
        rule = check_fallback_witness(fx.top, commit)
        landed = check_disposition_verb()
        rc, out = run_fixture_verb(fx, "check", "--build", "tCodex", "--request", FX_KEY)
        gate, seen = read_plan_gate(fx, "tCodex")
        return [("AC1 claude-code's drain is derived at its landing", derive_drain_commit(fx.top, "claude-code") == drain,
                 drain),
                ("AC1 codex, with no prompt-submit row, has no drain", derive_drain_commit(fx.top, "codex") is None, kit),
                ("AC1 the disposition after claude-code's drain reads `fallback · codex undrained`, exit 0",
                 rule == (0, "fallback · codex undrained"), rule),
                ("AC1 ratify.py check prints `fallback · codex undrained`, exit 0",
                 check_owed(rc == 0 and out == "fallback · codex undrained\n", landed), (rc, out, fx.err)),
                ("AC1 the plan gate releases", check_owed(bool(gate) and not gate.endswith(" · held"), landed),
                 (gate, seen))]
    finally:
        fx.remove()


def run_case_crossing(plant):
    """AC2: §4's three commits: A's disposition, the drain, B's disposition; the builds are `tEarly` and `tLate`, since
    the record door refuses a one-letter slug."""
    fx = build_fixture()
    try:
        kit = derive_kit_rel(fx.top)
        base = render_fixture_base(fx, "claude-code", ["tEarly", "tLate"])
        base[f"{kit}/harnesses/claude-code.toml"] = render_fixture_table("unmeasured")
        write_fixture_commit(fx, base, "the base")
        c_a = write_fixture_disposition(fx, "tEarly")
        drain = write_fixture_commit(fx, {f"{kit}/{SELF}": "# the reader lands\n",
                                          f"{kit}/harnesses/claude-code.toml": render_fixture_table("yes")},
                                     "claude-code's drain")
        c_b = write_fixture_disposition(fx, "tLate")
        rules = check_fallback_witness(fx.top, c_a), check_fallback_witness(fx.top, c_b)
        landed = check_disposition_verb()
        said = [run_fixture_verb(fx, "check", "--build", b, "--request", FX_KEY) for b in ("tEarly", "tLate")]
        return [("AC2 the drain is the commit where ratify.py lands and prompt-submit reads yes",
                 derive_drain_commit(fx.top, "claude-code") == drain, drain),
                ("AC2 build tEarly's disposition, before the drain, reads `fallback · before drain`, exit 0",
                 rules[0] == (0, f"fallback · before drain {drain[:8]}"), rules[0]),
                ("AC2 build tLate's disposition, after it, reads `fallback refused · claude-code drained at <D8>`, exit 1",
                 rules[1] == (1, f"fallback refused · claude-code drained at {drain[:8]}"), rules[1]),
                ("AC2 ratify.py check --build tEarly prints `fallback · before drain`, exit 0",
                 check_owed(said[0][0] == 0 and said[0][1].startswith("fallback · before drain"), landed), said[0]),
                ("AC2 ratify.py check --build tLate prints `fallback refused · claude-code drained at <D8>`, exit 1",
                 check_owed(said[1] == (1, f"fallback refused · claude-code drained at {drain[:8]}\n"), landed),
                 said[1])]
    finally:
        fx.remove()


def write_fixture_receipt(fx, line):
    """One receipt line in the request's intake record, the text beside it."""
    fx.home.mkdir(parents=True, exist_ok=True)
    (fx.home / f"{FX_KEY}.md").write_bytes(b"please build tIntake\n")
    with open(fx.home / f"{FX_KEY}.intake", "ab") as fh:
        fh.write((line + " received-utc=2026-12-14T00:00:00Z redacted=0 bytes=20 capped=no\n").encode("utf-8"))


def run_case_intake(plant):
    """AC3: an owner hook receipt and no disposition record: `intake · hook`, the gate released."""
    fx = build_fixture()
    try:
        write_fixture_commit(fx, render_fixture_base(fx, "claude-code", ["tIntake"]), "the base")
        write_fixture_claim(fx, "tIntake", FX_KEY)
        write_fixture_receipt(fx, "origin=hook session=fx-owner")
        rc, out = run_fixture_verb(fx, "check", "--build", "tIntake", "--request", FX_KEY)
        gate, seen = read_plan_gate(fx, "tIntake")
        return [("AC3 ratify.py check prints `intake · hook`, exit 0", (rc, out) == (0, "intake · hook\n"),
                 (rc, out, fx.err)),
                ("AC3 the plan gate releases with no disposition record",
                 gate.endswith(" · ratified intake · hook"), (gate, seen))]
    finally:
        fx.remove()


def run_case_act_proposes(plant):
    """AC4: only a mailbox receipt an act posted, with no proof: `none`, the gate held."""
    fx = build_fixture()
    try:
        write_fixture_commit(fx, render_fixture_base(fx, "claude-code", ["tActs"]), "the base")
        write_fixture_claim(fx, "tActs", FX_KEY)
        write_fixture_receipt(fx, "origin=mailbox sender=act-0a1b2c3d4e5f tag=a message=m-18 proof=none")
        rc, out = run_fixture_verb(fx, "check", "--build", "tActs", "--request", FX_KEY)
        gate, seen = read_plan_gate(fx, "tActs")
        return [("AC4 ratify.py check prints `none`, exit 1", (rc, out) == (1, "none\n"), (rc, out, fx.err)),
                ("AC4 the plan gate holds", gate.endswith(" · held"), (gate, seen))]
    finally:
        fx.remove()


def run_case_dispositions(plant):
    """AC5: one build placed through the intake record, one whose disposition is only in its claim commit."""
    fx = build_fixture()
    try:
        write_fixture_commit(fx, render_fixture_base(fx, "claude-code", ["tPlaced", "tClaimed"]), "the base")
        claimed_key = "f0e1d2c3b4a5"
        fx.home.mkdir(parents=True, exist_ok=True)
        (fx.home / f"{FX_KEY}.placement").write_bytes(
            b"placed-utc: 2026-12-13T00:00:00Z\ndisposition: amend\nbuild: tPlaced\nplaybook: none\n"
            b"reason: the first placement\ncheck: refused amend\n\n"
            b"placed-utc: 2026-12-14T00:00:00Z\ndisposition: continue\nbuild: tPlaced\nplaybook: none\n"
            b"reason: the owner continues it\nscenarios: none\nfacts: none\ncheck: pass\n")
        write_fixture_claim(fx, "tClaimed", claimed_key, "patch", "a patch of tPlaced")
        placed = run_fixture_verb(fx, "disposition", "--build", "tPlaced", "--request", FX_KEY)
        claimed = run_fixture_verb(fx, "disposition", "--build", "tClaimed", "--request", claimed_key)
        other = run_fixture_verb(fx, "disposition", "--build", "tClaimed", "--request", "0123456789ab")
        script = launch.resolve_kit_dir("loop", "placement.py", HERE) / "placement.py"
        p = subprocess.run([sys.executable, str(script), "record", "--request", FX_KEY], cwd=str(fx.top),
                           stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace",
                           timeout=300)
        record = (p.returncode, p.stdout.replace("\r", ""))
        return [("AC5 the intake-placed build answers its newest passed placement, exit 0",
                 placed == (0, "disposition: continue\nbuild: tPlaced\nplaybook: none\nreason: the owner continues it\n"),
                 placed),
                ("AC5 the claim-commit-only build answers its claim's disposition, exit 0",
                 claimed == (0, "disposition: patch\nbuild: tClaimed\nplaybook: none\nreason: a patch of tPlaced\n"),
                 claimed),
                ("AC5 a request neither source holds prints `disposition — tClaimed · none`, exit 1",
                 other == (1, "disposition — tClaimed · none\n"), other),
                ("AC5 placement.py record prints the intake-placed build's disposition line",
                 record[0] == 0 and record[1].startswith("disposition: continue\nbuild: tPlaced\n"), (record, p.stderr))]
    finally:
        fx.remove()


CASE_RUNS = {"codex": run_case_codex, "crossing": run_case_crossing, "intake": run_case_intake,
             "act-proposes": run_case_act_proposes, "dispositions": run_case_dispositions}
#: Each case's planted break, the arm's red: the drain read globally, the ancestry test inverted, the intake branch
#: skipped, a non-ratifying receipt admitted.
PLANTS = {"drain-global": "codex", "ancestry-inverted": "crossing", "skip-intake": "intake",
          "admit-receipt": "act-proposes"}


@contextlib.contextmanager
def set_plant(plant):
    g = globals()
    saved = {n: g[n] for n in ("derive_drain_commit", "check_is_ancestor", "read_intake", "check_intake_ratifies")}
    if plant == "drain-global":
        g["derive_drain_commit"] = lambda repo, adapter: saved["derive_drain_commit"](repo, "claude-code")
    elif plant == "ancestry-inverted":
        g["check_is_ancestor"] = lambda repo, older, newer: not saved["check_is_ancestor"](repo, older, newer)
    elif plant == "skip-intake":
        g["read_intake"] = lambda key, root=None: None
    elif plant == "admit-receipt":
        g["check_intake_ratifies"] = lambda receipt, repo: None
    try:
        yield
    finally:
        g.update(saved)


def run_fixture(name=None, plant=None) -> int:
    """Each case over a fresh scratch repository: one `ratify: ok|FAIL|owed · <case> · <check>` line per check. An
    `owed` check is a fallback's own command while the loop kit's disposition verb is unlanded: never a pass."""
    bad = owed = 0
    for case_name in [name] if name else list(CASE_RUNS):
        try:
            with set_plant(plant):
                results = CASE_RUNS[case_name](plant)
        except Exception as exc:  # noqa: BLE001 — a case that raised is a failed case, named
            results = [(f"{case_name} ran", False, f"{type(exc).__name__}: {exc}")]
        for check, ok, got in results:
            bad += ok is False
            owed += ok is None
            word = "owed" if ok is None else "ok" if ok else "FAIL"
            tail = " · TOOL-dDeclaredLoop-122" if ok is None else "" if ok else f" · {got}"
            print(f"{SAY}: {word} · {case_name} · {check}{tail}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed, {owed} owed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

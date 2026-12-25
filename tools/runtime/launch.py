#!/usr/bin/env python3
"""launch.py — the one act launcher, `launch_act`, and the argv factory under it (TOOL-dWellOiledMachine-1).

KIT_RUNTIME_VERSION below is the version constant a deployer greps; the README carries the same marker.

`launch_act(item, work_order, harness, env)` turns one act's work order into `(argv, env, backend)` and
starts nothing: the caller runs the argv, unless it hands a `start`, which the role's credential order then
calls (TOOL-dWellOiledMachine-56 §8 F4). The backend is `runtime.spawn-backend`, read at each launch
through the policy kit's `get` verb run as a bounded subprocess, since a kit imports no sibling kit
(PLAY-dOrderedCharter-7); a fan above 1 is `in-session` under every value. A launch's grant is the work
order's `permissions`, carried as exactly ONE `--settings` mapping: an untrusted workspace ignores its
`.claude/` settings' permissions, and of two `--settings` the binary keeps the last. The argv never
carries a permission-skipping flag, and `preflight.py` refuses every launch that skips hooks or
permissions, over an environment filtered to its allowlist (TOOL-dWellOiledMachine-37).

`python launch.py argv --prompt <p> --output-format <f> [--settings <JSON>]` prints the factory's argv
as one JSON array, for a caller in another kit; it spawns nothing either.

The act's harness and credential are its role's (TOOL-dWellOiledMachine-56): `read_role_act` runs the roles kit's
`roles_lib.py act <role>` as a bounded process, `launch_act` refuses a role whose first harness is not the one it
launches and a secret reference keyed to another role, and `derive_bare_pin` keeps the launch out of bare mode by
the adapter's `bare-default` row, `yes` and `unmeasured` refusing.

    python launch.py --fixture [--plant harness|credential-role|credential-read|bare]
                         S7's planted cases over scratch repositories under the host temp directory; exit 1 a FAIL

WHAT IT DOES NOT CHECK: that a `bare-default` or `credential-read` row is still true of the binary on PATH, which
only `conformance.py run --live` measures; a binary newer than its newest measured row reads that row.
"""
import json
import pathlib
import re
import subprocess
import sys

KIT_RUNTIME_VERSION = "1.10"
HARNESSES = ("claude-code",)
GET_BOUND = 60  # seconds `policy.py get` may take before the launch is refused


class LaunchRefused(Exception):
    """A launch this kit will not build, its message the `launch — refused · ...` line."""


# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir


# >>> derive_rel_path -- canonical copy: rel_path.py in the gov lib dir (byte-identical; gated)
def derive_rel_path(path, root):
    """<path> relative to <root>, joined with "/"; the absolute path where no relative one exists, as
    between two Windows drives.

    An answer that is absolute, or whose first segment is "..", names nothing under <root>: a caller that
    keeps only the paths under it tests both.
    """
    import os
    try:
        rel = os.path.relpath(path, root)
    except ValueError:
        rel = os.path.abspath(path)
    return rel.replace(os.sep, "/")
# <<< derive_rel_path


def build_headless_argv(prompt, output_format, schema=None, agent=None, settings=None):
    """-> the `claude -p` argv: `--json-schema` when a schema is given (`{}` included), `--agent` when an
    agent is, and ONE `--settings` holding `settings` when a mapping is. Starts nothing."""
    argv = ["claude", "-p", prompt, "--output-format", output_format]
    if schema is not None:
        argv += ["--json-schema", json.dumps(schema, separators=(",", ":"))]
    if agent:
        argv += ["--agent", agent]
    if settings is not None:
        argv += ["--settings", json.dumps(settings, separators=(",", ":"))]
    return argv


def build_refusal(value, reason):
    """-> the LaunchRefused a spawn-backend read raises, `value` in TOML's spelling."""
    return LaunchRefused(f"launch — refused · runtime.spawn-backend {value} · {reason}")


def read_spawn_backend(cwd=None):
    """-> `runtime.spawn-backend` as `policy.py get` prints it in the repository at `cwd`, the policy kit
    found by the inlined resolver. A refusal, a missing kit or an overrun raises LaunchRefused."""
    try:
        kit = resolve_kit_dir("policy", "policy.py", pathlib.Path(__file__).parent)
    except LookupError as exc:
        raise build_refusal("(unread)", f"no policy kit: {exc}") from None
    try:
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", "runtime.spawn-backend"], cwd=cwd,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=GET_BOUND)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise build_refusal("(unread)", f"policy.py get did not finish: {exc}") from None
    if p.returncode != 0:
        reason = (p.stderr or "").strip().splitlines()[-1:] or [f"policy.py get exited {p.returncode}"]
        named = re.search(r"runtime\.spawn-backend: (\"[^\"]*\")", reason[0])
        raise build_refusal(named.group(1) if named else "(unread)", reason[0])
    return p.stdout.strip()


def render_session_text(item, work_order):
    """-> the in-session act's prompt: run the Workflow `script` with the act's own fields as its args, a
    work order's `returns` among them where it carries one, wait for its result, then return exactly that
    through StructuredOutput."""
    args = {"item": item, "role": work_order["role"], "text": work_order["text"],
            "schema": work_order.get("schema")}
    if work_order.get("returns") is not None:   # a fresh relaunch's kept returns (TOOL-dWellOiledMachine-8 S7)
        args["returns"] = work_order["returns"]
    return ("Call the Workflow tool once, with scriptPath %s and args %s, and do nothing else. Wait for "
            "the Workflow's result; do not answer before it arrives. Then call StructuredOutput with "
            "exactly the object the Workflow returned, unchanged." % (
                json.dumps(work_order.get("script")), json.dumps(args, separators=(",", ":"))))


BASELINE = pathlib.Path(__file__).resolve().parent / "baseline.settings.json"


def read_baseline_ask():
    """-> the gated tools, `permissions.ask` of `baseline.settings.json` beside this file (S7). A baseline
    this cannot read refuses the launch naming that path: an act without it would run ungated."""
    try:
        ask = json.loads(BASELINE.read_text(encoding="utf-8"))["permissions"]["ask"]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise LaunchRefused(f"launch — refused · {BASELINE.as_posix()} is unreadable: {exc}") from None
    if not isinstance(ask, list) or not all(isinstance(r, str) and r for r in ask):
        raise LaunchRefused(f"launch — refused · {BASELINE.as_posix()} permissions.ask is not a list of tool names")
    return ask


def build_grant(grant, baseline):
    """-> the one `permissions` mapping an act launches with (TOOL-dWellOiledMachine-10 S7, its F7): the act's
    own `ask`, then each baseline rule it does not hold, in the baseline's order; an act `allow` rule on a
    gated tool, the bare name or `<tool>(...)`, left out, since the PermissionRequest decision is that tool's
    only allow path; every other rule of the grant unchanged."""
    out = dict(grant or {})
    gated = set(baseline)
    if "allow" in out:
        out["allow"] = [r for r in out["allow"] if str(r).split("(", 1)[0] not in gated]
    ask = list(out.get("ask") or [])
    out["ask"] = ask + [r for r in baseline if r not in ask]
    return out


def run_roles_verb(workspace, *args):
    """-> the lines the roles kit's `roles_lib.py <args>` prints in `workspace`, the working directory where None,
    found through the inlined resolver, since a kit imports no sibling kit, and bounded by GET_BOUND. An exit
    other than 0, no roles kit or an overrun raises LaunchRefused naming its line."""
    try:
        kit = resolve_kit_dir("roles", "roles_lib.py", pathlib.Path(__file__).parent)
    except LookupError as exc:
        raise LaunchRefused(f"launch — refused · roles · no roles kit: {exc}") from None
    try:
        p = subprocess.run([sys.executable, str(kit / "roles_lib.py"), *args], cwd=workspace, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=GET_BOUND)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise LaunchRefused(f"launch — refused · roles · roles_lib.py {args[0]} did not finish: "
                            f"{type(exc).__name__}") from None
    lines = [ln.strip() for ln in p.stdout.splitlines() if ln.strip()]
    if p.returncode != 0:
        last = (lines or (p.stderr or "").strip().splitlines() or [f"roles_lib.py {args[0]} exited {p.returncode}"])[-1]
        raise LaunchRefused(last if last.startswith("launch — refused · ") else f"launch — refused · roles · {last}")
    return lines


def read_role_act(role, workspace=None):
    """-> `(harnesses, [(class, reference or None)])` the roles kit's `act <role>` prints in `workspace`
    (TOOL-dWellOiledMachine-56 S4): the role's harnesses in order, and its credential classes with their secret
    references. A refusal, or no harness printed, raises LaunchRefused."""
    harnesses, creds = [], []
    for ln in run_roles_verb(workspace, "act", role):
        kind, _sep, rest = ln.partition(" ")
        if kind == "harness":
            harnesses.append(rest)
        elif kind == "credential":
            cls, _sep, ref = rest.partition(" · ")
            creds.append((cls, None if ref in ("", "-") else ref))
    if not harnesses:
        raise LaunchRefused(f"launch — refused · harness · {role} resolves none")
    return harnesses, creds


def derive_bare_pin(adapter, version=None):
    """-> the argv a launch on `adapter` appends to stay out of bare mode (TOOL-dWellOiledMachine-56 S6), from its
    `bare-default` row at binary `version`, the newest measured where None: [] for `no`, [<flag>] for
    `yes:<flag>`. `yes`, `unmeasured` and any other value raise LaunchRefused `bare-default`: bare mode reads no
    subscription login."""
    import harness as adapters   # here, not at the top: harness imports this module
    try:
        row = adapters.read_capability(adapter, "bare-default", version)
    except ValueError as exc:   # an unreadable table
        raise LaunchRefused(f"launch — refused · bare-default · {exc}") from None
    value = str(row["value"]) if row else adapters.UNMEASURED
    if value == "no":
        return []
    flag = value[len("yes:"):] if value.startswith("yes:") else ""
    if flag.startswith("-") and not any(c.isspace() for c in flag):
        return [flag]
    raise LaunchRefused(f"launch — refused · bare-default · {adapter} reads {value}")


def read_credential_reads(adapter):
    """-> the classes the adapter's `credential-read` row names a way to pass, its `<class>=<how>` parts whose
    `<how>` is measured; none where the row is unmeasured (TOOL-dWellOiledMachine-56 S5)."""
    import harness as adapters
    row = adapters.read_capability(adapter, "credential-read")
    parts = [p.partition("=") for p in str(row["value"]).split(";")] if row else []
    return {cls.strip() for cls, eq, how in parts if eq and how.strip() not in ("", adapters.UNMEASURED)}


def derive_act_env(env) -> dict:
    """An act launch's environment: `preflight.derive_launch_env`'s allowlist over `env`, then GOV_SESSION_KIND=act.
    The one construction `launch_act` and the spike's env case share (TOOL-dWellOiledMachine-79 S24)."""
    import preflight   # here, not at the top: preflight imports launch
    return dict(preflight.derive_launch_env(env), GOV_SESSION_KIND="act")


def launch_act(item, work_order, harness, env, workspace=None, admit_hooks=(), start=None):
    """One act's work order -> (argv, env, backend). `item` is the loop item's tag; the work order carries
    `role`, `fan` (default 1), `schema`, `text`, `script` for a Workflow act, and `permissions`, the grant
    in the settings file's shape, absent by default, merged with the permission baseline into the one
    `--settings` every act launch carries. The role's harnesses and credential references are read through
    `read_role_act` in `workspace`: a first harness other than `harness` is refused (TOOL-dWellOiledMachine-56
    §8 F3), and each reference passes the roles kit's `credential-check`. `derive_bare_pin`'s flag is appended
    before `preflight.check_launch_preflight` runs on the argv and on `preflight.derive_launch_env(env)` with
    GOV_SESSION_KIND=act added after the filter, in `workspace`, the working directory where None, a
    `PermissionRequest` hook command named in `admit_hooks` passing its hook clause only
    (TOOL-dWellOiledMachine-37). With no `start` it starts nothing and reads no store. Given `start(argv, env)`
    -> `(started, text)`, `preflight.run_with_credentials` then tries the role's classes with their references,
    each start handed the argv and the environment plus the class's variable; a class the adapter's
    `credential-read` row does not name is skipped first, printing one `credential —` line (§8 F4)."""
    if harness not in HARNESSES:
        raise LaunchRefused(f"launch — refused · harness {harness} has no launcher")
    fan = work_order.get("fan", 1)
    backend = "in-session" if fan > 1 else read_spawn_backend()
    settings = {"permissions": build_grant(work_order.get("permissions"), read_baseline_ask())}
    if backend == "in-session":
        argv = build_headless_argv(render_session_text(item, work_order), "json", work_order.get("schema"),
                                   settings=settings)
    elif backend == "headless":
        argv = build_headless_argv(work_order["text"], "json", work_order.get("schema"),
                                   agent=work_order["role"], settings=settings)
    else:  # deny by default: a value the catalogue admitted and no branch here builds
        raise LaunchRefused(f"launch — refused · runtime.spawn-backend {json.dumps(backend)} · no launcher builds it")
    role = work_order["role"]
    harnesses, creds = read_role_act(role, workspace)
    if harnesses[0] != harness:
        raise LaunchRefused(f"launch — refused · harness · {role} resolves {harnesses[0]}, not {harness}")
    for _cls, ref in creds:
        if ref:
            run_roles_verb(workspace, "credential-check", role, ref)
    argv = argv + derive_bare_pin(harness)
    import preflight   # here, not at the top: a copy of this file alone still imports (preflight imports launch)
    out = derive_act_env(env)
    preflight.check_launch_preflight(argv, out, harness, workspace, admit_hooks)
    if start is not None:
        reads, kept = read_credential_reads(harness), []
        for cls, ref in creds:
            if cls in reads:
                kept.append((cls, ref))
            else:
                print(f"credential — {cls} · skipped: credential-read unmeasured", flush=True)
        preflight.run_with_credentials(lambda extra: start(argv, dict(out, **extra)), [c for c, _r in kept],
                                       {c: r for c, r in kept if r})
    return argv, out, backend


# ------------------------------------------------------------------------------------------ the fixture
LAUNCH_PLANTS = ("harness", "credential-role", "credential-read", "bare")
FIXTURE_ORDER = {"role": "judge", "fan": 2, "text": "x"}   # fan 2 is in-session under every value: no backend read
FIXTURE_READS = "setup-token=env:CLAUDE_CODE_OAUTH_TOKEN; oauth-shared=harness-store; api-key=env:ANTHROPIC_API_KEY"


def run_launch_fixture(plants):
    """S7's launch cases, each over a scratch repository committing a planted policy and a claude-code table planted
    under GOV_HARNESS_TABLES, the stub `claude` of preflight.py's fixture logging its argv and environment:
    `launch: PASS`, exit 0, or one `launch: FAIL` line per failure, exit 1."""
    import contextlib
    import hashlib
    import io
    import os
    import preflight
    import secret_scan
    bad, seen = [], []

    def check(case, ok, got=""):
        seen.append(case)
        print("launch: %s · %s%s" % ("ok" if ok else "FAIL", case, "" if ok else " · %s" % (got,)), flush=True)
        if not ok:
            bad.append(case)

    for k in [k for k in os.environ if k.startswith(("GIT_", "GOV_"))]:
        del os.environ[k]
    saved, cwd, real = dict(os.environ), os.getcwd(), read_role_act
    fx = preflight.Fixture()
    tables = fx.top / "t"
    tables.mkdir()
    os.environ["GOV_HARNESS_TABLES"] = str(tables)

    def seed_table(bare="no", reads=FIXTURE_READS):
        rows = [("bare-default", bare)] if bare else []
        rows.append(("credential-read", reads))
        (tables / "claude-code.toml").write_text('[install]\nskill = ".claude/skills"\n' + "".join(
            '\n[[capability]]\nname = "%s"\nvalue = "%s"\nmeasured-on = "2026-12-13"\nbinary-version = "9.9.9"\n'
            % row for row in rows), encoding="utf-8", newline="\n")

    def seed_repo(name, extra=""):
        repo = fx.top / name
        fx.init_repo(repo, extra)
        os.chdir(repo)   # the secret store's `runtime.secret-home` is read in the working directory
        return repo

    def run_launch(repo, start=None, order=FIXTURE_ORDER, parent=None):
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                got = launch_act("item.fx", order, "claude-code", parent or fx.base, workspace=repo, start=start)
        except LaunchRefused as exc:
            got = str(exc)
        return got, [ln for ln in buf.getvalue().splitlines() if ln.startswith(("credential — ", "launch — "))]

    def run_stub(argv, env):
        return fx.run_stub(argv, env)

    try:
        for plant in plants:
            seed_table()
            if plant == "harness":
                repo = seed_repo("h", '\n[roles.harness]\njudge = ["codex", "claude-code"]\n')
                got = run_launch(repo)[0]
                check("AC1 a judge resolving codex first, launched on claude-code, is refused naming both",
                      got == "launch — refused · harness · judge resolves codex, not claude-code", got)
                got = run_launch(repo, order=dict(FIXTURE_ORDER, role="builder"))[0]
                check("AC1 the builder, resolving claude-code, launches", isinstance(got, tuple), got)
            elif plant == "credential-role":
                repo = seed_repo("c", '\n[roles.auth]\njudge = ["setup-token"]\n')
                os.environ[secret_scan.derive_env_name("act_setup_token_judge")] = "fx-judge-token"
                got, lines = run_launch(repo, run_stub)
                token = (fx.read_stub_log() or [{}])[-1].get("token")
                check("AC3 the judge starts on its own act_setup_token_judge",
                      isinstance(got, tuple) and lines == ["credential — setup-token · started"]
                      and token == hashlib.sha256(b"fx-judge-token").hexdigest(), (got, lines, token))
                started = len(fx.read_stub_log())
                globals()["read_role_act"] = lambda role, workspace=None: (
                    ["claude-code"], [("setup-token", "act_setup_token_builder")])
                try:
                    got, lines = run_launch(repo, run_stub)
                finally:
                    globals()["read_role_act"] = real
                check("AC3 a resolver handing the judge act_setup_token_builder is refused and the stub never starts",
                      got == "launch — refused · credential-role · act_setup_token_builder is not judge's"
                      and not lines and len(fx.read_stub_log()) == started, (got, lines))
            elif plant == "credential-read":
                repo = seed_repo("cr")
                seed_table(reads="oauth-shared=harness-store; api-key=env:ANTHROPIC_API_KEY")
                got, lines = run_launch(repo, run_stub)
                check("AC4 a credential-read naming no setup-token part skips it and starts the stub on oauth-shared",
                      isinstance(got, tuple) and lines == ["credential — setup-token · skipped: credential-read unmeasured",
                                                           "credential — oauth-shared · started"]
                      and (fx.read_stub_log() or [{}])[-1].get("token") is None, (got, lines))
            else:
                repo = seed_repo("bare")
                for value, want in (("yes", None), (None, None), ("yes:--no-bare", "--no-bare"), ("no", "")):
                    seed_table(bare=value)
                    got = run_launch(repo, run_stub)[0]
                    argv = (fx.read_stub_log() or [{}])[-1].get("argv") or []
                    if want is None:
                        check("AC5 a bare-default row %s is refused" % (value or "absent, unmeasured,"),
                              isinstance(got, str) and got.startswith("launch — refused · bare-default"), got)
                    else:
                        check("AC5 bare-default %s: the stub's argv %s" % (value, "ends with " + want if want else
                                                                           "carries neither --bare nor --no-bare"),
                              isinstance(got, tuple) and (argv[-1:] == [want] if want else
                                                          "--bare" not in argv and "--no-bare" not in argv), (got, argv))
                argv, env, _b = run_launch(repo, parent=dict(fx.base, CLAUDE_CODE_SIMPLE="1"))[0]
                got = fx.run_direct(argv, dict(env, CLAUDE_CODE_SIMPLE="1"))
                check("AC5 a parent's CLAUDE_CODE_SIMPLE never reaches the act, and a built environment carrying it "
                      "is refused", "CLAUDE_CODE_SIMPLE" not in env
                      and got == "launch — refused · skip · CLAUDE_CODE_SIMPLE=1", (sorted(env), got))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        check("the fixture ran", False, f"{type(exc).__name__}: {exc}")
    finally:
        globals()["read_role_act"] = real
        os.chdir(cwd)
        os.environ.clear()
        os.environ.update(saved)
        fx.remove()
    print("launch: %s — %d case(s) · %d failed" % ("FAIL" if bad else "PASS", len(seen), len(bad)))
    return 1 if bad else 0


def main(argv):
    import argparse
    if argv == ["--fixture"] or (len(argv) == 3 and argv[:2] == ["--fixture", "--plant"] and argv[2] in LAUNCH_PLANTS):
        import launch   # the one module preflight.py's refusals are raised from, never this script's __main__ copy
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
        return launch.run_launch_fixture(LAUNCH_PLANTS if len(argv) == 1 else (argv[2],))
    ap = argparse.ArgumentParser(prog="launch.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    a = sub.add_parser("argv", help="print build_headless_argv's list as one JSON array")
    a.add_argument("--prompt", required=True)
    a.add_argument("--output-format", required=True)
    a.add_argument("--settings", help="a JSON mapping, emitted as the argv's one --settings")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    try:
        settings = None if args.settings is None else json.loads(args.settings)
    except ValueError as exc:
        print(f"launch — refused · --settings is not JSON: {exc}", file=sys.stderr)
        return 2
    if settings is not None and not isinstance(settings, dict):
        print("launch — refused · --settings is not a JSON object", file=sys.stderr)
        return 2
    print(json.dumps(build_headless_argv(args.prompt, args.output_format, settings=settings)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

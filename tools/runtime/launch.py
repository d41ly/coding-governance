#!/usr/bin/env python3
"""launch.py — the one act launcher, `launch_act`, and the argv factory under it (TOOL-dWellOiledMachine-1).

KIT_RUNTIME_VERSION below is the version constant a deployer greps; the README carries the same marker.

`launch_act(item, work_order, harness, env)` turns one act's work order into `(argv, env, backend)` and
starts nothing: the caller runs the argv. The backend is `runtime.spawn-backend`, read at each launch
through the policy kit's `get` verb run as a bounded subprocess, since a kit imports no sibling kit
(PLAY-dOrderedCharter-7); a fan above 1 is `in-session` under every value. A launch's grant is the work
order's `permissions`, carried as exactly ONE `--settings` mapping: an untrusted workspace ignores its
`.claude/` settings' permissions, and of two `--settings` the binary keeps the last. The argv never
carries a permission-skipping flag, and `preflight.py` refuses every launch that skips hooks or
permissions, over an environment filtered to its allowlist (TOOL-dWellOiledMachine-37).

`python launch.py argv --prompt <p> --output-format <f> [--settings <JSON>]` prints the factory's argv
as one JSON array, for a caller in another kit; it spawns nothing either.
"""
import json
import pathlib
import re
import subprocess
import sys

KIT_RUNTIME_VERSION = "1.0"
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
    """-> the in-session act's prompt: run the Workflow `script` with the act's own fields as its args,
    wait for its result, then return exactly that through StructuredOutput."""
    args = {"item": item, "role": work_order["role"], "text": work_order["text"],
            "schema": work_order.get("schema")}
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


def launch_act(item, work_order, harness, env, workspace=None, admit_hooks=()):
    """One act's work order -> (argv, env, backend). `item` is the loop item's tag; the work order carries
    `role`, `fan` (default 1), `schema`, `text`, `script` for a Workflow act, and `permissions`, the grant
    in the settings file's shape, absent by default, merged with the permission baseline into the one
    `--settings` every act launch carries. The env is `preflight.derive_launch_env(env)` with
    GOV_SESSION_KIND=act added after the filter. `preflight.check_launch_preflight` runs on both in
    `workspace`, the working directory where None, a `PermissionRequest` hook command named in
    `admit_hooks` passing its hook clause only (TOOL-dWellOiledMachine-37). Starts nothing."""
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
    import preflight   # here, not at the top: a copy of this file alone still imports (preflight imports launch)
    out = dict(preflight.derive_launch_env(env), GOV_SESSION_KIND="act")
    preflight.check_launch_preflight(argv, out, harness, workspace, admit_hooks)
    return argv, out, backend


def main(argv):
    import argparse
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

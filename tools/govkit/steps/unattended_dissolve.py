#!/usr/bin/env python3
"""unattended_dissolve.py — the three upgrade steps that carry an adopter across the unattended kit's
dissolution (TOOL-dWellOiledMachine-28, S10).

    python <gov tool root>/govkit/steps/unattended_dissolve.py U1|U2|U3 up|down|witness <target> <prefix>
    python <gov tool root>/govkit/steps/unattended_dissolve.py fixture <case> <dir>

U1 is the runtime descriptor's `runtime/unattended-hooks-to-packs`, U2 its `runtime/resume-tick-to-runtime`, U3
the unattended descriptor's `unattended/resume-schedule-retired`. `<prefix>` is the target's install prefix; a
kit is found under it by `resolve_kit_dir`, the receipt first, so a renamed home is followed.

A TARGET THAT INSTALLS NO UNATTENDED KIT has no moved hook to unwire and no forwarder to compare, so U1's up and
witness and U2's witness print that the step does not apply and exit 0, nothing written: every step is pending for
every target, whatever kits it claims, and a refusal there stopped each `update` for good. A settings line such a
target still holds for a hook of a kit it removed is not looked for. A target holding the unattended kit and no
runtime kit is refused, by the same three.

U1 UP. No settings hook command and no pack row naming one of the four moved hooks under the unattended kit's
directory: exit 0, nothing written. Otherwise the before-image of `.claude/settings.json` and
`.claude/hook-packs.json` is written through the step reader's `write_before_image`, the after-state computed
first by the same merges over scratch copies, so a re-run over a killed up converges on the first image. The
merges are the target's own `settings-merge.py`, the program govkit's `remove_wired_fragments` and
`run_fragment_merges` run: for each moved hook still wired, `--fragment <scratch> --unwire` takes out its pack
row and its own pre-dispatcher entry, `<scratch>` the runtime kit's fragment re-pointed at the old path, since
the old fragment is no longer a file; then `--fragment <runtime kit>/<hook>.fragment.json` wires the pack. The
unwire runs FIRST because a pack row is keyed by its name, which the old and the new share: wired first, the
pack would be the row the unwire then takes out. U1 WITNESS exits 0 when no settings hook and no pack row names
a moved hook under the unattended kit's directory and the pack table lists the four, 1 otherwise. U1 DOWN
restores both files from the before-image, byte-identical, or refuses naming the file edited since.

U2 UP writes nothing: the forwarder at the unattended kit's `resume-tick.sh` ships as an engine file. U2
WITNESS runs the target's `<unattended>/resume-tick.sh --repo <scratch> --dry-run` and the runtime kit's own,
`<scratch>` a repository it makes with one run record, never the target, since a tick walks every worktree of
the repository it is given. Each is bounded by `run_bounded`, whose expiry ends all the tick started. It exits 0
when the runtime tick exits 0 and the two print the same stdout and exit alike, 1 otherwise. U2 DOWN restores
nothing, the up having written nothing.

U3 UP removes from the target's `.unattended.conf` every line assigning one of the five retired keys, each with
the comment lines directly above it, and prints one line per held run it finds naming the durable tasks an
agent filed, which sit in a harness scheduler no script reaches. U3 WITNESS exits 0 when no line assigns one.
U3 DOWN restores the conf byte-identical from the before-image.

FIXTURE plants a scratch adopter tree at `<dir>` (absent or empty) at this install's image: the tools tree
copied whole, the unattended kit's pre-dissolution files put back beside its driver (the four hooks, their
module and fragments re-pointed at it, a second copy of the tick's logic at the forwarder's path), a
`.unattended.conf` carrying the five retired keys in one commented block, per-fragment settings entries for the
four hooks, one commit, and per case:
  pre-image    that alone;
  renamed-home the unattended kit moved to `<prefix>/ops-unattended`, named by the install receipt;
  stop-lease   an open run `tRun` leased to session `k-stop` and a stub driver at the unattended kit's
               directory that records each call in `driver.calls` and answers `--liveness` LIVE, with the
               runtime kit's forwarders in place and the messages table beside the hook;
  held-past, held-future, held-owner
               a HELD record of `tRun` committed an hour ago, owing a restart whose fire instant has passed,
               one still ahead, or none (`none · owner`), the runtime tick's forwarder in place, and a stub
               `claude` under `<dir>/bin` that records its argv in `<dir>/stub.log`;
  mail-notice  session `k1` bound to `tRun` through the card file, the notice stamp `mail-notice.tRun.log`
               under the git dir's sidecar root reading `every-tool-call`, older than its `fetch-seconds`,
               with this node's absolute bash and one unread row, and a stub driver at the unattended kit's
               directory only that records `--mail notice <slug>` in `driver.calls`.
Each case prints `fixture — <case> · <dir>`. WHAT IT DOES NOT PLANT: the harness's scheduler store, so U3's
printed line is graded on its shape alone.

Exit 0 done or not applicable, 1 refused or not applied, naming why, 2 a usage error.
"""

import importlib.util
import json
import os
import pathlib
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

SAY = "unattended-dissolve"
STEP_IDS = {"U1": "runtime/unattended-hooks-to-packs", "U2": "runtime/resume-tick-to-runtime",
            "U3": "unattended/resume-schedule-retired"}
HOOKS = ("gate-guard", "stop-guard", "stall-recorder", "mail-notice")
SETTINGS = ".claude/settings.json"
PACKS = ".claude/hook-packs.json"
CONF = ".unattended.conf"
RETIRED_KEYS = ("RESUME_SCHEDULE", "RESUME_SCHEDULE_CREATE", "RESUME_SCHEDULE_DELETE", "RESUME_SCHEDULE_DELAY",
                "RESUME_SCHEDULE_LIMIT")
KEY_LINE_RE = re.compile(rb"^[ \t]*(?:export[ \t]+)?(" + b"|".join(k.encode() for k in RETIRED_KEYS) + rb")=")
MERGER = "settings-merge.py"
TICK = "resume-tick.sh"
TICK_BOUND_S = 120  # PINNED 2026-12-16: the resume-tick suite's own hang bound for one tick
GOV_TOOLS = pathlib.Path(__file__).resolve().parents[2]  # gov's tool root, whose kits the fixture copies
CASES = ("pre-image", "renamed-home", "stop-lease", "held-past", "held-future", "held-owner", "mail-notice")


def load_steps():
    """The step reader beside this file's directory, imported by its path: the runner's `-I` drops this
    file's own directory from `sys.path`, and the before-image helpers live there."""
    path = pathlib.Path(__file__).resolve().parents[1] / "upgrade_steps.py"
    mod = sys.modules.get("upgrade_steps")
    if mod is not None and getattr(mod, "__file__", None) and pathlib.Path(mod.__file__).resolve() == path:
        return mod
    spec = importlib.util.spec_from_file_location("upgrade_steps", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["upgrade_steps"] = mod
    spec.loader.exec_module(mod)
    return mod


STEPS = load_steps()
Refusal = STEPS.Refusal


class StepNotApplicable(Exception):
    """The target holds nothing the step moves, so the verb writes nothing and exits 0, printing why."""


def resolve_kit_rel(target: pathlib.Path, prefix: str, home: str, anchor: str) -> str | None:
    """The target-relative posix directory of the kit gov homes at `home`, found by `resolve_kit_dir` from the
    prefix, the receipt first; None where no such kit sits inside the target."""
    try:
        kit = STEPS.resolve_kit_dir(home, anchor, target / prefix).resolve()
    except LookupError:
        return None
    try:
        return kit.relative_to(target).as_posix()
    except ValueError:
        return None


def read_json(path: pathlib.Path) -> dict:
    """The JSON object at `path`, {} where it is absent; a file that is not one refuses."""
    if not path.is_file():
        return {}
    try:
        doc = json.loads(path.read_text(encoding="utf-8-sig"))
    except ValueError as e:
        raise Refusal(f"{path.name}: does not parse as JSON ({e}), so its hooks cannot be read") from None
    if not isinstance(doc, dict):
        raise Refusal(f"{path.name}: is not a JSON object, so its hooks cannot be read")
    return doc


def read_commands(settings: dict, packs: dict) -> list[str]:
    """Every hook command in the settings document and every pack row's command in the pack table."""
    out = []
    hooks = settings.get("hooks") if isinstance(settings.get("hooks"), dict) else {}
    for groups in hooks.values():
        for g in groups if isinstance(groups, list) else []:
            for h in (g.get("hooks") if isinstance(g, dict) else None) or []:
                if isinstance(h, dict):
                    out.append(str(h.get("command", "")))
    events = packs.get("events") if isinstance(packs.get("events"), dict) else {}
    for rows in events.values():
        for r in rows if isinstance(rows, list) else []:
            if isinstance(r, dict):
                out.append(str(r.get("command", "")))
    return out


def read_wired_old(target: pathlib.Path, old_dir: str) -> list[str]:
    """The moved hooks whose old path, `<old_dir>/<hook>.js`, a settings command or a pack row still names."""
    cmds = read_commands(read_json(target / SETTINGS), read_json(target / PACKS))
    return [h for h in HOOKS if any(f"{old_dir}/{h}.js" in c for c in cmds)]


def read_merger(target: pathlib.Path, prefix: str) -> pathlib.Path:
    """The target's own settings-merge.py under the prefix; a refusal where there is none."""
    rel = f"{prefix}/{MERGER}" if prefix not in ("", ".") else MERGER
    if STEPS.derive_contained_rel(rel) and (target / rel).is_file():
        return target / rel
    raise Refusal(f"{MERGER}: the target holds none at {prefix or '.'}/, so its settings cannot be merged; "
                  f"remedy: install the settings-merge entry, then re-run the step")


def build_env() -> dict:
    """The caller's environment less every `GIT_` name, so a merge answers for the target alone."""
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def run_merges(target: pathlib.Path, merger: pathlib.Path, settings: pathlib.Path, wired: list[str],
               old_dir: str, rt_dir: str, scratch: pathlib.Path) -> None:
    """For each wired moved hook: unwire its old entry and row through a scratch fragment naming the old path,
    then wire the runtime kit's pack. Run from the target root, as govkit runs every merge."""
    calls = []
    for n in wired:
        frag = json.loads((target / rt_dir / f"{n}.fragment.json").read_text(encoding="utf-8"))
        old = scratch / f"old-{n}.fragment.json"
        old.write_text(json.dumps(dict(frag, hook_path=f"{old_dir}/{n}.js", owner="unattended")) + "\n",
                       encoding="utf-8")
        calls.append([str(old), "--unwire"])
    calls += [[f"{rt_dir}/{n}.fragment.json"] for n in wired]
    for extra in calls:
        argv = STEPS.build_merge_argv(merger, settings, settings != target / SETTINGS)
        p = subprocess.run([*argv, "--fragment", *extra],
                           cwd=str(target), env=build_env(), stdin=subprocess.DEVNULL, capture_output=True,
                           encoding="utf-8", errors="replace", timeout=TICK_BOUND_S)
        if p.returncode != 0:
            tail = " / ".join((p.stderr or p.stdout).strip().splitlines()[-3:]) or f"exit {p.returncode}"
            raise Refusal(f"{MERGER} --fragment {' '.join(extra)} exited {p.returncode}: {tail}")


def read_kit_dirs(target: pathlib.Path, prefix: str) -> tuple[str, str]:
    """The unattended kit's and the runtime kit's target-relative directories. A target with no unattended kit
    raises StepNotApplicable, and one holding it with no runtime kit is refused."""
    ud = resolve_kit_rel(target, prefix, "unattended", "unattended.sh")
    if ud is None:
        raise StepNotApplicable(f"the target installs no unattended kit under {prefix or '.'}/, so it holds nothing "
                                f"the step moves")
    rt = resolve_kit_rel(target, prefix, "runtime", "dispatch.js")
    if rt is None:
        raise Refusal(f"the target installs no runtime kit under {prefix or '.'}/, so there is no pack to wire")
    return ud, rt


def cmd_u1_up(target: pathlib.Path, prefix: str) -> int:
    ud, rt = read_kit_dirs(target, prefix)
    wired = read_wired_old(target, ud)
    if not wired:
        print(f"{SAY}: U1 up · no settings command and no pack row names a hook under {ud}/, so there is nothing to move")
        return 0
    merger = read_merger(target, prefix)
    scratch = pathlib.Path(tempfile.mkdtemp(prefix="unattended-dissolve-"))
    try:
        def derive_after(before):
            copy = scratch / "image" / ".claude"
            STEPS.remove_tree(copy.parent)
            copy.mkdir(parents=True)
            for rel in (SETTINGS, PACKS):
                data = (before or {}).get(rel) if before is not None else (
                    (target / rel).read_bytes() if (target / rel).is_file() else None)
                if data is not None:
                    (copy / pathlib.PurePosixPath(rel).name).write_bytes(data)
            run_merges(target, merger, copy / "settings.json", wired, ud, rt, scratch)
            return {rel: (copy / pathlib.PurePosixPath(rel).name).read_bytes() for rel in (SETTINGS, PACKS)}

        after = STEPS.write_before_image(target, STEP_IDS["U1"], derive_after)
        run_merges(target, merger, target / SETTINGS, read_wired_old(target, ud), ud, rt, scratch)
    finally:
        STEPS.remove_tree(scratch)
    for rel in (SETTINGS, PACKS):
        if (target / rel).read_bytes() != after[rel]:
            raise Refusal(f"{rel}: the merges wrote other bytes than the before-image records; remedy: run the "
                          f"step's down, which restores the file or names why it cannot")
    print(f"{SAY}: U1 up · {', '.join(wired)} unwired from {ud}/ and wired as packs from {rt}/")
    return 0


def cmd_u1_witness(target: pathlib.Path, prefix: str) -> int:
    ud, rt = read_kit_dirs(target, prefix)
    wired = read_wired_old(target, ud)
    if wired:
        print(f"{SAY}: U1 witness · {', '.join(wired)} still wired under {ud}/: not applied")
        return 1
    events = read_json(target / PACKS).get("events") or {}
    rows = {r.get("name"): str(r.get("command", "")) for v in events.values() if isinstance(v, list)
            for r in v if isinstance(r, dict)}
    missing = [h for h in HOOKS if f"{rt}/{h}.js" not in rows.get(h, "")]
    if missing:
        print(f"{SAY}: U1 witness · the pack table lists no {', '.join(missing)} pack under {rt}/: not applied")
        return 1
    print(f"{SAY}: U1 witness · no hook is wired under {ud}/ and the four packs are wired under {rt}/: applied")
    return 0


# >>> run_tree_kill_py -- canonical copy: run_tree_kill.py in the gov lib dir (byte-identical; gated)
def run_tree_kill(proc):
    """Kill a timed-out child and what it started, then reap it: `taskkill /T` on Windows, the child's
    own process group on POSIX. Each step is best-effort, because the child may already be gone."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=30)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        proc.kill()
    except OSError:
        pass
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        pass
# <<< run_tree_kill_py


def build_kill_job():
    """`(kernel32, job)`, a Windows job object that ends every process in it once its handle closes, the shape of
    the process monitor's `run_shell`: `taskkill /T` misses what an MSYS shell started. A refusal where none is made."""
    import ctypes
    k32 = ctypes.WinDLL("kernel32")
    k32.CreateJobObjectW.restype = ctypes.c_void_p
    k32.AssignProcessToJobObject.argtypes = (ctypes.c_void_p, ctypes.c_void_p)
    job = ctypes.c_void_p(k32.CreateJobObjectW(None, None))
    limit = (ctypes.c_ubyte * 144)()  # JOBOBJECT_EXTENDED_LIMIT_INFORMATION
    ctypes.c_uint32.from_buffer(limit, 16).value = 0x2000  # KILL_ON_JOB_CLOSE
    if not job or not k32.SetInformationJobObject(job, 9, limit, len(limit)):
        raise Refusal("no job object could be made to bound the command, so it was not started")
    return k32, job


def run_bounded(argv: list[str], cwd: pathlib.Path, env: dict, stderr: int) -> tuple[int, str]:
    """`argv`'s exit and its stdout, or `(124, "")` past `TICK_BOUND_S`, with all it started ended and not its
    own process alone (TOOL-dWellOiledMachine-1019 S2). Its output goes to a file: a pipe is read until the last
    process holding it ends, which no kill of the first one brings. A job that cannot be joined refuses."""
    k32, job = build_kill_job() if os.name == "nt" else (None, None)
    try:
        with tempfile.TemporaryFile("w+", encoding="utf-8", errors="replace") as out:
            proc = subprocess.Popen(argv, cwd=str(cwd), env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=stderr,
                                    **({} if os.name == "nt" else {"start_new_session": True}))
            # ponytail: what the child starts before it joins the job is the tree kill's alone to end
            if job and not k32.AssignProcessToJobObject(job, int(proc._handle)) and proc.poll() is None:
                run_tree_kill(proc)
                raise Refusal(f"{argv[0]}: could not be bounded by a job object, so it was ended")
            try:
                rc = proc.wait(timeout=TICK_BOUND_S)
            except subprocess.TimeoutExpired:
                run_tree_kill(proc)
                return 124, ""
            out.seek(0)
            return rc, out.read()
    finally:
        if job:
            k32.CloseHandle(job)  # ends every process still in it


def run_tick(repo: pathlib.Path, tick: pathlib.Path) -> tuple[int, str]:
    """One `--dry-run` tick over `repo`, bounded: its exit and its stdout; a tick past the bound is 124."""
    argv = STEPS.resolve_shell_argv(["bash", tick.as_posix(), "--repo", repo.as_posix(), "--dry-run"])
    return run_bounded(argv, repo, build_env(), subprocess.DEVNULL)


def cmd_u2_up(_target: pathlib.Path, _prefix: str) -> int:
    print(f"{SAY}: U2 up · writes nothing: the forwarder ships as an engine file")
    return 0


def cmd_u2_witness(target: pathlib.Path, prefix: str) -> int:
    ud, rt = read_kit_dirs(target, prefix)
    with STEPS.build_scratch_dir(prefix="ud-tick-") as td:
        repo = pathlib.Path(td)
        write_record(repo, "phase: BUILDING\nsession: k1\npid: absent\n")
        (repo / CONF).write_text(FX_CONF, encoding="utf-8", newline="\n")
        run_git(repo, "init", "-q", "-b", "main")
        new_rc, new_out = run_tick(repo, target / rt / TICK)
        old_rc, old_out = run_tick(repo, target / ud / TICK)
    if new_rc != 0 or old_rc != new_rc or old_out != new_out:
        print(f"{SAY}: U2 witness · {ud}/{TICK} --dry-run (exit {old_rc}) does not print what {rt}/{TICK} "
              f"--dry-run (exit {new_rc}) prints: not applied")
        return 1
    print(f"{SAY}: U2 witness · {ud}/{TICK} and {rt}/{TICK} print the same {len(new_out.splitlines())} "
          f"line(s) under --dry-run: applied")
    return 0


def derive_conf_after(data: bytes) -> bytes:
    """The conf less every line assigning a retired key and the comment lines directly above each."""
    lines = data.splitlines(keepends=True)
    drop = set()
    for i, line in enumerate(lines):
        if KEY_LINE_RE.match(line):
            drop.add(i)
            j = i - 1
            while j >= 0 and lines[j].lstrip().startswith(b"#"):
                drop.add(j)
                j -= 1
    return b"".join(line for i, line in enumerate(lines) if i not in drop)


def read_held_slugs(target: pathlib.Path) -> list[tuple[str, int]]:
    """Each run record under the memory root reading `phase: HELD`, with how many hold rows owed it a restart."""
    root = "memory"
    conf = target / CONF
    if conf.is_file():
        m = re.search(r'^MEMORY_ROOT="?([^"\s]+)"?\s*$', conf.read_text(encoding="utf-8", errors="replace"), re.M)
        root = m.group(1) if m and STEPS.derive_contained_rel(m.group(1)) else root
    out = []
    for rec in sorted((target / root / "builds").glob("*/RUN.md")):
        text = rec.read_text(encoding="utf-8", errors="replace")
        if re.search(r"^phase: HELD\s*$", text, re.M):
            out.append((rec.parent.name, len(re.findall(r"^.*hold · item .* · resume unattended-resume-", text, re.M))))
    return out


def cmd_u3_up(target: pathlib.Path, _prefix: str) -> int:
    conf = target / CONF
    data = conf.read_bytes() if conf.is_file() else b""
    if derive_conf_after(data) == data:
        print(f"{SAY}: U3 up · {CONF} assigns no retired key, so there is nothing to remove")
    else:
        after = STEPS.write_before_image(target, STEP_IDS["U3"], lambda before: {
            CONF: derive_conf_after((before or {}).get(CONF) if before is not None else conf.read_bytes())})
        conf.write_bytes(after[CONF])
        print(f"{SAY}: U3 up · {CONF} no longer assigns a retired key")
    for slug, n in read_held_slugs(target):
        print(f"unattended: {max(n, 1)} durable task(s) named unattended-resume-{slug.lower()} may remain in your "
              f"harness scheduler; delete them with the tool RESUME_SCHEDULE_DELETE named")
    return 0


def cmd_u3_witness(target: pathlib.Path, _prefix: str) -> int:
    conf = target / CONF
    data = conf.read_bytes() if conf.is_file() else b""
    if derive_conf_after(data) != data:
        print(f"{SAY}: U3 witness · {CONF} still assigns a retired key: not applied")
        return 1
    print(f"{SAY}: U3 witness · {CONF} assigns no retired key: applied")
    return 0


def cmd_down(step: str):
    def run_down(target: pathlib.Path, _prefix: str) -> int:
        restored = STEPS.write_from_before_image(target, STEP_IDS[step])
        print(f"{SAY}: {step} down · restored {', '.join(restored) or 'nothing: no before-image, no up applied'}")
        return 0
    return run_down


# ------------------------------------------------------------------------------------------- the fixture
FX_SLUG = "tRun"
FX_CONF = """MEMORY_ROOT=memory
UNITS_REGION_CUTOFF="2026-08-19"
LANDER="echo land"
BYPASS_BAN="--no-verify"
GATE_CMD="true"
GATE_BOUND="3600"
UNIT_STALL_BOUND="1800"
RESUME_STALE_BOUND="1"
WIRING_CHECK="true"
KEEPALIVE_CREATE="CronCreate"
KEEPALIVE_DELETE="CronDelete"
PHASES_EXTRA=""
DOD_EXTRA=""

# The durable restart carrier, retired by TOOL-dWellOiledMachine-28 S7.
RESUME_SCHEDULE="on"
RESUME_SCHEDULE_CREATE="create_scheduled_task"
RESUME_SCHEDULE_DELETE="delete_scheduled_task"

# The fire delay of a probe hold.
RESUME_SCHEDULE_DELAY="1800"
RESUME_SCHEDULE_LIMIT="6"
"""
FX_STUB_DRIVER = """#!/usr/bin/env bash
printf '%s\\n' "$*" >> "{calls}"
[ "${{1:-}}" = --liveness ] && printf 'phase: BUILDING\\nstate: live\\nsession: k-stop\\nverdict: LIVE\\n'
exit 0
"""
FX_STUB_CLAUDE = """#!/bin/sh
printf 'argv %s\\n' "$*" >> "{log}"
case "$1" in auth) printf '{{"loggedIn": true}}\\n' ;; esac
exit 0
"""


def run_git(d: pathlib.Path, *args: str, date: str | None = None) -> None:
    env = dict(build_env(), GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
    if date:
        env.update(GIT_COMMITTER_DATE=date, GIT_AUTHOR_DATE=date)
    rc, out = run_bounded(["git", *args], d, env, subprocess.STDOUT)
    if rc != 0:
        raise subprocess.CalledProcessError(rc, ["git", *args], out)


def write_record(d: pathlib.Path, facts: str) -> None:
    b = d / "memory" / "builds" / FX_SLUG
    b.mkdir(parents=True, exist_ok=True)
    (b / "README.md").write_text(f"---\nslug: {FX_SLUG}\nnode: a\nopened: 2026-08-01\nstreams: architecture\n"
                                 f"roster: ARCH\nids: ARCH-{FX_SLUG}-1\n---\n\n# {FX_SLUG}\n", encoding="utf-8")
    (b / "RUN.md").write_text(f"# {FX_SLUG} — run state\n\n<!-- run:generated -->\n<!-- /run:generated -->\n\n"
                              f"## Run facts\nwitness: abc\n{facts}run-branch: refs/heads/main\n\n## Parked\n",
                              encoding="utf-8", newline="\n")


def write_fixture(case: str, d: pathlib.Path) -> int:
    if d.exists() and any(d.iterdir()):
        print(f"{SAY}: fixture refused · {d} is not empty", file=sys.stderr)
        return 2
    d.mkdir(parents=True, exist_ok=True)
    prefix = GOV_TOOLS.name
    tools = d / prefix
    shutil.copytree(GOV_TOOLS, tools, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "node_modules"))
    rt = tools / STEPS.resolve_kit_dir("runtime", "dispatch.js", GOV_TOOLS).name
    ud = tools / STEPS.resolve_kit_dir("unattended", "unattended.sh", GOV_TOOLS).name
    # THE PRE-IMAGE: the hooks, their module and fragments back beside the driver, and the tick's logic twice.
    settings = {"hooks": {}}
    for n in HOOKS:
        shutil.copy(rt / f"{n}.js", ud / f"{n}.js")
        frag = json.loads((rt / f"{n}.fragment.json").read_text(encoding="utf-8"))
        (ud / f"{n}.fragment.json").write_text(json.dumps(dict(frag, hook_path=f"{{kit}}/{ud.name}/{n}.js",
                                                                owner="unattended"), indent=2) + "\n", encoding="utf-8")
        settings["hooks"].setdefault(frag["event"], []).append({"matcher": frag["matcher"], "hooks": [
            {"type": "command", "command": f'node "${{CLAUDE_PROJECT_DIR}}/{prefix}/{ud.name}/{n}.js"'}]})
    shutil.copy(rt / "run-lease.js", ud / "run-lease.js")
    shutil.copy(rt / TICK, ud / TICK)
    (d / ".claude").mkdir()
    (d / SETTINGS).write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8", newline="\n")
    (d / CONF).write_text(FX_CONF, encoding="utf-8", newline="\n")
    run_git(d, "init", "-q", "-b", "main")
    run_git(d, "config", "user.email", "t@t.test")
    run_git(d, "config", "user.name", "t")
    run_git(d, "config", "core.autocrlf", "false")
    hour_ago = f"{int(time.time()) - 3600} +0000"
    if case == "renamed-home":
        home = ud.name  # the resolved home, so the receipt's source names no kit directory literally
        ud.rename(tools / "ops-unattended")
        ud = tools / "ops-unattended"
        (d / ".governance").mkdir()
        (d / ".governance" / "install.json").write_text(json.dumps({"files": [
            {"path": f"{prefix}/ops-unattended/unattended.sh", "source": f"{home}/unattended.sh"}]}) + "\n",
            encoding="utf-8")
    if case in ("stop-lease", "mail-notice"):
        calls = (d / "driver.calls").as_posix()
        (ud / "unattended.sh").write_text(FX_STUB_DRIVER.format(calls=calls), encoding="utf-8", newline="\n")
    if case == "stop-lease":
        write_record(d, "phase: BUILDING\nsession: k-stop\npid: absent\n")
    if case.startswith("held-"):
        owed = {"held-past": "unattended-resume-trun · fire 2026-01-01T00:00:00Z",
                "held-future": "unattended-resume-trun · fire 2099-01-01T00:00:00Z",
                "held-owner": "none · owner"}[case]
        write_record(d, f"phase: HELD\nheld-at: 2026-01-01T00:00:00Z\nresume-owed: {owed}\n"
                        f"session: 11111111-2222-3333-4444-555555555555\npid: 999999999\n")
        (d / "bin").mkdir()
        (d / "bin" / "claude").write_text(FX_STUB_CLAUDE.format(log=(d / "stub.log").as_posix()),
                                          encoding="utf-8", newline="\n")
    if case in ("stop-lease", "held-past", "held-future", "held-owner", "mail-notice"):
        shutil.copy(GOV_TOOLS / ud.name / TICK, ud / TICK)  # the forwarder the update lands
    if case == "mail-notice":
        write_record(d, "phase: BUILDING\nsession: k1\npid: absent\n")
        (d / ".claude" / "orientation-card.md").write_text(
            f"card-owner — k1\n\n## route\n- build: {FX_SLUG}\n", encoding="utf-8", newline="\n")
    run_git(d, "add", "-A")
    run_git(d, "commit", "-q", "-m", f"fixture {case}", "--no-verify", date=hour_ago)
    if case == "mail-notice":
        side = d / ".git" / "unattended"
        side.mkdir(parents=True, exist_ok=True)
        stamp = side / f"mail-notice.{FX_SLUG}.log"
        stamp.write_text(json.dumps({"notice": "every-tool-call", "fetch-seconds": 10,
                                     "bash": pathlib.Path(STEPS.resolve_bash()).resolve().as_posix()}) + "\n"
                         + json.dumps({"id": "0123456789ab"}) + "\n", encoding="utf-8", newline="\n")
        old = time.time() - 120
        os.utime(stamp, (old, old))
    print(f"fixture — {case} · {d.as_posix()}")
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["fixture"]:
        if len(argv) != 3 or argv[1] not in CASES:
            sys.stderr.write(f"usage: python unattended_dissolve.py fixture {'|'.join(CASES)} <dir>\n")
            return 2
        return write_fixture(argv[1], pathlib.Path(argv[2]).resolve())
    verbs = {"U1": {"up": cmd_u1_up, "down": cmd_down("U1"), "witness": cmd_u1_witness},
             "U2": {"up": cmd_u2_up, "down": cmd_down("U2"), "witness": cmd_u2_witness},
             "U3": {"up": cmd_u3_up, "down": cmd_down("U3"), "witness": cmd_u3_witness}}
    if len(argv) != 4 or argv[0] not in verbs or argv[1] not in verbs[argv[0]]:
        sys.stderr.write("usage: python unattended_dissolve.py U1|U2|U3 up|down|witness <target> <prefix>\n"
                         "       python unattended_dissolve.py fixture <case> <dir>\n")
        return 2
    prefix = argv[3]
    if prefix not in ("", ".") and STEPS.derive_contained_rel(prefix) is None:
        sys.stderr.write(f"{SAY}: '{prefix}' is not an install prefix inside the target\n")
        return 2
    try:
        return verbs[argv[0]][argv[1]](pathlib.Path(argv[2]).resolve(), prefix)
    except StepNotApplicable as e:
        print(f"{SAY}: {argv[0]} {argv[1]} · does not apply · {e}")
        return 0
    except Refusal as e:
        sys.stderr.write(f"{SAY}: {argv[0]} {argv[1]} refused · {e}\n")
        return 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))

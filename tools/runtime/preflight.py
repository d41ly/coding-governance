#!/usr/bin/env python3
"""preflight.py — the launch preflight between `launch_act` and every act session (TOOL-dWellOiledMachine-37).

`check_launch_preflight(argv, env, harness, workspace, admit_hooks=())` runs inside launch.py's `launch_act` on the
argv and environment it built, before it returns them. A refusal raises launch.py's `LaunchRefused`,
`launch — refused · <rule> · <detail>`, and nothing starts. The rules, in order:

- `skip`: an argv carrying `--bare`, `--safe-mode`, `--dangerously-skip-permissions`,
  `--allow-dangerously-skip-permissions` or `--permission-mode bypassPermissions`, or a `--setting-sources` list
  lacking `project`; an environment carrying a non-empty `CLAUDE_CODE_SIMPLE` or `CLAUDE_CODE_SAFE_MODE`.
- `worktree-pointer` (`check_worktree_pointers`): an absolute path in the workspace's `.git` file or the `gitdir`
  file it points back from is repaired by `git worktree repair --relative-paths`; one still absolute, or a git
  without that option, refuses naming the file. A `.git` directory, a main checkout, holds no pointer and passes; a
  workspace outside any repository refuses. Every later rule reads the workspace's repository top.
- `skip`, for claude-code: any settings source the session loads, the managed, user, project and local settings
  files and each enabled plugin's hook file (PLUGIN_HOOKS), holding `disableAllHooks: true`, `permissions.defaultMode`
  `bypassPermissions`, an `allow` rule on a gated tool (the baseline's `ask` list), or a `PermissionRequest` hook
  other than the dispatcher's. A hook command named in `admit_hooks` passes that last clause only (§8 F4). A source
  that exists and does not parse refuses.
- `untrusted-hook`, for codex: the SHA-256 of every hook file `.codex/hooks.json` wires must appear in the trusted
  set held by the file the adapter's `hook-trust-store` row names; an unmeasured row, an unreadable store or a
  missing hash refuses, naming the row, the store or the hook.

`derive_launch_env(parent_env)` is the one filter `launch_act` builds its environment from: only the names in
`LAUNCH_ENV_ALLOW` pass, so the parent's messaging token, entrypoint, session variables, every other `CLAUDE_*`,
`ANTHROPIC_API_KEY` and every `GOV_SECRET_*` never reach an act; a caller adds its own keys after it.

`run_with_credentials(start, classes=None, refs=None)` tries the act's credential classes in order, `classes`
defaulting to `runtime.act-auth` read by `policy.py get` as a bounded process (its refusal, or no policy kit,
refuses the launch, `launch — refused · act-auth · <why>`). `setup-token` and `api-key` read the reference
`refs[<class>]`, the roles kit's `act_<class>` or a role's own `act_<class>_<role>` (TOOL-dWellOiledMachine-56 S3), a
class handed none reading absent, through secret_scan.py's `read_secret_ref`, and hand the value
to `start` only as `CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY`; `oauth-shared` hands nothing. `start(extra)`
-> `(started, text)`. An absent value, or a failure `derive_auth_failure` reads `expired` or `rejected`, moves on; a
`transient` one relaunches the same class up to `AUTH_TRANSIENT_ATTEMPTS` times, counted apart from
`RESUME_ATTEMPTS`. Each step prints `credential — <class> · <outcome>`; no class left prints and raises
`launch — refused · no-credential`. gov reads and copies no credential file.

    python preflight.py --fixture [--plant skip|trust|env|credentials|pointer]
                         the planted cases over a scratch repository under the host temp directory; exit 1 a FAIL
    python preflight.py --live
                         one short act per credential class the real store on this node holds under the reference
                         the fixture role's `read_role_act` names, each outcome printed, never a value; exit 3 when
                         the store holds none

WHAT IT DOES NOT CHECK: a flag or variable the harness renames after its help text was measured; that a hook
command naming `dispatch.js` is the dispatcher; settings an enabled plugin declares outside its PLUGIN_HOOKS file;
Codex hooks wired outside the workspace's `.codex/hooks.json`; that `AUTH_FAILURE_CLASSES` match a binary's real
start-failure text, UNVERIFIED until `--live` records each class's text.
"""
import hashlib
import json
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
GIT_BOUND = 60  # seconds a git call may take
LAUNCH_ENV_ALLOW = ("PATH", "HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "SYSTEMROOT", "SystemDrive", "COMSPEC",
                    "PATHEXT", "TEMP", "TMP", "TMPDIR", "LANG", "LC_ALL", "TERM", "USER", "USERNAME", "LOGNAME",
                    "SHELL")
SKIP_FLAGS = ("--bare", "--safe-mode", "--dangerously-skip-permissions", "--allow-dangerously-skip-permissions")
SKIP_VARS = ("CLAUDE_CODE_SIMPLE", "CLAUDE_CODE_SAFE_MODE")
DISPATCHER = '/dispatch.js"'  # the dispatcher entry's spelling, as the wiring check reads it
MANAGED_SETTINGS = {"win32": (r"C:\Program Files\ClaudeCode\managed-settings.json",
                              r"C:\ProgramData\ClaudeCode\managed-settings.json"),
                    "darwin": ("/Library/Application Support/ClaudeCode/managed-settings.json",),
                    "linux": ("/etc/claude-code/managed-settings.json",)}
CODEX_HOOKS = (".codex", "hooks.json")
PLUGIN_HOOKS = ("hooks", "hooks.json")  # an installed plugin's hook file, under its installPath
CREDENTIAL_VARS = {"setup-token": "CLAUDE_CODE_OAUTH_TOKEN", "api-key": "ANTHROPIC_API_KEY"}
# The start-failure text of each class, first match wins and no match is `rejected` (§8 F3). UNVERIFIED until the
# live arm records each class's text on a binary.
AUTH_FAILURE_CLASSES = (("expired", re.compile(r"expired", re.I)),
                        ("rejected", re.compile(r"invalid|unauthori[sz]ed|\b40[13]\b|forbidden|revoked", re.I)),
                        ("transient", re.compile(r"overloaded|\b5\d\d\b|rate.?limit|\b429\b|timed? ?out|ECONNRESET|"
                                                 r"ETIMEDOUT|temporarily|try again|refresh", re.I)))
AUTH_TRANSIENT_ATTEMPTS = 2  # PINNED 2026-12-08: the contended OAuth refresh resolved on one retry


def build_preflight_refusal(rule, detail):
    """-> the LaunchRefused `launch — refused · <rule> · <detail>`."""
    import launch
    return launch.LaunchRefused(f"launch — refused · {rule} · {detail}")


def derive_launch_env(parent_env):
    """-> the names of `parent_env` in LAUNCH_ENV_ALLOW, compared without case on Windows, and nothing else."""
    fold = (lambda k: k.upper()) if os.name == "nt" else (lambda k: k)
    allow = {fold(n) for n in LAUNCH_ENV_ALLOW}
    return {k: v for k, v in parent_env.items() if fold(k) in allow}


def check_argv_skip(argv):
    """-> the skipping flag `argv` carries, with its value where it has one, or None."""
    for i, arg in enumerate(argv):
        flag, eq, value = str(arg).partition("=")
        if flag in SKIP_FLAGS:
            return flag
        if flag in ("--permission-mode", "--setting-sources"):
            value = value if eq else str(argv[i + 1]) if i + 1 < len(argv) else ""
            if flag == "--permission-mode" and value == "bypassPermissions":
                return f"{flag} {value}"
            if flag == "--setting-sources" and "project" not in [s.strip() for s in value.split(",")]:
                return f"{flag} {value}"
    return None


def check_env_skip(env):
    """-> `<NAME>=<value>` of the first non-empty SKIP_VARS variable `env` carries, or None."""
    upper = {str(k).upper(): v for k, v in env.items()}
    return next((f"{n}={upper[n]}" for n in SKIP_VARS if upper.get(n)), None)


def check_absolute(text):
    return pathlib.PurePosixPath(text).is_absolute() or pathlib.PureWindowsPath(text).is_absolute()


def run_git(*args):
    """`git <args>` through the `git` PATH resolves, PATHEXT included -> the completed process."""
    return subprocess.run([shutil.which("git") or "git", *args], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", stdin=subprocess.DEVNULL, timeout=GIT_BOUND)


def read_worktree_pointers(top):
    """-> [(file, its path)] of the `.git` file at `top` and the `gitdir` file it points back from."""
    dotgit = top / ".git"
    try:
        text = dotgit.read_text(encoding="utf-8").strip()
    except OSError as exc:
        raise build_preflight_refusal("worktree-pointer", f"{dotgit.as_posix()} is unreadable: {exc.strerror}") from None
    if not text.startswith("gitdir:"):
        raise build_preflight_refusal("worktree-pointer", f"{dotgit.as_posix()} holds no gitdir: line")
    pointer = text[len("gitdir:"):].strip()
    back = (pathlib.Path(pointer) if check_absolute(pointer) else top / pointer) / "gitdir"
    try:
        return [(dotgit, pointer), (back, back.read_text(encoding="utf-8").strip())]
    except OSError as exc:
        raise build_preflight_refusal("worktree-pointer", f"{back.as_posix()} is unreadable: {exc.strerror}") from None


def check_worktree_pointers(workspace):
    """S7: the workspace's worktree pointers relative, repaired where absolute -> the repository top."""
    p = run_git("-C", str(workspace), "rev-parse", "--show-toplevel")
    if p.returncode != 0 or not p.stdout.strip():
        raise build_preflight_refusal("worktree-pointer", f"{pathlib.Path(workspace).as_posix()} is in no git repository")
    top = pathlib.Path(p.stdout.strip())
    if (top / ".git").is_dir():
        return top
    bad = [f for f, v in read_worktree_pointers(top) if check_absolute(v)]
    if not bad:
        return top
    p = run_git("-C", str(top), "worktree", "repair", "--relative-paths")
    if p.returncode != 0:
        why = ((p.stderr or "").strip().splitlines() or [f"exit {p.returncode}"])[-1]
        raise build_preflight_refusal("worktree-pointer", f"{bad[0].as_posix()} holds an absolute path, and "
                                      f"git worktree repair --relative-paths failed: {why}")
    bad = [f for f, v in read_worktree_pointers(top) if check_absolute(v)]
    if bad:
        raise build_preflight_refusal("worktree-pointer", f"{bad[0].as_posix()} still holds an absolute path after "
                                      "git worktree repair --relative-paths")
    return top


def read_json_source(path, rule):
    """-> the JSON object at `path`, or None where it is absent; one that does not parse refuses under `rule`."""
    try:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return None
    except (OSError, ValueError) as exc:
        raise build_preflight_refusal(rule, f"{pathlib.Path(path).as_posix()} is unreadable: {exc}") from None
    if not isinstance(data, dict):
        raise build_preflight_refusal(rule, f"{pathlib.Path(path).as_posix()} is not a JSON object")
    return data


def resolve_home(env):
    """The home the act session reads its user settings from: `env`'s, else this process's."""
    names = ("USERPROFILE", "HOME") if os.name == "nt" else ("HOME", "USERPROFILE")
    upper = {str(k).upper(): v for k, v in env.items()}
    return pathlib.Path(next((upper[n] for n in names if upper.get(n)), None) or pathlib.Path.home())


def read_settings_sources(top, env):
    """-> [(path, mapping)] of every settings source a claude-code session at `top` loads that exists."""
    home = resolve_home(env)
    files = [*MANAGED_SETTINGS.get(sys.platform, ()), home / ".claude" / "settings.json",
             top / ".claude" / "settings.json", top / ".claude" / "settings.local.json"]
    out = [(pathlib.Path(f), d) for f in files for d in [read_json_source(f, "skip")] if d is not None]
    # ponytail: a plugin enabled in any source counts, a later source's `false` included: over-reading fails closed
    enabled = sorted({n for _p, d in out if isinstance(d.get("enabledPlugins"), dict)
                      for n, on in d["enabledPlugins"].items() if on is True})
    if enabled:
        installed = read_json_source(home / ".claude" / "plugins" / "installed_plugins.json", "skip") or {}
        rows = installed.get("plugins") if isinstance(installed.get("plugins"), dict) else {}
        for name in enabled:
            for row in rows.get(name) or []:
                if isinstance(row, dict) and row.get("installPath"):
                    hooks = pathlib.Path(row["installPath"]).joinpath(*PLUGIN_HOOKS)
                    data = read_json_source(hooks, "skip")
                    if data is not None:
                        out.append((hooks, data))
    return out


def derive_hook_commands(data, event=None):
    """-> every hook command `data`'s `hooks` table wires, on `event` only where one is named."""
    hooks = data.get("hooks") if isinstance(data.get("hooks"), dict) else {}
    out = []
    for ev, groups in hooks.items():
        if event is not None and ev != event:
            continue
        for group in groups if isinstance(groups, list) else []:
            for h in (group.get("hooks") if isinstance(group, dict) else None) or []:
                out.append(str(h.get("command", "")) if isinstance(h, dict) else "")
    return out


def check_settings_source(path, data, gated, admit_hooks=()):
    """-> the first `skip` detail one settings source holds, naming its file and key, or None."""
    where = pathlib.Path(path).as_posix()
    if data.get("disableAllHooks") is True:
        return f"{where} disableAllHooks true"
    perms = data.get("permissions") if isinstance(data.get("permissions"), dict) else {}
    if perms.get("defaultMode") == "bypassPermissions":
        return f"{where} permissions.defaultMode bypassPermissions"
    allow = perms.get("allow") if isinstance(perms.get("allow"), list) else []
    rule = next((r for r in allow if str(r).split("(", 1)[0] in gated), None)
    if rule is not None:
        return f"{where} permissions.allow {rule}"
    cmd = next((c for c in derive_hook_commands(data, "PermissionRequest")
                if DISPATCHER not in c and c not in admit_hooks), None)
    return None if cmd is None else f"{where} hooks.PermissionRequest {cmd}"


def resolve_hook_file(command, top):
    """The file a hook command runs: its first argument naming a file, the command itself where none does."""
    try:
        words = [w.strip('"') for w in shlex.split(command, posix=os.name != "nt")]
    except ValueError:
        return None
    paths = [pathlib.Path(w) if check_absolute(w) else top / w for w in words]
    return next((p for p in paths[1:] if p.is_file()), paths[0] if paths and paths[0].is_file() else None)


def check_codex_hooks(top):
    """S3: every hook file the workspace's Codex hook configuration wires hashes into the trusted set."""
    import harness
    try:
        row = harness.read_capability("codex", "hook-trust-store")
    except ValueError as exc:
        raise build_preflight_refusal("untrusted-hook", str(exc)) from None
    if not row:
        raise build_preflight_refusal("untrusted-hook", "the codex hook-trust-store row is unmeasured, so no hook is trusted")
    store = pathlib.Path(os.path.expanduser(str(row["value"])))
    try:
        trusted = {h.lower() for h in re.findall(r"\b[0-9a-fA-F]{64}\b", store.read_text(encoding="utf-8", errors="replace"))}
    except OSError as exc:
        raise build_preflight_refusal("untrusted-hook", f"the trust store {store.as_posix()} is unreadable: "
                                      f"{exc.strerror}") from None
    config = top.joinpath(*CODEX_HOOKS)
    for cmd in derive_hook_commands(read_json_source(config, "untrusted-hook") or {}):
        path = resolve_hook_file(cmd, top)
        if path is None:
            raise build_preflight_refusal("untrusted-hook", f"{cmd} in {config.as_posix()} names no hook file to hash")
        if hashlib.sha256(path.read_bytes()).hexdigest() not in trusted:
            raise build_preflight_refusal("untrusted-hook", f"{path.as_posix()} is not in the trusted set {store.as_posix()}")


def check_launch_preflight(argv, env, harness, workspace, admit_hooks=()):
    """S1: refuse a skipping launch, an unrepaired worktree pointer, a skipping settings source (claude-code) or an
    untrusted hook (codex), raising LaunchRefused. `workspace` None is the working directory."""
    hit = check_argv_skip(argv) or check_env_skip(env)
    if hit:
        raise build_preflight_refusal("skip", hit)
    top = check_worktree_pointers(workspace if workspace is not None else os.getcwd())
    if harness == "codex":
        check_codex_hooks(top)
    elif harness == "claude-code":
        import launch
        gated = launch.read_baseline_ask()
        for path, data in read_settings_sources(top, env):
            hit = check_settings_source(path, data, gated, tuple(admit_hooks))
            if hit:
                raise build_preflight_refusal("skip", hit)
    else:  # deny by default: a harness no rule here reads
        raise build_preflight_refusal("skip", f"harness {harness} has no preflight")


def read_act_auth():
    """-> `runtime.act-auth`, one member per line of `policy.py get` in the working directory's repository."""
    import launch
    try:
        kit = launch.resolve_kit_dir("policy", "policy.py", HERE)
    except LookupError as exc:
        raise build_preflight_refusal("act-auth", f"no policy kit: {exc}") from None
    try:
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", "runtime.act-auth"], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                           timeout=launch.GET_BOUND)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise build_preflight_refusal("act-auth", f"policy.py get did not finish: {type(exc).__name__}") from None
    if p.returncode != 0:
        raise build_preflight_refusal("act-auth", ((p.stderr or "").strip().splitlines()
                                                   or [f"policy.py get exited {p.returncode}"])[-1])
    return [ln.strip() for ln in p.stdout.splitlines() if ln.strip()]


def derive_auth_failure(text):
    """-> `expired`, `rejected` or `transient` for a start failure's text; `rejected` where no pattern matches."""
    return next((cls for cls, rx in AUTH_FAILURE_CLASSES if rx.search(text or "")), "rejected")


def run_with_credentials(start, classes=None, refs=None):
    """S5: `start(extra_env)` -> `(started, text)` tried per class in order -> `(class, text)` of the start.
    Raises LaunchRefused `no-credential` when no class is left."""
    import secret_scan
    classes = read_act_auth() if classes is None else list(classes)
    refs = refs or {}
    for cls in classes:
        extra = {}
        if cls in CREDENTIAL_VARS:
            ref = refs.get(cls)   # a class handed no reference reads absent, never its own name (56 S3)
            value = secret_scan.read_secret_ref(ref) if ref else None
            if not value:
                print(f"credential — {cls} · absent", flush=True)
                continue
            extra = {CREDENTIAL_VARS[cls]: value}
        elif cls != "oauth-shared":
            raise build_preflight_refusal("act-auth", f"{cls} is no credential class")
        retries = 0
        while True:
            started, text = start(extra)
            if started:
                print(f"credential — {cls} · started", flush=True)
                return cls, text
            outcome = derive_auth_failure(text)
            print(f"credential — {cls} · {outcome}", flush=True)
            if outcome != "transient" or retries >= AUTH_TRANSIENT_ATTEMPTS:
                break
            retries += 1
    print("launch — refused · no-credential", flush=True)
    raise build_preflight_refusal("no-credential", "no credential class started the act")


# ------------------------------------------------------------------------------------------ the fixture
STUB = r'''import hashlib, json, os, pathlib, sys
top = pathlib.Path(__file__).parent
token = os.environ.get("CLAUDE_CODE_OAUTH_TOKEN")
with open(top / "stub.log", "a", encoding="utf-8") as fh:
    fh.write(json.dumps({"env": sorted(os.environ), "argv": sys.argv[1:],
                         "token": hashlib.sha256(token.encode()).hexdigest() if token else None}) + "\n")
plan = top / "plan"
steps = plan.read_text(encoding="utf-8").split() if plan.exists() else []
plan.write_text(" ".join(steps[1:]), encoding="utf-8")
step = steps[0] if steps else "ok"
FAIL = {"expired": "OAuth token has expired", "rejected": "Invalid API key", "transient": "API Error: 529 Overloaded"}
if step in FAIL:
    print(FAIL[step])
    sys.exit(1)
print(json.dumps({"type": "result", "subtype": "success"}))
'''
GIT_STUB = r'''import subprocess, sys
if "--relative-paths" in sys.argv:
    print("error: unknown option `relative-paths'", file=sys.stderr)
    sys.exit(129)
sys.exit(subprocess.call([%r, *sys.argv[1:]]))
'''
ORDER = {"role": "fx", "fan": 2, "text": "x"}  # fan 2 is in-session under every value: no policy read
PLANTS = ("skip", "trust", "env", "credentials", "pointer")


class Fixture:
    """A scratch repository `r` on main, its home `h`, a stub `claude` first on PATH, under the host temp directory."""

    def __init__(self):
        import tempfile
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="pf-"))
        self.repo, self.home, self.bin = self.top / "r", self.top / "h", self.top / "b"
        for d in (self.repo, self.home / ".claude", self.bin):
            d.mkdir(parents=True)
        self.write_shim(self.bin / "claude", self.top / "stub.py", STUB)
        self.project = {"hooks": {"PermissionRequest": [{"matcher": "Bash", "hooks": [{"type": "command", "command":
                        'node "${CLAUDE_PROJECT_DIR}/%s/dispatch.js" PermissionRequest' % HERE.name}]}]}}
        self.write_json(self.repo / ".claude" / "settings.json", self.project)
        self.init_repo(self.repo, "")
        self.base = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                         PATH=str(self.bin) + os.pathsep + os.environ.get("PATH", ""))

    def write_shim(self, path, script, text):
        script.write_text(text, encoding="utf-8")
        if os.name == "nt":
            path.with_suffix(".cmd").write_text('@"%s" "%s" %%*\r\n' % (sys.executable, script), encoding="utf-8")
        else:
            path.write_text('#!/bin/sh\nexec "%s" "%s" "$@"\n' % (sys.executable, script), encoding="utf-8")
            path.chmod(0o755)

    def write_json(self, path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data), encoding="utf-8", newline="\n")

    def run_git(self, *args, cwd=None):
        return subprocess.run(["git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *args],
                              cwd=cwd or self.repo, capture_output=True, text=True, encoding="utf-8", errors="replace",
                              stdin=subprocess.DEVNULL, timeout=GIT_BOUND)

    def init_repo(self, repo, extra):
        """A repository at `repo` whose one commit on main holds `.governance/policy.toml`: `env-injected` and
        `extra`, read by `policy.py get` there, with no earlier valid revision to fall back on."""
        (repo / ".governance").mkdir(parents=True)
        (repo / ".governance" / "policy.toml").write_text('[runtime]\nsecret-home = "env-injected"\n' + extra,
                                                          encoding="utf-8", newline="\n")
        for args in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main"), ("add", "-A"),
                     ("commit", "-q", "--no-verify", "-m", "policy")):
            self.run_git(*args, cwd=repo)

    def run_stub(self, argv, env):
        exe = shutil.which(argv[0], path=env.get("PATH")) or argv[0]
        p = subprocess.run([exe, *argv[1:]], env=env, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL, timeout=120)
        return p.returncode == 0, p.stdout + p.stderr

    def read_stub_log(self):
        try:
            return [json.loads(ln) for ln in (self.top / "stub.log").read_text(encoding="utf-8").splitlines() if ln]
        except OSError:
            return []

    def run_launch(self, parent=None, workspace=None, admit=()):
        """One launch through `launch_act`: its refusal line, or `started` once the stub ran."""
        import launch
        try:
            argv, env, _b = launch.launch_act("item.preflight", ORDER, "claude-code", parent or self.base,
                                              workspace=workspace or self.repo, admit_hooks=admit)
        except launch.LaunchRefused as exc:
            return str(exc)
        return "started" if self.run_stub(argv, env)[0] else "stub failed"

    def run_direct(self, argv, env, harness="claude-code", admit=()):
        """`check_launch_preflight` called directly: its refusal line, or `started` once the stub ran."""
        import launch
        try:
            check_launch_preflight(argv, env, harness, self.repo, admit)
        except launch.LaunchRefused as exc:
            return str(exc)
        return "started" if harness != "claude-code" or self.run_stub(argv, env)[0] else "stub failed"

    def remove(self):
        def set_writable(func, path, _exc):   # git writes its objects read-only on Windows
            os.chmod(path, 0o700)
            func(path)
        shutil.rmtree(self.top, onexc=set_writable)


def run_plant_skip(fx, check):
    """AC1: each skipping flag, variable and settings source refused; the clean launch and an admitted hook pass."""
    import launch
    got = fx.run_launch()
    check("AC1 the clean launch passes and starts the stub", got == "started", got)
    argv, env, _b = launch.launch_act("item.preflight", ORDER, "claude-code", fx.base, workspace=fx.repo)
    for flag in (["--bare"], ["--safe-mode"], ["--dangerously-skip-permissions"],
                 ["--permission-mode", "bypassPermissions"], ["--setting-sources", "user"]):
        got = fx.run_direct(argv + flag, env)
        check(f"AC1 {' '.join(flag)} is refused naming it",
              got == f"launch — refused · skip · {' '.join(flag)}", got)
    got = fx.run_direct(argv, dict(env, CLAUDE_CODE_SIMPLE="1"))
    check("AC1 CLAUDE_CODE_SIMPLE=1 is refused naming it", got == "launch — refused · skip · CLAUDE_CODE_SIMPLE=1", got)
    project, local = fx.repo / ".claude" / "settings.json", fx.repo / ".claude" / "settings.local.json"
    user = fx.home / ".claude" / "settings.json"
    second = {"hooks": {"PermissionRequest": [{"hooks": [{"type": "command", "command": "python second.py"}]}]}}
    for name, path, data, admit, want in (
            ("a project file holding disableAllHooks: true", project, dict(fx.project, disableAllHooks=True), (),
             f"{project.as_posix()} disableAllHooks true"),
            ("a local file allowing Bash(git fetch *)", local, {"permissions": {"allow": ["Bash(git fetch *)"]}}, (),
             f"{local.as_posix()} permissions.allow Bash(git fetch *)"),
            ("a user file adding a second PermissionRequest hook", user, second, (),
             f"{user.as_posix()} hooks.PermissionRequest python second.py"),
            ("the user file's second hook, admitted", user, second, ("python second.py",), None),
            ("the admitted user file with disableAllHooks: true", user, dict(second, disableAllHooks=True),
             ("python second.py",), f"{user.as_posix()} disableAllHooks true")):
        fx.write_json(path, data)
        got = fx.run_launch(admit=admit)
        if path == project:
            fx.write_json(project, fx.project)
        else:
            path.unlink()
        ok = got == "started" if want is None else got.startswith("launch — refused · skip · ") and want in got
        check(f"AC1 {name} is {'started' if want is None else 'refused naming its file and key'}", ok, got)


def run_plant_trust(fx, check):
    """AC2: a Codex workspace's two wired hooks trusted by hash; one edited byte, or the shipped unmeasured row, refuses."""
    import harness
    hooks = {"hooks": {"PreToolUse": [{"hooks": [{"type": "command", "command": "python hook-a.py"}]}],
                       "Stop": [{"hooks": [{"type": "command", "command": "python hook-b.py"}]}]}}
    fx.write_json(fx.repo.joinpath(*CODEX_HOOKS), hooks)
    for name in ("hook-a.py", "hook-b.py"):
        (fx.repo / name).write_text(f"print('{name}')\n", encoding="utf-8", newline="\n")
    store = fx.top / "trusted.txt"
    store.write_text("".join(hashlib.sha256((fx.repo / n).read_bytes()).hexdigest() + "\n"
                             for n in ("hook-a.py", "hook-b.py")), encoding="utf-8")
    os.environ.pop("GOV_HARNESS_TABLES", None)
    shipped = harness.resolve_table_path("codex").read_text(encoding="utf-8")
    row = 'name = "hook-trust-store"\nvalue = "unmeasured"\n'
    tables = fx.top / "t"
    tables.mkdir()
    (tables / "codex.toml").write_text(shipped.replace(row, 'name = "hook-trust-store"\nvalue = "%s"\nmeasured-on = '
                                                       '"2026-12-13"\nbinary-version = "0.0.0"\n' % store.as_posix()),
                                       encoding="utf-8")
    argv, env = ["codex", "exec", "x"], derive_launch_env(fx.base)
    got = fx.run_direct(argv, env, "codex")
    check("AC2 the shipped codex table lands hook-trust-store unmeasured, and it refuses",
          row in shipped and got.startswith("launch — refused · untrusted-hook · ") and "unmeasured" in got, got)
    os.environ["GOV_HARNESS_TABLES"] = str(tables)
    try:
        got = fx.run_direct(argv, env, "codex")
        check("AC2 both wired hooks hashed into the planted store raise nothing", got == "started", got)
        with open(fx.repo / "hook-a.py", "ab") as fh:
            fh.write(b"#")
        got = fx.run_direct(argv, env, "codex")
        check("AC2 hook-a.py changed by one byte is refused naming it",
              got.startswith("launch — refused · untrusted-hook · ") and "hook-a.py" in got, got)
    finally:
        os.environ.pop("GOV_HARNESS_TABLES", None)


def run_plant_env(fx, check):
    """AC3: the parent's messaging token, entrypoint, session id and API key never reach the stub; PATH does."""
    planted = ("CLAUDE_CODE_MESSAGING_TOKEN", "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_CODE_SESSION_ID", "ANTHROPIC_API_KEY")
    parent = dict(fx.base, **{k: "planted" for k in planted})
    got = fx.run_launch(parent)
    seen = {k.upper() for k in (fx.read_stub_log() or [{"env": []}])[-1]["env"]}
    allow = {n.upper() for n in LAUNCH_ENV_ALLOW} | {"GOV_SESSION_KIND"}
    leaked = sorted(k.upper() for k in parent if k.upper() in seen and k.upper() not in allow)
    check("AC3 the stub's environment holds none of the planted four and holds PATH",
          got == "started" and not any(k in seen for k in planted) and "PATH" in seen, (got, sorted(seen)))
    check("AC3 no parent variable outside LAUNCH_ENV_ALLOW reaches the act", got == "started" and not leaked, leaked)


def run_plant_credentials(fx, check):
    """AC4: setup-token absent, expired, rejected and transient twice then admitted, under `env-injected`."""
    import contextlib
    import io
    import launch
    import secret_scan
    var, value = secret_scan.derive_env_name("fx-setup-token"), "fx-planted-token"
    refs = {"setup-token": "fx-setup-token"}
    os.environ["RESUME_ATTEMPTS"] = "6"

    def run_start(extra):
        argv, env, _b = launch.launch_act("item.preflight", ORDER, "claude-code", fx.base, workspace=fx.repo)
        return fx.run_stub(argv, dict(env, **extra))

    def run_order(plan, held=True):
        (fx.top / "plan").write_text(" ".join(plan), encoding="utf-8")
        if held:
            os.environ[var] = value
        else:
            os.environ.pop(var, None)
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                cls = run_with_credentials(run_start, None, refs)[0]
        except launch.LaunchRefused as exc:
            cls = str(exc)
        return cls, [ln for ln in buf.getvalue().splitlines() if ln.startswith(("credential — ", "launch — "))]

    moved = ["credential — oauth-shared · started"]
    for name, plan, held, want in (("absent", ["ok"], False, ["credential — setup-token · absent"] + moved),
                                   ("expired", ["expired", "ok"], True, ["credential — setup-token · expired"] + moved),
                                   ("rejected", ["rejected", "ok"], True, ["credential — setup-token · rejected"] + moved)):
        cls, lines = run_order(plan, held)
        check(f"AC4 setup-token {name} moves to oauth-shared", cls == "oauth-shared" and lines == want, (cls, lines))
    cls, lines = run_order(["transient", "transient", "ok"])
    token = (fx.read_stub_log() or [{}])[-1].get("token")
    check("AC4 transient twice relaunches setup-token twice, then starts on it, RESUME_ATTEMPTS unchanged",
          cls == "setup-token" and lines == ["credential — setup-token · transient"] * 2 + ["credential — setup-token · started"]
          and os.environ.get("RESUME_ATTEMPTS") == "6", (cls, lines))
    check(f"AC4 the started act holds the value read from {var} under env-injected",
          token == hashlib.sha256(value.encode()).hexdigest(), token)
    cls, lines = run_order(["transient", "transient", "transient", "ok"])
    check("AC4 a third transient failure moves on to oauth-shared", cls == "oauth-shared"
          and lines == ["credential — setup-token · transient"] * 3 + moved, (cls, lines))
    cls, lines = run_order(["expired", "expired"])
    check("AC4 no class left refuses the launch", cls.startswith("launch — refused · no-credential")
          and lines[-1] == "launch — refused · no-credential", (cls, lines))
    bad = fx.top / "p"   # its own repository: a valid earlier revision would be read instead
    fx.init_repo(bad, 'act-auth = ["api-key", "setup-token"]\n')
    os.chdir(bad)
    try:
        cls, lines = run_order(["ok"])
    finally:
        os.chdir(fx.repo)
    check("AC4 a policy listing api-key first refuses the launch before any class is tried",
          cls.startswith("launch — refused · act-auth · ") and "must be last" in cls and not lines, (cls, lines))
    pattern = "." + "credentials" + ".json"   # spelled apart, so this file holds no hit
    p = subprocess.run(["git", "grep", "-n", pattern, "--", HERE.parent.name], cwd=HERE.parent.parent, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=GIT_BOUND)
    check("AC4 git grep finds no credential file named under the tool root", p.returncode == 1 and not p.stdout,
          (p.returncode, p.stdout[:300]))


def run_plant_pointer(fx, check):
    """AC6: an absolute worktree pointer repaired relative before the launch; a git without the option refuses."""
    wt = fx.top / "w"
    fx.run_git("-c", "worktree.useRelativePaths=false", "worktree", "add", "-q", "-b", "wt", str(wt))
    dotgit = wt / ".git"
    before = dotgit.read_text(encoding="utf-8").strip() if dotgit.is_file() else ""
    got = fx.run_launch(workspace=wt)
    after = dotgit.read_text(encoding="utf-8").strip()
    check("AC6 an absolute .git pointer reads gitdir: ../ afterwards and the launch passes",
          check_absolute(before[len("gitdir:"):].strip()) and after.startswith("gitdir: ../") and got == "started",
          (before, after, got))
    admin = (wt / after[len("gitdir:"):].strip()).resolve()
    for path, text in ((dotgit, f"gitdir: {admin.as_posix()}\n"), (admin / "gitdir", f"{dotgit.as_posix()}\n")):
        with open(path, "r+", encoding="utf-8", newline="\n") as fh:   # r+: Windows refuses truncating a hidden .git
            fh.write(text)
            fh.truncate()
    stub_bin = fx.top / "g"
    stub_bin.mkdir()
    fx.write_shim(stub_bin / "git", fx.top / "git_stub.py", GIT_STUB % (shutil.which("git") or "git"))
    saved = os.environ["PATH"]
    os.environ["PATH"] = str(stub_bin) + os.pathsep + saved
    try:
        got = fx.run_launch(workspace=wt)
    finally:
        os.environ["PATH"] = saved
    check("AC6 with git rejecting --relative-paths the launch is refused naming the pointer",
          got.startswith("launch — refused · worktree-pointer · ") and ".git" in got, got)
    import launch
    try:
        check_launch_preflight(["claude", "-p", "x"], {}, "claude-code", fx.home)
        got = "passed"
    except launch.LaunchRefused as exc:
        got = str(exc)
    check("S7 a workspace outside any repository is refused", got.startswith("launch — refused · worktree-pointer · ")
          and "in no git repository" in got, got)


def run_fixture(plants):
    """Each plant over one scratch fixture: `preflight: PASS`, exit 0, or one `preflight: FAIL` line per failure, exit 1."""
    sys.path.insert(0, str(HERE))
    bad, seen = [], []

    def check(case, ok, got=""):
        seen.append(case)
        print("preflight: %s · %s%s" % ("ok" if ok else "FAIL", case, "" if ok else " · %s" % (got,)), flush=True)
        if not ok:
            bad.append(case)

    for k in [k for k in os.environ if k.startswith(("GIT_", "GOV_"))]:
        del os.environ[k]
    saved, cwd = dict(os.environ), os.getcwd()
    fx = Fixture()
    try:
        os.chdir(fx.repo)
        runs = {"skip": run_plant_skip, "trust": run_plant_trust, "env": run_plant_env,
                "credentials": run_plant_credentials, "pointer": run_plant_pointer}
        for plant in plants:
            try:
                runs[plant](fx, check)
            except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
                check(f"the {plant} plant ran", False, f"{type(exc).__name__}: {exc}")
    finally:
        os.chdir(cwd)
        os.environ.clear()
        os.environ.update(saved)
        fx.remove()
    print("preflight: %s — %d case(s) · %d failed" % ("FAIL" if bad else "PASS", len(seen), len(bad)))
    return 1 if bad else 0


def run_live():
    """S8's live arm: one short act per class whose credential this node's store holds, each outcome printed."""
    sys.path.insert(0, str(HERE))
    import launch
    import secret_scan
    claude = shutil.which("claude")
    if claude is None:
        print("preflight — live NOT RUN · no claude on PATH")
        return 3
    version = (subprocess.run([claude, "--version"], capture_output=True, text=True, encoding="utf-8", errors="replace",
                              stdin=subprocess.DEVNULL, timeout=60).stdout.split() or ["?"])[0]
    try:
        refs = dict(launch.read_role_act(ORDER["role"])[1])
    except launch.LaunchRefused as exc:
        print(f"preflight — live NOT RUN · {exc}")
        return 2
    held = [c for c, ref in refs.items() if c in CREDENTIAL_VARS and ref and secret_scan.read_secret_ref(ref)]
    if not held:
        print(f"preflight — live NOT RUN · the store holds no credential of {', '.join(CREDENTIAL_VARS)}")
        return 3

    def run_start(extra):
        argv, env, _b = launch.launch_act("item.preflight-live", dict(ORDER, text="Reply with the word ok."),
                                          "claude-code", dict(os.environ))
        p = subprocess.run([claude, *argv[1:], "--max-turns", "1"], env=dict(env, **extra), capture_output=True,
                           text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=600)
        text = (p.stdout + p.stderr).strip()
        if p.returncode != 0:
            print(f"preflight — live · start failure text · {text[:300]}", flush=True)
        return p.returncode == 0, text

    for cls in held:
        try:
            run_with_credentials(run_start, [cls], {cls: refs[cls]})
            outcome = "started"
        except launch.LaunchRefused as exc:
            outcome = str(exc)
        print(f"preflight — live · {cls} · {outcome} · claude {version}", flush=True)
    return 0


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv == ["--live"]:
        return run_live()
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant" and argv[2] in PLANTS)):
        return run_fixture(PLANTS if len(argv) == 1 else (argv[2],))
    print("usage: python preflight.py --fixture [--plant %s] | --live" % "|".join(PLANTS), file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

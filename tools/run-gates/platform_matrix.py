#!/usr/bin/env python3
"""platform_matrix.py — what is known of each platform `platforms.supported` names, at one commit (DEPL-dShippedRelease-26).

    python platform_matrix.py rows [--host <uname -s>]              # the runner rows, or `<name> TAB <half>` of the one that host is
    python platform_matrix.py verify --sha <sha> [--ci-rows <dir>]  # one line per supported platform
    python platform_matrix.py bar                                   # the leg `platform matrix`
    python platform_matrix.py bar --fixture [--case <name>]         # the planted cases, then the leg; or one case alone

THE RUNNERS are the `[[adapter]]` rows of `point.flow.platform-runners` in the runtime kit's `points.toml`. Each names a platform
and carries `half`, the held partition's half it runs; `uname`, the `uname -s` prefixes of a host that is one; `runs-on`, the runner
of its CI job; and `launch`, the argv that runs its bar from another host, empty where none exists. `check_platform_runners` grades
them, and no verb goes on over a finding. Where no runtime kit is installed `RUNNER_DEFAULTS` stands, held equal to the rows by a
case.

`verify` prints `platform — <name> · <verified|red|unverified|off> · <how>` for each platform, in the order the policy names them.
`platforms.verify` says what it reads:

    held   the newest record of a held half at the commit, or at most PLATFORM_WALK first-parent commits behind it · exit 0 always
    bar    the newest record of a bar, looked for the same way, and for the platform this host is the verdict its own
           full bar left for the commit's tree, `<git common dir>/gate-verdict/<tree>`                              · exit 1 on a miss
    ci     the conclusion of the job `bar-<platform>` at the commit, by `remote_verdict.py`'s witness rule         · exit 1 on a miss
    off    nothing                                                                                                · exit 0

A record is `<git common dir>/platform-verdict/<sha>/<platform>`, which `held_halves.py --record` writes. It is a claim of the node
that wrote it, and a node that holds none reads `unverified`. A green one whose leg manifest is not the commit's graded other legs,
so it is `unverified` too; a red one stays `red`, and says so. A supported platform with no runner row is always `unverified`.

`bar` runs the `launch` of each supported platform but the one this host is, whose bar is the one that is running. It exits 1 where
one is red, and where this host cannot reach one. Under any other value it says so on one line and exits 0.

Exit 0, 1 as above, or 2 refused: a policy value, a runner row or a commit that does not read. Nothing is verified by a refusal.

WHAT IT DOES NOT CHECK: that a record was earned, since it is a file of this node; that a green means on one platform what it means
on another, which the paired held runs own; and, in the leg under `bar`, the platform this host is, whose verdict the runner writes as
its bar ends.
"""
import argparse
import contextlib
import io
import json
import os
import pathlib
import subprocess
import sys
import tomllib
from unittest import mock

sys.dont_write_bytecode = True
HERE = pathlib.Path(os.path.abspath(__file__)).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import remote_verdict  # noqa: E402  the witness rule of a CI job
from held_halves import HALF_RULES  # noqa: E402  the partition's rules, one per half
from leg_factory import resolve_kit_dir  # noqa: E402  the kit's inline copy of the sibling resolver
from verdict_backends import (Refusal, build_scratch_dir, read_common_dir, read_local_verdict, read_policy_value,  # noqa: E402
                              read_tag_lines, read_tree_of, resolve_bash, run_git)

SAY = "platform-matrix"
LEG = "platform matrix"
SUPPORTED_KEY = "platforms.supported"
VERIFY_KEY = "platforms.verify"
#: The catalogue's two defaults, read only where no policy kit resolves beside this kit. A case holds them to it.
PLATFORM_DEFAULTS = {SUPPORTED_KEY: ["windows-gitbash", "linux"], VERIFY_KEY: "held"}
POINT = "point.flow.platform-runners"
#: The rows of POINT, read only where no runtime kit resolves beside this kit. A case holds them to it.
RUNNER_DEFAULTS = (
    {"name": "windows-gitbash", "half": "windows", "uname": ["MINGW", "MSYS", "CYGWIN"], "runs-on": "windows-latest", "launch": []},
    {"name": "linux", "half": "wsl", "uname": ["Linux"], "runs-on": "ubuntu-latest", "launch": ["bash", "{kit}/run-held-wsl.sh", "--bar"]},
)
#: How many first-parent commits behind the commit asked for a record may lie: a held run runs at a tip that is rarely the tag's own.
PLATFORM_WALK = 64
RECORD_DIR = "platform-verdict"
#: The emitted workflow, its job per platform and the step whose conclusion is the bar's: the names the template of
#: `ci_emit.py` gives them, which a case of that file holds equal.
CI_WORKFLOW, CI_JOB, CI_STEP = remote_verdict.EMITTED_WORKFLOW, "bar-", "the merge bar"


# --------------------------------------------------------------------------------------------- the runner rows
def read_platform_runners(root=HERE):
    """The runner rows of the runtime kit resolved from the folder `root`, this kit's by default, each with its `name` and its four
    fields, or RUNNER_DEFAULTS where no such kit resolves. A Refusal where the registry does not read."""
    try:
        path = resolve_kit_dir("runtime", "points.toml", root) / "points.toml"
    except LookupError:
        return [dict(row) for row in RUNNER_DEFAULTS]
    try:
        held = tomllib.loads(path.read_text(encoding="utf-8")).get("adapter")
    except (OSError, ValueError) as e:   # a TOML error and a decoding error are ValueErrors
        raise Refusal(f"{path.as_posix()} does not read, so no platform runner is known: {e}") from None
    return [{key: row.get(key) for key in RUNNER_DEFAULTS[0]} for row in held or [] if isinstance(row, dict) and row.get("point") == POINT]


def check_platform_runners(rows):
    """One finding for each thing wrong with the runner `rows`: a field outside its shape, a half the partition has no rule for, a
    half or a host two rows claim, since a record and a host each name one platform, and no row at all."""
    def check_words(value):
        """True for a list of non-empty strings, or an empty one."""
        return isinstance(value, list) and all(isinstance(word, str) and word for word in value)
    found, halves, hosts = [], {}, {}
    if not rows:
        found.append(f"the registry holds no [[adapter]] row of {POINT}")
    for row in rows:
        name = row.get("name")
        at = f"runner row {name!r}"
        half = row.get("half")
        if half not in HALF_RULES:
            found.append(f"{at} · half {half!r} is none the partition has a rule for: {', '.join(HALF_RULES)}")
        elif half in halves:
            found.append(f"{at} · half {half!r} is the row {halves[half]!r}'s already")
        halves.setdefault(half, name)
        if not (check_words(row.get("uname")) and row["uname"]):
            found.append(f"{at} · uname {row.get('uname')!r} is no list of `uname -s` prefixes")
        else:
            for prefix in row["uname"]:
                other = next((held for held in hosts if held.startswith(prefix) or prefix.startswith(held)), None)
                if other:
                    found.append(f"{at} · uname {prefix!r} is a host of the row {hosts[other]!r} already")
                hosts.setdefault(prefix, name)
        if not (isinstance(row.get("runs-on"), str) and row["runs-on"]):
            found.append(f"{at} · runs-on {row.get('runs-on')!r} names no runner")
        if not check_words(row.get("launch")):
            found.append(f"{at} · launch {row.get('launch')!r} is no argv")
    return found


def load_platform_runners():
    """`{name: row}` of this install's runner rows, in their order. A Refusal naming each finding over them."""
    rows = read_platform_runners()
    found = check_platform_runners(rows)
    if found:
        raise Refusal("; ".join(found))
    return {row["name"]: row for row in rows}


def resolve_host_row(uname, rows):
    """The row of `rows` whose `uname` names a host that answers `uname` to `uname -s`, or None."""
    return next((row for row in rows.values() if uname.startswith(tuple(row["uname"]))), None)


def read_uname():
    """What `uname -s` answers on this host, by the shell the bar runs in. A Refusal where nothing answers."""
    shell = resolve_bash("")
    try:
        p = subprocess.run([shell, "-c", "uname -s"], capture_output=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=60) if shell else None
    except (OSError, subprocess.TimeoutExpired):
        p = None
    said = p.stdout.strip() if p and p.returncode == 0 else ""
    if not said:
        raise Refusal("no bash here answers `uname -s`, so which platform this host is, is not known")
    return said


# --------------------------------------------------------------------------------------------- the readings
def read_matrix_policy(root):
    """`(the supported platforms, the value of platforms.verify)` at the landed revision of `root`. PLATFORM_DEFAULTS, said on one
    line, where no policy kit resolves beside this kit. A Refusal passing on the reader's own, and for no platform or a value no verb reads."""
    supported, refused = read_policy_value(root, SUPPORTED_KEY, every=True)
    if refused:
        raise Refusal(f"{SUPPORTED_KEY} does not read: {refused}")
    verify, refused = read_policy_value(root, VERIFY_KEY)
    if refused:
        raise Refusal(f"{VERIFY_KEY} does not read: {refused}")
    if supported is None or verify is None:
        print(f"{SAY}: {SUPPORTED_KEY} and {VERIFY_KEY} read their catalogue defaults: no policy kit resolves beside this kit")
        supported, verify = PLATFORM_DEFAULTS[SUPPORTED_KEY], PLATFORM_DEFAULTS[VERIFY_KEY]
    if verify not in ("held", "bar", "ci", "off"):
        raise Refusal(f"{VERIFY_KEY} reads {verify!r}, and nothing here reads that value")
    if not supported:
        raise Refusal(f"{SUPPORTED_KEY} names no platform, so there is nothing to verify")
    return supported, verify


def read_manifest_blob(root, sha):
    """The blob of the leg manifest beside this kit's folder at `sha` of `root`, or ''."""
    rc, kit = run_git(HERE, "rev-parse", "--show-prefix")
    if rc != 0:
        raise Refusal(f"this kit's folder {HERE.as_posix()} is in no git work tree, so no leg manifest derives")
    rel = (pathlib.PurePosixPath(kit.rstrip("/")).parent / "gate-legs.json").as_posix()
    rc, blob = run_git(root, "rev-parse", "--verify", "-q", f"{sha}:{rel}")
    return blob if rc == 0 else ""


def read_behind_record(root, sha, platform, kind):
    """`(record, commits behind)` of the newest record of `platform` whose `kind` is `kind`, at `sha` or at most PLATFORM_WALK
    first-parent commits behind it, its commit under `sha`; None where there is none. A record of the other kind graded other legs,
    so it is passed over. A Refusal where the commits or a record do not read."""
    common = read_common_dir(root)
    rc, out = run_git(root, "rev-list", "--first-parent", "-n", str(PLATFORM_WALK + 1), sha)
    if common is None or rc != 0:
        raise Refusal(f"the commits behind {sha[:8]} do not read")
    for behind, commit in enumerate(out.split()):
        path = common / RECORD_DIR / commit / platform
        try:
            record = read_tag_lines(path.read_bytes().decode("utf-8", "replace"))
        except FileNotFoundError:
            continue
        except OSError as e:
            raise Refusal(f"{path.as_posix()} does not read: {e}") from None
        if record.get("kind") == kind:
            return dict(record, sha=commit), behind
    return None


def derive_record_state(root, sha, platform, kind):
    """`(state, how)` of `platform` at `sha` by the newest record of `kind`."""
    got = read_behind_record(root, sha, platform, kind)
    if got is None:
        return "unverified", f"no {kind} record at {sha[:8]} or within {PLATFORM_WALK} commits behind it"
    record, behind = got
    verdict = record.get("verdict") or "NONE"
    how = f"{kind} run {record.get('run_id') or '-'} at {record['sha'][:8]}" + (f", {behind} commit(s) behind" if behind else "")
    same = bool(record.get("manifest_blob")) and record["manifest_blob"] == read_manifest_blob(root, sha)
    how += "" if same else f", over another leg manifest than {sha[:8]} holds"
    if verdict == "RED":
        return "red", how
    if verdict != "GREEN":
        return "unverified", f"{how}, which reached no verdict: {verdict}"
    return "verified" if same else "unverified", how


def derive_own_state(root, sha, platform):
    """`(state, how)` under `bar` of the `platform` this host is, by the verdict that the runner writes for a tree as its full bar ends:
    this host's own bar has no launch and so no record beside the others', and a second copy of its verdict could differ from the
    first (DEPL-dShippedRelease-78 S61). Where the runner left none that holds, a record filed for the platform answers."""
    got = read_local_verdict({}, sha, read_tree_of(root, sha), root)
    if got.state in ("GREEN", "RED"):
        return {"GREEN": "verified", "RED": "red"}[got.state], f"this host's {got.why.removeprefix('the ')}"
    state, how = derive_record_state(root, sha, platform, "bar")
    return state, how if state != "unverified" else f"{how}, and this host's own bar left none: {got.why}"


def derive_ci_state(root, sha, platform, responses):
    """`(state, how)` of `platform` by its job of the emitted workflow at `sha`."""
    backend = {"workflow": CI_WORKFLOW, "job": CI_JOB + platform, "step": CI_STEP}
    got = remote_verdict.read_remote_verdict(backend, sha, read_tree_of(root, sha), repo=root, responses=responses)
    state = {"GREEN": "verified", "RED": "red"}.get(got.state, "unverified")
    return state, " ".join(f"ci {got.state} · {got.why}".split())


def derive_platform_rows(root, sha, responses=None):
    """`(the value of platforms.verify, [(platform, state, how)])` of each supported platform at the commit `sha` names in `root`.
    `responses` is the folder of saved answers `ci` reads in place of the network."""
    supported, verify = read_matrix_policy(root)
    rows = load_platform_runners()
    rc, full = run_git(root, "rev-parse", "--verify", "-q", f"{sha}^{{commit}}")
    if rc != 0:
        raise Refusal(f"{sha} names no commit here")

    here = resolve_host_row(read_uname(), rows) if verify == "bar" else None

    def derive_state(platform):
        """`(state, how)` of one supported platform under the value read."""
        if verify == "off":
            return "off", f"{VERIFY_KEY} is off, so nothing was read"
        if platform not in rows:
            return "unverified", "no runner registered"
        if verify == "ci":
            return derive_ci_state(root, full, platform, responses)
        return derive_own_state(root, full, platform) if rows[platform] is here else derive_record_state(root, full, platform, verify)
    return verify, [(platform, *derive_state(platform)) for platform in supported]


# --------------------------------------------------------------------------------------------- the verbs
def load_redactor():
    """The runtime kit's `render_redacted`, or `str` where no such kit resolves beside this one. That kit goes last on the import
    path, since it holds modules named as Python's own are."""
    try:
        kit = str(resolve_kit_dir("runtime", "redaction.py", HERE))
    except LookupError:
        return str
    if kit not in sys.path:
        sys.path.append(kit)
    from redaction import render_redacted  # noqa: PLC0415
    return render_redacted


def print_platform(platform, state, how):
    """The one line of a platform, which the release cut reads back, each secret in it replaced."""
    print(load_redactor()(f"platform — {platform} · {state} · {how}"), flush=True)


def run_rows(host=None):
    """`rows`: each runner row, or `<name> TAB <half>` of the row `host` is one of -> 0; a Refusal naming the rows where none is."""
    rows = load_platform_runners()
    if host is None:
        for name, row in rows.items():
            print(f"{name} · half {row['half']} · uname {' '.join(row['uname'])} · runs-on {row['runs-on']} · "
                  f"launch {' '.join(row['launch']) or '(none)'}")
        return 0
    row = resolve_host_row(host, rows)
    if row is None:
        raise Refusal(f"this host answers {host!r} to `uname -s`, and no runner row names it: "
                      + ", ".join(f"{name} is {' '.join(r['uname'])}" for name, r in rows.items()))
    print(f"{row['name']}\t{row['half']}")
    return 0


def run_verify(root, sha, responses=None):
    """`verify` -> 1 where the policy asks for a verdict and a platform has none that is green, else 0."""
    verify, found = derive_platform_rows(root, sha, responses)
    for line in found:
        print_platform(*line)
    return 1 if verify in ("bar", "ci") and any(state != "verified" for _platform, state, _how in found) else 0


def build_launch_argv(row):
    """The argv of the runner `row`'s launch on this host, `{kit}` this kit's folder. The shell is the one that can see the script,
    never the bare name, which on Windows is WSL's launcher."""
    argv = [word.replace("{kit}", HERE.as_posix()) for word in row["launch"]]
    if argv[0] == "bash":
        shell = resolve_bash(argv[1])
        if not shell:
            raise Refusal(f"no bash here can see {argv[1]}, so {row['name']} was not launched")
        argv[0] = shell
    elif argv[0] in ("python", "python3"):
        argv[0] = sys.executable
    return argv


def run_bar(root):
    """`bar`: the launch of each supported platform this host is not, one after the other -> 1 where one is red or out of reach."""
    supported, verify = read_matrix_policy(root)
    if verify != "bar":
        print(f"{LEG} — skipped · {VERIFY_KEY} is {verify}, and this leg runs the platforms under bar alone")
        return 0
    rows, missed = load_platform_runners(), 0
    here = resolve_host_row(read_uname(), rows)
    for platform in supported:
        row = rows.get(platform)
        if row is not None and row is here:
            print_platform(platform, "unverified", "this host is one, and its bar is the one that is running")
            continue
        if row is None or not row["launch"]:
            state, how = "unverified", "no runner registered" if row is None else "no launch reaches it from this host"
        else:
            print(f"{SAY}: {platform} · {' '.join(row['launch'])}", flush=True)
            # No bound of its own: it is a whole bar, and the leg's ceiling ends it with this process.
            rc = subprocess.run(build_launch_argv(row), cwd=str(root), stdin=subprocess.DEVNULL).returncode
            state, how = {0: "verified", 1: "red"}.get(rc, "unverified"), f"its launch exited {rc}"
        missed += state != "verified"
        print_platform(platform, state, how)
    return 1 if missed else 0


# --------------------------------------------------------------------------------------------- the cases
#: The remote of a scratch repository, and its policy file.
FX_REMOTE, FX_URL = "fx-hub", "https://github.com/fx/fx.git"
FX_POLICY = ".governance/policy.toml"


class MatrixWorld:
    """One case's scratch repository, whose landed branch is its own `main`, with the values the policy reader answers."""

    def __init__(self, top):
        """The repository under `top`, with a hosted remote and no commit yet, and the checks it missed."""
        self.root, self.misses, self.policy = pathlib.Path(top, "r"), [], {}
        self.root.mkdir()
        self.run_steps(("init", "-q", "-b", "main"), ("remote", "add", FX_REMOTE, FX_URL),
                       ("symbolic-ref", f"refs/remotes/{FX_REMOTE}/HEAD", f"refs/remotes/{FX_REMOTE}/main"))
        rc, kit = run_git(HERE, "rev-parse", "--show-prefix")
        self.manifest = (pathlib.PurePosixPath(kit.rstrip("/")).parent / "gate-legs.json").as_posix()

    def run_steps(self, *steps):
        """Each git command of `steps` in the repository; an AssertionError where one fails, since the case then plants nothing."""
        for step in steps:
            rc, _out, err = run_git(self.root, "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *step, both=True)
            if rc != 0:
                raise AssertionError(f"git {' '.join(step)} exited {rc}: {err}")

    def write_commit(self, files=()):
        """A landed commit holding `files` -> its sha."""
        for rel, text in dict(files).items():
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_text(text, encoding="utf-8", newline="\n")
        self.run_steps(("add", "-A"), ("commit", "-q", "--allow-empty", "-m", "fx"), ("update-ref", f"refs/remotes/{FX_REMOTE}/main", "HEAD"))
        return run_git(self.root, "rev-parse", "HEAD")[1]

    def write_record(self, sha, platform, verdict, kind="held", blob=None):
        """A record of `platform` at `sha`, over the leg manifest that commit holds unless `blob` names another."""
        path = read_common_dir(self.root) / RECORD_DIR / sha / platform
        path.parent.mkdir(parents=True, exist_ok=True)
        blob = run_git(self.root, "rev-parse", f"{sha}:{self.manifest}")[1] if blob is None else blob
        path.write_text(f"verdict\t{verdict}\nrun_id\tfx-1\nmanifest_blob\t{blob}\nkind\t{kind}\n", encoding="utf-8", newline="\n")

    def read_tree(self, sha):
        """The first 8 digits of the tree of `sha`."""
        return read_tree_of(self.root, sha)[:8]

    def write_own_verdict(self, sha, verdict):
        """The verdict `verdict` of this host's own full bar on the tree of `sha`, as the runner leaves one."""
        tree = read_tree_of(self.root, sha)
        path = read_common_dir(self.root) / "gate-verdict" / tree
        path.parent.mkdir(exist_ok=True)
        path.write_text(f"tree\t{tree}\nsha\t{sha}\nverdict\t{verdict}\nkind\tfull\nrun_id\tfx-2\nreused\t0\nreused_cache\t0\nselection\tnone\n",
                        encoding="utf-8", newline="\n")

    def write_answers(self, name, sha, jobs, workflow=CI_WORKFLOW, job=CI_JOB, step=CI_STEP):
        """A folder of the saved answers of a push run of `workflow` at `sha`, `jobs` the conclusion of its `step` in each job
        by what follows `job` in the job's name, a platform in the emitted workflow."""
        folder = self.root.parent / name
        folder.mkdir()
        base = "/repos/fx/fx"
        for path, body in (
                (f"{base}/actions/workflows/{workflow.rsplit('/', 1)[-1]}/runs?head_sha={sha}&event=push&per_page=10", {"workflow_runs": [
                    {"id": 7, "head_sha": sha, "event": "push", "path": workflow, "status": "completed", "check_suite_id": 9}]}),
                (f"{base}/actions/runs/7/jobs?per_page=100", {"jobs": [
                    {"name": job + tail, "steps": [{"name": step, "conclusion": said}]} for tail, said in jobs.items()]}),
                (f"{base}/check-suites/9", {"app": {"slug": remote_verdict.APP_SLUG}})):
            (folder / remote_verdict.derive_response_name(path)).write_text(json.dumps(body), encoding="utf-8")
        return folder

    def read_planted_value(self, _repo, key, every=False):
        """The stand-in for the policy kit's reader, over the values of `policy` and, for the rest, the catalogue's."""
        value = self.policy.get(key, {**PLATFORM_DEFAULTS, remote_verdict.TRUST_KEY: remote_verdict.TRUST[0],
                                      remote_verdict.SCOPE_KEY: remote_verdict.SCOPES[0], remote_verdict.PIN_KEY: None}.get(key))
        if key == remote_verdict.PIN_KEY and value is None:
            return None, remote_verdict.DERIVED_REFUSAL
        return (list(value) if every else value), ""

    def run_verb(self, *argv, planted=True, program=None, **patches):
        """`(exit, what it said)` of this program, or of the entry `program`, run over the scratch repository, each function `patches`
        names stood in for, and the policy reader too unless `planted` is False."""
        me, said = sys.modules[__name__], io.StringIO()
        if planted:
            patches["read_policy_value"] = self.read_planted_value
        with contextlib.ExitStack() as stack:
            for name, act in patches.items():
                stack.enter_context(mock.patch.object(me, name, act))
            if planted:
                stack.enter_context(mock.patch.object(remote_verdict, "read_policy_value", self.read_planted_value))
            stack.enter_context(contextlib.chdir(self.root))
            stack.enter_context(contextlib.redirect_stdout(said))
            stack.enter_context(contextlib.redirect_stderr(said))
            rc = (program or main)([str(word) for word in argv])
        return rc, said.getvalue()

    def check(self, what, ok, seen=""):
        """One line for the check `what`, with what was `seen` where it missed."""
        print(f"  {'ok' if ok else 'MISSED'} · {what}" + ("" if ok else f" · {seen}"))
        if not ok:
            self.misses.append(what)

    def check_lines(self, what, got, rc, *lines):
        """Holds where the run `got` exited `rc` and printed `lines`, whole and nothing else."""
        self.check(what, got[0] == rc and got[1].splitlines() == list(lines), got)


def check_rows_case(w):
    """The rows, their defaults and each row that is refused."""
    rows = read_platform_runners()
    w.check("this install's rows hold", check_platform_runners(rows) == [], check_platform_runners(rows))
    w.check("the defaults are the rows", rows == [dict(row) for row in RUNNER_DEFAULTS], rows)
    w.check("they stand where no runtime kit resolves", read_platform_runners(w.root) == rows)
    try:
        catalogue = resolve_kit_dir("policy", "catalogue.toml", HERE) / "catalogue.toml"
        held = {key["name"]: key["default"] for key in tomllib.loads(catalogue.read_text(encoding="utf-8"))["key"]}
        w.check("the policy defaults are the catalogue's", {key: held.get(key) for key in PLATFORM_DEFAULTS} == PLATFORM_DEFAULTS, held)
    except LookupError as e:
        print(f"  NOT DRIVEN · the policy defaults against the catalogue · {e}")
    w.check_lines("rows prints both with their four fields", w.run_verb("rows"), 0,
                  "windows-gitbash · half windows · uname MINGW MSYS CYGWIN · runs-on windows-latest · launch (none)",
                  "linux · half wsl · uname Linux · runs-on ubuntu-latest · launch bash {kit}/run-held-wsl.sh --bar")
    for host, want in (("Linux", "linux\twsl"), ("MINGW64_NT-10.0-22631", "windows-gitbash\twindows")):
        w.check_lines(f"a host that answers {host}", w.run_verb("rows", "--host", host), 0, want)
    w.check_lines("a host no row names", w.run_verb("rows", "--host", "Darwin"), 2, f"{SAY}: refused · this host answers 'Darwin' to "
                  "`uname -s`, and no runner row names it: windows-gitbash is MINGW MSYS CYGWIN, linux is Linux")
    windows, linux = (dict(row) for row in rows)
    for what, planted, said in (
            ("a half with no rule", [windows, dict(linux, name="mac", half="macos")],
             "runner row 'mac' · half 'macos' is none the partition has a rule for: windows, wsl"),
            ("a half two rows claim", [windows, linux, dict(linux, name="mac", uname=["Darwin"])],
             "runner row 'mac' · half 'wsl' is the row 'linux''s already"),
            ("a host two rows claim", [windows, dict(linux, uname=["MINGW64"])],
             "runner row 'linux' · uname 'MINGW64' is a host of the row 'windows-gitbash' already"),
            ("no host", [windows, dict(linux, uname=[])], "runner row 'linux' · uname [] is no list of `uname -s` prefixes"),
            ("no runner", [windows, dict(linux, **{"runs-on": None})], "runner row 'linux' · runs-on None names no runner"),
            ("a launch that is no argv", [windows, dict(linux, launch="bash x")], "runner row 'linux' · launch 'bash x' is no argv"),
            ("no row", [], f"the registry holds no [[adapter]] row of {POINT}")):
        w.check_lines(f"{what} is refused by name", w.run_verb("rows", read_platform_runners=lambda planted=planted: planted), 2,
                      f"{SAY}: refused · {said}")
    kit = w.root / resolve_kit_dir("runtime", "points.toml", HERE).name
    kit.mkdir()
    (kit / "points.toml").write_text("[[adapter]\n", encoding="utf-8")
    try:
        read_platform_runners(w.root)
        w.check("a registry that does not parse is refused", False)
    except Refusal as e:
        w.check("a registry that does not parse is refused", "does not read, so no platform runner is known" in str(e), e)


def check_record_case(w):
    """`held` and `bar` over each record there may be: none, a red, a green here and behind, one too old, and one of other legs."""
    first = w.write_commit({w.manifest: "[]\n"})
    sha = w.write_commit()
    here, there, none = sha[:8], first[:8], "no held record at %s or within %d commits behind it"

    def render_lines(windows, linux):
        """The two lines of the default set."""
        return f"platform — windows-gitbash · {windows}", f"platform — linux · {linux}"
    absent = f"unverified · {none % (here, PLATFORM_WALK)}"
    w.write_record(sha, "linux", "RED")
    w.check_lines("held reports a red half and a platform with none, and exits 0", w.run_verb("verify", "--sha", sha), 0,
                  *render_lines(absent, f"red · held run fx-1 at {here}"))
    w.write_record(first, "windows-gitbash", "GREEN")
    w.write_record(sha, "linux", "NONE")
    w.check_lines("a green of the commit before says how far behind; a half with a cause reached none", w.run_verb("verify", "--sha", sha), 0,
                  *render_lines(f"verified · held run fx-1 at {there}, 1 commit(s) behind",
                         f"unverified · held run fx-1 at {here}, which reached no verdict: NONE"))
    w.check_lines("a record past the walk is none", w.run_verb("verify", "--sha", sha, PLATFORM_WALK=0), 0,
                  *render_lines(f"unverified · {none % (here, 0)}", f"unverified · held run fx-1 at {here}, which reached no verdict: NONE"))
    w.check_lines("nor does a record of a later commit speak for an earlier", w.run_verb("verify", "--sha", first), 0,
                  *render_lines(f"verified · held run fx-1 at {there}", f"unverified · {none % (there, PLATFORM_WALK)}"))
    w.write_record(sha, "linux", "GREEN", blob="0" * 40)
    w.write_record(sha, "windows-gitbash", "RED", blob="0" * 40)
    other = f"held run fx-1 at {here}, over another leg manifest than {here} holds"
    w.check_lines("a green over another manifest is unverified, and a red stays one", w.run_verb("verify", "--sha", sha), 0,
                  *render_lines(f"red · {other}", f"unverified · {other}"))
    w.policy[VERIFY_KEY] = "bar"

    def read_unnamed():
        """A host that no row names, so each platform is read by its record."""
        return "Darwin"
    w.check_lines("bar passes a held record over, and a miss exits 1", w.run_verb("verify", "--sha", sha, read_uname=read_unnamed), 1,
                  *(line.replace("no held", "no bar") for line in render_lines(absent, absent)))
    for platform in PLATFORM_DEFAULTS[SUPPORTED_KEY]:
        w.write_record(sha, platform, "GREEN", kind="bar")
    w.check_lines("two green bars exit 0", w.run_verb("verify", "--sha", sha, read_uname=read_unnamed), 0, *render_lines(*[f"verified · bar run fx-1 at {here}"] * 2))
    w.write_record(sha, "linux", "RED", kind="bar")
    w.check_lines("one red bar exits 1", w.run_verb("verify", "--sha", sha, read_uname=read_unnamed), 1,
                  *render_lines(f"verified · bar run fx-1 at {here}", f"red · bar run fx-1 at {here}"))
    w.check_lines("this host's own bar answers for its platform, by the verdict the runner left for the tree", w.write_own_verdict(
        first, "GREEN") or w.run_verb("verify", "--sha", sha, read_uname=lambda: "Linux"), 0, *render_lines(
            f"verified · bar run fx-1 at {here}", f"verified · this host's full bar, run fx-2, on tree {w.read_tree(sha)}"))
    w.write_own_verdict(sha, "RED")
    w.check_lines("and a red one of it exits 1", w.run_verb("verify", "--sha", sha, read_uname=lambda: "Linux"), 1, *render_lines(
        f"verified · bar run fx-1 at {here}", f"red · this host's full bar, run fx-2, red on tree {w.read_tree(sha)}"))
    w.policy[VERIFY_KEY] = "off"
    off = f"off · {VERIFY_KEY} is off, so nothing was read"
    w.check_lines("off says so for each and reads no record", w.run_verb("verify", "--sha", sha, read_behind_record=None), 0, *render_lines(off, off))
    w.check_lines("a name of no commit is refused", w.run_verb("verify", "--sha", "no-such"), 2, f"{SAY}: refused · no-such names no commit here")


def check_supported_case(w):
    """The supported set: one platform, two with no runner, none, and the two keys read by the policy kit at the landed revision."""
    sha = w.write_commit({w.manifest: "[]\n"})
    miss = f"unverified · no held record at {sha[:8]} or within {PLATFORM_WALK} commits behind it"
    w.policy[SUPPORTED_KEY] = ["linux"]
    w.check_lines("one platform prints one line", w.run_verb("verify", "--sha", sha), 0, f"platform — linux · {miss}")
    w.policy[SUPPORTED_KEY] = ["linux", "macos", "pwsh-launch"]
    lost = [f"platform — {name} · unverified · no runner registered" for name in ("macos", "pwsh-launch")]
    w.check_lines("a platform with no row has no runner", w.run_verb("verify", "--sha", sha), 0, f"platform — linux · {miss}", *lost)
    w.policy[SUPPORTED_KEY] = []
    w.check_lines("an empty set is refused", w.run_verb("verify", "--sha", sha), 2,
                  f"{SAY}: refused · {SUPPORTED_KEY} names no platform, so there is nothing to verify")
    w.policy[VERIFY_KEY] = "bar"
    w.check_lines("by the leg too, which would else pass over nothing", w.run_verb("bar"), 2,
                  f"{SAY}: refused · {SUPPORTED_KEY} names no platform, so there is nothing to verify")
    w.policy.update({SUPPORTED_KEY: ["linux"], VERIFY_KEY: "weekly"})
    w.check_lines("a value no verb reads is refused", w.run_verb("verify", "--sha", sha), 2,
                  f"{SAY}: refused · {VERIFY_KEY} reads 'weekly', and nothing here reads that value")
    w.check_lines("no policy kit reads the defaults, and says so", w.run_verb("verify", "--sha", sha, planted=False,
                  read_policy_value=lambda *_a, **_k: (None, "")), 0,
                  f"{SAY}: {SUPPORTED_KEY} and {VERIFY_KEY} read their catalogue defaults: no policy kit resolves beside this kit",
                  f"platform — windows-gitbash · {miss}", f"platform — linux · {miss}")
    try:
        resolve_kit_dir("policy", "policy.py", HERE)
    except LookupError as e:
        print(f"  NOT DRIVEN · the policy kit's own reading · {e}")
        return
    sha = w.write_commit({FX_POLICY: "[platforms]\nsupported = []\n"})
    rc, said = w.run_verb("verify", "--sha", sha, planted=False)
    w.check("the landed empty set is refused by the policy kit", rc == 2 and f"refused · {SUPPORTED_KEY} does not read: " in said
            and "never empty" in said, (rc, said))
    sha = w.write_commit({FX_POLICY: '[platforms]\nsupported = ["linux"]\nverify = "bar"\n'})
    w.check_lines("the landed values are read", w.run_verb("verify", "--sha", sha, planted=False, read_uname=lambda: "Darwin"), 1,
                  f"platform — linux · unverified · no bar record at {sha[:8]} or within {PLATFORM_WALK} commits behind it")


def check_ci_case(w):
    """`ci` over saved answers: both green, one of each other state, and a workflow the owner never pinned."""
    sha = w.write_commit({w.manifest: "[]\n"})
    w.policy.update({VERIFY_KEY: "ci", remote_verdict.TRUST_KEY: "app-only"})
    both = {"windows-gitbash": "success", "linux": "success"}
    green = f"ci GREEN · run 7 of {CI_WORKFLOW}, its source unchecked under verdict.remote.trust = app-only"
    first = f"platform — windows-gitbash · verified · {green}"
    answers = w.write_answers("green", sha, both)
    w.check_lines("two green jobs exit 0", w.run_verb("verify", "--sha", sha, "--ci-rows", answers), 0, first,
                  f"platform — linux · verified · {green}")
    for what, jobs, said in (("a red job", {**both, "linux": "failure"}, "red · ci RED · run 7's bar step concluded failure"),
                             ("a job the workflow lacks", {"windows-gitbash": "success"}, "unverified · ci NONE · run 7 carries no job bar-linux"),
                             ("a bar step that was skipped", {**both, "linux": "skipped"},
                              "unverified · ci NONE · job bar-linux's bar step concluded skipped")):
        got = w.run_verb("verify", "--sha", sha, "--ci-rows", w.write_answers(what.replace(" ", "-"), sha, jobs))
        w.check_lines(f"{what} exits 1", got, 1, first, f"platform — linux · {said}")
    w.policy[remote_verdict.TRUST_KEY] = remote_verdict.TRUST[0]
    rc, said = w.run_verb("verify", "--sha", sha, "--ci-rows", answers)
    w.check("an unpinned workflow verifies nothing", rc == 1 and said.count("unverified · ci HELD · no pin: ") == 2, (rc, said))
    check_printed_pin(w, both)
    sha = run_git(w.root, "rev-parse", "HEAD")[1]
    w.policy[remote_verdict.TRUST_KEY] = "app-only"
    for path in answers.iterdir():
        path.unlink()
    rc, said = w.run_verb("verify", "--sha", sha, "--ci-rows", answers)
    w.check("an answer that did not come verifies nothing", rc == 1 and said.count("unverified · ci DEAD PROBE · GET ") == 2, (rc, said))
    w.run_steps(("remote", "add", "other", FX_URL))
    rc, said = w.run_verb("verify", "--sha", sha, "--ci-rows", answers)
    w.check("DEPL-dShippedRelease-179 AC8: two remotes and none chosen says so, with the way to choose", rc == 1 and said.count(
        "unverified · ci DEAD PROBE · cannot choose a remote: ") == 2 and "GOV_REMOTE" in said and "github.com repository" not in said, (rc, said))


def check_printed_pin(w, jobs):
    """The pin is the line the shipped verb `remote_verdict.py pin` prints, set as printed. It grades `jobs` of the emitted workflow
    alone in a project, then beside the `remote-ci` row's, which the same id grades too; and one moved workflow holds both back."""
    key = remote_verdict.PIN_KEY
    row = remote_verdict.check_backend("remote-ci", remote_verdict.read_backends(remote_verdict.TOOL_ROOT))

    def set_printed_pin(files):
        """A landed commit of `files`, the pin the verb prints there set -> its sha and the files the verb named."""
        sha = w.write_commit(files)
        rc, said = w.run_verb("pin", program=remote_verdict.main)
        *named, last = said.splitlines() or [""]
        w.policy[key] = last.partition(f'{key} = "')[2].rstrip('"') if rc == 0 else None
        return sha, [line.split()[0] for line in named]

    def read_both(name, sha):
        """What `verify` answers over saved answers at `sha`, and the row's own verdict there."""
        own = w.write_answers(f"{name}-row", sha, {"": "success"}, row["workflow"], row["job"], row["step"])
        with mock.patch.object(remote_verdict, "read_policy_value", w.read_planted_value):
            verdict = remote_verdict.read_remote_verdict(row, sha, read_tree_of(w.root, sha), repo=w.root, responses=own)
        return w.run_verb("verify", "--sha", sha, "--ci-rows", w.write_answers(name, sha, jobs)), verdict

    w.policy[key] = None
    rc, said = w.run_verb("pin", program=remote_verdict.main)
    w.check("a commit with no declared workflow has none to pin", rc == 2 and "holds no declared workflow" in said, (rc, said))
    sha, named = set_printed_pin({CI_WORKFLOW: "on: push\n"})
    pinned = f"verified · ci GREEN · run 7 of {CI_WORKFLOW}, its pinned files at %s deriving the pin"
    w.check("the verb names the emitted workflow, where it is the only one", named == [CI_WORKFLOW], named)
    w.check_lines("DEPL-dShippedRelease-78 AC31: the id it printed grades each platform", read_both("alone", sha)[0], 0,
                  *(f"platform — {name} · {pinned % sha[:8]}" for name in jobs))
    sha, named = set_printed_pin({row["workflow"]: "on: push\n"})
    got, verdict = read_both("beside", sha)
    w.check("beside the remote-ci workflow it names both", named == sorted([CI_WORKFLOW, row["workflow"]]), named)
    w.check_lines("and one id grades each platform", got, 0, *(f"platform — {name} · {pinned % sha[:8]}" for name in jobs))
    w.check("and the remote-ci backend", (verdict.state, verdict.witness) == ("GREEN", "witnessed"), verdict)
    sha = w.write_commit({row["workflow"]: "on: [push, pull_request]\n"})
    (rc, said), verdict = read_both("moved", sha)
    w.check("one of the two moved holds both back", rc == 1 and said.count("unverified · ci HELD · the files ") == 2
            and verdict.state == "HELD", (rc, said, verdict))
    w.write_commit({row["workflow"]: "on: push\n"})


def check_bar_case(w):
    """The leg: its skip under each other value, and under `bar` a launch that is green, red, no verdict and none at all."""
    for value in ("held", "ci", "off"):
        w.policy[VERIFY_KEY] = value
        w.check_lines(f"{value} skips the leg", w.run_verb("bar", read_uname=None), 0,
                      f"{LEG} — skipped · {VERIFY_KEY} is {value}, and this leg runs the platforms under bar alone")
    w.policy[VERIFY_KEY] = "bar"
    windows, linux = (dict(row) for row in RUNNER_DEFAULTS)
    here = "platform — windows-gitbash · unverified · this host is one, and its bar is the one that is running"
    for rc, want, said in ((0, 0, "verified · its launch exited 0"), (1, 1, "red · its launch exited 1"), (2, 1, "unverified · its launch exited 2")):
        planted = [windows, dict(linux, launch=["python", "-c", f"raise SystemExit({rc})"])]
        w.check_lines(f"a launch that exits {rc} makes the leg exit {want}", w.run_verb(
            "bar", read_uname=lambda: "MINGW64_NT-10.0", read_platform_runners=lambda planted=planted: planted), want, here,
            f"{SAY}: linux · python -c raise SystemExit({rc})", f"platform — linux · {said}")
    w.check_lines("a platform no launch reaches is a miss", w.run_verb("bar", read_uname=lambda: "Linux"), 1,
                  "platform — windows-gitbash · unverified · no launch reaches it from this host",
                  "platform — linux · unverified · this host is one, and its bar is the one that is running")
    w.policy[SUPPORTED_KEY] = ["windows-gitbash", "macos"]
    w.check_lines("so is one with no row", w.run_verb("bar", read_uname=lambda: "MINGW64_NT-10.0"), 1, here,
                  "platform — macos · unverified · no runner registered")
    argv = build_launch_argv(linux)
    w.check("the row's launch names a shell by its path, and a script that is there", os.path.isabs(argv[0]) and pathlib.Path(argv[1]).is_file()
            and argv[2:] == ["--bar"], argv)
    w.check("this host is a platform with a row", resolve_host_row(read_uname(), load_platform_runners()) is not None, read_uname())


CASES = {"rows": check_rows_case, "records": check_record_case, "supported": check_supported_case, "ci": check_ci_case, "bar": check_bar_case}


def run_fixture(names):
    """The cases `names`, each in a scratch repository of its own with no git setting of this machine -> 0 where each check held."""
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_")) or k in ("GOV_BASH", "GOV_PYTHON")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    missed = 0
    for name in names:
        print(f"{SAY}: case {name}")
        with build_scratch_dir("pm-") as top, mock.patch.dict(os.environ, env, clear=True):
            w = MatrixWorld(top)
            CASES[name](w)
        missed += len(w.misses)
        print(f"{SAY}: case {name} · {len(w.misses)} missed")
    return 1 if missed else 0


def main(argv):
    """The command line -> the exit."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):   # a case runs a verb under a captured stream
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="platform_matrix.py", description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="verb", required=True)
    sub.add_parser("rows", help="the runner rows").add_argument("--host", help="what `uname -s` answers on a host")
    verify = sub.add_parser("verify", help="what is known of each supported platform at a commit")
    verify.add_argument("--sha", required=True)
    verify.add_argument("--ci-rows", help="a folder of saved answers read in place of the network")
    bar = sub.add_parser("bar", help="the leg `platform matrix`")
    bar.add_argument("--fixture", action="store_true", help="the planted cases first")
    bar.add_argument("--case", choices=list(CASES), help="one planted case and no leg")
    args = ap.parse_args(argv)
    try:
        if args.verb == "rows":
            return run_rows(args.host)
        if args.verb == "verify":
            return run_verify(".", args.sha, args.ci_rows)
        if args.case:
            return run_fixture([args.case])
        return max(run_fixture(CASES) if args.fixture else 0, run_bar("."))
    except Refusal as e:
        print(f"{SAY}: refused · {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

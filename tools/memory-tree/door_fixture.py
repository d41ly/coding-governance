#!/usr/bin/env python3
"""door_fixture.py — the record door's fixture (TOOL-dWellOiledMachine-58 S10).

    python <prefix>/memory-tree/door_fixture.py                # every case, then one count line; 1 on a miss
    python <prefix>/memory-tree/door_fixture.py --case <name> [--verb <GOV_DOOR_VERB>] [--closing <verb>]
    python <prefix>/memory-tree/door_fixture.py --list

Each case builds a scratch world under %TEMP%: a bare remote and two clones, `a` and `b`, the build `fxFix`
(its README, units region and one spec, `TOOL-fxFix-1`) and `RUN_CLAIMS` on, with I17 session bindings planted
through the runtime kit's `session_binding.py set` (§8 F7): `s1` on fleet tag `a` in clone `a` and `s2` on `b`
in clone `b`, the users `fleet.toml` gives those tags. It drives the coordination verbs of the unattended kit
found by `resolve_kit_dir`, never `gov_record.py door` itself, then prints one line per observation, its last
`door-fixture: <case> · <held|MISSED> · exit <n>`, and exits 0 held, 1 missed.

AN IN-PROCESS CASE runs in a bash shell this fixture writes, which sources the driver and runs
`( load_driver_conf && <plant> && ... )` as the unattended suite's in-process harness does: it overrides
`derive_mail_ref`, sets `GOVREF_DOOR=()`, or calls `write_lease_tombstone` or `remove_gov_ref` with the
`GOVREF_` names set as `write_mail_ref` sets them, under the case's `GOV_DOOR_VERB`, printing its line or the
`GOVREF_WHY` it leaves. `--verb` names that verb for `closing-build`'s in-process delete, and `--closing <verb>`
adds the name to `DOOR_CLOSING_VERBS` in the door this fixture runs in its own process (`--door-closing`), so
a plant lives in that shell or that process only and no kit file is edited.

The build is `fxFix`, not the spec's `fx`: the slug grammar refuses a two-letter slug, so `fx` reaches no verb.

THE NODE CASES (TOOL-dWellOiledMachine-63 S6, `node-*`) run each verb in clone `a` with `CLAUDE_CODE_SESSION_ID`
removed and the user `fleet.toml` gives tag `a`, beside a run-state file of `fxFix` naming `s1` on this host:
`node-unregistered` runs as a user no row names, the registry's empty answer, and `node-foreign-host` names
another host. A write the claim table refuses before the door (a renewal of tag `b`'s lease, a tombstone of a lease
another session holds, a renewal of another host's run, which `--beat` skips on its own host check) is run in
process past it, so the door alone judges it. TOOL-dWellOiledMachine-87 S4: `node-prior-session`,
`node-foreign-keepalive` and `node-parity` name `s2` the run's session and `s1` its `prior-session` member, the
first two under the run keepalive `absent` and `k2`; `node-parity` plants the build lease raw under each of three
sessions by two keepalives and, per mode `beat` and `take-over`, prints whether `check_claim_writable` reads it
`mine` and whether the door admits a renewal carrying the same, a row where the two differ missing.

THE TOKEN CASES (TOOL-dWellOiledMachine-57 S7, `token-*` and `forged-request-*`) plant a `github-token`-class value
built at run time, so no file of this kit carries one: in a lease record's `witness` key, pushed raw past the
door so `--lease renew` and `--beat` copy it, in a `--mail post` body, in a mirror event and an adapter's outgoing
payload read by the runtime kit's `secret_scan.py payload`, and in the text `--request` publishes. The forgeries
are an act-bound session's `--request-publish` and a text commit pushed raw whose `proof` does not recompute,
each claimed by `--lease acquire request` in clone `b`.

THE NAMESPACE CASES (TOOL-dWellOiledMachine-992 S3): `life-token` writes a `refs/gov/life/fxFix` request of `s1`
through `write_gov_ref` in process, first clean, which the session rule admits, then carrying a `github-token`-class
value in its `by` key, which the scan refuses. `binding-node` runs the runtime kit's `bindings.sh write_binding` in
clone `a` with no session id, the door wired as `supervise.write_binding_sh` wires it, `--node a`: a binding whose
`node` is `b` is refused `cross-node`, and the supervisor's own, `node: a`, is written.

THE ATTENDANCE CASES (TOOL-dWellOiledMachine-84 S2): `s1`, the owner's bound session, creates a `session`-scope
override on the one ref `refs/gov/attendance` through `write_gov_ref` in process. `attendance-owner` then writes a
second override of `s1` on its tip, which lands; `attendance-foreign` has `s2`, in clone `b`, write one on that tip
naming `s1`'s session, which the session rule refuses `cross-session`, the ref unchanged.
THE POPULATION CASES (TOOL-dWellOiledMachine-90 S52): `attendance-token`, `binding-token` and `decision-token` each
have `s1` write a record carrying a `github-token`-class value on its namespace in process, and the scan refuses
it under that namespace's own population, as `life-token` does under `life`. `host-parity` builds no world: the
Python `build_records.read_host_name` and the bash `lib-unattended.sh` one print one name, `COMPUTERNAME` set or not.
`namespace-coverage` (S3) builds no world: it reads every `refs/gov/<name>` literal `git grep` finds in the runtime,
unattended and memory-tree kits, and prints each one whose first arm in the `case "$ref"` of `write_gov_ref`, in
every `gov_ref_sh` copy, runs no door, or that no arm matches, outside `DOOR_EXEMPT`.
`raised-case` (TOOL-dWellOiledMachine-999 S5) builds no world of its own: it runs three cases through `run_cases`
over a kit copy with no `# >>> gov_ref_sh` marker, so two raise, and checks that the third and the count line print.

WHAT IT DOES NOT CHECK: a remote's own hooks, which the clones turn off; a slow remote, every read local;
the owner's guarded command, whose terminal a fixture has none of.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import os
import pathlib
import re
import secrets
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
from backlog import resolve_kit_dir  # noqa: E402  the kit's inline copy of the sibling resolver
import build_records  # noqa: E402  the host rule the run-state file's `host:` is read against
from build_records import FX_REMOTE  # noqa: E402  the fixtures' one remote name
import gov_record  # noqa: E402  the door, whose closing verbs `--door-closing` grows in this process only
from history_store import remove_tree  # noqa: E402  the kit's read-only-safe tree removal
import record_kinds  # noqa: E402  the registry `gov_record.py new quiesce` reads, copied into each clone
from tree_lib import scan_bash  # noqa: E402  the kit's one bash resolver

SAY = "door-fixture"
CEILING_HOURS = 0.01   # quiesce-ceiling's `runtime.act-ceiling`, past one driver run
FX, FY, UNIT = "fxFix", "fyFix", "TOOL-fxFix-1"
#: Each fixture session: its clone, its fleet tag and the user `fleet.toml` gives that tag.
SESSIONS = {"s1": ("a", "daily-agent"), "s2": ("b", "agent5")}
#: The node writer's cases (TOOL-dWellOiledMachine-63 S6), each verb run in clone `a` with no session id.
NODE_CASES = ("node-beat", "node-acquire-run", "node-cross-tag", "node-foreign-tombstone", "node-prune",
              "node-unregistered", "node-foreign-host", "node-prior-session", "node-foreign-keepalive", "node-parity")
#: The token-shape and request-proof cases (TOOL-dWellOiledMachine-57 S7).
TOKEN_CASES = ("token-lease", "token-mail", "token-beat", "token-mirror", "token-adapter", "token-request",
               "forged-request-act", "forged-request-raw")
#: The door's wider namespaces (TOOL-dWellOiledMachine-992 S3).
NAMESPACE_CASES = ("life-token", "binding-node", "attendance-foreign", "attendance-owner", "namespace-coverage",
                   "attendance-token", "binding-token", "decision-token", "host-parity")
#: The refs `write_gov_ref` pushes with no door, each with its reason (TOOL-dWellOiledMachine-58 S2).
DOOR_EXEMPT = {"refs/gov/bar-red": "the post-merge hook writes it from no session, and its payload is the bar's own "
                                   "verdict fields"}
CASES = ("own-mail", "cross-session-mail", "foreign-release", "forged-tombstone", "holder-tombstone",
         "prune-no-lease", "closing-build", "other-mailbox", "quiesce-ceiling", "unwired",
         "fenced-push-forged") + NODE_CASES + TOKEN_CASES + NAMESPACE_CASES + ("raised-case",)
#: The identity every gov commit carries, which a raw plant copies so only its payload differs.
GOV_CLAIM_ENV = {"GIT_AUTHOR_NAME": "gov-claim", "GIT_AUTHOR_EMAIL": "gov-claim@invalid",
                 "GIT_COMMITTER_NAME": "gov-claim", "GIT_COMMITTER_EMAIL": "gov-claim@invalid"}
#: The user no row of `fleet.toml` names: a node with no fleet tag (AC5).
NO_FLEET_USER = "no-fleet-row"
#: Each copy of the `gov_ref_sh` block: its kit and its file, found through `resolve_kit_dir`.
BLOCK_COPIES = (("lib", "gov-ref.sh"), ("unattended", "unattended.sh"), ("run-gates", "post-merge.sh"),
                ("memory-tree", "gov-claim.sh"), ("runtime", "bindings.sh"))
CONF = """MEMORY_ROOT=memory
UNITS_REGION_CUTOFF="2026-08-19"
SPEC_THIN_CUTOFF=""
SPEC_AUDIT_DEFAULT=""
PROMPT_BRIEF_CUTOFF="2099-01-01"
PROMPT_BRIEF_SKELETON_CUTOFF="2099-01-01"
LANDER="echo land"
LANDER_MODE="primary"
BYPASS_BAN="--no-verify"
GATE_CMD="true"
GATE_BOUND="3600"
GATE_WALL="21600"
UNIT_STALL_BOUND="1800"
TASK_STALL_BOUND="5400"
RESUME_STALE_BOUND="5400"
WIRING_CHECK="true"
KEEPALIVE_CREATE="CronCreate"
KEEPALIVE_DELETE="CronDelete"
RUN_CLAIMS="on"
PHASES_EXTRA=""
DOD_EXTRA=""
"""
README = """---
slug: {slug}
opened: 2026-12-08
ids: {unit}
---

# {slug}

<!-- gen:build-index -->
**Build status:** OPEN · 1 unit(s)

<!-- gen:build-units -->
| Unit | Status | Rev | Last change |
|---|---|---|---|
| [{unit} — the unit](spec/2026-12-08-spec-{unit}.md) | OPEN | rev-1 | 2026-12-08 |
<!-- /gen:build-units -->
<!-- /gen:build-index -->
"""
SPEC = """# {unit} — the fixture's unit

**Status:** OPEN · rev-1 · 2026-12-08 · node a · Tier-1
"""


class World:
    """One scratch world: `top` holding `origin.git`, clones `a` and `b`, and the scratch files a case writes."""

    def __init__(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="d58-", dir=os.environ.get("TEMP") or None)).absolute()
        self.driver = resolve_kit_dir("unattended", "unattended.sh", KIT) / "unattended.sh"
        self.binder = resolve_kit_dir("runtime", "session_binding.py", KIT) / "session_binding.py"
        found, _tried, refusal = scan_bash(str(self.driver))
        if not found:
            raise LookupError(refusal)
        self.bash = found
        self.origin = self.top / "origin.git"
        self.clones = {"a": self.top / "a", "b": self.top / "b"}

    def run_git(self, cwd, *args, check=True):
        p = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env=derive_env(None), input="")
        if check and p.returncode != 0:
            raise OSError(f"git {' '.join(args)} exited {p.returncode}: {p.stderr.strip()[-200:]}")
        return p.stdout.strip()

    def write_world(self, policy=None):
        """The remote, clone `a` holding the base commit, clone `b` cloned from it, and both bindings."""
        hooks = self.top / "no-hooks"
        hooks.mkdir()
        self.run_git(self.top, "init", "-q", "--bare", "-b", "main", str(self.origin))
        a = self.clones["a"]
        self.run_git(self.top, "init", "-q", "-b", "main", str(a))
        files = {".unattended.conf": CONF, ".memory-tree.conf": 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\n'
                 'FAMILIES="tooling:TOOL"\n'}
        for slug in (FX, FY):
            unit = f"TOOL-{slug}-1"
            files[f"memory/builds/{slug}/README.md"] = README.format(slug=slug, unit=unit)
            files[f"memory/builds/{slug}/spec/2026-12-08-spec-{unit}.md"] = SPEC.format(unit=unit)
        reg = resolve_kit_dir("memory-tree", record_kinds.REGISTRY, KIT) / record_kinds.REGISTRY
        files[f"{record_kinds.derive_kit_rel()}/{record_kinds.REGISTRY}"] = reg.read_bytes().decode("utf-8")
        if policy:
            files[".governance/policy.toml"] = policy
        for rel, text in files.items():
            path = a / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode("utf-8"))
        self.write_clone_config(a)
        self.run_git(a, "add", "-A")
        self.run_git(a, "commit", "-q", "--no-verify", "-m", "the door fixture's base")
        self.run_git(a, "remote", "add", FX_REMOTE, str(self.origin))
        self.run_git(a, "push", "-q", FX_REMOTE, "main")
        self.run_git(a, "remote", "set-head", FX_REMOTE, "-a")
        self.run_git(self.top, "clone", "-q", str(self.origin), str(self.clones["b"]))
        self.write_clone_config(self.clones["b"])
        self.run_git(self.clones["b"], "remote", "set-head", FX_REMOTE, "-a")
        for sid, (clone, _user) in SESSIONS.items():
            self.write_binding(sid, "node", clone)

    def write_clone_config(self, clone):
        for k, v in (("user.email", "fx@door.test"), ("user.name", "door fixture"), ("core.autocrlf", "false"),
                     ("core.hooksPath", str(self.top / "no-hooks"))):
            self.run_git(clone, "config", k, v)

    def write_binding(self, sid, key, value, clone=None):
        """One field of `sid`'s I17 binding in its own clone, or in `clone`, through the binding store's one writer
        (§8 F7)."""
        p = subprocess.run([sys.executable, str(self.binder), "set", sid, key, value],
                           cwd=str(self.clones[clone or SESSIONS[sid][0]]), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=derive_env(sid))
        if p.returncode != 0:
            raise OSError(f"the binding of {sid} did not take {key}={value}: {p.stdout.strip()}")

    def write_run_state(self, host, session="s1", keepalive="absent", prior=None):
        """Clone `a`'s run-state file of `fxFix` (TOOL-dWellOiledMachine-63 S6): a run of `session` leased on
        `host`, its keepalive `absent` as a lease verb's claim carries it unless the case names another, and no
        `keepalive:` line where `keepalive` is None (TOOL-dWellOiledMachine-94 S34), a `prior-session` line only
        where `prior` is given (TOOL-dWellOiledMachine-87 S4), and a `lease-utc` no claim carries, so the beat is due
        at once."""
        path = self.clones["a"] / "memory" / "builds" / FX / "RUN.md"
        path.write_bytes((f"# {FX} - run state\n\n## Run facts\nphase: RUNNING\nmode: slug\nlease-utc: "
                          f"2026-01-01T00:00:00Z\nhost: {host}\npid: absent\nsession: {session}\n"
                          + (f"keepalive: {keepalive}\n" if keepalive is not None else "")
                          + (f"prior-session: {prior}\n" if prior is not None else "")).encode("utf-8"))

    def run_driver(self, sid, *argv, clone=None, env=None):
        """`(exit, output)` of the driver run as a process in `sid`'s clone, as `sid`, or in `clone` under `env`."""
        p = subprocess.run([self.bash, str(self.driver), *argv], cwd=str(self.clones[clone or SESSIONS[sid][0]]),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env=env or derive_env(sid), stdin=subprocess.DEVNULL, timeout=600)
        return p.returncode, (p.stdout + p.stderr).replace("\r", "")

    def run_inproc(self, sid, body, clone=None, env=None, **put):
        """`(exit, output)` of `body` run in a shell that sourced the driver, after `load_driver_conf`, as `sid`, or
        in `clone` under `env`: the plant lives in that shell only."""
        script = self.top / f"plant-{time.time_ns()}.sh"
        script.write_bytes(('. "$1" || exit 2\n( load_driver_conf || exit 2\n' + body + '\n)\n').encode("utf-8"))
        env = dict(env or derive_env(sid))
        env.update(put)
        p = subprocess.run([self.bash, str(script), str(self.driver)], cwd=str(self.clones[clone or SESSIONS[sid][0]]),
                           capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
                           stdin=subprocess.DEVNULL, timeout=600)
        return p.returncode, (p.stdout + p.stderr).replace("\r", "")

    def run_driver_loop(self, sid, verb, *flags):
        """`(exit, output)` of the loop kit's `loop_transition.py <verb> <flags>` run in `sid`'s clone."""
        lt = resolve_kit_dir("loop", "loop_transition.py", KIT) / "loop_transition.py"
        p = subprocess.run([sys.executable, str(lt), verb, *flags], cwd=str(self.clones[SESSIONS[sid][0]]),
                           capture_output=True, text=True, encoding="utf-8", errors="replace", env=derive_env(sid),
                           stdin=subprocess.DEVNULL, timeout=600)
        return p.returncode, (p.stdout + p.stderr).replace("\r", "")

    def read_remote_ref(self, ref):
        return self.run_git(self.top, "--git-dir", str(self.origin), "rev-parse", "-q", "--verify", ref, check=False)

    def read_lease_status(self, tail, key="status"):
        """The remote lease `tail`'s record `key`, its `status` by default; `-` where it carries none."""
        body = self.run_git(self.top, "--git-dir", str(self.origin), "log", "-1", "--format=%B",
                            f"refs/gov/leases/{tail}", "--", check=False)
        return next((ln[len(key) + 2:] for ln in body.splitlines() if ln.startswith(f"{key}: ")), "-")

    def read_remote_refs(self, prefix):
        return self.run_git(self.top, "--git-dir", str(self.origin), "for-each-ref",
                            "--format=%(refname) %(objectname)", prefix, check=False)

    def write_body(self, text="the door fixture's message\n"):
        path = self.top / f"body-{time.time_ns()}-{secrets.token_hex(4)}.txt"   # two in one clock tick differ
        path.write_bytes(text.encode("utf-8"))
        return str(path)

    def write_post(self, sid, slug):
        """One `intake` post of `sid` on its own mail ref of `slug`."""
        return self.run_driver(sid, "--mail", "post", slug, "--to", f"build:{FY if slug == FX else FX}", "--kind",
                               "intake", "--subject", f"door fixture {sid} {time.time_ns()}", self.write_body())


def derive_env(sid):
    """This process's environment less every `GIT_` variable and the identity a case sets, then `sid`'s."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")
           and k not in ("GOV_NODE", "GOV_DOOR_VERB", "CLAUDE_CODE_SESSION_ID", "GOV_SESSION_KIND", "GOV_ACT")}
    env.update(GOV_RUNLOG="0", PYTHONIOENCODING="utf-8")
    if sid:
        env.update(CLAUDE_CODE_SESSION_ID=sid, USERNAME=SESSIONS[sid][1], USER=SESSIONS[sid][1])
    return env


def derive_node_env(user=SESSIONS["s1"][1]):
    """The node writer's environment: no session id, and `user` the user, tag `a`'s by default."""
    return dict(derive_env(None), USERNAME=user, USER=user)


#: The in-process delete: `remove_gov_ref <REF> <TIP>` under `$VERB`, the GOVREF_ names as `write_mail_ref` sets them.
REMOVE_BODY = """export GOV_DOOR_VERB="$VERB"
resolve_claim_remote >/dev/null || { echo "no remote"; exit 2; }
[ -n "$RUNLOG_GITDIR" ] || resolve_runlog_dirs || :
[ -z "$DOOR_CLOSING" ] || GOVREF_DOOR=("$DOOR_PY" "$DOOR_FIXTURE" --door-closing "$DOOR_CLOSING" door)
resolve_gov_door; GOVREF_RUNNER=observe_remote; GOVREF_REMOTE=$CR_NAME; GOVREF_GITDIR=$RUNLOG_GITDIR
remove_gov_ref "$REF" "$TIP"; rc=$?
echo "remove_gov_ref exit $rc · ${GOVREF_WHY:-deleted}"; exit $rc"""
#: The in-process tombstone: `write_lease_tombstone <slug> <unit id>` under `$VERB`.
TOMBSTONE_BODY = """export GOV_DOOR_VERB="$VERB"
write_lease_tombstone "$SLUG" "$UNIT_ID"; exit $?"""


#: The in-process forged write: `$MSG` committed on the fetched tip `$TIP` of `$REF` and written by `write_gov_ref`
#: under `$VERB`, so the door alone judges it, past the claim table a verb asks first.
FORGE_BODY = """export GOV_DOOR_VERB="$VERB"
resolve_claim_remote >/dev/null || { echo "no remote"; exit 2; }
[ -n "$RUNLOG_GITDIR" ] || resolve_runlog_dirs || :
git fetch -q "$CR_NAME" "+$REF:refs/gov/remote/forged" 2>&1 || { echo "no tip fetched"; exit 2; }
resolve_gov_door; GOVREF_RUNNER=observe_remote; GOVREF_REMOTE=$CR_NAME; GOVREF_GITDIR=$RUNLOG_GITDIR
c=$(build_gov_commit "$TIP" "$MSG") || { echo "no commit built"; exit 2; }
write_gov_ref "$REF" "$TIP" "$c"; rc=$?
echo "write_gov_ref exit $rc · ${GOVREF_WHY:-written}"; exit $rc"""
#: The in-process create: `$MSG` committed with no parent and written by `write_gov_ref` to `$REF` under `$VERB`.
CREATE_BODY = """export GOV_DOOR_VERB="$VERB"
resolve_claim_remote >/dev/null || { echo "no remote"; exit 2; }
[ -n "$RUNLOG_GITDIR" ] || resolve_runlog_dirs || :
resolve_gov_door; GOVREF_RUNNER=observe_remote; GOVREF_REMOTE=$CR_NAME; GOVREF_GITDIR=$RUNLOG_GITDIR
c=$(build_gov_commit "" "$MSG") || { echo "no commit built"; exit 2; }
write_gov_ref "$REF" "" "$c"; rc=$?
echo "write_gov_ref exit $rc · ${GOVREF_WHY:-written}"; exit $rc"""
#: The in-process acquire of the run lease `run/$CADENCE/$PERIOD`: `run_lease_verb`'s create after its own session
#: gate, which refuses a sessionless holder act before any write: its tag, claim read, table and writer.
ACQUIRE_BODY = """export GOV_DOOR_VERB=lease.acquire
tag=$(resolve_fleet_tag) || { echo "no fleet tag: $tag"; exit 2; }
FLEET_TAG=$tag; derive_lease_ref run "$CADENCE" "$PERIOD" >/dev/null || { echo "$LEASE_WHY"; exit 2; }
read_claims quiet || { echo "no claims read: $CL_WHY"; exit 2; }
check_claim_writable "${LEASE_REF#"$LEASE_NS"/}" lease "$tag" absent acquire || { echo "table refused: $CW_CAUSE"; exit 1; }
WL_REF=$LEASE_REF; WL_KIND=run; WL_SLUG=-; WL_TAG=$tag; WL_VERDICT=none; WL_WITNESS=-; WL_QUEUE=""; CW_NODE=""
write_claim "${LEASE_REF#"$LEASE_NS"/}" live absent quiet "" ""; rc=$?
echo "write_claim exit $rc · ${WC_WHY:-written}"; exit $rc"""
#: The in-process renewal: the beat's claim read, table and writer, run with no host gate (AC7).
RENEW_BODY = """read_claims quiet || { echo "no claims read: $CL_WHY"; exit 2; }
check_claim_writable "$SLUG" beat absent s1 absent "$REL"; echo "check_claim_writable exit $? · $CW_CLS"
write_claim "$SLUG" live absent quiet "$REL"; rc=$?
echo "write_claim exit $rc · ${WC_WHY:-written}"; exit $rc"""
#: The in-process class read (TOOL-dWellOiledMachine-87 S4): `check_claim_writable` in `$MODE`, handed the run-state
#: file's keepalive and session as `--beat` hands them, its class printed.
CLASS_BODY = """read_claims quiet || { echo "no claims read: $CL_WHY"; exit 2; }
fact "$REL" session >/dev/null; sid=$_fact; fact "$REL" keepalive >/dev/null
check_claim_writable "$SLUG" "$MODE" "$_fact" "$sid" "$_fact" "$REL"
echo "check_claim_writable class $CW_CLS"; exit 0"""


def run_remove(w, sid, ref, verb, closing="", **where):
    tip = w.read_remote_ref(ref)
    return w.run_inproc(sid, REMOVE_BODY, REF=ref, TIP=tip, VERB=verb, DOOR_CLOSING=closing,
                        DOOR_PY=sys.executable, DOOR_FIXTURE=str(pathlib.Path(__file__).resolve()), **where)


def check_node_case(w, case, check_run, check_fact):
    """One node-writer case of TOOL-dWellOiledMachine-63 §6 over the world `w`, each sessionless verb run in clone `a`
    as tag `a`'s user, the run-state file of `fxFix` naming `s1` on this host unless the case says otherwise."""
    node = {"clone": "a", "env": derive_node_env()}
    build_tail, unit_tail = f"{FX}/build", f"{FX}/unit/{UNIT}"
    if case in ("node-beat", "node-unregistered", "node-foreign-host"):
        check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
        w.write_run_state(build_records.read_host_name() if case != "node-foreign-host" else "another-host")
        before = w.read_remote_ref(f"refs/gov/leases/{build_tail}")
        if case == "node-beat":
            check_run("--beat with no session", *w.run_driver(None, "--beat", FX, **node), 0,
                      f"beat — {FX} · renewed")
            check_fact("the remote's build lease moved", w.read_remote_ref(f"refs/gov/leases/{build_tail}") != before)
        elif case == "node-unregistered":
            check_run("--beat with no session on a node with no fleet row",
                      *w.run_driver(None, "--beat", FX, clone="a", env=derive_node_env(NO_FLEET_USER)), 0,
                      f"door — refused · refs/gov/leases/{build_tail} · no-session")
            check_fact("the build lease is unchanged", w.read_remote_ref(f"refs/gov/leases/{build_tail}") == before)
        else:
            rel = f"memory/builds/{FX}/RUN.md"
            check_run("the beat's renewal of another host's run, with no session",
                      *w.run_inproc(None, RENEW_BODY, SLUG=FX, REL=rel, **node), 2,
                      f"door — refused · refs/gov/leases/{build_tail} · cross-session")
            check_fact("the build lease is unchanged", w.read_remote_ref(f"refs/gov/leases/{build_tail}") == before)
    elif case == "node-acquire-run":
        check_run("the sessionless acquire of run/wake/w1, past the --lease verb's own session gate",
                  *w.run_inproc(None, ACQUIRE_BODY, CADENCE="wake", PERIOD="w1", **node), 0, "write_claim exit 0")
        check_fact("the run lease records session absent", w.read_lease_status("run/wake/w1", "session") == "absent")
        check_fact("the run lease records fleet-tag a", w.read_lease_status("run/wake/w1", "fleet-tag") == "a")
    elif case == "node-cross-tag":
        check_run("s2 acquires the build lease on b", *w.run_driver("s2", "--lease", "acquire", "build", FX), 0)
        w.write_run_state(build_records.read_host_name())
        ref = f"refs/gov/leases/{build_tail}"
        tip = w.read_remote_ref(ref)
        msg = w.run_git(w.top, "--git-dir", str(w.origin), "log", "-1", "--format=%B", tip).replace(
            "session: s2", "session: absent")
        check_run("a sessionless renewal of tag b's lease",
                  *w.run_inproc(None, FORGE_BODY, REF=ref, TIP=tip, MSG=msg, VERB="lease.renew", **node), 2,
                  f"door — refused · {ref} · cross-session")
        check_fact("the build lease is unchanged", w.read_remote_ref(ref) == tip)
    elif case == "node-foreign-tombstone":
        w.write_binding("s2", "node", "a", clone="a")
        s2_on_a = dict(derive_env("s2"), USERNAME=SESSIONS["s1"][1], USER=SESSIONS["s1"][1])
        check_run("s2 acquires the unit lease on tag a",
                  *w.run_driver("s2", "--lease", "acquire", "unit", FX, UNIT, clone="a", env=s2_on_a), 0)
        w.write_run_state(build_records.read_host_name())
        check_run("the sessionless write_lease_tombstone of s2's lease",
                  *w.run_inproc(None, TOMBSTONE_BODY, VERB="lease.release", SLUG=FX, UNIT_ID=UNIT, **node),
                  2, f"door — refused · refs/gov/leases/{unit_tail} · forged-tombstone")
        check_fact("s2's unit lease reads live", w.read_lease_status(unit_tail) == "live")
        w2 = World()
        try:
            w2.write_world()
            check_run("s1 acquires the unit lease", *w2.run_driver("s1", "--lease", "acquire", "unit", FX, UNIT), 0)
            w2.write_run_state(build_records.read_host_name())
            check_run("the sessionless write_lease_tombstone of the hosted run's lease",
                      *w2.run_inproc(None, TOMBSTONE_BODY, VERB="lease.release", SLUG=FX, UNIT_ID=UNIT, **node),
                      0, f"lease — {unit_tail} · released withdrawn")
            check_fact("s1's unit lease reads withdrawn", w2.read_lease_status(unit_tail) == "withdrawn")
        finally:
            remove_tree(w2.top)
    elif case == "node-prune":
        check_run("s2 posts on its own ref of the build", *w.write_post("s2", FX), 0, "mail — posted")
        mail_b = f"refs/gov/mail/{FX}/b/s2"
        w.write_binding("s1", "build", FX)
        check_run("s1 copies the mail", *w.run_driver_loop("s1", "mail-records", f"--build={FX}"), 0, "record(s)")
        w.write_run_state(build_records.read_host_name())
        before = w.read_remote_ref(mail_b)
        check_run("the sessionless remove_gov_ref under life.unlease, no lease held",
                  *run_remove(w, None, mail_b, "life.unlease", **node), 2, f"door — refused · {mail_b} · not-holder")
        check_fact("s2's mail ref stays", bool(before) and w.read_remote_ref(mail_b) == before)
    elif case in ("node-prior-session", "node-foreign-keepalive"):
        check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
        check_run("s1 acquires the unit lease", *w.run_driver("s1", "--lease", "acquire", "unit", FX, UNIT), 0)
        prior = case == "node-prior-session"
        w.write_run_state(build_records.read_host_name(), "s2", "absent" if prior else "k2", "s1")
        before = w.read_remote_ref(f"refs/gov/leases/{build_tail}")
        if prior:
            check_run("--beat with no session, the lease under the prior session",
                      *w.run_driver(None, "--beat", FX, **node), 0, f"beat — {FX} · renewed")
            check_fact("the remote's build lease moved", w.read_remote_ref(f"refs/gov/leases/{build_tail}") != before)
        else:
            check_run("the beat's renewal under keepalive absent, the run's k2",
                      *w.run_inproc(None, RENEW_BODY, SLUG=FX, REL=f"memory/builds/{FX}/RUN.md", **node), 2,
                      f"door — refused · refs/gov/leases/{build_tail} · cross-session")
            check_fact("the build lease is unchanged", w.read_remote_ref(f"refs/gov/leases/{build_tail}") == before)
        check_run("the sessionless write_lease_tombstone of the prior session's unit lease",
                  *w.run_inproc(None, TOMBSTONE_BODY, VERB="lease.release", SLUG=FX, UNIT_ID=UNIT, **node),
                  *((0, f"lease — {unit_tail} · released withdrawn") if prior else
                    (2, f"door — refused · refs/gov/leases/{unit_tail} · forged-tombstone")))
        want = "withdrawn" if prior else "live"
        check_fact(f"s1's unit lease reads {want}", w.read_lease_status(unit_tail) == want)
    elif case == "node-parity":
        check_parity_case(w, node, check_run, check_fact)


def check_parity_case(w, node, check_run, check_fact):
    """`node-parity` (TOOL-dWellOiledMachine-87 AC3): the build lease of `fxFix` planted raw under each row's session
    and keepalive, then read by `check_claim_writable` in the row's mode and renewed past the claim table through
    `FORGE_BODY` under `lease.<mode>`, one line per row; a row where `mine` and the door's admission differ misses."""
    check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
    w.write_run_state(build_records.read_host_name(), "s2", "absent", "s1")
    ref, seen = f"refs/gov/leases/{FX}/build", set()
    for sid in ("s2", "s1", "s3"):
        for ka in ("absent", "k2"):
            for mode in ("beat", "take-over"):
                tip = w.read_remote_ref(ref)
                msg = w.run_git(w.top, "--git-dir", str(w.origin), "log", "-1", "--format=%B", tip)
                msg = re.sub(r"(?m)^keepalive: .*$", f"keepalive: {ka}", re.sub(r"(?m)^session: .*$", f"session: {sid}", msg))
                tip = write_raw_commit(w, ref, msg, tip)
                out = w.run_inproc(None, CLASS_BODY, SLUG=FX, REL=f"memory/builds/{FX}/RUN.md", MODE=mode, **node)[1]
                cls = (re.findall(r"check_claim_writable class (\S*)", out) or ["unread"])[-1]
                rc, out = w.run_inproc(None, FORGE_BODY, REF=ref, TIP=tip, MSG=msg, VERB=f"lease.{mode}", **node)
                door = "admits" if rc == 0 else "refuses" if "door — refused" in out else "unread"
                seen.add((cls == "mine", door))
                check_fact(f"row {sid} {ka} {mode} · claim {cls} · door {door}",
                           cls != "unread" and door != "unread" and (cls == "mine") == (door == "admits"))
    check_fact("the matrix holds a row both admit and one both refuse", {(True, "admits"), (False, "refuses")} <= seen)
    # TOOL-dWellOiledMachine-94 S34: the run's own session s2 under the run's keepalive, with the record's
    # `keepalive` line dropped, then with the run-state file's `keepalive:` fact dropped: both refuse in the door and
    # read not `mine`, as the `mine` rows read them.
    for label, drop, state_ka in (("record keepalive absent", True, "absent"), ("run-state keepalive absent", False, None)):
        w.write_run_state(build_records.read_host_name(), "s2", state_ka, "s1")
        for mode in ("beat", "take-over"):
            tip = w.read_remote_ref(ref)
            msg = w.run_git(w.top, "--git-dir", str(w.origin), "log", "-1", "--format=%B", tip)
            msg = re.sub(r"(?m)^session: .*$", "session: s2", msg)
            msg = re.sub(r"(?m)^keepalive: .*\n?", "", msg) if drop else re.sub(r"(?m)^keepalive: .*$", "keepalive: absent", msg)
            tip = write_raw_commit(w, ref, msg, tip)
            out = w.run_inproc(None, CLASS_BODY, SLUG=FX, REL=f"memory/builds/{FX}/RUN.md", MODE=mode, **node)[1]
            cls = (re.findall(r"check_claim_writable class (\S*)", out) or ["unread"])[-1]
            rc, out = w.run_inproc(None, FORGE_BODY, REF=ref, TIP=tip, MSG=msg, VERB=f"lease.{mode}", **node)
            door = "admits" if rc == 0 else "refuses" if "door — refused" in out else "unread"
            check_fact(f"row {label} {mode} · claim {cls} · door {door}",
                       cls not in ("unread", "mine") and door == "refuses")


def derive_token():
    """A `github-token`-class value made at run time, so no committed file carries one."""
    return "gh" + "p_" + secrets.token_hex(18)


def write_raw_commit(w, ref, msg, parent):
    """A gov-claim commit of `msg` on `parent` pushed raw from clone `a` to `ref`, past every door; its sha."""
    a = w.clones["a"]
    w.run_git(a, "fetch", "-q", FX_REMOTE, f"+{ref}:refs/fx/raw")
    p = subprocess.run(["git", "commit-tree", w.run_git(a, "mktree"), "-p", parent, "-m", msg], cwd=str(a),
                       capture_output=True, text=True, encoding="utf-8", input="",
                       env=dict(derive_env(None), **GOV_CLAIM_ENV))
    c = p.stdout.strip()
    w.run_git(a, "push", "-q", FX_REMOTE, f"{c}:{ref}")
    return c


def write_raw_witness(w, ref, value):
    """The remote's lease `ref` renewed raw, its record's `witness` key `value`."""
    tip = w.read_remote_ref(ref)
    w.run_git(w.clones["a"], "fetch", "-q", FX_REMOTE, f"+{ref}:refs/fx/raw")
    msg = re.sub(r"(?m)^witness: .*$", f"witness: {value}", w.run_git(w.clones["a"], "log", "-1", "--format=%B", tip))
    return write_raw_commit(w, ref, msg, tip)


def run_scan(*argv):
    """`(exit, output)` of the runtime kit's `secret_scan.py <argv>`."""
    rt = resolve_kit_dir("runtime", "secret_scan.py", KIT) / "secret_scan.py"
    p = subprocess.run([sys.executable, str(rt), *argv], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", stdin=subprocess.DEVNULL, timeout=600)
    return p.returncode, (p.stdout + p.stderr).replace("\r", "")


def read_request_key(out):
    """The content key a `--request` output's `request — <key> ·` line names, else ""."""
    m = re.search(r"request — ([0-9a-f]{12}) · ", out)
    return m.group(1) if m else ""


def check_token_case(w, case, check_run, check_fact):
    """One case of TOOL-dWellOiledMachine-57 §6 over the world `w`, each through the coordination verbs or the scan
    an adapter runs, never through the door itself."""
    token = derive_token()
    build_ref = f"refs/gov/leases/{FX}/build"
    if case == "token-lease":
        check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
        check_run("--lease renew of a clean record", *w.run_driver("s1", "--lease", "renew", "build", FX), 0)
        before = write_raw_witness(w, build_ref, token)
        check_run("--lease renew copying a witness holding the token",
                  *w.run_driver("s1", "--lease", "renew", "build", FX), 2,
                  f"door — refused · {build_ref} · token-shape github-token · population beat")   # S2: a renewal is a beat
        check_fact("the remote's build lease is unchanged", w.read_remote_ref(build_ref) == before)
    elif case == "token-mail":
        mail = f"refs/gov/mail/{FX}/a/s1"
        check_run("--mail post of a body holding the token",
                  *w.run_driver("s1", "--mail", "post", FX, "--to", f"build:{FY}", "--kind", "intake", "--subject",
                                "planted", w.write_body(f"the key is {token}\n")),
                  2, f"door — refused · {mail} · token-shape github-token · population mail")
        check_fact("the remote holds no mail ref of s1", not w.read_remote_ref(mail))
        check_run("--mail post of the clean body", *w.write_post("s1", FX), 0, "mail — posted")
        check_fact("the remote holds s1's mail ref", bool(w.read_remote_ref(mail)))
    elif case == "token-beat":
        check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
        w.write_run_state(build_records.read_host_name())
        before = write_raw_witness(w, build_ref, token)
        check_run("--beat copying a witness holding the token", *w.run_driver("s1", "--beat", FX), 0,
                  f"door — refused · {build_ref} · token-shape github-token · population beat")
        check_fact("the remote's build lease is unchanged", w.read_remote_ref(build_ref) == before)
    elif case in ("token-mirror", "token-adapter"):
        population = case[len("token-"):]
        dirty, clean = w.write_body(f"event: sent {token}\n"), w.write_body("event: sent nothing\n")
        check_run(f"payload {population} over the planted payload", *run_scan("payload", population, dirty), 1,
                  f"scan — refused · {population} · github-token")
        check_run(f"payload {population} over the clean payload", *run_scan("payload", population, clean), 0)
        check_run("payload chat, an unknown population", *run_scan("payload", "chat", clean), 2,
                  " ".join(("lease", "mail", "beat", "mirror", "request", "adapter")))
    elif case == "token-request":
        w.write_binding("s1", "owner", "yes")
        rc, out = w.run_driver("s1", "--request", w.write_body(f"build the thing with {token}\n"))
        check_run("--request of a text holding the token, owner-bound", rc, out, 0, "· published · ")
        key = read_request_key(out)
        body = w.run_git(w.top, "--git-dir", str(w.origin), "log", "-1", "--format=%B", f"refs/gov/requests/{key}",
                         "--", check=False)
        check_fact("the text commit carries <redacted:github-token>", "<redacted:github-token>" in body)
        check_fact("the text commit carries no token", bool(body) and token[4:] not in body)
        check_run("payload request over the published text", *run_scan("payload", "request", w.write_body(body)), 0)
    elif case == "forged-request-act":
        w.write_binding("s1", "owner", "act-0a1b2c3d4e5f")
        rc, out = w.run_driver("s1", "--request", w.write_body("build the act's thing\n"))
        key = read_request_key(out)
        check_run("--request in an act-bound session records the root", rc, out, 0, "not the owner's session")
        before = w.read_remote_ref(f"refs/gov/requests/{key}")
        check_run("--request-publish in the act-bound session", *w.run_driver("s1", "--request-publish", key), 2,
                  f"request — {key} · not published: not the owner's session")
        check_fact("the request ref gains no commit", bool(before) and w.read_remote_ref(f"refs/gov/requests/{key}") == before)
    elif case == "forged-request-raw":
        w.write_binding("s1", "owner", "yes")
        rc, out = w.run_driver("s1", "--request", w.write_body("build the owner's thing\n"))
        check_run("the owner's --request publishes", rc, out, 0, "· published · ")
        owned = read_request_key(out)
        w.write_binding("s1", "owner", "machine")
        text = w.write_body("build the forger's thing\n")
        rc, out = w.run_driver("s1", "--request", text)
        forged = read_request_key(out)
        check_run("a second --request, not owner-bound, records its root alone", rc, out, 0, "not the owner's session")
        ref = f"refs/gov/requests/{forged}"
        _, msg = run_scan("request-text", forged, text, "s1", "a")
        msg = re.sub(r"(?m)^proof: .*$", "proof: 000000000000", msg.rstrip("\n"))
        write_raw_commit(w, ref, msg, w.read_remote_ref(ref))
        check_run("--lease acquire request of the forged text on clone b",
                  *w.run_driver("s2", "--lease", "acquire", "request", forged), 1,
                  f"request — {forged} · unproven: proof")
        check_run("--lease acquire request of the owner's text on clone b",
                  *w.run_driver("s2", "--lease", "acquire", "request", owned), 0)


def check_namespace_case(w, case, check_run, check_fact):
    """One case of TOOL-dWellOiledMachine-992 AC3 over the world `w`: a life request through the session rule and
    the scan, or a binding through the fleet-tag rule from the runtime kit's own writer."""
    if case == "life-token":
        ref = f"refs/gov/life/{FX}"
        for n, by in enumerate(("-", derive_token())):
            rid = secrets.token_hex(6)
            msg = (f"gov-life {FX}/{rid}\n\nid: {rid}\nverb: pause\nbuild: {FX}\nby: {by}\nsession: s1\n"
                   f"fleet-tag: a\nrequested-utc: 2026-12-17T00:00:0{n}Z")
            if n == 0:
                check_run("s1's clean life request", *w.run_inproc("s1", CREATE_BODY, REF=ref, MSG=msg,
                                                                    VERB="life.request"), 0, "written")
                before = w.read_remote_ref(ref)
                check_fact("the remote holds the life request", bool(before))
                w.run_git(w.top, "--git-dir", str(w.origin), "update-ref", "-d", ref, before)
            else:
                check_run("s1's life request carrying the token",
                          *w.run_inproc("s1", CREATE_BODY, REF=ref, MSG=msg, VERB="life.request"), 2,
                          f"door — refused · {ref} · token-shape github-token · population life")
                check_fact("the remote holds no life request", not w.read_remote_ref(ref))
    elif case in ("attendance-token", "binding-token", "decision-token"):
        # 90 S52: each namespace scans under its own population, so a token in its record is refused naming it.
        ref, pop, head = {"attendance-token": ("refs/gov/attendance", "attendance", f"gov-attendance {FX}"),
                          "binding-token": (f"refs/gov/bindings/act-{secrets.token_hex(6)}", "binding", "gov-binding"),
                          "decision-token": (f"refs/gov/decisions/{FX}-{secrets.token_hex(3)}", "decision",
                                             "gov-decision")}[case]
        msg = (f"{head}\n\nvalue: {derive_token()}\nscope: session\nbuild: {FX}\nsession: s1\nnode: a\nfleet-tag: a\n"
               "written-utc: 2026-12-17T00:00:00Z")
        check_run(f"s1's {pop} record carrying the token",
                  *w.run_inproc("s1", CREATE_BODY, REF=ref, MSG=msg, VERB=""), 2,
                  f"door — refused · {ref} · token-shape github-token · population {pop}")
        check_fact(f"the remote holds no {pop} record", not w.read_remote_ref(ref))
    elif case == "binding-node":
        sh = resolve_kit_dir("runtime", "bindings.sh", KIT) / "bindings.sh"
        door = (KIT / "gov_record.py").as_posix()
        env = dict(derive_node_env(), GOV_DOOR_SCRIPT=door, GOV_DOOR_NODE="a")
        acts = ("act-" + secrets.token_hex(6), "act-" + secrets.token_hex(6))
        for act, node in zip(acts, ("b", "a")):
            p = subprocess.run([w.bash, sh.as_posix(), "write_binding", act, "1", node, "9b1c44e0a2f7"],
                               cwd=str(w.clones["a"]), capture_output=True, text=True, encoding="utf-8",
                               errors="replace", env=env, stdin=subprocess.DEVNULL, timeout=600)
            out = (p.stdout + p.stderr).replace("\r", "")
            ref = f"refs/gov/bindings/{act}"
            if node == "b":
                check_run("a sessionless binding naming node b, the door's --node a", p.returncode, out, 2,
                          f"door — refused · {ref} · cross-node")
                check_fact("the remote holds no binding of b", not w.read_remote_ref(ref))
            else:
                check_run("the supervisor's own binding, node a, no session set", p.returncode, out, 0,
                          f"written {ref}")
                check_fact("the remote holds the binding of a", bool(w.read_remote_ref(ref)))
    elif case in ("attendance-foreign", "attendance-owner"):
        ref = "refs/gov/attendance"
        msg = (f"gov-attendance {FX}\n\nvalue: unattended\nscope: session\nbuild: {FX}\nsession: s1\nfleet-tag: a\n"
               "written-utc: 2026-12-17T00:00:0{}Z")
        check_run("s1's override, the owner's bound session",
                  *w.run_inproc("s1", CREATE_BODY, REF=ref, MSG=msg.format(0), VERB=""), 0, "written")
        before = w.read_remote_ref(ref)
        check_fact("the remote holds s1's override", bool(before))
        sid = "s2" if case == "attendance-foreign" else "s1"
        rc, out = w.run_inproc(sid, FORGE_BODY, REF=ref, TIP=before, MSG=msg.format(1), VERB="")
        if sid == "s2":
            check_run("s2's override naming s1's session", rc, out, 2, f"door — refused · {ref} · cross-session")
            check_fact("the attendance ref is unchanged", w.read_remote_ref(ref) == before)
        else:
            check_run("s1's second override on its tip", rc, out, 0, "written")
            check_fact("the attendance ref moved", w.read_remote_ref(ref) not in ("", before))


def check_namespace_coverage():
    """`(held, lines)` of TOOL-dWellOiledMachine-84 S3: each `refs/gov/<name>` literal of the runtime, unattended,
    memory-tree, lib and run-gates kits and the lander `push-main.sh` (TOOL-dWellOiledMachine-94 S11), whose first
    `case "$ref"` arm of `write_gov_ref` runs no door, in any `gov_ref_sh` copy, outside `DOOR_EXEMPT`. An empty
    population or a copy with no door arm misses, so a probe that read nothing never holds.
    WHAT IT DOES NOT CHECK: a ref spelled through a variable, which no literal names, nor which rule the door meets."""
    import fnmatch
    top = pathlib.Path(subprocess.run(["git", "-C", str(KIT), "rev-parse", "--show-toplevel"], capture_output=True,
                                      text=True, encoding="utf-8", check=True).stdout.strip())
    lander = resolve_kit_dir("lib", "gov-ref.sh", KIT).parent / "push-main.sh"   # the lander sits at the tool root
    kits = [resolve_kit_dir("runtime", "secret_scan.py", KIT), resolve_kit_dir("unattended", "unattended.sh", KIT), KIT,
            resolve_kit_dir("lib", "gov-ref.sh", KIT), resolve_kit_dir("run-gates", "post-merge.sh", KIT),
            *([lander] if lander.is_file() else [])]
    p = subprocess.run(["git", "-C", str(top), "grep", "-ohE", "refs/gov/[a-z-]+/?", "--",
                        *(pathlib.Path(os.path.relpath(k, top)).as_posix() for k in kits)],  # gov:one-root — the top is git's own of the resolved kit
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    population = sorted(set(p.stdout.split()))
    lines, misses = [f"{SAY}: namespace-coverage · population · {len(population)} ref(s)"], []
    if not population:
        misses.append("the population is empty")
    for kit, anchor in BLOCK_COPIES:
        text = (resolve_kit_dir(kit, anchor, KIT) / anchor).read_bytes().decode("utf-8").replace("\r\n", "\n")
        block = text[text.index("# >>> gov_ref_sh"):text.index("# <<< gov_ref_sh")]
        body = block[block.index('case "$ref" in'):]
        body = body[:body.index("\n  esac")]
        arms = [(m.group(1).split("|"), m.group(2).strip() != ";;")
                for m in re.finditer(r"^    ([^\s()]+)\)(.*)$", body, re.M)]
        if not any(door for _pats, door in arms):
            misses.append(f"{kit}/{anchor} has no door arm")
        for ref in population:
            door = next((d for pats, d in arms if any(fnmatch.fnmatchcase(ref, pt) for pt in pats)), False)
            if not door and ref not in DOOR_EXEMPT:
                misses.append(f"{ref} · no door entry in {kit}/{anchor}")
    lines += [f"{SAY}: namespace-coverage · exempt · {r} · {why}" for r, why in DOOR_EXEMPT.items()]
    return not misses, lines + [f"{SAY}: namespace-coverage · unmatched · {m}" for m in misses]


def check_host_parity():
    """`(held, lines)` of TOOL-dWellOiledMachine-90 S29: the Python `build_records.read_host_name` and the bash
    `lib-unattended.sh#read_host_name` print one name with `COMPUTERNAME=AbC` and with it unset. A side that prints
    nothing misses, so two silent readers never agree."""
    lib = resolve_kit_dir("unattended", "lib-unattended.sh", KIT) / "lib-unattended.sh"
    found, _tried, refusal = scan_bash(str(lib))
    if not found:
        return False, [f"{SAY}: host-parity · miss · no bash: {refusal}"]
    lines, misses = [], []
    for label, cn in (("COMPUTERNAME=AbC", "AbC"), ("COMPUTERNAME unset", None)):
        env = {k: v for k, v in os.environ.items() if k != "COMPUTERNAME"}
        if cn:
            env["COMPUTERNAME"] = cn
        said = []
        for argv in ([sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import build_records; "
                      "print(build_records.read_host_name())", str(KIT)],
                     [found, "-c", '. "$1" >/dev/null 2>&1; read_host_name', "_", lib.as_posix()]):
            p = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
                               stdin=subprocess.DEVNULL, timeout=120)
            said.append(p.stdout.strip())
        lines.append(f"{SAY}: host-parity · {label} · python {said[0] or '-'} · bash {said[1] or '-'}")
        if not said[0] or said[0] != said[1]:
            misses.append(f"{label}: python {said[0]!r}, bash {said[1]!r}")
    return not misses, lines + [f"{SAY}: host-parity · miss · {m}" for m in misses]


def check_raised_case():
    """`(held, lines)` of TOOL-dWellOiledMachine-999 S5: with `BLOCK_COPIES` pointed at one `gov-claim.sh` copy whose
    `# >>> gov_ref_sh` marker is gone, `unwired` and `namespace-coverage` raise `ValueError`, and `run_cases` still
    runs `host-parity` after them and prints its count line. An exception that leaves `run_cases` is the miss."""
    global BLOCK_COPIES
    marker, anchor = "# >>> gov_ref_sh", "gov-claim.sh"
    kept, top, out, misses = BLOCK_COPIES, pathlib.Path(tempfile.mkdtemp(prefix="dfr")), io.StringIO(), []
    try:
        text = (KIT / anchor).read_bytes().decode("utf-8")
        copy = top / anchor
        copy.write_bytes("".join(ln for ln in text.splitlines(True) if marker not in ln).encode("utf-8"))
        BLOCK_COPIES = (("memory-tree", str(copy)),)   # absolute, so resolve_kit_dir's probe joins it unchanged
        with contextlib.redirect_stdout(out):
            run_cases(("unwired", "namespace-coverage", "host-parity"), "", "")
    except Exception as exc:  # noqa: BLE001 — the defect this case stands for, reported as its miss
        misses.append(f"the run ended at {type(exc).__name__}: {exc}")
    finally:
        BLOCK_COPIES = kept
        remove_tree(top)
    said = out.getvalue()
    wants = [f"{SAY}: {c} · {w}" for c in ("unwired", "namespace-coverage") for w in ("raised ValueError", "MISSED")]
    misses += [f"no line opens «{w}»" for w in (*wants, f"{SAY}: host-parity · held", f"{SAY}: 3 case(s) · 2 missed")
               if not any(ln.startswith(w) for ln in said.splitlines())]
    return not misses, [f"  | {ln}" for ln in said.splitlines()] + [f"{SAY}: raised-case · miss · {m}" for m in misses]


def check_case(case, verb, closing):
    """`(held, lines)` of one case over a fresh world."""
    if case == "raised-case":
        return check_raised_case()
    if case == "namespace-coverage":
        return check_namespace_coverage()
    if case == "host-parity":
        return check_host_parity()
    lines, misses = [], []

    def check_run(label, rc, out, want_rc, *wants):
        last = [ln for ln in out.splitlines() if ln.strip()]
        lines.append(f"{SAY}: {case} · {label} · exit {rc} · {(last or ['nothing'])[-1]}")
        if rc != want_rc or any(w not in out for w in wants):
            misses.append(f"{label}: exit {rc}, want {want_rc} and {wants}: {out.strip()[-400:]}")

    def check_fact(label, cond):
        lines.append(f"{SAY}: {case} · {label} · {'yes' if cond else 'NO'}")
        if not cond:
            misses.append(label)

    w = World()
    try:
        # 0.01 h, 36 s, not the spec's 0.001 h: 3.6 s is under one driver run here, so a first run could pass it
        w.write_world(f"[runtime]\nact-ceiling = {CEILING_HOURS}\n" if case == "quiesce-ceiling" else None)
        mail_a, unit_tail = f"refs/gov/mail/{FX}/a/s1", f"{FX}/unit/{UNIT}"
        if case == "own-mail":
            check_run("--mail post as s1 on its own ref", *w.write_post("s1", FX), 0, "mail — posted")
            check_fact("the remote holds s1's mail ref", bool(w.read_remote_ref(mail_a)))
        elif case in ("cross-session-mail", "unwired"):
            w.write_post("s1", FX)
            before = w.read_remote_ref(mail_a)
            plant = ('derive_mail_ref() { MAIL_REF="refs/gov/mail/%s/a/s1"; MAIL_WHY=""; printf \'%%s\\n\' "$MAIL_REF"; }'
                     % FX if case == "cross-session-mail" else "GOVREF_DOOR=()")
            sid = "s2" if case == "cross-session-mail" else "s1"
            body = (plant + '\nmain --mail post %s --to build:%s --kind intake --subject planted "$BODY"' % (FX, FY))
            rc, out = w.run_inproc(sid, body, BODY=w.write_body())
            if case == "cross-session-mail":
                check_run("--mail post as s2 onto s1's ref", rc, out, 2, f"door — refused · {mail_a} · cross-session")
            else:
                check_run("--mail post with GOVREF_DOOR=()", rc, out, 2, "door — not wired")
                counts = []
                for kit, anchor in BLOCK_COPIES:
                    text = (resolve_kit_dir(kit, anchor, KIT) / anchor).read_bytes().decode("utf-8")
                    block = text[text.index("# >>> gov_ref_sh"):text.index("# <<< gov_ref_sh")]
                    counts.append(block.count("GOVREF_DOOR"))
                lines.append(f"{SAY}: {case} · GOVREF_DOOR in each gov_ref_sh copy · {' '.join(map(str, counts))}")
                check_fact("every copy counts GOVREF_DOOR alike", len(set(counts)) == 1 and counts[0] > 0)
            check_fact("the remote's mail ref is unchanged", w.read_remote_ref(mail_a) == before)
        elif case in ("foreign-release", "forged-tombstone", "holder-tombstone"):
            check_run("s1 acquires the unit lease", *w.run_driver("s1", "--lease", "acquire", "unit", FX, UNIT), 0)
            if case == "foreign-release":
                check_run("s2 releases it --as withdrawn", *w.run_driver("s2", "--lease", "release", "unit", FX, UNIT,
                                                                   "--as", "withdrawn"),
                    1, f"lease refused — live-holder · {unit_tail}")
            elif case == "forged-tombstone":
                check_run("s2's write_lease_tombstone under lease.release",
                    *w.run_inproc("s2", TOMBSTONE_BODY, VERB="lease.release", SLUG=FX, UNIT_ID=UNIT),
                    2, f"door — refused · refs/gov/leases/{unit_tail} · forged-tombstone")
            else:
                check_run("s1's write_lease_tombstone under lease.release",
                    *w.run_inproc("s1", TOMBSTONE_BODY, VERB="lease.release", SLUG=FX, UNIT_ID=UNIT),
                    0, f"lease — {unit_tail} · released withdrawn")
            want = "withdrawn" if case == "holder-tombstone" else "live"
            check_fact(f"the unit lease reads {want}", w.read_lease_status(unit_tail) == want)
        elif case == "prune-no-lease":
            check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
            w.write_post("s1", FX)
            refs = w.read_remote_refs(f"refs/gov/mail/{FX}/")
            check_run("--unlease as s2, who holds no lease", *w.run_driver("s2", "--unlease", FX), 2, "not-holder")
            check_fact("every mail ref stays", w.read_remote_refs(f"refs/gov/mail/{FX}/") == refs and bool(refs))
            w.write_binding("s2", "build", FX)
            check_run("s2 copies the mail", *w.run_driver_loop("s2", "mail-records", f"--build={FX}"), 0, "record(s)")
            check_run("s2's remove_gov_ref under life.unlease", *run_remove(w, "s2", mail_a, "life.unlease"), 2,
                f"door — refused · {mail_a} · not-holder")
            check_fact("the ref stays", w.read_remote_refs(f"refs/gov/mail/{FX}/") == refs)
        elif case == "closing-build":
            check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
            check_run("s2 posts on its own ref of the build", *w.write_post("s2", FX), 0, "mail — posted")
            mail_b = f"refs/gov/mail/{FX}/b/s2"
            if not verb:
                check_run("--unlease as the holder", *w.run_driver("s1", "--unlease", FX), 0, "build lease withdrawn")
                recs = sorted((w.clones["a"] / "memory" / "builds" / FX / "build").glob("*-mailbox-message-*.md"))
                texts = [r.read_bytes().decode("utf-8") for r in recs]
                check_fact("one mailbox-message record per message, each State undisposed",
                     bool(texts) and all("**State:** undisposed" in t for t in texts))
                check_fact("s2's mail ref is deleted", not w.read_remote_ref(mail_b))
                check_fact("the build lease reads withdrawn", w.read_lease_status(f"{FX}/build") == "withdrawn")
                # DEPL-dShippedRelease-4 AC14: over a `landed` tombstone the same verb closes nothing a second time
                check_run("s1 acquires the second build's lease", *w.run_driver("s1", "--lease", "acquire", "build", FY), 0)
                check_run("s1 releases it --as landed", *w.run_driver("s1", "--lease", "release", "build", FY, "--as",
                                                                   "landed"), 0, "released landed")
                lease = f"refs/gov/leases/{FY}/build"
                stood = w.read_remote_ref(lease)
                check_run("--unlease over a landed tombstone", *w.run_driver("s1", "--unlease", FY), 0, "already closed")
                check_fact("it writes nothing", bool(stood) and w.read_remote_ref(lease) == stood)
            else:
                w.write_binding("s1", "build", FX)
                check_run("s1 copies the mail", *w.run_driver_loop("s1", "mail-records", f"--build={FX}"), 0, "record(s)")
                rc, out = run_remove(w, "s1", mail_b, verb, closing)
                if verb in (closing, *gov_record.DOOR_CLOSING_VERBS):
                    check_run(f"remove_gov_ref under {verb}, a closing verb here", rc, out, 0, "deleted")
                    check_fact("the ref is deleted", not w.read_remote_ref(mail_b))
                else:
                    check_run(f"remove_gov_ref under {verb}", rc, out, 2, "not-closing-verb")
                    check_fact("the ref stays", bool(w.read_remote_ref(mail_b)))
        elif case == "other-mailbox":
            check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
            w.write_post("s1", FY)
            mail_y = f"refs/gov/mail/{FY}/a/s1"
            before = w.read_remote_ref(mail_y)
            w.write_binding("s1", "build", FX)
            check_run("the holder's remove_gov_ref of another build's ref", *run_remove(w, "s1", mail_y, "life.unlease"),
                2, "delete-refused")
            check_fact("the other build's ref is unchanged", bool(before) and w.read_remote_ref(mail_y) == before)
        elif case == "quiesce-ceiling":
            check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
            check_run("s2 acquires the unit lease on b", *w.run_driver("s2", "--lease", "acquire", "unit", FX, UNIT), 0)
            check_run("--quiesce, the first run", *w.run_driver("s1", "--quiesce", FX), 3, "quiesce — waiting · 1 unit lease(s)")
            time.sleep(CEILING_HOURS * 3600 + 2)
            check_run("--quiesce past the ceiling", *w.run_driver("s1", "--quiesce", FX), 0, f"quiesce — done · {FX}")
            recs = sorted((w.clones["a"] / "memory" / "builds" / FX / "build").glob("*-quiesce-*.md"))
            text = recs[-1].read_bytes().decode("utf-8") if recs else ""
            entries = [e.split() for v in gov_record.read_field_lines(text, "Unit-leases") for e in v.split(";")]
            check_fact("the quiesce record's Unit-leases names ceiling",
                 any(e[:2] == [f"refs/gov/leases/{unit_tail}", "ceiling"] for e in entries))
            check_run("--unlease", *w.run_driver("s1", "--unlease", FX), 0, "build lease withdrawn")
            check_fact("the unit lease reads withdrawn", w.read_lease_status(unit_tail) == "withdrawn")
            w2 = World()
            try:
                w2.write_world()
                check_run("no quiesce · s1 acquires the build lease", *w2.run_driver("s1", "--lease", "acquire", "build", FX), 0)
                check_run("no quiesce · s2 acquires the unit lease", *w2.run_driver("s2", "--lease", "acquire", "unit", FX, UNIT), 0)
                check_run("no quiesce · --unlease", *w2.run_driver("s1", "--unlease", FX), 2,
                    f"door — refused · refs/gov/leases/{unit_tail} · forged-tombstone")
                check_fact("no quiesce · the unit lease stays live", w2.read_lease_status(unit_tail) == "live")
            finally:
                remove_tree(w2.top)
        elif case in NODE_CASES:
            check_node_case(w, case, check_run, check_fact)
        elif case in TOKEN_CASES:
            check_token_case(w, case, check_run, check_fact)
        elif case in NAMESPACE_CASES:
            check_namespace_case(w, case, check_run, check_fact)
        elif case == "fenced-push-forged":
            check_run("s1 acquires the build lease", *w.run_driver("s1", "--lease", "acquire", "build", FX), 0)
            rc, out = run_fenced_push(w)
            check_run("run_build_push with a beat naming s2", rc, out, 1,
                f"door — refused · refs/gov/leases/{FX}/build · cross-session")
    finally:
        remove_tree(w.top)
    return not misses, lines + [f"{SAY}: {case} · miss · {m}" for m in misses]


def run_fenced_push(w):
    """AC9: the commit queue's `run_build_push` in clone `a` as `s1`, its fence read planted to hand a beat whose
    record names `s2`; `(exit, output)`, exit 1 where the push was refused and the branch and lease stayed."""
    rt = resolve_kit_dir("runtime", "commit_queue.py", KIT)
    lease = f"refs/gov/leases/{FX}/build"
    tip = w.read_remote_ref(lease)
    a = w.clones["a"]
    w.run_git(a, "fetch", "-q", FX_REMOTE, f"+{lease}:refs/gov/remote/leases/{FX}/build")
    record = w.run_git(a, "log", "-1", "--format=%B", tip).replace("session: s1", "session: s2")
    tree = w.run_git(a, "mktree")
    beat = subprocess.run(["git", "commit-tree", tree, "-p", tip, "-m", record], cwd=str(a), capture_output=True,
                          text=True, encoding="utf-8", env=dict(derive_env("s1"), GIT_AUTHOR_NAME="gov-claim",
                          GIT_AUTHOR_EMAIL="gov-claim@invalid", GIT_COMMITTER_NAME="gov-claim",
                          GIT_COMMITTER_EMAIL="gov-claim@invalid")).stdout.strip()
    w.run_git(a, "checkout", "-q", "-b", f"build/{FX}")
    w.run_git(a, "commit", "-q", "--allow-empty", "--no-verify", "-m", "a pass")
    script = ("import sys, os; sys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[2]); import commit_queue as q\n"
              "q.read_build_fence = lambda repo, build, unit=None: (sys.argv[3], sys.argv[4], sys.argv[5])\n"
              "ok, line = q.run_build_push(sys.argv[2], 'build/%s', 'pass-commit', '%s')\nsys.exit(0 if ok else 1)\n"
              % (FX, FX))
    p = subprocess.run([sys.executable, "-c", script, str(rt), str(a), lease, tip, beat], cwd=str(a),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=derive_env("s1"),
                       stdin=subprocess.DEVNULL, timeout=600)
    out = (p.stdout + p.stderr).replace("\r", "")
    unchanged = w.read_remote_ref(lease) == tip and not w.read_remote_ref(f"refs/heads/build/{FX}")
    out += f"\n{SAY}: the remote's branch and lease {'unchanged' if unchanged else 'MOVED'}\n"
    return (p.returncode if unchanged else 9), out


def run_cases(cases, verb, closing):
    """Run each case, print its lines, and return the missed count. A case that raises is a miss named by its type and
    the cases after it run, whatever the type (TOOL-dWellOiledMachine-999 S4)."""
    missed = 0
    for case in cases:
        try:
            held, lines = check_case(case, verb, closing)
        except Exception as exc:  # noqa: BLE001 — a case that raised is a missed case, named
            held, lines = False, [f"{SAY}: {case} · raised {type(exc).__name__}: {exc}"]
        missed += not held
        for line in lines:
            print(line)
        print(f"{SAY}: {case} · {'held' if held else 'MISSED'} · exit {0 if held else 1}", flush=True)
    if len(cases) > 1:
        print(f"{SAY}: {len(cases)} case(s) · {missed} missed")
    return missed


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


def main(argv):
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    if argv[:1] == ["--door-closing"] and len(argv) >= 3:
        gov_record.DOOR_CLOSING_VERBS = gov_record.DOOR_CLOSING_VERBS + (argv[1],)
        return gov_record.main(argv[2:])
    ap = argparse.ArgumentParser(prog="door_fixture.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("--case", choices=CASES)
    ap.add_argument("--verb", default="")
    ap.add_argument("--closing", default="")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args(argv)
    if a.list:
        print("\n".join(CASES))
        return 0
    if not a.case:
        check_suite_grant(os.path.basename(sys.argv[0]), "the record door fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    return 1 if run_cases((a.case,) if a.case else CASES, a.verb, a.closing) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""commit_keys.py — the `Gov-*` trailers written from the binding at every commit site, and the commit-key check
at the push and in `commit-msg` (TOOL-dWellOiledMachine-33).

THE ONE WRITER. `derive_gov_trailers(binding, identity)` turns a binding into the lines every commit site writes:
`Gov-Act: <act>`, `Gov-Unit: <unit>` and `Gov-Item: <instance key>` (I14), each only where the binding names it,
then `Gov-Session` as `trace.identity` says: none under `act-only`, the harness session id under `session`, and
under `salted` `derive_session_digest(<id>)`, the HMAC-SHA256 of the id under the node salt in lowercase hex, the
value the act binding's `digest:` carries. `read_commit_binding(repo, act)` reads the binding: for an act (`--act`,
else `GOV_ACT`) the act's pending record (`act.py`), its `cause` the instance key and the unit the key's `<pass>`;
else the session binding (I17) of `CLAUDE_CODE_SESSION_ID`, an act's where it names one and the owner's where
`owner` reads `yes`. The owner's binding writes no `Gov-Act:`: a commit carrying neither act mark is the owner's.
The sites are the commit queue (`commit_queue.enqueue_commit`), the lander (`push-main.sh`) and the
`prepare-commit-msg` filler in the owner's session.

THE NODE SALT is read by `read_node_salt` from the node's credential store and never from a file: the Windows
Credential Manager target `gov-node-salt`, libsecret's `service gov key node-salt`, or, where
`runtime.secret-home` reads `env-injected`, `GOV_NODE_SALT` as the service manager hands it to the process. A
store holding none is written once with 32 random bytes; no store reachable is exit 2, `commit keys — salted
needs a node salt: <why>`. The salt is never printed, logged or passed to a child.

THE CHECK, `check_commit_keys(repo, rng, identity)`: the `Gov-Act:` half is `bindings.check_bindings` over the
act-made commits of the range, called and never copied (`no act`, `unmarked` and `malformed` red, `not-local`
counted and never passed); the `Gov-Session` half is one `commit keys —` line per finding naming the sha and the
rule: `gov-session-under-act-only`, `no-gov-session` (an act-made commit with none under `session`) and
`raw-or-foreign-digest` (under `salted`, a value that is not 64 hex or, on an act-made commit, differs from its
binding's `digest:`). A commit carrying neither act mark is graded by the `act-only` and `salted` rules alone.
The four keys are read through the one trailer reader, which refuses a key the trailer key table does not register.

    python commit_keys.py trailers [--act <act>]     the lines, one per line; exit 2 no binding
    python commit_keys.py digest <session>           the salted digest; exit 2 no node salt
    python commit_keys.py --check [--default-tip <sha>]
                                                     the leg over `<current default>..HEAD`, `--no-merges`:
                                                     exit 0 clean, 1 a finding, 2 a refusal
    python commit_keys.py --message <file>           the `commit-msg` arm over the commit being made
    python commit_keys.py --selftest [--plant <case>]
                                                     every plant in a bare remote and its clones under the temp dir

`commits.edge-check` (`push-leg` the default, `commit-msg`, `off`) is read first by `--check` and `--message`:
`off` prints `commit keys — off (commits.edge-check: off)`, exit 0; `--message` checks only under `commit-msg`.

WHAT IT DOES NOT CHECK: a commit made with `--no-verify`, which only the push leg grades; an act-made commit with
no `Gov-Session` under `salted`, which the rule table passes; two first uses racing to write the salt, where the
later write wins (TOOL-dWellOiledMachine-90's lock); and a macOS keychain, which is not a store read here.
"""
from __future__ import annotations

import hashlib
import hmac
import os
import pathlib
import re
import secrets
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act  # noqa: E402 - the pending act record and the policy reader
import bindings  # noqa: E402 - the binding reader, its verdict and the one trailer reader
import session_binding  # noqa: E402 - the I17 session binding

SAY = "commit keys"
GOV_KEYS = ("Gov-Act", "Gov-Unit", "Gov-Item", "Gov-Session")
IDENTITIES = ("act-only", "session", "salted")
EDGE_CHECKS = ("push-leg", "commit-msg", "off")
OFF_LINE = f"{SAY} — off (commits.edge-check: off)"
HEX64 = re.compile(r"[0-9a-f]{64}")
TRAILER_RE = re.compile(r"[A-Za-z0-9-]+: ")
SALT_TARGET = "gov-node-salt"
SALT_ENV = "GOV_NODE_SALT"
SALT_ATTRS = ("service", "gov", "key", "node-salt")
STORE_BOUND = 60  # seconds one credential-store call may take


class SaltMissing(LookupError):
    """No node salt is reachable, so nothing salted can be written."""


def read_policy_key(key, repo=None) -> str:
    """`key` as the policy kit's `get` prints it in `repo`; ValueError naming why it is unread."""
    try:
        return act.read_act_policy(key, repo)
    except ValueError as exc:
        raise ValueError(str(exc).replace("act — refused · ", "")) from None


def read_trace_identity(repo=None) -> str:
    """`trace.identity`, one of IDENTITIES; ValueError for any other answer."""
    value = read_policy_key("trace.identity", repo)
    if value not in IDENTITIES:
        raise ValueError(f"trace.identity reads {value!r}, which is none of {', '.join(IDENTITIES)}")
    return value


def run_secret_tool(args, stdin=None):
    """`secret-tool <args>`'s stdout, or None where it fails; the salt rides stdin, never the argv."""
    try:
        p = subprocess.run(["secret-tool", *args], input=stdin, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=STORE_BOUND)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return p.stdout.rstrip("\n") if p.returncode == 0 else None


def write_node_salt(salt) -> None:
    """Write `salt` into this node's credential store: `CredWriteW` on the generic target `gov-node-salt`, or
    `secret-tool store`. OSError where the store refuses."""
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes

        class CREDENTIAL(ctypes.Structure):
            _fields_ = [("Flags", wintypes.DWORD), ("Type", wintypes.DWORD), ("TargetName", wintypes.LPWSTR),
                        ("Comment", wintypes.LPWSTR), ("LastWritten", wintypes.FILETIME),
                        ("CredentialBlobSize", wintypes.DWORD), ("CredentialBlob", ctypes.POINTER(ctypes.c_ubyte)),
                        ("Persist", wintypes.DWORD), ("AttributeCount", wintypes.DWORD),
                        ("Attributes", ctypes.c_void_p), ("TargetAlias", wintypes.LPWSTR),
                        ("UserName", wintypes.LPWSTR)]

        blob = salt.encode("utf-16-le")   # the encoding `read_credential_manager` reads an even-length blob in
        buf = (ctypes.c_ubyte * len(blob)).from_buffer_copy(blob)
        cred = CREDENTIAL(Type=1, TargetName=SALT_TARGET, CredentialBlobSize=len(blob),
                          CredentialBlob=ctypes.cast(buf, ctypes.POINTER(ctypes.c_ubyte)), Persist=2, UserName="gov")
        advapi = ctypes.WinDLL("advapi32", use_last_error=True)
        advapi.CredWriteW.argtypes = [ctypes.POINTER(CREDENTIAL), wintypes.DWORD]
        advapi.CredWriteW.restype = wintypes.BOOL
        if not advapi.CredWriteW(ctypes.byref(cred), 0):   # 1: CRED_TYPE_GENERIC · 2: CRED_PERSIST_LOCAL_MACHINE
            raise OSError(f"CredWriteW refused the target {SALT_TARGET}: error {ctypes.get_last_error()}")
        return
    if run_secret_tool(["store", "--label=gov node salt", *SALT_ATTRS], stdin=salt) is None:
        raise OSError("secret-tool store refused the node salt")


def read_node_salt(repo=None) -> str:
    """S6: this node's salt from its credential store, written once with 32 random bytes where the store holds
    none. SaltMissing naming why where no store is reachable."""
    try:
        home = read_policy_key("runtime.secret-home", repo)
    except ValueError as exc:
        raise SaltMissing(str(exc)) from None
    if home == "env-injected":
        salt = os.environ.get(SALT_ENV, "")
        if not salt:
            raise SaltMissing(f"runtime.secret-home is env-injected and the service manager set no {SALT_ENV}")
        return salt
    if os.name == "nt":
        from secret_scan import read_credential_manager

        def read():
            return read_credential_manager(SALT_TARGET)
    elif sys.platform.startswith("linux") and shutil.which("secret-tool"):
        def read():
            return run_secret_tool(["lookup", *SALT_ATTRS])
    else:
        raise SaltMissing(f"no credential store this kit reads on {sys.platform} (runtime.secret-home {home})")
    salt = read()
    if not salt:
        try:
            write_node_salt(secrets.token_hex(32))
        except OSError as exc:
            raise SaltMissing(str(exc)) from None
        salt = read()
    if not salt:
        raise SaltMissing("the credential store holds no salt after it was written")
    return salt


def derive_session_digest(session, repo=None) -> str:
    """S5: the HMAC-SHA256 of the harness session id under the node salt, 64 lowercase hex."""
    return hmac.new(read_node_salt(repo).encode("utf-8"), session.encode("utf-8"), hashlib.sha256).hexdigest()


def read_commit_binding(repo=None, act_id=None) -> dict:
    """The binding a commit site runs under, `{"act", "unit", "item", "session"}` each where it is named: an
    act's (`act_id`, else GOV_ACT) from its pending record, else the session binding of CLAUDE_CODE_SESSION_ID,
    an act's or the owner's. LookupError naming why there is none."""
    act_id = act_id or os.environ.get("GOV_ACT", "").strip() or None
    if act_id is None:
        sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "").strip()
        if not sid:
            raise LookupError("neither GOV_ACT nor CLAUDE_CODE_SESSION_ID names this process's binding")
        try:
            held = session_binding.read_binding(sid, repo)
        except session_binding.Refused as exc:
            raise LookupError(str(exc)) from None
        if held is None:
            raise LookupError(f"no session binding for {sid} in this repository")
        header = held[0]
        if header.get("act", "none") != "none":
            act_id = header["act"]
        elif header.get("owner") == "yes":
            return {"session": sid}
        else:
            raise LookupError(f"the session binding of {sid} reads owner {header.get('owner')} and names no act")
    if not act.ACT_RE.fullmatch(act_id):
        raise LookupError(f"{act_id!r} is not an act id")
    rec = act.read_act(act_id, repo) or {}
    binding = {"act": act_id}
    key = rec.get("cause", "none")
    if key != "none":
        binding["item"] = key
        unit = key.partition("@")[2].partition("#")[0]
        if unit:
            binding["unit"] = unit
    if rec.get("session", act.PENDING) != act.PENDING:
        binding["session"] = rec["session"]
    return binding


def derive_gov_trailers(binding, identity, repo=None) -> list:
    """S1: the `Gov-*` lines for `binding` under `trace.identity` `identity`, in their order."""
    lines = [f"{key}: {binding[field]}" for key, field in (("Gov-Act", "act"), ("Gov-Unit", "unit"),
                                                          ("Gov-Item", "item")) if binding.get(field)]
    sid = binding.get("session")
    if sid and identity == "session":
        lines.append(f"Gov-Session: {sid}")
    elif sid and identity == "salted":
        lines.append(f"Gov-Session: {derive_session_digest(sid, repo)}")
    return lines


def derive_trailered_message(message, lines) -> str:
    """`message` with `lines` joined to its trailer block before the attribution trailer, or as a trailer
    paragraph of their own where its last paragraph is no trailer block; a line it already holds is not added."""
    body = message.rstrip("\n")
    if not lines:
        return body + "\n"
    head, sep, last = body.rpartition("\n\n")
    rows = last.split("\n")
    if sep and all(TRAILER_RE.match(r) for r in rows):
        at = next((i for i, r in enumerate(rows) if r.lower().startswith("co-authored-by:")), len(rows))
        rows[at:at] = [ln for ln in lines if ln not in rows]
        return head + "\n\n" + "\n".join(rows) + "\n"
    return body + "\n\n" + "\n".join(lines) + "\n"


def derive_session_rule(sessions, acts, identity, repo, state):
    """The `Gov-Session` rule one commit breaks, or None: `sessions` its values, `acts` the acts it is made by,
    None for a commit carrying neither act mark."""
    if identity == "act-only":
        return "gov-session-under-act-only" if sessions else None
    if identity == "session":
        return "no-gov-session" if acts is not None and not sessions else None
    if identity == "salted" and sessions:
        want = None
        if acts and len(set(acts)) == 1 and act.ACT_RE.fullmatch(acts[0]):
            want = (bindings.read_binding(repo, acts[0], state)["fields"] or {}).get("digest")
        if any(not HEX64.fullmatch(v) or (acts is not None and v != want) for v in sessions):
            return "raw-or-foreign-digest"
    return None


def check_commit_keys(repo, rng, identity, default_tip=None, state=None):
    """S7 over `rng`: `(lines, rc)`, the `Gov-Act:` half's lines, one `commit keys —` line per finding and the
    total; rc 0 only where neither half reds. ValueError names an unregistered key, LookupError a refusal."""
    state = {} if state is None else state
    rows = bindings.read_commits(repo, ["--no-merges", rng], GOV_KEYS)   # every key registered, or nothing is read
    lines, rc = bindings.check_bindings(repo, default_tip, state)
    _n, made = bindings.read_act_commits(repo, rng)
    by_sha = {c["sha"]: (c["acts"] or [c["committer"]]) for c in made}
    found = 0
    for row in rows:
        rule = derive_session_rule(row["trailers"]["Gov-Session"], by_sha.get(row["sha"]), identity, repo, state)
        if rule:
            found += 1
            lines.append(f"{SAY} — {row['sha'][:8]} · Gov-Session · {rule}")
    lines.append(f"{SAY} — {len(made)} act-made commits in {rng} · trace.identity {identity} · {found} finding(s)")
    return lines, 1 if rc or found else 0


def check_message_keys(repo, path, identity):
    """S9's `commit-msg` arm: S7 over the one commit being made, its act mark read from `git var
    GIT_COMMITTER_IDENT` and the message's `Gov-Act:`; `(lines, rc)`."""
    text = pathlib.Path(path).read_bytes().decode("utf-8", "replace")
    parsed = bindings.run_git(repo, ["interpret-trailers", "--parse"], stdin=text.encode("utf-8")).decode("utf-8", "replace")
    pairs = [ln.partition(":") for ln in parsed.splitlines()]
    acts = [v.strip() for k, _s, v in pairs if k.strip() == "Gov-Act"]
    sessions = [v.strip() for k, _s, v in pairs if k.strip() == "Gov-Session"]
    ident = bindings.run_git(repo, ["var", "GIT_COMMITTER_IDENT"]).decode("utf-8", "replace")
    hit = re.search(r"<([^>]*)>", ident)
    email = hit.group(1) if hit else ""
    who = email[:-len(bindings.ACT_EMAIL)] if email.lower().endswith(bindings.ACT_EMAIL) else None
    lines, red, state = [], False, {}
    made = bool(acts) or who is not None
    if made:
        verdict, shown = bindings.derive_act_verdict(repo, acts, who, state)
        lines.append(f"act — this commit · {verdict} · {shown}")
        red = not verdict.startswith("bound")
    rule = derive_session_rule(sessions, (acts or [who]) if made else None, identity, repo, state)
    if rule:
        lines.append(f"{SAY} — this commit · Gov-Session · {rule}")
    return lines, 1 if red or rule else 0


def run_cli(argv) -> int:
    repo = os.getcwd()
    try:
        if argv[:1] == ["trailers"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--act")):
            binding = read_commit_binding(repo, argv[2] if len(argv) == 3 else None)
            for line in derive_gov_trailers(binding, read_trace_identity(repo), repo):
                print(line)
            return 0
        if argv[:1] == ["digest"] and len(argv) == 2:
            print(derive_session_digest(argv[1], repo))
            return 0
        if argv[:1] in (["--check"], ["--message"]):
            mode = read_policy_key("commits.edge-check", repo)
            if mode not in EDGE_CHECKS:
                raise ValueError(f"commits.edge-check reads {mode!r}, which is none of {', '.join(EDGE_CHECKS)}")
            if mode == "off":
                print(OFF_LINE)
                return 0
            if argv[0] == "--message" and len(argv) == 2:
                if mode != "commit-msg":
                    return 0
                lines, rc = check_message_keys(repo, argv[1], read_trace_identity(repo))
            elif argv[0] == "--check" and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--default-tip")):
                tip = argv[2] if len(argv) == 3 else None
                lines, rc = check_commit_keys(repo, bindings.derive_act_range(repo, tip), read_trace_identity(repo), tip)
            else:
                raise ValueError("usage: --check [--default-tip <sha>] | --message <file>")
            print("\n".join(lines))
            return rc
    except SaltMissing as exc:
        print(f"{SAY} — salted needs a node salt: {exc}", file=sys.stderr)
        return 2
    except (LookupError, ValueError, OSError) as exc:
        print(f"{SAY} — refused · {exc}", file=sys.stderr)
        return 2
    print(f"{SAY} — usage: trailers [--act <act>] | digest <session> | --check [--default-tip <sha>] | "
          f"--message <file> | --selftest [--plant {'|'.join(PLANTS)}]", file=sys.stderr)
    return 2


# ---- the self-test: a bare remote and its clones under the temp dir, one plant per case -----------------------
FX_ACT = bindings.FIXTURE_ACTS[1]
FX_SID = "6c1f0b8e-2a7d-4f43-9e0b-1d2c3b4a5f60"
FX_KEY = "item.fx.unit@TOOL-tFix-33#0a1b2c3d"
FX_SALT = "fixture-store-" + "5a" * 16
FX_CHARTER = "Co-Authored-By: Fx <fx@example.invalid>"
SCRUBBED = ("GOV_ACT", "CLAUDE_CODE_SESSION_ID", SALT_ENV, "GOV_REMOTE", "GOV_DEFAULT_BRANCH", "GOV_BUILD")


def set_fixture_hooks(clone, hooks) -> None:
    """The clone's own `core.hooksPath`, so a node-wide hooks path never runs in a fixture."""
    hooks.mkdir(exist_ok=True)
    bindings.run_fixture_git(clone, "config", "core.hooksPath", hooks.as_posix())


def write_keys_policy(clone, text) -> None:
    """`text` as the clone's policy file, committed and pushed to `main`, the revision the policy kit reads."""
    (clone / ".governance").mkdir(exist_ok=True)
    (clone / ".governance" / "policy.toml").write_text(text, encoding="utf-8", newline="\n")
    bindings.run_fixture_git(clone, "add", ".governance/policy.toml")
    bindings.run_fixture_git(clone, "commit", "-q", "--no-verify", "-m", "policy")
    bindings.run_fixture_git(clone, "push", "-q", "--no-verify", "origin", "HEAD:refs/heads/main")


def read_fixture_committer(fx, clone, act_id) -> dict:
    rc, out = bindings.run_fixture_shell(fx, clone, "derive_act_identity", act_id)
    if rc:
        raise OSError(f"derive_act_identity {act_id} exited {rc}: {out}")
    return dict(line.split("=", 1) for line in out.splitlines())


def write_keys_commit(fx, clone, message, act_id=None) -> str:
    """An empty commit carrying `message`, under `act_id`'s committer where one is given; -> its sha."""
    committer = read_fixture_committer(fx, clone, act_id) if act_id else None
    bindings.run_fixture_git(clone, "commit", "-q", "--no-verify", "--allow-empty", "-m", message,
                             env=bindings.build_fixture_env(committer))
    return bindings.run_fixture_git(clone, "rev-parse", "HEAD")


def run_keys_cli(cwd, *args, env=None, script=None) -> tuple:
    """This module's CLI, or `script`'s, in `cwd`: `(exit, stdout and stderr)`."""
    p = subprocess.run([sys.executable, "-B", str(script or pathlib.Path(__file__)), *args], cwd=cwd,
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=dict(bindings.build_fixture_env(), **(env or {})), timeout=300)
    return p.returncode, (p.stdout + p.stderr).strip()


def write_fixture_act(clone, act_id, session) -> None:
    """A pending act record naming FX_KEY and `session`, as `build_act_launch` writes one."""
    act.write_act_pending({"act": act_id, "item": "item.fx.unit", "work-order": f"{FX_KEY}·task-sha {bindings.FIXTURE_TASK}",
                           "harness": "claude-code", "session": session, "node": "a", "cause": FX_KEY, "epoch": "1",
                           "transcript": f"claude-code:{session}", "state": "running"}, clone)


def build_keys_clone(fx, top, identity="session", digest=None):
    """A fixture clone on a branch, its hooks its own, with FX_ACT's pending record and its binding published."""
    a = bindings.build_bindings_fixture(top, identity)
    set_fixture_hooks(a, top / "no-hooks")
    bindings.run_fixture_git(a, "checkout", "-q", "-b", "w")
    write_fixture_act(a, FX_ACT, FX_SID)
    rc, out = bindings.run_fixture_shell(fx, a, "write_binding", FX_ACT, "1", "a", bindings.FIXTURE_TASK,
                                         *([digest] if digest else []))
    if rc:
        raise OSError(f"write_binding exited {rc}: {out}")
    return a


def run_plant_queue(fx, top):
    """AC1, AC4's clean half: the queue's commit carries the four keys in the trailer block holding `Pass:`, and
    `--check` over it exits 0."""
    a = build_keys_clone(fx, top)
    (a / "ret.txt").write_text("a planted return\n", encoding="utf-8")
    import commit_queue
    sha = commit_queue.enqueue_commit(a, "tFix", a, ["ret.txt"],
                                      f"TOOL-tFix-33: a planted return\n\nPass: TOOL-tFix-33\n{FX_CHARTER}\n", FX_ACT)
    block = bindings.run_fixture_git(a, "log", "-1", "--format=%B", sha).rsplit("\n\n", 1)[-1].split("\n")
    want = [f"Gov-Act: {FX_ACT}", "Gov-Unit: TOOL-tFix-33", f"Gov-Item: {FX_KEY}", f"Gov-Session: {FX_SID}"]
    held = "Pass: TOOL-tFix-33" in block and all(w in block for w in want) and block[-1] == FX_CHARTER
    rc, out = run_keys_cli(a, "--check")
    return held and rc == 0, f"trailer block {block}; --check exit {rc}{'' if rc == 0 else ': ' + out[-300:]}"


def run_plant_unmarked(fx, top):
    """AC4: an act commit under the act committer with no `Gov-Act:` reads `unmarked`, exit 1."""
    a = build_keys_clone(fx, top)
    sha = write_keys_commit(fx, a, f"an act commit naming no act\n\nGov-Session: {FX_SID}", FX_ACT)
    rc, out = run_keys_cli(a, "--check")
    hit = f"act — {sha[:8]} · unmarked" in out
    return rc == 1 and hit, f"--check exit {rc}, {sha[:8]} {'reads' if hit else 'DOES NOT read'} unmarked"


def run_plant_session(fx, top):
    """AC6: each identity's planted act commit reds its rule; a digest equal to the binding's passes."""
    cases = (("act-only", f"Gov-Session: {FX_SID}", "gov-session-under-act-only"),
             ("session", "", "no-gov-session"),
             ("salted", f"Gov-Session: {FX_SID}", "raw-or-foreign-digest"),
             ("salted", "Gov-Session: " + "cd" * 32, "raw-or-foreign-digest"),
             ("salted", "Gov-Session: " + bindings.FIXTURE_DIGEST, None))
    held, seen = True, []
    for i, (identity, line, rule) in enumerate(cases):
        sub = top / str(i)
        sub.mkdir()
        a = build_keys_clone(fx, sub, identity, bindings.FIXTURE_DIGEST if identity == "salted" else None)
        sha = write_keys_commit(fx, a, f"plant {i}\n\nGov-Act: {FX_ACT}" + (f"\n{line}" if line else ""), FX_ACT)
        rc, out = run_keys_cli(a, "--check")
        ok = (rc == 1 and f"{SAY} — {sha[:8]} · Gov-Session · {rule}" in out) if rule else rc == 0
        held = held and ok
        seen.append(f"{identity} {line or 'no Gov-Session'}: exit {rc}{'' if ok else ' WRONG: ' + out[-200:]}")
    return held, "; ".join(seen)


def run_plant_digest(fx, top):
    """AC7: two digests under the stub store agree, are its HMAC, and the salt is in no file; no store, exit 2."""
    a = bindings.build_bindings_fixture(top, "salted")
    write_keys_policy(a, '[trace]\nidentity = "salted"\n\n[runtime]\nsecret-home = "env-injected"\n')
    r1, r2 = (run_keys_cli(a, "digest", FX_SID, env={SALT_ENV: FX_SALT}) for _ in range(2))
    want = hmac.new(FX_SALT.encode(), FX_SID.encode(), hashlib.sha256).hexdigest()
    rc, out = run_keys_cli(a, "digest", FX_SID)
    leaks = [p.name for p in top.rglob("*") if p.is_file() and FX_SALT.encode() in p.read_bytes()]
    ok = r1 == r2 == (0, want) and rc == 2 and "salted needs a node salt" in out and not leaks
    return ok, (f"digests {r1[1][:12]}… and {r2[1][:12]}… (want {want[:12]}…), no store exit {rc} «{out[-120:]}», "
                f"salt in {leaks or 'no file'}")


def run_plant_off(fx, top):
    """AC8: under `off` an unmarked act commit passes: `--check` and `--message` print the off line, exit 0."""
    a = build_keys_clone(fx, top)
    write_keys_policy(a, '[commits]\nedge-check = "off"\n')
    write_keys_commit(fx, a, "an unmarked act commit", FX_ACT)
    (top / "msg").write_text("an unmarked act commit\n", encoding="utf-8")
    got = [run_keys_cli(a, "--check"), run_keys_cli(a, "--message", str(top / "msg"))]
    return got == [(0, OFF_LINE)] * 2, f"--check and --message answer {got}"


def run_plant_unregistered(fx, top):
    """AC9: a kit beside a trailer key table holding no `Gov-Item` row refuses, exit 2, naming the key."""
    a = build_keys_clone(fx, top)
    kits = top / "k"
    shutil.copytree(HERE, kits / HERE.name, ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
    policy = act.launch.resolve_kit_dir("policy", "policy.py", HERE)
    shutil.copytree(policy, kits / policy.name, ignore=shutil.ignore_patterns("__pycache__"))
    table = bindings.resolve_kit_dir("playbook", "edges.toml", HERE)
    text = (table / "edges.toml").read_text(encoding="utf-8")
    cut = re.sub(r'\[\[trailer\]\]\r?\nkey = "Gov-Item"\r?\n[^\[]*', "", text)
    (kits / table.name).mkdir()
    (kits / table.name / "edges.toml").write_text(cut, encoding="utf-8")
    rc, out = run_keys_cli(a, "--check", script=kits / HERE.name / pathlib.Path(__file__).name)
    ok = cut != text and rc == 2 and "'Gov-Item' is not registered" in out
    return ok, f"the cut table {'lost' if cut != text else 'KEPT'} its Gov-Item row; --check exit {rc} «{out[-160:]}»"


def build_hooks_clone(fx, top):
    """A clone holding the runtime, policy and playbook kits and the python resolver at the bare prefix, the
    layout both hooks probe second, so no tool root is spelled and a moved prefix installs alike; and this
    repository's two hooks as its own; -> (clone, the owner's env) or None where no hook is tracked."""
    root = next((d for d in HERE.parents if (d / ".githooks" / "prepare-commit-msg").is_file()), None)
    if root is None:
        return None
    a = build_keys_clone(fx, top)
    tools = a
    shutil.copytree(HERE, tools / HERE.name, ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
    policy = act.launch.resolve_kit_dir("policy", "policy.py", HERE)
    shutil.copytree(policy, tools / policy.name, ignore=shutil.ignore_patterns("__pycache__"))
    table = bindings.resolve_kit_dir("playbook", "edges.toml", HERE)
    (tools / table.name).mkdir()
    shutil.copyfile(table / "edges.toml", tools / table.name / "edges.toml")
    shims = bindings.resolve_kit_dir("lib", "resolve-python.sh", HERE)
    (tools / shims.name).mkdir()
    for name in ("resolve-python.sh", "refuse-wrong-shell.sh"):
        shutil.copyfile(shims / name, tools / shims.name / name)
    hooks = top / "fixture-hooks"
    hooks.mkdir()
    for name in ("prepare-commit-msg", "commit-msg"):
        shutil.copyfile(root / ".githooks" / name, hooks / name)
    set_fixture_hooks(a, hooks)
    session_binding.set_binding(FX_SID, lambda header, sections: None, repo=a)
    return a, dict(bindings.build_fixture_env(), CLAUDE_CODE_SESSION_ID=FX_SID)


def run_plant_hooks(fx, top):
    """AC3, AC5: the filler writes `Gov-Session` and no `Gov-Act:` into the owner's commit and leaves a message
    carrying a `Gov-*` trailer byte for byte; strict's `commit-msg` arm refuses an unmarked act commit, HEAD
    unmoved, while the default preset makes it and the push leg reds it."""
    built = build_hooks_clone(fx, top)
    if built is None:
        return None, "no tracked .githooks/prepare-commit-msg above this kit, so the hook plants did not run"
    a, owner = built

    def run_commit(message, env):
        p = subprocess.run(["git", "commit", "-q", "--allow-empty", "-m", message], cwd=a, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=300)
        return p.returncode, bindings.run_fixture_git(a, "log", "-1", "--format=%B"), (p.stdout + p.stderr).strip()

    seen = []
    _rc, body, err = run_commit("x", owner)
    filled = f"Gov-Session: {FX_SID}" in body.split("\n") and "Gov-Act:" not in body
    seen.append(f"owner commit {'filled' if filled else 'NOT FILLED: ' + repr(body) + ' ' + err[-200:]}")
    kept = "y\n\nGov-Session: another-session"
    _rc, body, _err = run_commit(kept, owner)
    same = body == kept
    seen.append(f"a Gov-* message {'unchanged' if same else 'CHANGED: ' + repr(body)}")
    actor = bindings.build_fixture_env(read_fixture_committer(fx, a, FX_ACT))
    write_keys_policy(a, 'preset = "strict"\n')
    head = bindings.run_fixture_git(a, "rev-parse", "HEAD")
    rc, _body, err = run_commit("an unmarked act commit", actor)
    refused = rc == 1 and bindings.run_fixture_git(a, "rev-parse", "HEAD") == head
    seen.append(f"strict act commit exit {rc}{', HEAD unmoved' if refused else ' MADE: ' + err[-200:]}")
    write_keys_policy(a, '[trace]\nidentity = "session"\n')
    rc, _body, err = run_commit("an unmarked act commit", actor)
    sha = bindings.run_fixture_git(a, "rev-parse", "HEAD")
    crc, out = run_keys_cli(a, "--check")
    leg = rc == 0 and crc == 1 and f"act — {sha[:8]} · unmarked" in out
    seen.append(f"default act commit exit {rc}, the push leg exit {crc}{'' if leg else ': ' + (err + out)[-200:]}")
    return filled and same and refused and leg, "; ".join(seen)


PLANTS = {"queue": run_plant_queue, "unmarked": run_plant_unmarked, "session": run_plant_session,
          "digest": run_plant_digest, "off": run_plant_off, "unregistered": run_plant_unregistered,
          "hooks": run_plant_hooks}


def run_commit_keys_fixture(plant=None) -> int:
    """Each plant, or the one named, in its own short-named directory under the temp dir; 0 when each holds."""
    names = [plant] if plant else list(PLANTS)
    for name in (*SCRUBBED, *bindings.GIT_ENV_LEAKS):
        os.environ.pop(name, None)
    try:
        fx = {"bash": bindings.hosts.resolve_bash(bindings.BINDINGS_SH.as_posix())}
    except LookupError as exc:
        print(f"{SAY}: refused · no bash runs bindings.sh: {exc}", file=sys.stderr)
        return 2
    root, failed, skipped = pathlib.Path(tempfile.mkdtemp(prefix="ck")), 0, 0
    try:
        for i, name in enumerate(names):
            top = root / str(i)
            top.mkdir()
            try:
                ok, detail = PLANTS[name](fx, top)
            except (OSError, ValueError, LookupError, subprocess.SubprocessError) as exc:
                ok, detail = False, f"the plant did not complete: {exc}"
            print(f"{'SKIP' if ok is None else 'PASS' if ok else 'FAIL'} {name} — {detail}")
            failed += ok is False
            skipped += ok is None
    finally:
        bindings.remove_tree(root)
    print(f"{SAY}: selftest · {len(names) - failed - skipped} of {len(names)} plant(s) held · {skipped} skipped")
    return 1 if failed else 0


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8")
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["--selftest"]:
        if len(args) == 1 or (len(args) == 3 and args[1] == "--plant" and args[2] in PLANTS):
            return run_commit_keys_fixture(args[2] if len(args) == 3 else None)
        args = []
    return run_cli(args)


if __name__ == "__main__":
    sys.exit(main())

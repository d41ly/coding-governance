#!/usr/bin/env python3
"""intake.py — the intake record: each owner prompt written verbatim, its secrets redacted and its size capped
(TOOL-dWellOiledMachine-4, I27).

    python intake.py hook                          the UserPromptSubmit pack: `session_id` and `prompt` on stdin
    python intake.py show <key>                    the record of one content key, exit 0; `intake — <key> · none`, exit 1
    python intake.py log --session <id>            that session's receipts, one `<key> <receipt>` line each
    python intake.py fixture [--case <name>] [--plant <break>]
                                                   AC1-AC4 over a scratch repository

THE RECORD is node-local and never committed, under `<git-common-dir>/requests/`, the directory the unattended
kit's `--request` keeps per content key: `<key>.md`, the prompt's text, written once through a temp file and
`os.replace`, the first copy kept as `--request` keeps it; and `<key>.intake`, one receipt line per arrival,
appended with one write:

    origin=hook session=<id> received-utc=<utc> redacted=<n> bytes=<n> capped=<yes|no>

`<key>` is what the loop kit's `request.py key -` prints for the prompt as typed, the prompt piped on its stdin,
so an unredacted prompt never touches disk; any failure of that verb is a write error. `write_intake`, the one
write path, renders the text through the redactor's `render_redacted`, counting `scan_secrets`' spans as
`redacted`, then cuts the result to INTAKE_CAP_BYTES at a UTF-8 boundary, `capped=yes`; `bytes` is the prompt's
own length. A prompt that is empty or whitespace writes nothing.

THE HOOK writes only for the owner's sessions: it reads the session's binding (`session_binding.py`'s
`read_binding`); `owner: yes` writes, an act's or a machine's binding writes nothing, and no binding writes
nothing and says `intake — not written · no session binding for <id>` on stderr, exit 0. Any error exits 1, never
2, with one `intake — not written · <why>` line on stderr (TOOL-dWellOiledMachine-75): the pack is a `record`
pack, whose exit 2 the dispatcher says and never obeys, so a lost record is a failed pack, refused under
`runtime.hook-failure` `closed` and journaled under `open`.

WHAT IT DOES NOT CHECK: the dispatcher's refusal itself, which the dispatcher's fixture observes; and the
payload's field names, the harness's hook reference, are unmeasured on the claude-code adapter's `prompt-submit`
row.
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import launch  # noqa: E402
import redaction  # noqa: E402
import session_binding  # noqa: E402

SAY = "intake"
#: The cap on one prompt's stored text, a KiB-round figure as this repository's caps are (§8 F2).
INTAKE_CAP_BYTES = 65536
#: The bound on `request.py key -`, inside the pack's 5000 ms budget.
KEY_TIMEOUT_S = 4
KEY_RE = re.compile(r"[0-9a-f]{12}")
WORD_RE = re.compile(r"[a-z][a-z0-9-]*")
RECEIPT_KEYS = ("origin", "session", "received-utc", "redacted", "bytes", "capped")


def resolve_requests_dir(root=None) -> pathlib.Path:
    """`<git-common-dir>/requests` of the repository at `root` (the working directory where None)."""
    return session_binding.resolve_bindings_dir(root).parent.parent / "requests"


def derive_intake_key(text) -> str:
    """The content key `request.py key -` prints for `text`, piped on its stdin; ValueError where it prints none."""
    verb = launch.resolve_kit_dir("loop", "request.py", HERE) / "request.py"
    p = subprocess.run([sys.executable, "-B", str(verb), "key", "-"], input=text, capture_output=True,
                       encoding="utf-8", errors="replace", timeout=KEY_TIMEOUT_S)
    key = p.stdout.strip()
    if p.returncode != 0 or not KEY_RE.fullmatch(key):
        raise ValueError(f"request.py key - exited {p.returncode}: {(key or p.stderr.strip())[:200]}")
    return key


def render_intake_text(text) -> tuple[str, int, bool]:
    """(the stored text, the secrets redacted, whether it was capped): redacted first, then cut to the cap."""
    redacted = len(redaction.scan_secrets(text))
    data = redaction.render_redacted(text).encode("utf-8")
    if len(data) <= INTAKE_CAP_BYTES:
        return data.decode("utf-8"), redacted, False
    # a cut inside a character leaves a partial tail, which "ignore" drops: the text ends on a whole character
    return data[:INTAKE_CAP_BYTES].decode("utf-8", "ignore"), redacted, True


def write_intake_text(path, stored) -> bool:
    """Write `<key>.md` once, through a temp file and `os.replace`; False where a first copy is kept."""
    if path.exists():
        return False
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_bytes(stored.encode("utf-8"))
    # ponytail: two first writers of one key race to the replace; both hold the same key's words, so either copy is the first
    os.replace(tmp, path)
    return True


def render_receipt(fields) -> str:
    return " ".join(f"{k}={fields[k]}" for k in RECEIPT_KEYS) + "\n"


def parse_receipt(line) -> dict:
    return dict(cell.partition("=")[::2] for cell in line.split())


def write_intake(text, origin, fields, root=None):
    """S2: the record of `text` arriving from `origin`, `fields` holding its `session` -> its key, or None for an
    empty text, which writes nothing. Any error raises, having appended no receipt."""
    if not isinstance(text, str):
        raise ValueError(f"the prompt is {type(text).__name__}, not text")
    if not text.strip():
        return None
    if not (isinstance(origin, str) and WORD_RE.fullmatch(origin)):
        raise ValueError(f"origin {origin!r} is not one lowercase word")
    sid = session_binding.check_session_id(fields.get("session"))
    key = derive_intake_key(text)
    stored, redacted, capped = render_intake_text(text)
    home = resolve_requests_dir(root)
    home.mkdir(parents=True, exist_ok=True)
    write_intake_text(home / f"{key}.md", stored)
    line = render_receipt({"origin": origin, "session": sid, "received-utc": session_binding.render_utc(),
                           "redacted": redacted, "bytes": len(text.encode("utf-8")),
                           "capped": "yes" if capped else "no"})
    with open(home / f"{key}.intake", "ab") as fh:
        fh.write(line.encode("utf-8"))
    return key


def read_intake(key, root=None):
    """S3: (the text or None, the parsed receipts) of `key`, or None where the key has no record."""
    if not (isinstance(key, str) and KEY_RE.fullmatch(key)):
        raise ValueError(f"key {key!r} is not twelve hex digits")
    home = resolve_requests_dir(root)
    md, receipts = home / f"{key}.md", home / f"{key}.intake"
    if not md.is_file() and not receipts.is_file():
        return None
    text = md.read_bytes().decode("utf-8") if md.is_file() else None
    lines = receipts.read_bytes().decode("utf-8").splitlines() if receipts.is_file() else []
    return text, [parse_receipt(ln) for ln in lines if ln.strip()]


def read_session_owner(sid, root=None):
    """The `owner` of the session's binding, or None where it has no binding."""
    held = session_binding.read_binding(sid, root)
    return None if held is None else held[0].get("owner")


def run_hook(payload, root=None) -> int:
    """S4: the owner's prompt written, any other session's left alone; raises on a write error."""
    sid = payload.get("session_id")
    owner = read_session_owner(sid, root)
    if owner is None:
        print(f"{SAY} — not written · no session binding for {sid}", file=sys.stderr)
        return 0
    if owner == "yes":
        write_intake(payload.get("prompt"), "hook", {"session": sid}, root)
    return 0


def run_log(sid, root=None) -> int:
    home = resolve_requests_dir(root)
    lines = []
    for path in sorted(home.glob("*.intake")) if home.is_dir() else []:
        for line in path.read_bytes().decode("utf-8").splitlines():
            if parse_receipt(line).get("session") == sid:
                lines.append(f"{path.stem} {line}")
    print("\n".join(lines) if lines else f"{SAY} — session {sid} · none")
    return 0 if lines else 1


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):   # the fixture runs a verb under a captured stream
            stream.reconfigure(encoding="utf-8", newline="\n")
    try:
        if argv == ["hook"]:
            payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
            if not isinstance(payload, dict):
                raise ValueError("the hook payload is not a JSON object")
            return run_hook(payload)
        if len(argv) == 2 and argv[0] == "show":
            held = read_intake(argv[1])
            if held is None:
                print(f"{SAY} — {argv[1]} · none")
                return 1
            text, receipts = held
            print(f"{SAY} — {argv[1]} · {len(receipts)} receipt(s)")
            for r in receipts:
                print(render_receipt(r), end="")
            print()
            sys.stdout.write(text or "")
            return 0
        if len(argv) == 3 and argv[:2] == ["log", "--session"]:
            return run_log(session_binding.check_session_id(argv[2]))
    except Exception as exc:  # noqa: BLE001 — any error is the one line; the hook's is a failed pack, exit 1
        if argv == ["hook"]:
            print(f"{SAY} — not written · {type(exc).__name__}: {exc}", file=sys.stderr)
            return 1
        print(f"{SAY} — refused · {exc}", file=sys.stderr)
        return 2
    if argv[:1] == ["fixture"]:
        opts = dict(zip(argv[1::2], argv[2::2]))
        if len(argv) % 2 and set(opts) <= {"--case", "--plant"} and opts.get("--case") in (None, *CASE_RUNS) \
                and opts.get("--plant") in (None, *PLANTS):
            return run_fixture(opts.get("--case"), opts.get("--plant"))
    print(__doc__.split("\n\n")[1], file=sys.stderr)
    return 2


# ------------------------------------------------------------------------------------------ the fixture
class Fixture:
    """A scratch repository under the temp dir, its session `fx-<owner>` bound with that owner, or unbound."""

    def __init__(self, owner):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="ik-"))
        subprocess.run(["git", "init", "-q", str(self.top)], capture_output=True, encoding="utf-8", timeout=60,
                       check=True)
        self.sid = f"fx-{owner or 'unbound'}".replace("_", "-")
        if owner:
            path = session_binding.resolve_binding_path(self.sid, self.top)
            path.parent.mkdir(parents=True, exist_ok=True)
            header = {"session": self.sid, "owner": owner, "build": "none", "act": "none", "node": "fx"}
            path.write_text(session_binding.render_binding(header, []), encoding="utf-8", newline="\n")
        self.home = resolve_requests_dir(self.top)

    def run_hook_payload(self, prompt):
        """`intake.py hook` in this process, the payload on its stdin, from the repository -> (exit, stderr)."""
        payload = json.dumps({"session_id": self.sid, "prompt": prompt, "hook_event_name": "UserPromptSubmit"})
        held, cwd, err = sys.stdin, os.getcwd(), io.StringIO()
        sys.stdin = io.TextIOWrapper(io.BytesIO(payload.encode("utf-8")), encoding="utf-8")
        os.chdir(self.top)
        try:
            with contextlib.redirect_stderr(err):
                rc = main(["hook"])
        finally:
            sys.stdin = held
            os.chdir(cwd)
        return rc, err.getvalue()

    def run_verb(self, *argv):
        out, cwd = io.StringIO(), os.getcwd()
        os.chdir(self.top)
        try:
            with contextlib.redirect_stdout(out):
                rc = main(list(argv))
        finally:
            os.chdir(cwd)
        return rc, out.getvalue()

    def read_files(self) -> dict:
        """Every file under `requests/` -> its bytes; {} where none exists."""
        return {p.name: p.read_bytes() for p in self.home.rglob("*") if p.is_file()} if self.home.is_dir() else {}

    def remove(self):
        def remove_readonly(func, path, _exc):   # git writes its objects read-only on Windows
            with contextlib.suppress(OSError):
                os.chmod(path, 0o700)
                func(path)
        shutil.rmtree(self.top, onexc=remove_readonly)


def read_key_of_file(path) -> str:
    """`request.py key <file>`, the file form, the independent reading of the key AC1 compares."""
    verb = launch.resolve_kit_dir("loop", "request.py", HERE) / "request.py"
    p = subprocess.run([sys.executable, "-B", str(verb), "key", str(path)], capture_output=True, encoding="utf-8",
                       errors="replace", timeout=60)
    return p.stdout.strip()


def run_case_owner(plant):
    """AC1: `please land dFoo` from an owner binding, again, then once more as `Please  land DFOO`, one key."""
    fx = Fixture("yes")
    try:
        prompt = "please land dFoo"
        rc, err = fx.run_hook_payload(prompt)
        mds = sorted(fx.home.glob("*.md")) if fx.home.is_dir() else []
        md = mds[0] if len(mds) == 1 else fx.home / "none.md"
        key = md.stem
        first = md.read_bytes() if md.is_file() else b""
        stamp = md.stat().st_mtime_ns if md.is_file() else 0
        src, shown = fx.run_verb("show", key)
        r1 = [ln for ln in shown.splitlines() if ln.startswith("origin=")]
        rc2, _ = fx.run_hook_payload(prompt)
        rc3, _ = fx.run_hook_payload("Please  land DFOO")
        held = read_intake(key, fx.top) or (None, [])
        return [("AC1 the hook exits 0 and the .md holds the prompt's bytes", rc == 0 and first == prompt.encode("utf-8"),
                 (rc, err, first)),
                ("AC1 the key is what request.py key prints for the .md", KEY_RE.fullmatch(key) is not None
                 and read_key_of_file(md) == key, key),
                ("AC1 show prints one receipt origin=hook redacted=0 bytes=16 capped=no", src == 0 and len(r1) == 1
                 and r1[0].startswith(f"origin=hook session={fx.sid} ") and r1[0].endswith(" redacted=0 bytes=16 capped=no"),
                 (src, shown)),
                ("AC1 a repeat and a re-typing of one key add receipts and leave the .md's bytes and stamp",
                 rc2 == rc3 == 0 and len(held[1]) == 3 and held[0] == prompt and md.read_bytes() == first
                 and md.stat().st_mtime_ns == stamp, (rc2, rc3, held)),
                ("AC1 log --session prints the session's three receipts", fx.run_verb("log", "--session", fx.sid)[1]
                 .count(f"{key} origin=hook session={fx.sid} ") == 3, key)]
    finally:
        fx.remove()


def run_case_secret(plant):
    """AC2: a prompt carrying a GitHub token: the placeholder stored, `redacted=1`, the token's bytes nowhere."""
    fx = Fixture("yes")
    try:
        token = "gh" + "p_" + "Q7x" * 12   # assembled, so no scanner reads this source as holding one
        rc, err = fx.run_hook_payload(f"please land dFoo with {token} as the login")
        files = fx.read_files()
        md = next((v for k, v in files.items() if k.endswith(".md")), b"")
        receipt = next((v for k, v in files.items() if k.endswith(".intake")), b"").decode("utf-8")
        return [("AC2 the .md carries the placeholder", rc == 0 and b"<redacted:github-token>" in md, (rc, err, md)),
                ("AC2 the receipt reads redacted=1", " redacted=1 " in receipt, receipt),
                ("AC2 the token's bytes appear nowhere under requests/",
                 bool(files) and not any(token[3:].encode("utf-8") in v for v in files.values()), sorted(files))]
    finally:
        fx.remove()


def run_case_oversize(plant):
    """AC3: 70000 bytes whose cap falls inside a three-byte character."""
    fx = Fixture("yes")
    try:
        prompt = "ab" + "€" * 23332 + "cd"
        rc, err = fx.run_hook_payload(prompt)
        files = fx.read_files()
        md = next((v for k, v in files.items() if k.endswith(".md")), b"")
        receipt = next((v for k, v in files.items() if k.endswith(".intake")), b"").decode("utf-8")
        try:
            whole = md.decode("utf-8")
        except UnicodeDecodeError:
            whole = None
        return [("AC3 the prompt is 70000 bytes", len(prompt.encode("utf-8")) == 70000, len(prompt.encode("utf-8"))),
                ("AC3 the .md is 65536 bytes or fewer, ends on a whole character and is the prompt's head",
                 rc == 0 and 0 < len(md) <= INTAKE_CAP_BYTES and whole is not None and prompt.startswith(whole)
                 and len(md) > INTAKE_CAP_BYTES - 3, (rc, err, len(md))),
                ("AC3 the receipt reads bytes=70000 capped=yes", receipt.rstrip("\n").endswith(" bytes=70000 capped=yes"),
                 receipt)]
    finally:
        fx.remove()


def run_case_act(plant):
    """AC4: a prompt from an act's binding writes nothing."""
    fx = Fixture("act-0123456789ab")
    try:
        rc, err = fx.run_hook_payload("please land dFoo")
        return [("AC4 an act session's prompt writes nothing, exit 0", rc == 0 and not fx.read_files(),
                 (rc, err, sorted(fx.read_files())))]
    finally:
        fx.remove()


def run_case_unbound(plant):
    """AC4: a prompt from a session with no binding writes nothing and says so."""
    fx = Fixture(None)
    try:
        rc, err = fx.run_hook_payload("please land dFoo")
        return [("AC4 an unbound session says not written · no session binding, exit 0, writing nothing",
                 rc == 0 and err == f"intake — not written · no session binding for {fx.sid}\n" and not fx.read_files(),
                 (rc, err, sorted(fx.read_files())))]
    finally:
        fx.remove()


def run_case_unwritable(plant):
    """The hook's half of AC5: a file in place of `requests/`, so the record cannot be written: exit 1, a failed
    pack, one line (TOOL-dWellOiledMachine-75 AC1)."""
    fx = Fixture("yes")
    try:
        fx.home.write_bytes(b"a file, not the directory\n")
        rc, err = fx.run_hook_payload("please land dFoo")
        return [("AC5 the hook exits 1 with one `intake — not written ·` line, writing nothing",
                 rc == 1 and err.startswith("intake — not written · ") and err.count("\n") == 1
                 and fx.home.read_bytes() == b"a file, not the directory\n", (rc, err))]
    finally:
        fx.remove()


CASE_RUNS = {"owner": run_case_owner, "secret": run_case_secret, "oversize": run_case_oversize, "act": run_case_act,
             "unbound": run_case_unbound, "unwritable": run_case_unwritable}
# Each case's planted break, the arm's red: the text rewritten on a repeat, the redaction skipped, the cap skipped,
# the binding check skipped.
PLANTS = {"rewrite-repeat": "owner", "skip-redaction": "secret", "skip-cap": "oversize", "skip-binding": "act"}


@contextlib.contextmanager
def set_plant(plant):
    g = globals()
    saved = {n: g[n] for n in ("write_intake_text", "INTAKE_CAP_BYTES", "read_session_owner")}
    scan = redaction.scan_secrets
    if plant == "rewrite-repeat":
        def write_always(path, stored):
            path.unlink(missing_ok=True)
            return saved["write_intake_text"](path, stored)
        g["write_intake_text"] = write_always
    elif plant == "skip-redaction":
        redaction.scan_secrets = lambda text, rules=None: []
    elif plant == "skip-cap":
        g["INTAKE_CAP_BYTES"] = 1 << 30
    elif plant == "skip-binding":
        g["read_session_owner"] = lambda sid, root=None: "yes"
    try:
        yield
    finally:
        g.update(saved)
        redaction.scan_secrets = scan


def run_fixture(name=None, plant=None) -> int:
    """Each case over a fresh scratch repository: one `intake: ok|FAIL · <case> · <check>` line per check."""
    bad = 0
    for case_name in [name] if name else list(CASE_RUNS):
        try:
            with set_plant(plant):
                results = CASE_RUNS[case_name](plant)
        except Exception as exc:  # noqa: BLE001 — a case that raised is a failed case, named
            results = [(f"{case_name} ran", False, f"{type(exc).__name__}: {exc}")]
        for check, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {case_name} · {check}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

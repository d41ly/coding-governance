#!/usr/bin/env python3
"""secret_scan.py — the secret VALUE scan at the publishing boundary, and the shape report beside it (TOOL-dWellOiledMachine-17).

Every gov publication leaves the node by `git push`, so the pre-push hook hands every ref update to `publish`.
For each update the population is each commit's message and every blob it adds or changes; the commits come
from `read_update_commits`, and the EXPECTED count from `git rev-list --count` over the same range, never from
that enumerator. For each `[[adapter]]` row of the point registry whose `grant.secret` is a reference, one child
process, `scan --row <point>/<name> --population <file>`, its environment the parent's minus every
`GOV_SECRET_*` but the row's own, resolves the value with `read_secret_ref` and counts it and each encoding
`derive_value_encodings` builds over the population, so the value never leaves that child. It prints one
witness line, `render_scan_witness`'s, naming counts and a match id salted per run, never the value.

`runtime.secret-scan` (`value-gate` | `value-gate+shape-report`, the default) and `runtime.secret-home`
(`os-keychain`, the default, | `env-injected`) are read by the policy kit's `get` verb as a bounded subprocess;
a refusal, or no policy kit, takes the default for the first, prints one line, and leaves the second
unresolved. Under `value-gate+shape-report` the core's `scan_secrets` runs over the same population and prints
`secret-shape — <boundary> · <class id> <count>` per class found, refusing nothing.

    git's pre-push lines on stdin | python secret_scan.py publish <remote> [--boundary <name>]
        exit 0 nothing matched · 1 refused: a value matched, or a dead probe
    python secret_scan.py scan --row <point>/<name> --population <file> [--boundary <name>]
        the child: one witness line · exit 0 no match · 1 a match · 3 a dead probe

THE PAYLOAD SCAN (TOOL-dWellOiledMachine-57 S1) is the core's `scan_secrets` over one payload a coordination
write or an adapter is about to publish, its population one of `PAYLOAD_POPULATIONS`; it names class ids, never a
value. The record door runs it on every coordination write it admits, refusing `token-shape`; an adapter that
publishes anywhere but a gov ref runs it on the bytes it is about to send and sends nothing on exit 1.

    python secret_scan.py payload <population> <file>
        exit 0 `scan — clean · <population>` · 1 `scan — refused · <population> · <class id> …`
        · 2 an unknown population, naming the six, or an unreadable file
    python secret_scan.py proof <key> <intake-sha> <redacted-sha> <session> <fleet-tag>
        prints `derive_request_proof` over the five values
    python secret_scan.py request-text <key> <intake file> <session> <fleet-tag>
        prints the message of a request record's `text ·` commit (S4), the intake redacted; exit 2 unreadable
    python secret_scan.py request-check <key> <chain file>
        exit 0 `proven · <redacted-sha>` · 1 `unproven: <reason>` (S6) · 2 an unreadable chain file

The chain file is `git log --first-parent --format=%x01%an%x02%ae%x02%cn%x02%ce%x02%B <tip>` of the request
ref, newest first. THE PROOF'S LIMIT: a writer outside the door holding push rights who computes the proof is
not stopped (TOOL-dWellOiledMachine-58's limit); the proof binds what the door admitted to what a claimer reads.

A dead probe refuses: an unresolved value, a row whose grant names neither a reference nor `anonymous`, or
no commit read against a non-zero expected count. An empty expected population reads `none carried`, and an
`anonymous` row reads `not applicable`, never zero.

WHAT IT DOES NOT SEE: a push with `--no-verify`; an encoding outside the derived set, base64 at another
alignment inside a longer base64 run among them (ponytail: three-offset matching if a leak shows it).
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import os
import pathlib
import re
import secrets
import subprocess
import sys
import tempfile
import tomllib
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import points  # noqa: E402
import redaction  # noqa: E402
from launch import GET_BOUND, resolve_kit_dir  # noqa: E402

SECRET_REF_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")
SECRET_ENV_HEAD = "GOV_SECRET_"
SCAN_MODES = ("value-gate", "value-gate+shape-report")
GIT_BOUND = 300   # seconds one git read may take
CHILD_BOUND = 600  # seconds one row's child may take
ZERO = re.compile(r"0+")
DEAD = 3
#: The payloads a coordination write or an adapter publishes (TOOL-dWellOiledMachine-57 S1), a closed set.
#: `life`, `attendance`, `binding` and `decision` are the door's other namespaces (TOOL-dWellOiledMachine-90 S52).
PAYLOAD_POPULATIONS = ("lease", "mail", "beat", "mirror", "request", "adapter", "life", "attendance", "binding",
                       "decision")
#: The identity `build_gov_commit` writes every gov commit under, author and committer alike.
GOV_IDENTITY = ("gov-claim", "gov-claim@invalid")
HEX12 = re.compile(r"[0-9a-f]{12}")


def scan_payload(population, text) -> list:
    """-> the sorted class ids `scan_secrets` finds in `text`, never a value; ValueError on an unknown population."""
    if population not in PAYLOAD_POPULATIONS:
        raise ValueError(f"unknown population {population}: the populations are {' '.join(PAYLOAD_POPULATIONS)}")
    return sorted({rid for _, _, rid in redaction.scan_secrets(text)})


def derive_request_proof(key, intake_sha, redacted_sha, session, fleet_tag) -> str:
    """-> the first 12 hex of SHA-256 over the five values joined by LF (S5)."""
    joined = "\n".join((key, intake_sha, redacted_sha, session, fleet_tag))
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()[:12]


def derive_digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def render_request_text(key, intake, session, fleet_tag) -> str:
    """-> the `text ·` commit's message: the intake decoded (a BOM dropped, CRLF as LF, trailing newlines cut), run
    through `render_redacted`, after its rows; `intake` is the intake file's bytes, which `intake-sha` digests."""
    text = intake.decode("utf-8-sig").replace("\r\n", "\n").rstrip("\n")
    published = redaction.render_redacted(text)
    rsha, isha = derive_digest(published.encode("utf-8")), derive_digest(intake)
    proof = derive_request_proof(key, isha, rsha, session, fleet_tag)
    return (f"gov-request {key}\n\ntext · {rsha}\nintake-sha: {isha}\nsession: {session}\nfleet-tag: {fleet_tag}\n"
            f"proof: {proof}\n\n{published}")


def read_request_chain(data) -> list:
    """-> [(author name, author email, committer name, committer email, message)] of a chain file, newest first."""
    out = []
    for rec in data.split("\x01")[1:]:
        f = rec.split("\x02", 4)
        if len(f) == 5:
            out.append((*f[:4], f[4].replace("\r\n", "\n").rstrip("\n")))
    return out


def read_request_rows(message):
    """-> (the rows of a `gov-request` message as {key: value}, the first row, the text after the rows)."""
    _, _, rest = message.partition("\n\n")
    rows, _, body = rest.partition("\n\n")
    lines = rows.split("\n")
    keys = {}
    for ln in lines[1:]:
        k, sep, v = ln.partition(": ")
        if sep and k not in keys:
            keys[k] = v
    return keys, lines[0], body


def check_request_chain(key, chain) -> tuple[str, str]:
    """S6: -> ("", redacted-sha) where the chain holds exactly one `text ·` commit proven against its root, else
    (the one reason word, "")."""
    if not chain:
        return "no record", ""
    texts = [c for c in chain if read_request_rows(c[4])[1].startswith("text · ")]
    if not texts:
        return "no text", ""
    if len(texts) > 1:
        return "two texts", ""
    root, text = chain[-1], texts[0]
    rkeys = read_request_rows(root[4])[0]
    tkeys, first, body = read_request_rows(text[4])
    rsha = first[len("text · "):]
    if tkeys.get("session") != rkeys.get("session") or not rkeys.get("session"):
        return "session", ""
    if tkeys.get("fleet-tag") != rkeys.get("fleet-tag") or not rkeys.get("fleet-tag"):
        return "fleet-tag", ""
    if any((c[0], c[1]) != GOV_IDENTITY or (c[2], c[3]) != GOV_IDENTITY for c in (root, text)):
        return "identity", ""
    if not HEX12.fullmatch(rsha) or derive_digest(body.encode("utf-8")) != rsha:
        return "redacted-sha", ""
    if scan_payload("request", body):
        return "token-shape", ""
    proof = derive_request_proof(key, tkeys.get("intake-sha", ""), rsha, tkeys["session"], tkeys["fleet-tag"])
    if tkeys.get("proof") != proof:
        return "proof", ""
    return "", rsha


def derive_env_name(ref) -> str:
    """-> the variable `env-injected` reads for a reference: `push-service-token` is GOV_SECRET_PUSH_SERVICE_TOKEN."""
    return SECRET_ENV_HEAD + re.sub(r"[^A-Za-z0-9]", "_", ref).upper()


def derive_child_env(keep_ref=None) -> dict:
    """-> this process's environment minus every GOV_SECRET_* variable but `keep_ref`'s own."""
    keep = derive_env_name(keep_ref) if keep_ref and keep_ref != "anonymous" else None
    return {k: v for k, v in os.environ.items() if not k.startswith(SECRET_ENV_HEAD) or k == keep}


def read_policy_value(key) -> tuple[str | None, str]:
    """-> (`key` as `policy.py get` prints it in the repository at the cwd, ""), or (None, why it is unread)."""
    try:
        kit = resolve_kit_dir("policy", "policy.py", HERE)
    except LookupError as exc:
        return None, f"no policy kit: {exc}"
    try:
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", key], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=GET_BOUND, env=derive_child_env())
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, f"policy.py get did not finish: {type(exc).__name__}"
    if p.returncode != 0:
        return None, ((p.stderr or "").strip().splitlines()[-1:] or [f"policy.py get exited {p.returncode}"])[0]
    return p.stdout.strip(), ""


def read_credential_manager(target) -> str | None:
    """-> the generic credential `target` holds in the Windows Credential Manager, by `CredReadW`, or None."""
    import ctypes
    from ctypes import wintypes

    class CREDENTIAL(ctypes.Structure):
        _fields_ = [("Flags", wintypes.DWORD), ("Type", wintypes.DWORD), ("TargetName", wintypes.LPWSTR),
                    ("Comment", wintypes.LPWSTR), ("LastWritten", wintypes.FILETIME),
                    ("CredentialBlobSize", wintypes.DWORD), ("CredentialBlob", ctypes.POINTER(ctypes.c_ubyte)),
                    ("Persist", wintypes.DWORD), ("AttributeCount", wintypes.DWORD),
                    ("Attributes", ctypes.c_void_p), ("TargetAlias", wintypes.LPWSTR),
                    ("UserName", wintypes.LPWSTR)]

    advapi = ctypes.WinDLL("advapi32", use_last_error=True)
    advapi.CredReadW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                                 ctypes.POINTER(ctypes.POINTER(CREDENTIAL))]
    advapi.CredReadW.restype = wintypes.BOOL
    advapi.CredFree.argtypes = [ctypes.c_void_p]
    cred = ctypes.POINTER(CREDENTIAL)()
    if not advapi.CredReadW(target, 1, 0, ctypes.byref(cred)):  # 1: CRED_TYPE_GENERIC
        return None
    try:
        blob = ctypes.string_at(cred.contents.CredentialBlob, cred.contents.CredentialBlobSize)
    finally:
        advapi.CredFree(cred)
    # ponytail: cmdkey and most writers store UTF-16LE; an odd-length or undecodable blob is read as UTF-8
    try:
        return (blob.decode("utf-16-le") if len(blob) % 2 == 0 else blob.decode("utf-8")) or None
    except UnicodeDecodeError:
        return blob.decode("utf-8", errors="replace") or None


def read_secret_tool(name) -> str | None:
    """-> what `secret-tool lookup service gov name <name>` prints, or None."""
    try:
        p = subprocess.run(["secret-tool", "lookup", "service", "gov", "name", name], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=GET_BOUND, env=derive_child_env())
    except (OSError, subprocess.TimeoutExpired):
        return None
    if p.returncode != 0:
        return None
    return p.stdout.rstrip("\n") or None


def read_secret_ref(name, home=None) -> str | None:
    """-> the value the reference `name` resolves to where `runtime.secret-home` says, or None.

    The one reader of a secret by reference. `env-injected` reads GOV_SECRET_<NAME>; `os-keychain` reads the
    Credential Manager target `gov:<name>` on Windows and libsecret on Linux. The value is written to no
    file, argument list, child environment or output; gov reads and copies no credential file."""
    if home is None:
        home, _ = read_policy_value("runtime.secret-home")
    if home == "env-injected":
        return os.environ.get(derive_env_name(name)) or None
    if home == "os-keychain":
        if os.name == "nt":
            return read_credential_manager(f"gov:{name}")
        if sys.platform.startswith("linux"):
            return read_secret_tool(name)
    return None


def write_credential_manager(target, value) -> None:
    """`value` written as the generic credential `target` in the Windows Credential Manager, by `CredWriteW`, as
    UTF-16LE, the encoding `read_credential_manager` reads an even-length blob in. OSError where it refuses."""
    import ctypes
    from ctypes import wintypes

    class CREDENTIAL(ctypes.Structure):
        _fields_ = [("Flags", wintypes.DWORD), ("Type", wintypes.DWORD), ("TargetName", wintypes.LPWSTR),
                    ("Comment", wintypes.LPWSTR), ("LastWritten", wintypes.FILETIME),
                    ("CredentialBlobSize", wintypes.DWORD), ("CredentialBlob", ctypes.POINTER(ctypes.c_ubyte)),
                    ("Persist", wintypes.DWORD), ("AttributeCount", wintypes.DWORD),
                    ("Attributes", ctypes.c_void_p), ("TargetAlias", wintypes.LPWSTR),
                    ("UserName", wintypes.LPWSTR)]

    blob = value.encode("utf-16-le")
    buf = (ctypes.c_ubyte * len(blob)).from_buffer_copy(blob)
    cred = CREDENTIAL(Type=1, TargetName=target, CredentialBlobSize=len(blob),
                      CredentialBlob=ctypes.cast(buf, ctypes.POINTER(ctypes.c_ubyte)), Persist=2, UserName="gov")
    advapi = ctypes.WinDLL("advapi32", use_last_error=True)
    advapi.CredWriteW.argtypes = [ctypes.POINTER(CREDENTIAL), wintypes.DWORD]
    advapi.CredWriteW.restype = wintypes.BOOL
    if not advapi.CredWriteW(ctypes.byref(cred), 0):   # 1: CRED_TYPE_GENERIC · 2: CRED_PERSIST_LOCAL_MACHINE
        raise OSError(f"CredWriteW refused the target {target}: error {ctypes.get_last_error()}")


def write_secret_ref(name, value, home=None) -> None:
    """The reference `name` written with `value` where `runtime.secret-home` says, the grammar `read_secret_ref`
    reads (TOOL-dWellOiledMachine-79 S7): `os-keychain` the Credential Manager target `gov:<name>` on Windows and
    libsecret's `service gov name <name>` on Linux, the value on stdin, never the argv. OSError where nothing is
    writable: `env-injected`, which the service manager sets, an unresolved home, or a store that refuses."""
    if home is None:
        home, _ = read_policy_value("runtime.secret-home")
    if home == "os-keychain" and os.name == "nt":
        return write_credential_manager(f"gov:{name}", value)
    if home == "os-keychain" and sys.platform.startswith("linux"):
        try:
            p = subprocess.run(["secret-tool", "store", f"--label=gov {name}", "service", "gov", "name", name],
                               input=value, capture_output=True, text=True, encoding="utf-8", errors="replace",
                               timeout=GET_BOUND, env=derive_child_env())
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise OSError(f"secret-tool store did not finish: {type(exc).__name__}") from None
        if p.returncode != 0:
            raise OSError(f"secret-tool store refused {name}: exit {p.returncode}")
        return None
    raise OSError(f"runtime.secret-home {home or 'unresolved'} holds no store this kit writes {name} into")


def derive_value_encodings(value) -> list:
    """-> the value and each encoding the scan counts, longest first: standard and URL-safe base64 with and
    without padding, percent-encoding and lowercase hex."""
    raw = value.encode("utf-8")
    std, url = base64.b64encode(raw).decode("ascii"), base64.urlsafe_b64encode(raw).decode("ascii")
    found = {value, std, std.rstrip("="), url, url.rstrip("="), urllib.parse.quote(value, safe=""), raw.hex()}
    return sorted((e for e in found if e), key=len, reverse=True)


def scan_values(text, value) -> int:
    """-> how many places in `text` hold the value or one of its encodings; a span inside one already
    counted, an unpadded base64 inside its padded form say, is not counted again."""
    taken = []
    for enc in derive_value_encodings(value):
        at = text.find(enc)
        while at >= 0:
            end = at + len(enc)
            if not any(at < t_end and t_at < end for t_at, t_end in taken):
                taken.append((at, end))
            at = text.find(enc, at + 1)
    return len(taken)


def render_scan_witness(boundary, row, value, read, expected, blobs, matches, ident="-") -> str:
    commits = "none carried" if expected == 0 else f"{read}/{expected}"
    return (f"secret-scan — {boundary} · {row} · value {value} · commits {commits} · blobs {blobs} · "
            f"matches {matches} · id {ident}")


def run_git(args, stdin=None) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], input=stdin, capture_output=True, timeout=GIT_BOUND,
                          env=derive_child_env())


def derive_update_range(remote, old, new) -> list:
    """-> the rev-list arguments naming the commits one ref update carries: `<old>..<new>`, or for a new ref,
    or an old tip this clone does not hold, `<new> --not --remotes=<remote>`."""
    if not ZERO.fullmatch(old) and run_git(["cat-file", "-e", f"{old}^{{commit}}"]).returncode == 0:
        return [f"{old}..{new}"]
    return [new, "--not", f"--remotes={remote}"]


def read_update_commits(remote, old, new) -> list:
    """The enumerator: the commits one ref update carries, newest first."""
    p = run_git(["rev-list", *derive_update_range(remote, old, new)])
    return p.stdout.decode("ascii", "replace").split() if p.returncode == 0 else []


def read_population_blobs(commits) -> list:
    """-> every blob the commits add or change, merges against each parent, submodules and deletions left out."""
    if not commits:
        return []
    p = run_git(["diff-tree", "--stdin", "-r", "-m", "--root", "--no-commit-id", "--no-renames",
                 "--diff-filter=d"], stdin="".join(c + "\n" for c in commits).encode("ascii"))
    blobs = {}
    for line in p.stdout.decode("utf-8", "replace").splitlines():
        f = line.split("\t", 1)[0].split()
        if len(f) >= 4 and line.startswith(":") and f[1] != "160000" and not ZERO.fullmatch(f[3]):
            blobs[f[3]] = None
    return list(blobs)


def read_objects(shas) -> dict:
    """-> {sha: (type, bytes)} for every object `git cat-file --batch` finds among `shas`."""
    if not shas:
        return {}
    out = run_git(["cat-file", "--batch"], stdin="".join(s + "\n" for s in shas).encode("ascii")).stdout
    found, at = {}, 0
    while at < len(out):
        nl = out.find(b"\n", at)
        if nl < 0:
            break
        head = out[at:nl].decode("ascii", "replace").split()
        at = nl + 1
        if len(head) != 3:
            continue
        size = int(head[2])
        found[head[0]] = (head[1], out[at:at + size])
        at += size + 1
    return found


def read_texts(commits, blobs) -> tuple[int, list]:
    """-> (commits read, [each commit's message and each blob, as text])."""
    objs = read_objects(list(dict.fromkeys(commits + blobs)))
    read, texts = 0, []
    for c in commits:
        kind, body = objs.get(c, ("missing", b""))
        if kind == "commit":
            read += 1
            texts.append(body.split(b"\n\n", 1)[-1].decode("utf-8", "replace") if b"\n\n" in body else "")
    for b in blobs:
        kind, body = objs.get(b, ("missing", b""))
        if kind == "blob":
            texts.append(body.decode("utf-8", "replace"))
    return read, texts


def read_population(path) -> tuple[int, list, list]:
    expected, commits, blobs = 0, [], []
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        kind, _, sha = line.partition(" ")
        if kind == "expected":
            expected = int(sha)
        elif kind == "commit":
            commits.append(sha)
        elif kind == "blob":
            blobs.append(sha)
    return expected, commits, blobs


def run_row_scan(row_id, population, boundary) -> int:
    """The child: resolve the row's value, count it over the population, print one witness line."""
    point, _, name = row_id.partition("/")
    _, adapters = points.read_points()
    row = next((a for a in adapters if a.get("point") == point and a.get("name") == name), {})
    ref = (row.get("grant") or {}).get("secret") if isinstance(row.get("grant"), dict) else None
    expected, commits, blobs = read_population(population)
    read, texts = read_texts(commits, blobs)
    value = read_secret_ref(ref) if isinstance(ref, str) and SECRET_REF_RE.fullmatch(ref) else None
    if value is None:
        print(render_scan_witness(boundary, row_id, "no", read, expected, len(blobs), "-"))
        return DEAD
    matches = sum(scan_values(t, value) for t in texts)
    ident = "-"
    if matches:
        ident = hmac.new(secrets.token_bytes(32), value.encode("utf-8"), hashlib.sha256).hexdigest()[:12]
    print(render_scan_witness(boundary, row_id, "yes", read, expected, len(blobs), matches, ident))
    if expected and not read:
        return DEAD
    return 1 if matches else 0


def scan_shapes(texts) -> dict:
    """-> {class id: spans} `scan_secrets` finds over the texts."""
    found = {}
    for t in texts:
        for _, _, rid in redaction.scan_secrets(t):
            found[rid] = found.get(rid, 0) + 1
    return found


def check_publish(remote, lines, boundary) -> int:
    """`publish`: the value scan per adapter row, then the shape report; 1 refuses the push."""
    commits, expected = [], 0
    for line in lines:
        f = line.split()
        if len(f) != 4 or ZERO.fullmatch(f[1]):
            continue  # a delete carries nothing
        commits += read_update_commits(remote, f[3], f[1])
        p = run_git(["rev-list", "--count", *derive_update_range(remote, f[3], f[1])])
        expected += int(p.stdout or 0) if p.returncode == 0 else 0
    blobs = read_population_blobs(commits)
    read, texts = read_texts(commits, blobs)
    mode, why = read_policy_value("runtime.secret-scan")
    if mode not in SCAN_MODES:
        print(f"secret-scan — {boundary} · runtime.secret-scan unread, so {SCAN_MODES[1]} runs: "
              f"{why or 'it printed ' + repr(mode)}")
        mode = SCAN_MODES[1]
    try:
        _, adapters = points.read_points()
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"secret-scan — refused · {boundary} · dead probe: the point registry is unreadable: {exc}")
        return 1
    refusals = []
    fd, population = tempfile.mkstemp(prefix="secret-scan-", suffix=".txt")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(f"expected {expected}\n" + "".join(f"commit {c}\n" for c in commits)
                     + "".join(f"blob {b}\n" for b in blobs))
        for a in adapters:
            row_id = f"{a.get('point')}/{a.get('name')}"
            g = a.get("grant")
            secret = g.get("secret") if isinstance(g, dict) else None
            if secret == "anonymous":
                print(render_scan_witness(boundary, row_id, "anonymous", read, expected, len(blobs), "not applicable"))
                continue
            if not (isinstance(secret, str) and SECRET_REF_RE.fullmatch(secret)):
                print(render_scan_witness(boundary, row_id, "no", read, expected, len(blobs), "-"))
                refusals.append(f"{row_id} · dead probe: its grant names neither a reference nor anonymous")
                continue
            try:
                p = subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve()), "scan", "--row", row_id,
                                    "--population", population, "--boundary", boundary], capture_output=True,
                                   text=True, encoding="utf-8", errors="replace", timeout=CHILD_BOUND,
                                   env=derive_child_env(secret))
                rc, said = p.returncode, p.stdout
            except (OSError, subprocess.TimeoutExpired) as exc:
                rc, said = 2, f"the row's scan did not finish: {type(exc).__name__}\n"
            sys.stdout.write(said)
            if rc == 1:
                refusals.append(f"{row_id} · its value is in the pushed population")
            elif rc == DEAD:
                refusals.append(f"{row_id} · dead probe: the value is unresolved, or no commit was read "
                                "against a non-zero expected count")
            elif rc != 0:
                refusals.append(f"{row_id} · dead probe: the row's scan exited {rc}")
        if not adapters:
            print(render_scan_witness(boundary, "no adapter row", "not applicable", read, expected, len(blobs),
                                      "not applicable"))
    finally:
        os.unlink(population)
    if mode == "value-gate+shape-report":
        for rid, n in sorted(scan_shapes(texts).items()):
            print(f"secret-shape — {boundary} · {rid} {n}")
    for r in refusals:
        print(f"secret-scan — refused · {boundary} · {r}")
    return 1 if refusals else 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    boundary = "pre-push"
    if "--boundary" in argv:
        i = argv.index("--boundary")
        boundary = argv[i + 1] if i + 1 < len(argv) else ""
        argv = argv[:i] + argv[i + 2:]
    if argv[:1] == ["payload"] and len(argv) == 3:
        try:
            found = scan_payload(argv[1], pathlib.Path(argv[2]).read_bytes().decode("utf-8", "replace"))
        except ValueError as exc:
            print(f"scan — unread · {exc}")
            return 2
        except OSError as exc:
            print(f"scan — unread · {argv[1]} · the payload does not read: {type(exc).__name__}")
            return 2
        print(f"scan — refused · {argv[1]} · {' '.join(found)}" if found else f"scan — clean · {argv[1]}")
        return 1 if found else 0
    if argv[:1] == ["proof"] and len(argv) == 6:
        print(derive_request_proof(*argv[1:]))
        return 0
    if argv[:1] == ["request-text"] and len(argv) == 5:
        try:
            print(render_request_text(argv[1], pathlib.Path(argv[2]).read_bytes(), argv[3], argv[4]))
        except (OSError, UnicodeDecodeError) as exc:
            print(f"request — {argv[1]} · the intake does not read: {type(exc).__name__}")
            return 2
        return 0
    if argv[:1] == ["request-check"] and len(argv) == 3:
        try:
            chain = read_request_chain(pathlib.Path(argv[2]).read_bytes().decode("utf-8", "replace"))
        except OSError as exc:
            print(f"request — {argv[1]} · the chain does not read: {type(exc).__name__}")
            return 2
        why, rsha = check_request_chain(argv[1], chain)
        print(f"unproven: {why}" if why else f"proven · {rsha}")
        return 1 if why else 0
    if argv[:1] == ["publish"] and len(argv) == 2 and boundary:
        return check_publish(argv[1], sys.stdin.read().splitlines(), boundary)
    if argv[:1] == ["scan"] and len(argv) == 5 and argv[1] == "--row" and argv[3] == "--population" and boundary:
        try:
            return run_row_scan(argv[2], argv[4], boundary)
        except Exception as exc:  # a crash exits 1, which the parent reads as a match: name it, exit 2
            print(f"secret-scan — {boundary} · {argv[2]} · the scan failed: {type(exc).__name__}")
            return 2
    print("usage: python secret_scan.py publish <remote> [--boundary <name>] | "
          "scan --row <point>/<name> --population <file> [--boundary <name>] | payload <population> <file> | "
          "proof <key> <intake-sha> <redacted-sha> <session> <fleet-tag> | "
          "request-text <key> <intake file> <session> <fleet-tag> | request-check <key> <chain file>", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

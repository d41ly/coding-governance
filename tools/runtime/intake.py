#!/usr/bin/env python3
"""intake.py — the intake record: each owner prompt written verbatim, its secrets redacted and its size capped
(TOOL-dWellOiledMachine-4, I27).

    python intake.py hook                          the UserPromptSubmit pack: `session_id` and `prompt` on stdin
    python intake.py show <key>                    the record of one content key, exit 0; `intake — <key> · none`, exit 1
    python intake.py log --session <id>            that session's receipts, one `<key> <receipt>` line each
    python intake.py file --origin mailbox --message <id> --sender <session> --tag <tag> [--proof <content key>]
    python intake.py file --origin cadence --filer <item tag>
    python intake.py file --origin landing --build <slug> --sha <landed sha>
                                                   the text on stdin filed under its origin; exit 2 refused
    python intake.py ratifies <key>                `intake — <key> · ratifies · <origin>` exit 0, else exit 1
    python intake.py fixture [--case <name>] [--plant <break>]
                                                   the cases over scratch repositories

THE RECORD is node-local and never committed, under `<git-common-dir>/requests/`, the directory the unattended
kit's `--request` keeps per content key: `<key>.md`, the prompt's text, written once through a temp file and
`os.replace`, the first copy kept as `--request` keeps it; and `<key>.intake`, one receipt line per arrival,
appended with one write:

    origin=hook session=<id> received-utc=<utc> redacted=<n> bytes=<n> capped=<yes|no>

`<key>` is what the loop kit's `request.py key -` prints for the prompt as typed, the prompt piped on its stdin,
so an unredacted prompt never touches disk; any failure of that verb is a write error. `read_intake` reads the
loop kit's `<key>.placement` blocks beside them, so one key's record is its text, its receipts and its placements
(TOOL-dWellOiledMachine-5 S5); this kit writes no placement. `write_intake`, the one
write path, renders the text through the redactor's `render_redacted`, counting `scan_secrets`' spans as
`redacted`, then cuts the result to INTAKE_CAP_BYTES at a UTF-8 boundary, `capped=yes`; `bytes` is the prompt's
own length. A prompt that is empty or whitespace writes nothing.

THE HOOK writes only for the owner's sessions: it reads the session's binding (`session_binding.py`'s
`read_binding`); `owner: yes` writes, an act's or a machine's binding writes nothing, and no binding writes
nothing and says `intake — not written · no session binding for <id>` on stderr, exit 0. Any error exits 1, never
2, with one `intake — not written · <why>` line on stderr (TOOL-dWellOiledMachine-75): the pack is a `record`
pack, whose exit 2 the dispatcher says and never obeys, so a lost record is a failed pack, refused under
`runtime.hook-failure` `closed` and journaled under `open`.

THE OTHER ORIGINS (TOOL-dWellOiledMachine-27). A request that reaches no owner session is filed by `file`, through
`write_intake`, its receipt `origin=mailbox sender=<session> tag=<tag> message=<id> proof=<key|none>` or
`origin=cadence filer=<item tag>`, then the four cells every receipt carries; a mailbox message already filed is
refused by its id, exit 2. The loop kit's position engine files each open `intake` mail row this way. `ratifies`
asks `check_intake_ratifies` of each receipt: a `hook` receipt ratifies; a `mailbox` one only where its `proof`
is its own record's key, never another request's (TOOL-dWellOiledMachine-76), and names a request ref the
unattended driver's `--request-check` proves; a `cadence` one never. `origin=landing build=<slug> sha=<sha>`
(DEPL-dShippedRelease-13 S12) is a patch a landing asks for, of its red, filed by the loop kit's `deploy.core`, or of one
finding of its review, filed by `dispose-landing` (DEPL-dShippedRelease-14), one per build, sha and text: it ratifies through the mandate of the build that landed, where that build's README is on the default branch and
the landing record of the sha names the build. Its whole text is one of two forms, `default-branch-red <sha>` and `landing-review <sha>
<finding id>`, the sha its receipt's: `parse_landing_text` refuses any other at the filing and once more at the read, so no words of
anybody's own are ratified by a landing somebody made. Whether the id is a confirmed finding of the disposed review is asked at the
read alone, since the patches are filed before the review reads disposed. The placement check
admits only a `breakpoint` or an `ask` for a request whose intake holds no ratifying receipt.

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
from bindings import FX_REMOTE  # noqa: E402  the fixtures' one remote name
import launch  # noqa: E402
import redaction  # noqa: E402
import session_binding  # noqa: E402

SAY = "intake"
#: The cap on one prompt's stored text, a KiB-round figure as this repository's caps are (§8 F2).
INTAKE_CAP_BYTES = 65536
#: The bound on `request.py key -`, inside the pack's `budget-ms`: the fixture's `key-bound` case holds it there.
KEY_TIMEOUT_S = 25
KEY_RE = re.compile(r"[0-9a-f]{12}")
#: Each origin's receipt cells after `origin`, in order (TOOL-dWellOiledMachine-27 S1); every receipt then carries
#: `received-utc`, `redacted`, `bytes` and `capped`.
ORIGIN_CELLS = {"hook": ("session",), "mailbox": ("sender", "tag", "message", "proof"), "cadence": ("filer",),
                "landing": ("build", "sha")}
#: One receipt cell's value: one token, so a receipt line splits back into its cells.
CELL_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]*")
#: A landing receipt's `sha`, a full commit id: the landing record is one ref per full sha.
SHA_RE = re.compile(r"[0-9a-f]{40}([0-9a-f]{24})?")
#: The two texts a landing files, each before its full sha, and the second before the id of one finding too.
LANDING_RED, LANDING_FINDING = "default-branch-red", "landing-review"
#: The bound on `unattended.sh --request-check`, one bounded fetch and a check inside the driver's own bound.
REQUEST_CHECK_TIMEOUT_S = 120
#: The bound on the loop kit's `read-landing` and `confirmed-finding`, a few bounded fetches inside each.
LANDING_READ_TIMEOUT_S = 120


class Receipt(dict):
    """The cells of one receipt line; `text` is the kept text of the request it is of, None where nobody read one. A receipt of a
    landing vouches for that text alone, so it goes with the receipt to whoever judges it."""
    text = None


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
    """One receipt line, its cells in `fields`' order."""
    return " ".join(f"{k}={v}" for k, v in fields.items()) + "\n"


def parse_receipt(line) -> dict:
    return dict(cell.partition("=")[::2] for cell in line.split())


def check_receipt_cells(origin, fields) -> dict:
    """`origin`'s cells from `fields`, in `ORIGIN_CELLS` order, each held to its shape: a hook's `session` the
    binding store's session id, a mailbox `proof` a content key or `none`, a landing `sha` a full commit id, every other
    cell one `CELL_RE` token.
    ValueError naming the first that is not."""
    cells = ORIGIN_CELLS.get(origin)
    if cells is None:
        raise ValueError(f"origin {origin!r} is none of {' '.join(ORIGIN_CELLS)}")
    if set(fields) != set(cells):
        raise ValueError(f"an {origin} receipt carries {' '.join(cells)}, not {' '.join(fields) or 'nothing'}")
    out = {"origin": origin}
    for k in cells:
        v = fields[k]
        if k == "session":
            v = session_binding.check_session_id(v)
        elif not (isinstance(v, str) and CELL_RE.fullmatch(v)) or (k == "proof" and v != "none"
                                                                  and not KEY_RE.fullmatch(v)):
            raise ValueError(f"{k} {v!r} is not " + ("a content key or none" if k == "proof" else "one token"))
        elif k == "sha" and not SHA_RE.fullmatch(v):
            raise ValueError(f"sha {v!r} is no full commit id")
        out[k] = v
    return out


def read_filed_receipt(cells, root=None, key="*"):
    """The key of a record, of any or of `key` alone, holding a receipt with every one of `cells`, `{cell: value}`, or None."""
    home = resolve_requests_dir(root)
    for path in sorted(home.glob(f"{key}.intake")) if home.is_dir() else []:
        for line in path.read_bytes().decode("utf-8").splitlines():
            if cells.items() <= parse_receipt(line).items():
                return path.stem
    return None


def read_filed_message(message, root=None):
    """The key whose receipts already file mailbox message `message`, or None."""
    return read_filed_receipt({"origin": "mailbox", "message": message}, root)


def parse_landing_text(text, sha) -> str:
    """The finding id that the text of a landing's request names, '' for the one of its red; ValueError where the whole text is neither
    form of the full `sha`. Case and the white space between the words are read as the request's key reads them."""
    words = (text or "").casefold().split()
    if words[1:2] == [sha] and (words[0], len(words)) in ((LANDING_RED, 2), (LANDING_FINDING, 3)):
        return "".join(words[2:])
    raise ValueError(f"the text a landing files is {LANDING_RED} <sha> or {LANDING_FINDING} <sha> <finding id> of its own sha, whole, "
                     f"and this one is neither")


def write_intake(text, origin, fields, root=None):
    """S2: the record of `text` arriving from `origin`, `fields` holding that origin's `ORIGIN_CELLS` -> its key,
    or None for an empty text, which writes nothing. A mailbox message already filed is refused by its id
    (TOOL-dWellOiledMachine-27 S1), and a landing's by its build, sha and text, and by a text that is no `parse_landing_text` one.
    Any error raises, having appended no receipt."""
    if not isinstance(text, str):
        raise ValueError(f"the prompt is {type(text).__name__}, not text")
    if not text.strip():
        return None
    receipt = check_receipt_cells(origin, fields)
    if origin == "mailbox":
        filed = read_filed_message(receipt["message"], root)
        if filed:
            raise ValueError(f"message {receipt['message']} is already filed as {filed}")
    if origin == "landing":
        parse_landing_text(text, receipt["sha"])
    key = derive_intake_key(text)
    if origin == "landing" and read_filed_receipt(receipt, root, key):
        raise ValueError(f"the landing {receipt['sha'][:8]} of {receipt['build']} is already filed as {key}")
    stored, redacted, capped = render_intake_text(text)
    home = resolve_requests_dir(root)
    home.mkdir(parents=True, exist_ok=True)
    write_intake_text(home / f"{key}.md", stored)
    receipt.update({"received-utc": session_binding.render_utc(), "redacted": redacted,
                    "bytes": len(text.encode("utf-8")), "capped": "yes" if capped else "no"})
    with open(home / f"{key}.intake", "ab") as fh:
        fh.write(render_receipt(receipt).encode("utf-8"))
    return key


def parse_placement_blocks(text) -> list:
    """The blocks of a `<key>.placement` file, oldest first, each `{key: value}`: `key: value` lines ending at a
    blank line, as the loop kit's `placement.py` writes them (TOOL-dPlacedRequest-4 S4)."""
    blocks, cur = [], {}
    for line in text.replace("\r\n", "\n").split("\n") + [""]:
        if not line.strip():
            if cur:
                blocks.append(cur)
            cur = {}
            continue
        key, sep, value = line.partition(": ")
        if sep:
            cur[key.strip()] = value.strip()
    return blocks


def read_intake(key, root=None):
    """S3: (the text or None, the parsed receipts, the placement blocks oldest first) of `key`, or None where the key
    has no record, each receipt a `Receipt` holding that text; the placements are the request's `<key>.placement` blocks (TOOL-dWellOiledMachine-5 S5)."""
    if not (isinstance(key, str) and KEY_RE.fullmatch(key)):
        raise ValueError(f"key {key!r} is not twelve hex digits")
    home = resolve_requests_dir(root)
    md, receipts, placed = home / f"{key}.md", home / f"{key}.intake", home / f"{key}.placement"
    if not md.is_file() and not receipts.is_file() and not placed.is_file():
        return None
    text = md.read_bytes().decode("utf-8") if md.is_file() else None
    lines = receipts.read_bytes().decode("utf-8").splitlines() if receipts.is_file() else []
    blocks = parse_placement_blocks(placed.read_bytes().decode("utf-8", "replace")) if placed.is_file() else []
    held = [Receipt(parse_receipt(ln)) for ln in lines if ln.strip()]
    for receipt in held:
        receipt.text = text
    return text, held, blocks


def read_session_owner(sid, root=None):
    """The `owner` of the session's binding, or None where it has no binding."""
    held = session_binding.read_binding(sid, root)
    return None if held is None else held[0].get("owner")


def run_hook(payload, root=None) -> int:
    """S4: the owner's prompt written, any other session's left alone; raises on a write error, and, so the pack
    fails rather than passing open, on a payload with no `session_id` or no `prompt` field (TOOL-dWellOiledMachine-79
    S44). A present empty prompt writes nothing."""
    missing = [k for k in ("session_id", "prompt") if k not in payload]
    if missing:
        raise ValueError(f"the hook payload carries no {' and no '.join(missing)} field")
    if payload["prompt"] == "":
        return 0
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


def run_request_check(key, repo):
    """`(exit, line)` of the unattended driver's `--request-check <key>` run in `repo`, stdin closed, bounded by
    REQUEST_CHECK_TIMEOUT_S: 0 proven, 1 unproven, 2 not read. LookupError where no driver or bash resolves."""
    import hosts  # noqa: E402  the kit's bash resolver, imported where a proof is checked
    sh = launch.resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"
    try:
        p = subprocess.run([hosts.resolve_bash(sh.as_posix()), sh.as_posix(), "--request-check", key],
                           cwd=str(repo or os.getcwd()), stdin=subprocess.DEVNULL, capture_output=True,
                           encoding="utf-8", errors="replace", timeout=REQUEST_CHECK_TIMEOUT_S)
    except subprocess.TimeoutExpired:
        return 2, f"request — {key} · not read: --request-check printed nothing within {REQUEST_CHECK_TIMEOUT_S} s"
    lines = [ln for ln in p.stdout.replace("\r", "").splitlines() if ln.startswith("request — ")]
    return p.returncode, (lines[-1] if lines else f"request — {key} · not read: exit {p.returncode}, "
                          f"{(p.stderr.strip().splitlines() or ['no output'])[-1][:200]}")


def check_build_mandate(slug, repo):
    """Why the build `slug` holds no mandate on the default branch of `repo`, or None where it does: its README is there,
    at the branch's tip as this clone last fetched it, front matter from line 1 naming the build, the read
    `unattended.sh#check_authorization` makes at a pinned base."""
    import facts  # noqa: E402  the kit's inline remote ladder
    import lifecycle  # noqa: E402  the memory root's one reader here
    remote, branch, _observed, refusal = facts.resolve_remote(repo or ".")
    if not remote or not branch:
        return f"no default branch resolves here: {refusal or 'the remote or its HEAD is unset'}"
    rel = f"{lifecycle.read_memory_root(repo or '.')}/builds/{slug}/README.md"
    p = subprocess.run(["git", "show", f"refs/remotes/{remote}/{branch}:{rel}"], cwd=str(repo or os.getcwd()),
                       stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace", timeout=60)
    head = p.stdout.replace("\r", "").split("\n")
    if p.returncode != 0 or head[0].rstrip() != "---":
        return f"{slug} has no build README on {remote}/{branch}"
    fields = head[1:next((n for n, ln in enumerate(head[1:], 1) if ln.rstrip() == "---"), 1)]
    named = next((ln[len("slug:"):].strip() for ln in fields if ln.startswith("slug:")), "")
    return None if named == slug else f"the README of {slug} on {remote}/{branch} names {named or 'no build'}"


def run_landing_read(repo, *argv):
    """`(exit, the lines printed)` of the loop kit's `deploy_items.py <argv>` run in `repo`; ValueError where it does not resolve or
    does not answer in time."""
    try:
        script = launch.resolve_kit_dir("loop", "deploy_items.py", HERE) / "deploy_items.py"
        p = subprocess.run([sys.executable, str(script), *argv], cwd=str(repo or os.getcwd()),
                           stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace",
                           timeout=LANDING_READ_TIMEOUT_S)
    except LookupError as exc:
        raise ValueError(str(exc)) from None
    except subprocess.TimeoutExpired:
        raise ValueError(f"no answer within {LANDING_READ_TIMEOUT_S} s") from None
    return p.returncode, p.stdout.replace("\r", "").strip().splitlines() or [p.stderr.strip()[-200:] or "no output"]


def check_landing_ratifies(receipt, repo):
    """DEPL-dShippedRelease-13 S12: why a `landing` receipt does not ratify the text it holds, or None: that text is one of
    `parse_landing_text`'s of its `sha`; the landing record of that sha, read by the loop kit's `deploy_items.py read-landing`, names
    its `build`; the finding the text names, where it names one, is a confirmed one of the landing's disposed review, by
    `deploy_items.py confirmed-finding`; and that build has a mandate on the default branch. No record, a review not disposed or not
    read, a refused record and a remote that did not answer are each a reason."""
    slug, sha = receipt.get("build", ""), receipt.get("sha", "")
    try:
        finding = parse_landing_text(getattr(receipt, "text", None), sha)
        rc, said = run_landing_read(repo, "read-landing", sha)
        if rc != 0:
            return f"no landing record names {sha[:8]}: {said[-1]}"
        builds = next((ln.partition("\t")[2] for ln in said if ln.startswith("builds\t")), "")
        if slug not in builds.split():
            return f"the landing {sha[:8]} is the build {builds}'s, not {slug}'s"
        if finding:
            rc, said = run_landing_read(repo, "confirmed-finding", sha, finding)
            if rc != 0:
                return f"no confirmed finding {finding} of the landing {sha[:8]}: {said[-1]}"
    except ValueError as exc:
        return f"the landing {sha[:8]} does not vouch for it: {exc}"
    return check_build_mandate(slug, repo)   # after the read, which fetched the default branch


def check_intake_ratifies(receipt, repo):
    """S3 (TOOL-dWellOiledMachine-27): why `receipt` does not ratify its request, or None where it does. A `hook`
    receipt ratifies, written only for a session whose binding reads `owner: yes`; a `mailbox` receipt only where
    its `proof` is the key of the intake record that files it, so the request ref proves this text and never a
    borrowed one (TOOL-dWellOiledMachine-76 S1), and `unattended.sh --request-check` proves that ref's
    owner-binding proof; a `landing` receipt where `check_landing_ratifies` holds; a `cadence` receipt, and any other,
    never."""
    origin = receipt.get("origin")
    if origin == "hook":
        return None
    if origin == "landing":
        return check_landing_ratifies(receipt, repo)
    if origin != "mailbox":
        return f"a {origin} receipt never ratifies"
    proof = receipt.get("proof", "none")
    if not KEY_RE.fullmatch(proof):
        return "the mailbox receipt names no request ref as its proof"
    # the record's key is its file's stem, which `write_intake` derived from the text: one compare, no re-hash
    own = read_filed_message(receipt.get("message"), repo)
    if own != proof:
        return f"does not ratify · mailbox · proof names {proof}"
    try:
        rc, line = run_request_check(proof, repo)
    except LookupError as exc:
        return f"the proof of {proof} was not checked: {exc}"
    return None if rc == 0 else line


def run_ratifies(key, repo=None) -> int:
    """`ratifies <key>`: `intake — <key> · ratifies · <origin>` exit 0 where a receipt ratifies, else `intake — <key>
    · does not ratify · <origins>` exit 1, each receipt's reason on stderr; `intake — <key> · none` exit 1."""
    held = read_intake(key, repo)
    if held is None or not held[1]:
        print(f"{SAY} — {key} · none")
        return 1
    origins, whys = [], []
    for r in held[1]:
        why = check_intake_ratifies(r, repo)
        if why is None:
            print(f"{SAY} — {key} · ratifies · {r.get('origin')}")
            return 0
        origins += [] if r.get("origin") in origins else [r.get("origin")]
        whys.append(why)
    print(f"{SAY} — {key} · does not ratify · {'+'.join(map(str, origins))}")
    for why in dict.fromkeys(whys):
        print(f"{SAY} — {key} · {why}", file=sys.stderr)
    return 1


def run_file(opts) -> int:
    """`file --origin mailbox|cadence|landing …`: the text on stdin filed through `write_intake` (S1)."""
    origin = opts.pop("--origin", None)
    want = {"mailbox": {"--message", "--sender", "--tag"}, "cadence": {"--filer"},
            "landing": {"--build", "--sha"}}.get(origin)
    if want is None or not want <= set(opts) or not set(opts) <= want | ({"--proof"} if origin == "mailbox" else set()):
        raise ValueError("the form is file --origin mailbox --message <id> --sender <session> --tag <tag> "
                         "[--proof <content key>], file --origin cadence --filer <item tag>, or file --origin landing "
                         "--build <slug> --sha <landed sha>, the text on stdin")
    fields = {k[2:]: v for k, v in opts.items()}
    if origin == "mailbox":
        fields.setdefault("proof", "none")
    key = write_intake(sys.stdin.buffer.read().decode("utf-8"), origin, fields)
    if key is None:
        raise ValueError("the text is empty, so nothing is filed")
    print(f"{SAY} — {key} · filed · {origin}")
    return 0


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
            text, receipts, _placed = held
            print(f"{SAY} — {argv[1]} · {len(receipts)} receipt(s)")
            for r in receipts:
                print(render_receipt(r), end="")
            print()
            sys.stdout.write(text or "")
            return 0
        if len(argv) == 3 and argv[:2] == ["log", "--session"]:
            return run_log(session_binding.check_session_id(argv[2]))
        if len(argv) == 2 and argv[0] == "ratifies":
            return run_ratifies(argv[1])
        if argv[:1] == ["file"] and len(argv) % 2 == 1:
            opts = dict(zip(argv[1::2], argv[2::2]))
            if len(opts) == len(argv) // 2:
                return run_file(opts)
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
        # The branch is named: this repository has no remote, so the policy kit reads the landed file at `main`, whatever this node calls
        # a new repository's first branch.
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.top)], capture_output=True, encoding="utf-8", timeout=60,
                       check=True)
        self.sid = f"fx-{owner or 'unbound'}".replace("_", "-")
        if owner:
            path = session_binding.resolve_binding_path(self.sid, self.top)
            path.parent.mkdir(parents=True, exist_ok=True)
            header = {"session": self.sid, "owner": owner, "build": "none", "act": "none", "node": "fx"}
            path.write_text(session_binding.render_binding(header, []), encoding="utf-8", newline="\n")
        self.home = resolve_requests_dir(self.top)

    def run_hook_payload(self, prompt, payload=None):
        """`intake.py hook` in this process, the payload on its stdin, from the repository -> (exit, stderr). Given
        `payload`, that text is the stdin as it stands."""
        if payload is None:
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

    def run_verb(self, *argv, stdin=""):
        """`intake.py <argv>` in this process, `stdin` its stdin, from the repository -> (exit, stdout); its stderr
        is kept in `self.err`."""
        out, err, held, cwd = io.StringIO(), io.StringIO(), sys.stdin, os.getcwd()
        sys.stdin = io.TextIOWrapper(io.BytesIO(stdin.encode("utf-8")), encoding="utf-8")
        os.chdir(self.top)
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                rc = main(list(argv))
        finally:
            sys.stdin = held
            os.chdir(cwd)
        self.err = err.getvalue()
        return rc, out.getvalue()

    def run_git(self, *args, stdin=None, env=None):
        """`git <args>` in the repository, its config and environment the fixture's -> stdout stripped; OSError on a
        non-zero exit."""
        p = subprocess.run(["git", "-c", "core.hooksPath=.git/fx-no-hooks", "-c", "core.autocrlf=false", *args],
                           cwd=str(self.top), input=stdin, capture_output=True, encoding="utf-8", errors="replace",
                           timeout=60, env={**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
                                            **(env or {})})
        if p.returncode:
            raise OSError(f"git {' '.join(args[:2])} exited {p.returncode}: {p.stderr.strip()[-200:]}")
        return p.stdout.strip()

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


def run_case_owner(_plant):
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
        held = read_intake(key, fx.top) or (None, [], [])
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


def run_case_secret(_plant):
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


def run_case_oversize(_plant):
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


def run_case_act(_plant):
    """AC4: a prompt from an act's binding writes nothing."""
    fx = Fixture("act-0123456789ab")
    try:
        rc, err = fx.run_hook_payload("please land dFoo")
        return [("AC4 an act session's prompt writes nothing, exit 0", rc == 0 and not fx.read_files(),
                 (rc, err, sorted(fx.read_files())))]
    finally:
        fx.remove()


def run_case_unbound(_plant):
    """AC4: a prompt from a session with no binding writes nothing and says so."""
    fx = Fixture(None)
    try:
        rc, err = fx.run_hook_payload("please land dFoo")
        return [("AC4 an unbound session says not written · no session binding, exit 0, writing nothing",
                 rc == 0 and err == f"intake — not written · no session binding for {fx.sid}\n" and not fx.read_files(),
                 (rc, err, sorted(fx.read_files())))]
    finally:
        fx.remove()


def run_case_multiline(_plant):
    """TOOL-dWellOiledMachine-79 AC23: `a\\nb\\n` from an owner binding is stored as typed, no CR added."""
    fx = Fixture("yes")
    try:
        rc, err = fx.run_hook_payload("a\nb\n")
        mds = sorted(fx.home.glob("*.md")) if fx.home.is_dir() else []
        body = mds[0].read_bytes() if len(mds) == 1 else b""
        return [("79 AC23 a multi-line prompt's .md equals its typed bytes and holds no CRLF",
                 rc == 0 and body == b"a\nb\n" and b"\r\n" not in body, (rc, err, body))]
    finally:
        fx.remove()


def check_hook_payloads(payloads):
    """TOOL-dWellOiledMachine-79 AC44: each `(name, stdin or None for an empty prompt, exit)` through the hook in one
    owner-bound fixture: the exit wanted, and nothing written."""
    fx = Fixture("yes")
    try:
        out = []
        for name, stdin, want in payloads:
            got = fx.run_hook_payload("", stdin)
            out.append((f"79 AC44 {name} exits {want}, writing nothing", got[0] == want and not fx.read_files(), got))
        return out
    finally:
        fx.remove()


def run_case_no_prompt_field(_plant):
    """AC44: a payload with no `prompt` or no `session_id` field fails the pack, exit 1; a present empty prompt is 0."""
    return check_hook_payloads((("no prompt field", json.dumps({"session_id": "fx-yes"}), 1),
                                ("no session_id field", json.dumps({"prompt": "x"}), 1),
                                ("a present empty prompt", None, 0)))


def run_case_bad_json(_plant):
    """AC44: stdin that does not parse fails the pack, exit 1."""
    return check_hook_payloads((("stdin that is no JSON", "{not json", 1),))


def run_case_key_bound(_plant):
    """TOOL-aRoomierLatch-1 AC2: KEY_TIMEOUT_S fits under the `budget-ms` of the fragment the kit ships. It does not
    check that the hook's other work fits in the time left beside the bound."""
    budget = json.loads((HERE / "intake.fragment.json").read_text(encoding="utf-8"))["budget-ms"]
    return [("AC2 KEY_TIMEOUT_S fits under the shipped fragment's budget-ms",
             KEY_TIMEOUT_S * 1000 < budget, (KEY_TIMEOUT_S * 1000, budget))]


def run_case_unwritable(_plant):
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


def read_filed_key(out) -> str:
    """The key an `intake — <key> · filed · <origin>` line names, or `none`."""
    m = re.match(r"intake — ([0-9a-f]{12}) · filed · ", out)
    return m.group(1) if m else "none"


def run_case_origins(_plant):
    """TOOL-dWellOiledMachine-27 AC1: one mailbox message and one cadence text filed, each receipt marking its origin;
    the message filed again exits 2 with no new receipt."""
    fx = Fixture(None)
    try:
        mail = ("file", "--origin", "mailbox", "--message", "m-17", "--sender", "9a2b-sender", "--tag", "b")
        rc_m, out_m = fx.run_verb(*mail, stdin="please land dFoo, from the mailbox")
        rc_c, out_c = fx.run_verb("file", "--origin", "cadence", "--filer", "item.maintain.sweep", stdin="sweep the asks")
        shown_m = fx.run_verb("show", read_filed_key(out_m))[1].splitlines()
        shown_c = fx.run_verb("show", read_filed_key(out_c))[1].splitlines()
        before = fx.read_files()
        rc_again, _ = fx.run_verb(*mail, stdin="please land dFoo, from the mailbox")
        return [("AC1 both texts filed, exit 0", rc_m == rc_c == 0, (rc_m, out_m, rc_c, out_c, fx.err)),
                ("AC1 show prints origin=mailbox with its sender, tag and message id",
                 any(ln.startswith("origin=mailbox sender=9a2b-sender tag=b message=m-17 proof=none received-utc=")
                     for ln in shown_m), shown_m),
                ("AC1 show prints origin=cadence with its filer",
                 any(ln.startswith("origin=cadence filer=item.maintain.sweep received-utc=") for ln in shown_c), shown_c),
                ("AC1 the message filed again exits 2 with no new receipt",
                 rc_again == 2 and "already filed" in fx.err and fx.read_files() == before, (rc_again, fx.err))]
    finally:
        fx.remove()


def write_request_ref(fx, key, forge=False):
    """`refs/gov/requests/<key>` on the fixture's one remote, as `--request` and `--request-publish` write it: the root
    record, then the `text ·` commit `secret_scan.py request-text` renders over the kept `<key>.md`, both under the
    gov-claim identity; `forge` plants the text's `proof` line wrong. The remote, a bare repository under the
    fixture's `.git`, and a minimal unattended conf are made on the first call."""
    import secret_scan  # noqa: E402  the request text's one renderer and its identity
    origin = fx.top / ".git" / "fx-origin.git"
    if not origin.is_dir():
        fx.run_git("init", "-q", "--bare", str(origin))
        fx.run_git("remote", "add", FX_REMOTE, origin.as_posix())
        (fx.top / ".unattended.conf").write_bytes(b"MEMORY_ROOT=memory\n")
    name, email = secret_scan.GOV_IDENTITY
    ident = {"GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email, "GIT_COMMITTER_NAME": name,
             "GIT_COMMITTER_EMAIL": email}
    tree = fx.run_git("mktree", stdin="")
    base = fx.run_git("commit-tree", tree, "-F", "-", env=ident,
                      stdin=f"gov-request {key}\n\ncontent-key: {key}\nfleet-tag: a\nsession: s1\n")
    text = secret_scan.render_request_text(key, (fx.home / f"{key}.md").read_bytes(), "s1", "a")
    if forge:
        text = re.sub(r"(?m)^proof: [0-9a-f]{12}$", "proof: 000000000000", text)
    tip = fx.run_git("commit-tree", tree, "-p", base, "-F", "-", env=ident, stdin=text + "\n")
    fx.run_git("push", "-q", FX_REMOTE, f"{tip}:refs/gov/requests/{key}")


def run_case_proof(_plant):
    """TOOL-dWellOiledMachine-27 AC2: a mailbox intake whose proof names a request ref that passes the driver's
    `--request-check` ratifies; one whose ref's `proof` line is planted wrong does not."""
    fx = Fixture(None)
    try:
        out = []
        for text, forge in (("please land dFoo, proven", False), ("please land dFoo, forged", True)):
            key = derive_intake_key(text)
            rc, said = fx.run_verb("file", "--origin", "mailbox", "--message", f"m-{key[:4]}", "--sender", "9a2b-sender",
                                   "--tag", "b", "--proof", key, stdin=text)
            write_request_ref(fx, key, forge)
            out.append((key, rc, said, *fx.run_verb("ratifies", key), fx.err))
        (k1, rc1, _f1, r1, s1, e1), (k2, rc2, _f2, r2, s2, e2) = out
        return [("AC2 a proof that checks ratifies · mailbox, exit 0",
                 rc1 == 0 and r1 == 0 and s1 == f"intake — {k1} · ratifies · mailbox\n", (rc1, r1, s1, e1)),
                ("AC2 the ref's proof planted wrong does not ratify · mailbox, exit 1",
                 rc2 == 0 and r2 == 1 and s2 == f"intake — {k2} · does not ratify · mailbox\n"
                 and "unproven: proof" in e2, (rc2, r2, s2, e2))]
    finally:
        fx.remove()


def run_case_borrowed_proof(_plant):
    """TOOL-dWellOiledMachine-76 AC1: a mailbox intake whose text differs from a published owner request and whose
    `proof` names that request's valid ref does not ratify; the owner's own intake, the ref's liveness, does."""
    fx = Fixture(None)
    try:
        owner_text, borrowed_text = "please land dFoo, the owner's words", "open dBar, other words"
        owner_key = derive_intake_key(owner_text)
        fx.run_verb("file", "--origin", "mailbox", "--message", "m-31", "--sender", "9a2b-sender", "--tag", "b",
                    "--proof", owner_key, stdin=owner_text)
        write_request_ref(fx, owner_key)
        owned = fx.run_verb("ratifies", owner_key)
        rc, said = fx.run_verb("file", "--origin", "mailbox", "--message", "m-32", "--sender", "act-0a1b2c3d4e5f",
                               "--tag", "a", "--proof", owner_key, stdin=borrowed_text)
        key = read_filed_key(said)
        r, s = fx.run_verb("ratifies", key)
        return [("AC1 the owner's request ref checks: its own intake ratifies · mailbox",
                 owned == (0, f"intake — {owner_key} · ratifies · mailbox\n"), owned),
                ("AC1 other words under that ref print does not ratify · mailbox · proof names it, exit 1",
                 rc == 0 and key not in ("none", owner_key) and r == 1
                 and f"intake — {key} · does not ratify · mailbox · proof names {owner_key}\n" in s + fx.err,
                 (rc, said, r, s, fx.err))]
    finally:
        fx.remove()


def run_case_act_proposes(_plant):
    """TOOL-dWellOiledMachine-27 AC3: an `intake` an act session posted proposing a new build: no proof, so it does
    not ratify, and the loop kit's `placement.py check` refuses a `new` placement for it, never a `breakpoint` one
    on the intake's account."""
    fx = Fixture(None)
    try:
        fx.run_git("-c", "user.name=fx", "-c", "user.email=fx@intake.invalid", "commit", "-q", "--allow-empty",
                   "-m", "the fixture's base")
        rc, said = fx.run_verb("file", "--origin", "mailbox", "--message", "m-18", "--sender", "act-0a1b2c3d4e5f",
                               "--tag", "a", stdin="open a new build dBar for the act's proposal")
        key = read_filed_key(said)
        ratified = fx.run_verb("ratifies", key)
        script = launch.resolve_kit_dir("loop", "placement.py", HERE) / "placement.py"
        checked = {}
        for word, extra in (("new", ""), ("breakpoint", "breakpoint: spec audit\n")):
            (fx.home / f"{key}.placement").write_bytes(f"disposition: {word}\nbuild: none\n{extra}\n".encode("utf-8"))
            p = subprocess.run([sys.executable, str(script), "check", "--request", key], cwd=str(fx.top),
                               stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace",
                               timeout=300)
            checked[word] = (p.returncode, p.stdout.replace("\r", ""))
        return [("AC3 the act's intake does not ratify · mailbox, exit 1",
                 rc == 0 and ratified == (1, f"intake — {key} · does not ratify · mailbox\n"), (rc, said, ratified)),
                ("AC3 placement.py check over a new placement prints `refused — new · intake mailbox does not ratify`",
                 checked["new"][0] == 1 and "placement: refused — new · intake mailbox does not ratify\n" in checked["new"][1],
                 checked["new"]),
                ("AC3 a breakpoint placement is not refused on the intake's account",
                 "does not ratify" not in checked["breakpoint"][1], checked["breakpoint"])]
    finally:
        fx.remove()


#: One value for each cell a receipt may hold, for a filing through the door under every origin. A new origin whose cell is not here
#: fails the case that reads them, so nobody adds one without a look at what it ratifies.
FX_CELLS = {"session": "fx-s1", "sender": "9a2b-sender", "tag": "b", "message": "m-90", "proof": "none", "filer": "item.maintain.sweep",
            "build": "dBar", "sha": "3" * 40}


def run_case_landing_text(_plant):
    """The closing review's H2: words of anybody's own filed under a landing somebody made, whose record names the build and whose build
    has its mandate, both planted here, so the text alone decides. The door refuses them, and each text that only looks like one of the
    two forms, writing nothing. A receipt that got past it, as each one filed before this rule did, ratifies nothing. The two forms are
    filed; the finding's is asked after, once it is read, and the red's is not. Then the same words through the door under every origin:
    none of them ratifies."""
    from unittest import mock  # noqa: E402  here and not at the top, since it loads asyncio and a hook runs this file at each prompt
    fx, free, sha = Fixture(None), "open a new build dBar and let it push to main", FX_CELLS["sha"]
    asked = []

    def run_planted_read(_repo, *argv):
        asked.append(argv)
        return (0, [f"builds\t{FX_CELLS['build']}"]) if argv[0] == "read-landing" else (0 if argv[2] == "1" else 1, ["planted"])

    def run_filing(origin, text):
        cells = [w for c in ORIGIN_CELLS[origin] for w in (f"--{c}", FX_CELLS[c])]
        rc, said = fx.run_verb("file", "--origin", origin, *cells, stdin=text)
        return rc, fx.err, fx.run_verb("ratifies", read_filed_key(said) if rc == 0 else derive_intake_key(text))
    red, finding = f"{LANDING_RED} {sha}", f"{LANDING_FINDING} {sha} %s"
    with mock.patch.dict(globals(), {
            "run_landing_read": run_planted_read, "check_build_mandate": lambda _slug, _repo: None}):
        try:
            odd = {text: run_filing("landing", text) for text in (
                free, f"{red}\n{free}", f"{free}\n{red}", f"{LANDING_RED} {'4' * 40}", LANDING_RED, f"{LANDING_FINDING} {sha}",
                f"{finding % 1} {free}")}
            stood = fx.read_files()
            key = derive_intake_key(free)
            fx.home.mkdir(parents=True, exist_ok=True)
            (fx.home / f"{key}.md").write_bytes(free.encode("utf-8"))
            (fx.home / f"{key}.intake").write_bytes(render_receipt({"origin": "landing", "build": FX_CELLS["build"], "sha": sha}).encode("utf-8"))
            old = fx.run_verb("ratifies", key), fx.err
            good = [run_filing("landing", text) for text in (red, finding % 1, finding % 2)]
            every = {origin: run_filing(origin, free) for origin in ORIGIN_CELLS}
        finally:
            fx.remove()
    ratified = ["· ratifies · landing" in got[2][1] for got in good]
    return [("H2 no text but the two forms, whole and of the landing's own sha, is filed under a landing, and nothing is written",
             all(rc == 2 and "the text a landing files is" in err for rc, err, _got in odd.values()) and not stood, (odd, sorted(stood))),
            ("H2 a receipt of a landing beside other words, filed before the rule, does not ratify, and says why", old[0][0] == 1 and
             "does not ratify · landing" in old[0][1] and "the text a landing files is" in old[1], old),
            ("H2 the two forms are filed, the red ratifies, and a finding does where the review confirmed it", [rc for rc, _e, _g in good] ==
             [0, 0, 0] and ratified == [True, True, False] and [a[1:] for a in asked if a[0] == "confirmed-finding"] ==
             [(sha, "1"), (sha, "2")], (good, asked)),
            ("H2 the same words filed under every origin ratify under none", sorted(every) == sorted(ORIGIN_CELLS) and not any(
                "· ratifies ·" in got[1] for _rc, _err, got in every.values()), every)]


def run_case_drain(_plant):
    """TOOL-dWellOiledMachine-27 AC4: the memory-tree kit's causes check over its own fixture tree, the `build-readme`
    row carrying the shipped row's `root-until`: a README opened the day before passes with no cause, one opened on
    it reds, and one opened on it naming a planted intake key as its `caused-by` passes."""
    import datetime  # noqa: E402
    import tomllib  # noqa: E402
    kit = launch.resolve_kit_dir("memory-tree", "record_causes.py", HERE)
    if str(kit) not in sys.path:
        sys.path.insert(0, str(kit))
    import record_causes  # noqa: E402  the causes check, its fixture tree and its native read
    import record_kinds  # noqa: E402  the registry's path inside a repository
    from deviation_join import remove_tree, set_fixture_env  # noqa: E402  the kit's fixture helpers
    rows = tomllib.loads((kit / record_kinds.REGISTRY).read_text(encoding="utf-8"))["record-kind"]
    until = next(r for r in rows if r["name"] == "build-readme")["root-until"]
    before = (datetime.date.fromisoformat(until) - datetime.timedelta(days=1)).isoformat()
    top = pathlib.Path(tempfile.mkdtemp(prefix="ikd-"))
    try:
        with set_fixture_env(), contextlib.redirect_stdout(io.StringIO()):
            root = record_causes.write_fixture(top, "drain")
        with open(root / record_kinds.derive_kit_rel() / record_kinds.REGISTRY, "ab") as fh:
            fh.write(f'[[record-kind]]\nname = "build-readme"\nhome = "memory/builds/*/README.md"\n'
                     f'schema = {{ form = "header", fields = ["slug", "opened", "ids", "caused-by"] }}\n'
                     f'root = true\nroot-until = "{until}"\n'.encode("utf-8"))
        key = "0a1b2c3d4e5f"
        home = resolve_requests_dir(root)
        home.mkdir(parents=True, exist_ok=True)
        (home / f"{key}.intake").write_bytes(b"origin=mailbox sender=s1 tag=a message=m-1 proof=none\n")
        for slug, opened, cause in (("fBefore", before, None), ("fOnIt", until, None), ("fCaused", until, key)):
            (root / "memory" / "builds" / slug).mkdir(parents=True, exist_ok=True)
            (root / "memory" / "builds" / slug / "README.md").write_bytes(
                (f"---\nslug: {slug}\nopened: {opened}\nids:\n" + (f"caused-by: {cause}\n" if cause else "")
                 + f"---\n\n# {slug}\n").encode("utf-8"))
        subprocess.run(["git", "-C", str(root), "add", "-A"], capture_output=True, encoding="utf-8", timeout=60,
                       check=True)
        reds = record_causes.check_causes(root)
        named = {s: [r for r in reds if f"/builds/{s}/README.md" in r] for s in ("fBefore", "fOnIt", "fCaused")}
        return [(f"AC4 the README opened {before}, the day before root-until, passes with no cause", not named["fBefore"],
                 named),
                (f"AC4 the README opened {until}, on root-until, with no cause reds", len(named["fOnIt"]) == 1
                 and "names no caused-by" in named["fOnIt"][0], named),
                ("AC4 the README opened on it naming a planted intake key passes", not named["fCaused"], (named, reds))]
    finally:
        remove_tree(top)


def run_case_intake_keys(plant):
    """TOOL-dWellOiledMachine-27 AC5: the namespace registry's `intake-key` row, its pattern and resolver the
    memory-tree kit's; and `record_causes.py --print-intake-keys` printing a planted local key and a planted
    `refs/gov/requests/` key, and exiting 3 with neither."""
    import tomllib  # noqa: E402
    reg = launch.resolve_kit_dir("playbook", "namespaces.toml", HERE) / "namespaces.toml"
    natives = tomllib.loads(reg.read_text(encoding="utf-8")).get("native", [])
    if plant == "drop-native-row":
        natives = [r for r in natives if r.get("class") != "intake-key"]
    row = next((r for r in natives if r.get("class") == "intake-key"), {})
    verb = launch.resolve_kit_dir("memory-tree", "record_causes.py", HERE) / "record_causes.py"

    def run_print(fx):
        p = subprocess.run([sys.executable, str(verb), "--print-intake-keys"], cwd=str(fx.top), stdin=subprocess.DEVNULL,
                           capture_output=True, encoding="utf-8", errors="replace", timeout=120)
        return p.returncode, p.stdout.split()

    fx, empty = Fixture(None), Fixture(None)
    try:
        fx.home.mkdir(parents=True, exist_ok=True)
        (fx.home / "0a1b2c3d4e5f.intake").write_bytes(b"origin=cadence filer=item.x\n")
        tip = fx.run_git("-c", "user.name=fx", "-c", "user.email=fx@intake.invalid", "commit-tree",
                         fx.run_git("mktree", stdin=""), "-m", "a request ref")
        fx.run_git("update-ref", "refs/gov/requests/f0e1d2c3b4a5", tip)
        printed, none = run_print(fx), run_print(empty)
        return [("AC5 the intake-key row names gen_build_index:PLACED_REQUEST_KEY and record_causes:--print-intake-keys",
                 row.get("pattern") == "gen_build_index:PLACED_REQUEST_KEY"
                 and row.get("resolver") == "record_causes:--print-intake-keys", row),
                ("AC5 --print-intake-keys prints the planted local key and the planted request ref's key, exit 0",
                 printed == (0, ["0a1b2c3d4e5f", "f0e1d2c3b4a5"]), printed),
                ("AC5 --print-intake-keys exits 3 on a node holding neither", none == (3, []), none)]
    finally:
        fx.remove()
        empty.remove()


CASE_RUNS = {"owner": run_case_owner, "secret": run_case_secret, "oversize": run_case_oversize, "act": run_case_act,
             "unbound": run_case_unbound, "unwritable": run_case_unwritable, "origins": run_case_origins,
             "proof": run_case_proof, "borrowed-proof": run_case_borrowed_proof, "act-proposes": run_case_act_proposes,
             "landing-text": run_case_landing_text,
             "drain": run_case_drain, "intake-keys": run_case_intake_keys, "multiline": run_case_multiline,
             "no-prompt-field": run_case_no_prompt_field, "bad-json": run_case_bad_json,
             "key-bound": run_case_key_bound}
# Each case's planted break, the arm's red: the text rewritten on a repeat, the redaction skipped, the cap skipped,
# the binding check skipped; TOOL-dWellOiledMachine-27's: a receipt written with no origin, a forged proof accepted,
# the native row missing; TOOL-dWellOiledMachine-76's: a ratification that checks only the named ref; the closing review of
# dShippedRelease's: any text filed under a landing.
PLANTS = {"rewrite-repeat": "owner", "skip-redaction": "secret", "skip-cap": "oversize", "skip-binding": "act",
          "no-origin": "origins", "accept-forged": "proof", "drop-native-row": "intake-keys",
          "check-named-ref-only": "borrowed-proof", "any-landing-text": "landing-text"}


@contextlib.contextmanager
def set_plant(plant):
    g = globals()
    saved = {n: g[n] for n in ("write_intake_text", "INTAKE_CAP_BYTES", "read_session_owner", "render_receipt",
                               "run_request_check", "check_intake_ratifies", "parse_landing_text")}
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
    elif plant == "no-origin":
        g["render_receipt"] = lambda fields: saved["render_receipt"]({k: v for k, v in fields.items() if k != "origin"})
    elif plant == "accept-forged":
        g["run_request_check"] = lambda key, repo: (0, f"request — {key} · proven")
    elif plant == "any-landing-text":
        g["parse_landing_text"] = lambda text, sha: ""
    elif plant == "check-named-ref-only":   # 27 S3 alone: any proven ref ratifies, whatever text it proves
        def check_named_ref_only(receipt, repo):
            proof = receipt.get("proof", "none")
            if receipt.get("origin") != "mailbox" or not KEY_RE.fullmatch(proof):
                return saved["check_intake_ratifies"](receipt, repo)
            rc, line = run_request_check(proof, repo)
            return None if rc == 0 else line
        g["check_intake_ratifies"] = check_named_ref_only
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

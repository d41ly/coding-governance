#!/usr/bin/env python3
"""purposes.py — the review of the hook members' purposes (TOOL-dWellOiledMachine-22 S3, S4).

    python purposes.py review [--write [--ask <id>]]     at the repository's root

The members are the tracked `*.fragment.json` files, each `hook.<name>`. A member is read in this order:
its own `purpose` field, and one carrying it is not reviewed; then its script's header; then nothing. Each
member with no `purpose` prints one line, in the line format of TOOL-dTotalRecall-16's review:

    derived hook.<name> · <sentence> · <script>:<line>
    none hook.<name> · <what was found>

A sentence is derived only where the fragment is the one tracked fragment naming its `hook_path` script, and
the script's first comment block holds a line opening `<name> — `: the sentence runs from there to its first
period or the end of its paragraph, and is at most 120 bytes. A script two fragments share is `none` for
both, since one header cannot say what each entry is for; a longer sentence is `none`, never cut.

`--write` writes each derived sentence as the fragment's `purpose` and each `none` member's as
`{"pending": "<id>"}`, the `--ask` the main loop filed; with a `none` member and no `--ask` it refuses,
exit 2, writing nothing. With no member left to review it prints
`review — nothing to review · <n> member(s) carry a purpose`. Exit 0 reviewed · 2 refused.

WHAT IT DOES NOT READ: a point, whose purpose its own unit writes and `points.py check` grades; a hook a
target keeps at another path, as the script read is the fragment's own `{kit}`/`{here}` expansion; whether
the ask is open, which the main loop files first; whether a derived sentence is true of its hook.
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from points import PURPOSE_MAX_BYTES, check_purpose_text  # noqa: E402  the one sentence rule

SAY = "review"
COMMENT_RE = re.compile(r"^(?:/\*+|\*/|\*|//+|#+)\s?")
SENTENCE_END_RE = re.compile(r"\.(?=\s|$)")


def read_header(text: str) -> list[tuple[int, str]]:
    """`(line, text)` of each line of a script's first comment block, its comment marker stripped and a
    paragraph break read as `""`; the shebang is skipped."""
    out = []
    for n, raw in enumerate(text.splitlines(), 1):
        s = raw.strip()
        if n == 1 and s.startswith("#!"):
            continue
        if not s and not out:
            continue
        if not s or not COMMENT_RE.match(s):
            break
        body = COMMENT_RE.sub("", s, count=1)
        out.append((n, body[:-2].rstrip() if body.endswith("*/") else body))
    return out


def derive_hook_purpose(root: pathlib.Path, name: str, script: str, sharers: list[str]):
    """`((sentence, "<script>:<line>"), "")` where `script`'s header opens `<name> — <sentence>` within
    120 bytes and no other fragment names it, else `(None, <what was found>)`."""
    if sharers:
        return None, (f"{script} is shared with {', '.join('hook.' + s for s in sharers)}: "
                      "one header cannot say what each entry is for")
    path = root / script
    if not path.is_file():
        return None, f"{script} is not a file"
    header = read_header(path.read_bytes().decode("utf-8", "replace"))
    opening = f"{name} — "
    for i, (line, body) in enumerate(header):
        if not body.startswith(opening):
            continue
        parts = [body[len(opening):]]
        for _n, more in header[i + 1:]:
            if not more:
                break
            parts.append(more)
        sentence = SENTENCE_END_RE.split(" ".join(parts), maxsplit=1)[0].strip()
        if check_purpose_text(sentence):
            return (sentence, f"{script}:{line}"), ""
        return None, (f"{script}:{line} opens `{opening}` with a sentence of "
                      f"{len(sentence.encode('utf-8'))} bytes, over {PURPOSE_MAX_BYTES}")
    return None, f"{script}'s header holds no line opening `{opening}`"


def scan_unpurposed(root: pathlib.Path) -> tuple[list[dict], int]:
    """(each tracked fragment carrying no `purpose`, as `{"name", "path", "derived", "found"}` in
    `git ls-files` order; the count of those carrying one). ValueError naming a fragment that is not a
    JSON object with a string `name` and `hook_path`."""
    listed = subprocess.run(["git", "ls-files", "-z", "--", "*.fragment.json"], cwd=root, capture_output=True,
                            timeout=60, check=True).stdout.decode("utf-8").split("\0")
    frags = []
    for rel in filter(None, listed):
        try:
            frag = json.loads((root / rel).read_bytes().decode("utf-8"))
        except (OSError, ValueError) as exc:
            raise ValueError(f"{rel} is unreadable: {exc}") from None
        if not (isinstance(frag, dict) and isinstance(frag.get("name"), str)
                and isinstance(frag.get("hook_path"), str)):
            raise ValueError(f"{rel} is no fragment object with a string name and hook_path")
        here = pathlib.PurePosixPath(rel).parent
        script = (frag["hook_path"].replace("{here}/", f"{here.as_posix()}/")
                  .replace("{kit}/", f"{here.parent.as_posix()}/"))
        frags.append((rel, frag, pathlib.PurePosixPath(script).as_posix().removeprefix("./")))
    members = []
    for rel, frag, script in frags:
        if "purpose" in frag:
            continue
        sharers = [f["name"] for r, f, s in frags if s == script and r != rel]
        derived, found = derive_hook_purpose(root, frag["name"], script, sharers)
        members.append({"name": frag["name"], "path": rel, "derived": derived, "found": found})
    return members, len(frags) - len(members)


def write_fragment_purpose(path: pathlib.Path, purpose) -> None:
    """`purpose` written into the fragment at `path` as the line after its `"name"` line, the file's own
    line ending and indent kept; where no such line ends in a comma, the object is re-dumped with `purpose`
    second."""
    raw = path.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    lines, value = raw.split(nl), json.dumps(purpose, ensure_ascii=False)
    at = next((i for i, ln in enumerate(lines) if re.match(r'\s*"name"\s*:.*,\s*$', ln)), None)
    if at is None:
        frag = json.loads(raw)
        new = json.dumps({"name": frag.pop("name"), "purpose": purpose, **frag}, indent=2, ensure_ascii=False) + nl
    else:
        indent = lines[at][:len(lines[at]) - len(lines[at].lstrip())]
        new = nl.join(lines[:at + 1] + [f'{indent}"purpose": {value},'] + lines[at + 1:])
    if json.loads(new).get("purpose") != purpose:
        raise ValueError(f"{path} did not read back its purpose")
    path.write_bytes(new.encode("utf-8"))


def run_review(root: pathlib.Path, write: bool, ask: str | None) -> int:
    try:
        members, carried = scan_unpurposed(root)
    except (ValueError, subprocess.SubprocessError) as exc:
        print(f"{SAY}: refused · {exc}")
        return 2
    if not members:
        print(f"{SAY} — nothing to review · {carried} member(s) carry a purpose")
        return 0
    for m in members:
        print(f"derived hook.{m['name']} · {m['derived'][0]} · {m['derived'][1]}" if m["derived"]
              else f"none hook.{m['name']} · {m['found']}")
    if not write:
        return 0
    none = [m for m in members if m["derived"] is None]
    if none and not check_purpose_text(ask):
        print(f"{SAY}: refused · {len(none)} none member(s) need --ask <id>, one line, the ask the main loop "
              "filed; nothing written")
        return 2
    for m in members:
        write_fragment_purpose(root / m["path"], m["derived"][0] if m["derived"] else {"pending": ask})
    print(f"{SAY} — wrote {len(members) - len(none)} purpose(s) and {len(none)} pending on {ask or '-'}")
    return 0


def main(argv) -> int:
    if not argv or argv[0] != "review":
        print("usage: python purposes.py review [--write [--ask <id>]]", file=sys.stderr)
        return 2
    rest, write, ask = argv[1:], False, None
    while rest:
        flag = rest.pop(0)
        if flag == "--write":
            write = True
        elif flag == "--ask" and rest:
            ask = rest.pop(0)
        else:
            print(f"purposes: unknown argument {flag!r}", file=sys.stderr)
            return 2
    if ask is not None and not write:
        print("purposes: --ask is read only with --write", file=sys.stderr)
        return 2
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8",
                         timeout=60)
    if top.returncode:
        print(f"{SAY}: refused · not inside a git repository", file=sys.stderr)
        return 2
    return run_review(pathlib.Path(top.stdout.strip()), write, ask)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

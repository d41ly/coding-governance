#!/usr/bin/env python3
"""inline_blocks.py — every inline copy of a shared primitive, rendered from its canonical (DEPL-dShippedRelease-21).

    python inline_blocks.py --check   # name each copy that differs from its canonical; writes nothing
    python inline_blocks.py --write   # rewrite each such copy in place, its file's line ending kept
    python inline_blocks.py --rows    # the rows, `<stem>|<canonical file>|<excluded prefix>`, one per line

`<prefix>/lib/` is gov-internal and ships nothing, so a copy-installed kit carries a shared primitive between
`>>> <stem>` and `<<< <stem>` marker lines. THE ROWS are the `[[inline]]` tables of `kit.toml` beside this file:
`stem`, the marker's word; `source`, the file holding the canonical block; and `exclude`, the path prefix whose
files are the canonical's own and no copy. Both open with `{prefix}/`, the tool root, and a new primitive is
one row. A COPY is every block of a row's stem in a tracked `*.sh`, `*.py` or `*.js` file, a git
hook or the runbook, both marker lines included, compared with carriage returns dropped.

`--check` and `--write` name each drifted copy by its file and the block's place in it, each row with no copy,
since such a row grades nothing, and each canonical with no block. The regen verb runs both as this kit's
`[[generated]]` row, so a bar refuses a drifted copy and a landing writes it.

WHAT IT DOES NOT CHECK: a block whose stem no row names; that a host binds the names a block reads, which the
free-name read of `resolve-python.test.sh` beside this file grades; and an untracked file.

Exit 0 every copy equal, or written · 1 a fault named · 2 REFUSED: no row, a malformed row, or no repository.
"""
import pathlib
import subprocess
import sys
import tomllib

HERE = pathlib.Path(__file__).absolute().parent
sys.path.insert(0, str(HERE))
from region import RegionError, scan_regions  # noqa: E402 - the one marker-region reader

SAY = "inline-blocks"
KEYS = ("stem", "source", "exclude")
#: what a row's two paths open with: the tool root, spelled as every descriptor spells it
TOOL_ROOT = "{prefix}/"
#: a marker's comment leader: Python's and shell's first, then JavaScript's
LEADS = ("# ", "// ")
#: every tracked file a copy may sit in; the runbook's embedded program carries one
CARRIERS = ("*.sh", "*.py", "*.js", ".githooks/*", "WIRE-INTO-PROJECT.md")


class Refused(Exception):
    """Rows this verb cannot read as written, or no tree to read: exit 2."""


def derive_inline_rows():
    """`(root, [(stem, canonical, exclude)])`, both paths relative to the repository above this file."""
    root = next((d for d in HERE.parents if (d / ".git").exists()), None)
    if root is None:
        raise Refused("no repository above %s" % HERE.as_posix())
    base = HERE.parent.relative_to(root)
    try:
        rows = tomllib.loads((HERE / "kit.toml").read_text(encoding="utf-8")).get("inline") or []
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise Refused("kit.toml beside this file does not read: %s" % e) from None
    if not rows:
        raise Refused("kit.toml beside this file holds no [[inline]] row, so nothing was graded")
    out = []
    for n, row in enumerate(rows, 1):
        bad = sorted(set(KEYS) ^ set(row)) or [k for k in KEYS if not isinstance(row[k], str) or not row[k].strip()]
        if bad:
            raise Refused("[[inline]] row %d holds %s alone, each a text; at fault: %s" % (n, ", ".join(KEYS), ", ".join(bad)))
        if not all(row[k].startswith(TOOL_ROOT) for k in KEYS[1:]):
            raise Refused("[[inline]] row %d: source and exclude each open with %s" % (n, TOOL_ROOT))
        out.append((row["stem"], *((base / row[k].removeprefix(TOOL_ROOT)).as_posix() for k in KEYS[1:])))
    twice = sorted({s for s, _c, _e in out if [r[0] for r in out].count(s) > 1})
    if twice:
        raise Refused("two [[inline]] rows name one stem: %s" % ", ".join(twice))
    return root, out


def scan_blocks(text, stem):
    """`[(open, close)]`, the 0-based marker lines of every block of `stem` in `text`; RegionError on a malformed pair."""
    return sorted(p for lead in LEADS
                  for p in scan_regions(text, lead + ">>> " + stem, lead + "<<< " + stem, labelled=True))


def check_inline_blocks(root, rows, write=False):
    """`(faults, written)`: every fault as a line, and the paths rewritten. With `write` a drifted copy is rewritten
    from its canonical and is no fault. The rows are read again while a pass moves a file, since one block may sit
    inside another's canonical."""
    found = subprocess.run(["git", "grep", "-l", "-z", "-E", "^(# |// )>>> ", "--", *CARRIERS], cwd=root,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if found.returncode > 1:
        raise Refused("git grep could not list the copies: %s" % found.stderr.decode("utf-8", "replace").strip())
    carriers = sorted(p for p in found.stdout.decode("utf-8").split("\0") if p)
    texts, written = {}, []

    def read_text(rel):
        """The text of `rel` as this run has it: read once, then as a rewrite left it."""
        if rel not in texts:
            try:
                texts[rel] = (root / rel).read_bytes().decode("utf-8")
            except (OSError, UnicodeDecodeError) as e:
                raise Refused("%s does not read: %s" % (rel, e)) from None
        return texts[rel]

    for _pass in range(len(rows) + 1):
        faults, moved = [], set()
        for stem, source, exclude in rows:
            try:
                lines = read_text(source).split("\n")
                spans = scan_blocks(read_text(source), stem)
            except RegionError as e:
                faults.append("the canonical of %s in %s is malformed: %s" % (stem, source, e))
                continue
            if not spans:
                faults.append("the canonical %s holds no block of %s" % (source, stem))
                continue
            want = [ln.rstrip("\r") for ln in lines[spans[0][0]:spans[0][1] + 1]]
            copies = 0
            for rel in carriers:
                if rel.startswith(exclude) or ">>> " + stem not in read_text(rel):
                    continue
                try:
                    blocks = scan_blocks(read_text(rel), stem)
                except RegionError as e:
                    faults.append("%s: its block of %s is malformed: %s" % (rel, stem, e))
                    copies += 1
                    continue
                copies += len(blocks)
                body = read_text(rel).split("\n")
                drifted = [k for k, (o, c) in enumerate(blocks) if [ln.rstrip("\r") for ln in body[o:c + 1]] != want]
                if drifted and not write:
                    faults += ["%s: block %d of %d of %s differs from %s" % (rel, k + 1, len(blocks), stem, source)
                               for k in drifted]
                for k in reversed(drifted if write else []):   # the last first, so an earlier span keeps its lines
                    o, c = blocks[k]
                    end = "\r" if body[o].endswith("\r") else ""
                    body[o:c + 1] = [ln + end for ln in want]
                    texts[rel] = "\n".join(body)
                    moved.add(rel)
            if not copies:
                faults.append("no copy of %s was found, so its row grades nothing" % stem)
        if not moved:
            break
        written = sorted({*written, *moved})
    for rel in written:
        (root / rel).write_bytes(texts[rel].encode("utf-8"))
    return faults, written


def write_inline_blocks(root, rows):
    """`--write`: every drifted copy rewritten: -> (faults left, the paths written)."""
    return check_inline_blocks(root, rows, write=True)


def main(argv):
    """The three modes above: prints the lines and returns the exit code."""
    lines, code = [], 0
    try:
        root, rows = derive_inline_rows()
        if argv == ["--rows"]:
            lines = ["|".join(r) for r in rows]
        elif argv == ["--check"] or argv == ["--write"]:
            faults, written = write_inline_blocks(root, rows) if argv == ["--write"] else check_inline_blocks(root, rows)
            lines = ["%s: wrote %s" % (SAY, rel) for rel in written] + ["%s: RED %s" % (SAY, f) for f in faults]
            code = 1 if faults else 0
            lines.append("%s: %d row(s) · %d fault(s)%s" % (SAY, len(rows), len(faults), " · a drifted copy is rewritten by: "
                         "python %s --write" % (HERE.relative_to(root) / "inline_blocks.py").as_posix()
                         if code and argv == ["--check"] else ""))
        else:
            lines, code = ["usage: python inline_blocks.py --check | --write | --rows"], 2
    except Refused as e:
        lines, code = ["%s: REFUSED — %s" % (SAY, e)], 2
    sys.stdout.buffer.write("".join(ln + "\n" for ln in lines).encode("utf-8"))   # bytes: text mode adds CRs on Windows
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

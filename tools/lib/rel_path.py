"""rel_path — a path spelled relative to a root, answered across two drives (TOOL-dBridgedDrive-1 S1 S7).

The canonical copy. `<prefix>/lib/` is gov-internal and ships nothing, so every kit that needs the
block below carries it INLINE, byte-identical, once per kit, and `<prefix>/lib/resolve-python.test.sh`'s
parity table reds a copy that drifts. On Windows `os.path.relpath` raises ValueError where its two paths
sit on two drives; the block answers the absolute path there.

The block carries no single quote, since the drift-audit adopter holds it inside a single-quoted `-c`
program, and it imports `os` itself, since one carrier does not.

    python rel_path.py --census              # the tracked *.py and *.sh outside memory/, exit 1 on any bare call
    python rel_path.py --census <file>...    # the files named, and nothing else

THE CENSUS names each line that calls `relpath` under any name but `posixpath`, code held in a string
included, unless the source being read clears it:

  * the line is a comment;
  * it sits inside a `derive_rel_path` block, read through `region.py`'s `scan_regions`, whose text is this
    file's own; a call in a block that differs is a hit, whatever else would clear it;
  * in a Python file, it sits in the body of a `try` with a handler for ValueError, Exception or everything;
  * it carries `# gov:one-root — <reason>`, an author's claim that both paths share a root by construction.
    The marker clears its own line alone, and one with no reason clears nothing.

The tree's run leaves out `resolve-python*` beside this file, the suite that plants the banned line. Exit 0
clean, with one line of counts; 1 on a bare call, each printed `<file>:<line>: <text>`; 2 where it read no
file or found no call at all, which is never a pass, and where this file sits outside the repository, as
through a junction, since it cannot name that suite there.

WHAT IT DOES NOT CHECK: whether this file's own block is right, which that suite's table grades; whether a
marker's reason is true; what a handler does with the error; a `try` in a calling function; a function
defined inside a `try` and called outside it; code in a string that sits inside such a `try`; a call through an
alias, such as `rp = os.path.relpath`; an inline script in a file of another type; and whether a caller reads an
absolute answer as outside its root.
"""
import ast
import os
import re
import subprocess
import sys

from region import RegionError, scan_regions


# >>> derive_rel_path -- canonical copy: rel_path.py in the gov lib dir (byte-identical; gated)
def derive_rel_path(path, root):
    """<path> relative to <root>, joined with "/"; the absolute path where no relative one exists, as
    between two Windows drives.

    An answer that is absolute, or whose first segment is "..", names nothing under <root>: a caller that
    keeps only the paths under it tests both.
    """
    import os
    try:
        rel = os.path.relpath(path, root)
    except ValueError:
        rel = os.path.abspath(path)
    return rel.replace(os.sep, "/")
# <<< derive_rel_path


SAY = "relative-path census"
BLOCK = "derive_rel_path"
CALL_RE = re.compile(r"(?<!\bposixpath\.)(?<!\bdef )\brelpath\s*\(")
DRIFTED = "   [this `%s` block is not the canonical text]" % BLOCK
MARKED_RE = re.compile(r"#\s*gov:one-root\s+—\s.*\w")
CATCHES = ("ValueError", "Exception", "BaseException")


def read_guarded_lines(text):
    """The 1-based lines of the Python source `text` that sit in the body of a `try` with a handler for
    ValueError, Exception or everything; the empty set where it does not parse, so nothing is cleared."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return set()
    held = set()
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Try, ast.TryStar)):
            continue
        for handler in node.handlers:
            kinds = handler.type.elts if isinstance(handler.type, ast.Tuple) else [handler.type]
            if any(k is None or isinstance(k, ast.Name) and k.id in CATCHES for k in kinds):
                held.update(range(node.body[0].lineno, node.body[-1].end_lineno + 1))
                break
    return held


def read_block_text(lines, pair):
    """The text between the two marker lines of `pair`, an (open, close) index pair of `scan_regions`, each
    line's CR stripped."""
    return "\n".join(ln.rstrip("\r") for ln in lines[pair[0] + 1:pair[1]])


def scan_bare_calls(root, files=None):
    """`(hits, counts)` over `files`, or, with none given, over the tracked `*.py` and `*.sh` of the
    repository at `root` outside `memory/`: `hits` each bare call as `(file, line, text)` in file order, and
    `counts` the files read and the calls cleared as `block`, `guarded` and `marked`. OSError where a named
    file does not read, and over the tree where this file sits outside `root`; a tracked file gone from disk is
    passed over."""
    named = files is not None
    if not named:
        out = subprocess.run(["git", "-C", root, "ls-files", "-z", "--", "*.py", "*.sh", ":!memory/"],
                             capture_output=True, check=True).stdout.decode("utf-8", "replace")
        lib = os.path.dirname(os.path.abspath(__file__))
        own = derive_rel_path(os.path.join(lib, "resolve-python"), root)
        if os.path.isabs(own) or own.split("/")[0] == "..":
            raise OSError("this module's directory %s sits outside the repository %s" % (lib, root))
        files = sorted(p for p in out.split("\0") if p and not p.startswith(own))
    marks = ("# >>> " + BLOCK, "# <<< " + BLOCK)
    with open(__file__, encoding="utf-8") as fh:
        mine = fh.read()
    canonical = read_block_text(mine.split("\n"), scan_regions(mine, *marks, labelled=True)[0])
    hits, counts = [], {"files": 0, "block": 0, "guarded": 0, "marked": 0}
    for name in files:
        try:
            with open(name if named else os.path.join(root, name), "rb") as fh:
                text = fh.read().decode("utf-8", "replace").replace("\r\n", "\n")
        except FileNotFoundError:
            if named:
                raise
            continue
        counts["files"] += 1
        lines = text.split("\n")
        calls = [(n, ln) for n, ln in enumerate(lines, 1)
                 if CALL_RE.search(ln) and not ln.lstrip().startswith("#")]
        if not calls:
            continue
        try:
            pairs = scan_regions(text, *marks, labelled=True)
        except RegionError:
            pairs = []   # a block nobody can find clears nothing
        guarded = read_guarded_lines(text) if name.endswith(".py") else set()
        for n, ln in calls:
            block = next((p for p in pairs if p[0] < n - 1 < p[1]), None)
            if block and read_block_text(lines, block) == canonical:
                counts["block"] += 1
            elif block:
                hits.append((name, n, ln.strip() + DRIFTED))
            elif n in guarded:
                counts["guarded"] += 1
            elif MARKED_RE.search(ln):
                counts["marked"] += 1
            else:
                hits.append((name, n, ln.strip()))
    return hits, counts


def main(argv):
    if argv[:1] != ["--census"] or any(a.startswith("-") for a in argv[1:]):
        print("usage: python rel_path.py --census [<file>...]", file=sys.stderr)
        return 2
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")   # a path or the dash on any console
    try:
        root = None if argv[1:] else subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                                                    text=True, encoding="utf-8", check=True).stdout.strip()
        hits, counts = scan_bare_calls(root, argv[1:] or None)
    except (OSError, subprocess.CalledProcessError) as e:
        print("%s: refused, nothing graded: %s" % (SAY, e), file=sys.stderr)
        return 2
    for name, n, text in hits:
        print("%s:%d: %s" % (name, n, text))
    cleared = counts["block"] + counts["guarded"] + counts["marked"]
    if hits:
        print("%s: %d bare call(s) that raise where the two paths sit on two drives; take the `%s` block this "
              "kit carries, or mark the line `# gov:one-root — <reason>`" % (SAY, len(hits), BLOCK))
        return 1
    if not cleared:
        print("%s: refused, %d file(s) read and no call found, so nothing was graded" % (SAY, counts["files"]),
              file=sys.stderr)
        return 2
    print("%s — clean · %d file(s) · %d guarded · %d marked · %d in the block"
          % (SAY, counts["files"], counts["guarded"], counts["marked"], counts["block"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

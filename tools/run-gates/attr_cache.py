#!/usr/bin/env python3
"""attr_cache.py — each leg's verdict a clean bar measured at a sha, kept for the attributed bar. TOOL-dEarlyRed-5.

    python <this kit>/attr_cache.py write --common <dir> --sha <40 hex> --run <run dir> --root <path> --legs <file>
    python <this kit>/attr_cache.py read --common <dir> --sha <40 hex> --key <key>
    python <this kit>/attr_cache.py read --common <dir> --sha <40 hex> --row <row hash> --argv <argv>

Run from the repository root, as the runner runs it. `run-gates.sh` calls `write` once per bar whose
tree was clean when it started and did not move, and `derive_attribution` calls `read` once per red
leg of an attributed bar, after KF3 and the comparator rule and before it would re-run the leg at R.

THE STORE. `<common>/gate-attr-cache/<sha[0:2]>/<sha>/<key>`, one entry per leg the bar ran at
`<sha>`, and `<key>.out` beside it for a leg that failed: the runner's own redacted copy of its
output from the run record, so no credential the redaction strips is stored. An entry is
`key TAB value` lines: `status` (`ok`, `fail` or `timeout`, the leg row's own, its retry's where it
was retried), `rc`, `run` (the run id), `root` (the absolute root the bar ran in), `when` (epoch
seconds), `index` (the leg's index in the run) and `digest` (the sha256 hex of the run record's
output copy the leg row names, for every status). It lives in the git common dir, so every worktree
of a clone shares it and nothing pushes it.

THE BINDING (TOOL-dEarlyRed-9, `check_entry_bound`). An entry is admitted only while the run record
that earned it still vouches for it: `run` is a plain run id and `index` digits; `resolve_run_record`
finds `<common>/gate-run/<run>`, else the first `<common>/worktrees/*/gate-run/<run>` in sorted order,
holding a `header`, a path git's layout and the runner define and never one an entry spells; that
header's `head` is `--sha`, its `tree_clean` is `yes` and its `worktree` is the entry's `root`;
`read_leg_row` at `index` reads the entry's status and rc; and `derive_output_digest` of the output
copy that row names, and of a failed entry's cached `.out`, is the entry's `digest`. Any other entry,
a version-1 one without `index` and `digest` included, is a miss.

THE KEY (`derive_entry_key`). The first 32 hex of sha256("attr-cache v1\\n" + row hash + "\\n" +
entry blob). The row hash is the runner's `rowhashes[$i]`, so a changed manifest row moves it. The
entry blob is the git blob id of the first argv word that names a tracked file, `-` where none does:
at `write` read from HEAD's tree, at `read --row` hashed from the working tree with
`git hash-object`. A changed entry script therefore misses, whatever the comparator rule says.

`write` reads one line per executed leg from `--legs`, `index TAB row hash TAB argv` with the argv
US-joined (0x1f) as the runner holds it, reads the leg's status and rc from `<run>/<i>.retry.leg`
where it exists, else `<run>/<i>.leg`, and writes the entry, the `.out` first for a failed leg, each
file through a temp name and `os.replace`. A leg with no readable row, or with no readable output
copy, writes nothing. Before it writes, it removes `<sha>` directories older than 30 days by mtime,
at most once a day by the mtime of the store's `pruned` stamp (`remove_aged`); a store that does not
exist yet is not walked and gets no stamp, so the write that creates it does not hold off the next
day's prune.

`read` prints the entry's seven lines and, for a failed leg, `out TAB <absolute path>`, exit 0. A
miss, a malformed entry or an entry the binding refuses exits 1 printing nothing, the reason unsaid.
`--row` and `--argv` derive the key here, so the runner spells no second derivation of it.

Any I/O failure in either verb other than a missing file exits 2 with one line on stderr: it costs
the saving, never a verdict. The read resolves no path from an entry's text beyond a run id the
binding shape-checks first, looked up only inside the two run-record directories above.

WHAT IT DOES NOT CHECK. That the bar at `<sha>` ran L's environment: the reuse cache's `reads`
classes are not part of the key. That the run record itself is the runner's: the store and the run
records are both ordinary directories under the common dir, so a session that forges a header, a
leg row and an output copy that agree with its entry still passes; denying agent writes to those
stores is the hook's half, filed as an ask. A run record the runner's `GATE_RUN_KEEP` sweep removed
takes its entries with it: they miss, which costs the saving and never a verdict.
"""
import argparse
import contextlib
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

# >>> remove_tree_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A TREE REMOVAL THAT NEVER SWALLOWS A READ-ONLY FILE (TOOL-dQuietDisk-9 S1). git writes its objects
# read-only, and on Windows an unlink of one raises, so `rmtree(..., ignore_errors=True)` left every
# fixture repository's objects in the temp folder. The hook clears the bit on the failing path and
# retries it once; a removal that still fails raises nothing and answers False, as `ignore_errors` did.
def remove_tree(path) -> bool:
    """`path` removed, read-only files included; True when it is gone. Never raises."""
    def set_writable(func, failed, _exc):
        try:
            os.chmod(failed, 0o700)
            func(failed)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=set_writable)
    except OSError:
        pass
    return not os.path.lexists(path)


@contextlib.contextmanager
def build_scratch_dir(prefix=None):
    """A fresh `tempfile.mkdtemp` directory for the `with` block, removed by `remove_tree` on exit."""
    made = tempfile.mkdtemp(prefix=prefix)
    try:
        yield made
    finally:
        remove_tree(made)
# <<< remove_tree_py

STORE = "gate-attr-cache"
KEY_SALT = "attr-cache v1\n"
FIELDS = ("status", "rc", "run", "root", "when", "index", "digest")
RUN_DIR = "gate-run"
RUN_ID_RE = re.compile(r"\A[A-Za-z0-9][A-Za-z0-9._-]*\Z")
INDEX_RE = re.compile(r"\A[0-9]+\Z")
STATUSES = ("ok", "fail", "timeout")
US = "\x1f"
AGE_SECONDS = 30 * 86400
PRUNE_EVERY = 86400
PRUNED_STAMP = "pruned"
SHA_RE = re.compile(r"\A[0-9a-f]{40}\Z")
KEY_RE = re.compile(r"\A[0-9a-f]{32}\Z")
INT_RE = re.compile(r"\A-?[0-9]+\Z")
GIT_TIMEOUT = 60


class StoreError(Exception):
    """An I/O failure: exit 2, the saving lost and no verdict moved."""


def derive_entry_key(row_hash, entry_blob):
    """The 32-hex key of one leg row and its entry script's blob (`-` for none)."""
    text = KEY_SALT + row_hash + "\n" + entry_blob
    return hashlib.sha256(text.encode("utf-8", "surrogateescape")).hexdigest()[:32]


def derive_candidate_words(argv):
    """The argv words, in order, that could name a tracked file: relative, no `..`, no option, no magic."""
    out = []
    for w in argv.split(US):
        if not w or w.startswith(("-", ":", "/")) or "\n" in w or "\r" in w or re.match(r"\A[A-Za-z]:", w):
            continue
        if ".." in pathlib.PurePosixPath(w.replace("\\", "/")).parts:
            continue
        out.append(w)
    return out


def run_git(args, stdin_text=None):
    """One git call from the working directory -> its stdout, or None when it could not answer."""
    try:
        p = subprocess.run(["git", *args], input=stdin_text, capture_output=True, text=True,
                           encoding="utf-8", errors="surrogateescape", timeout=GIT_TIMEOUT)
    except (OSError, subprocess.SubprocessError):
        return None
    return p.stdout if p.returncode == 0 else None


def read_blob_types(words, prefix):
    """{word: blob id} for each word `<prefix><word>` names as a blob, through ONE cat-file process.
    `HEAD:` reads HEAD's tree and `:` the index."""
    if not words:
        return {}
    got = run_git(["cat-file", "--batch-check=%(objectname) %(objecttype)"],
                  "".join(prefix + w + "\n" for w in words))
    if got is None:
        return {}
    blobs = {}
    for w, line in zip(words, got.splitlines()):
        f = line.split(" ")
        if len(f) == 2 and f[1] == "blob" and re.fullmatch(r"[0-9a-f]{40,64}", f[0]):
            blobs[w] = f[0]
    return blobs


def derive_entry_blob(argv, blobs):
    """The blob id of the first argv word `blobs` holds, or `-`."""
    for w in derive_candidate_words(argv):
        if w in blobs:
            return blobs[w]
    return "-"


def derive_worktree_blob(argv):
    """The working tree's blob id of the first argv word naming a tracked file, or `-`."""
    words = derive_candidate_words(argv)
    tracked = read_blob_types(words, ":")
    for w in words:
        if w in tracked:
            got = run_git(["hash-object", "--", w])
            return got.strip() if got and got.strip() else "-"
    return "-"


def write_replaced(path, data):
    """`data` (bytes) into `path` through a sibling temp name and os.replace."""
    tmp = ""
    try:
        fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=path.name + ".", suffix=".tmp")
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.replace(tmp, str(path))
    except OSError:
        if tmp:
            try:
                os.remove(tmp)
            except OSError:
                pass
        raise


def read_leg_row(run, index):
    """(status, rc, output copy path) of leg `index` in run record `run`, its retry's where it was
    retried, or None when no row reads."""
    for sfx in (".retry", ""):
        leg = run / (index + sfx + ".leg")
        if not leg.is_file():
            continue
        f = leg.read_text(encoding="utf-8", errors="surrogateescape").split("\n", 1)[0].rstrip("\r").split("\t")
        if len(f) < 3 or f[1] not in STATUSES or not INT_RE.match(f[2]):
            return None
        return f[1], f[2], run / (index + sfx + ".out")
    return None


def write_entries(common, sha, run, root, legs_file):
    """The `write` verb: one entry per leg line of `legs_file`. -> the count written."""
    store = pathlib.Path(common) / STORE
    if not pathlib.Path(common).is_dir():
        raise StoreError("the common dir %s is not a directory" % common)
    rows = []
    try:
        text = pathlib.Path(legs_file).read_text(encoding="utf-8", errors="surrogateescape")
    except OSError as e:
        raise StoreError("the legs file could not be read: %s" % e)
    for line in text.split("\n"):
        f = line.rstrip("\r").split("\t", 2)
        if len(f) == 3 and f[0].isdigit() and f[1]:
            rows.append(f)
    words = sorted({w for _i, _h, av in rows for w in derive_candidate_words(av)})
    blobs = read_blob_types(words, "HEAD:")
    shadir = store / sha[:2] / sha
    run, now, n = pathlib.Path(run), int(time.time()), 0
    try:
        # THE PRUNE FIRST: a store this write creates has nothing to age, so its first write leaves
        # no stamp, and the next write past a day's gap walks it.
        remove_aged(store, now)
        for index, row_hash, argv in rows:
            got = read_leg_row(run, index)
            if got is None:
                continue
            status, rc, out = got
            digest = derive_output_digest(out)
            if digest is None:
                continue
            key = derive_entry_key(row_hash, derive_entry_blob(argv, blobs))
            shadir.mkdir(parents=True, exist_ok=True)
            if status == "fail":
                write_replaced(shadir / (key + ".out"), out.read_bytes())
            else:
                try:
                    (shadir / (key + ".out")).unlink()
                except FileNotFoundError:
                    pass
            values = (status, rc, run.name, root, str(now), index, digest)
            body = "".join("%s\t%s\n" % kv for kv in zip(FIELDS, values))
            write_replaced(shadir / key, body.encode("utf-8", "surrogateescape"))
            n += 1
    except OSError as e:
        raise StoreError("the attribution cache under %s was not written: %s" % (store, e))
    return n


def remove_aged(store, now):
    """Remove each `<sha>` directory older than 30 days, at most once a day by the `pruned` stamp."""
    stamp = store / PRUNED_STAMP
    try:
        if now - stamp.stat().st_mtime < PRUNE_EVERY:
            return
    except FileNotFoundError:
        pass
    if not store.is_dir():
        return
    cut = now - AGE_SECONDS
    for shard in store.iterdir():
        if len(shard.name) != 2 or not shard.is_dir():
            continue
        for d in shard.iterdir():
            if SHA_RE.match(d.name) and d.is_dir() and d.stat().st_mtime < cut:
                remove_tree(d)
    write_replaced(stamp, b"")


def parse_entry(text):
    """{field: value} of an entry's text, or None when it is malformed."""
    got = {}
    for line in text.split("\n"):
        if not line:
            continue
        k, tab, v = line.partition("\t")
        if not tab or k in got or not v:
            return None
        got[k] = v
    if any(k not in got for k in FIELDS) or got["status"] not in STATUSES:
        return None
    if not INT_RE.match(got["rc"]) or not INT_RE.match(got["when"]):
        return None
    return got


def derive_output_digest(path):
    """The sha256 hex of the file at `path`, or None when it is missing; any other I/O failure is StoreError."""
    try:
        return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()
    except (FileNotFoundError, NotADirectoryError, IsADirectoryError):
        return None
    except OSError as e:
        raise StoreError("the output copy %s could not be read: %s" % (path, e))


def resolve_run_record(common, run):
    """The directory of run record `run` in git's layout, the common dir's own `gate-run/<run>` first,
    then each linked worktree's in sorted order, the first holding a `header`; None where none does."""
    base = pathlib.Path(common)
    found = [base / RUN_DIR / run]
    try:
        found += [d / RUN_DIR / run for d in sorted((base / "worktrees").iterdir()) if d.is_dir()]
    except (FileNotFoundError, NotADirectoryError):
        pass
    for d in found:
        if (d / "header").is_file():
            return d
    return None


def check_entry_bound(common, sha, entry, key):
    """None when the run record `entry` names still vouches for it, else the reason, never printed: the
    run id's shape, the record found by `resolve_run_record`, its header's head, clean tree and root, its
    leg row's status and rc, and the digest of its output copy and of a failed entry's cached `.out`."""
    if not RUN_ID_RE.match(entry["run"]) or not INDEX_RE.match(entry["index"]):
        return "the run id or the index is malformed"
    record = resolve_run_record(common, entry["run"])
    if record is None:
        return "no run record %s holds a header" % entry["run"]
    head = {}
    for line in (record / "header").read_text(encoding="utf-8", errors="surrogateescape").split("\n"):
        k, tab, v = line.rstrip("\r").partition("\t")
        if tab and k not in head:
            head[k] = v
    if head.get("head") != sha or head.get("tree_clean") != "yes" or head.get("worktree") != entry["root"]:
        return "the run record's header names another sha, a dirty tree or another root"
    row = read_leg_row(record, entry["index"])
    if row is None or row[0] != entry["status"] or row[1] != entry["rc"]:
        return "the run record's leg row is not the entry's status and rc"
    if derive_output_digest(row[2]) != entry["digest"]:
        return "the run record's output copy is not the entry's digest"
    cached = pathlib.Path(common) / STORE / sha[:2] / sha / (key + ".out")
    if entry["status"] == "fail" and derive_output_digest(cached) != entry["digest"]:
        return "the cached output is not the entry's digest"
    return None


def read_entry(common, sha, key):
    """The `read` verb's lines for one entry, or None on a miss, a malformed entry or one the binding refuses."""
    entry = pathlib.Path(common) / STORE / sha[:2] / sha / key
    try:
        text = entry.read_text(encoding="utf-8", errors="surrogateescape")
    except (FileNotFoundError, NotADirectoryError, IsADirectoryError):
        return None
    except OSError as e:
        raise StoreError("the entry %s could not be read: %s" % (entry, e))
    got = parse_entry(text)
    if got is None:
        return None
    try:
        if check_entry_bound(common, sha, got, key) is not None:
            return None
    except OSError as e:
        raise StoreError("the run record of the entry %s could not be read: %s" % (entry, e))
    lines = ["%s\t%s" % (k, got[k]) for k in FIELDS]
    if got["status"] == "fail":
        out = entry.parent / (key + ".out")
        lines.append("out\t%s" % pathlib.Path(os.path.abspath(str(out))).as_posix())
    return lines


def main(argv):
    ap = argparse.ArgumentParser(prog="attr_cache.py", description="the attributed bar's per-sha leg verdicts")
    sub = ap.add_subparsers(dest="verb", required=True)
    w = sub.add_parser("write")
    r = sub.add_parser("read")
    for p in (w, r):
        p.add_argument("--common", required=True)
        p.add_argument("--sha", required=True)
    for flag in ("--run", "--root", "--legs"):
        w.add_argument(flag, required=True)
    r.add_argument("--key")
    r.add_argument("--row")
    r.add_argument("--argv")
    a = ap.parse_args(argv)
    if not SHA_RE.match(a.sha):
        print("attr-cache: --sha %r is not 40 lowercase hex" % a.sha, file=sys.stderr)
        return 2
    try:
        if a.verb == "write":
            write_entries(a.common, a.sha, a.run, a.root, a.legs)
            return 0
        if (a.key is None) == (a.row is None) or (a.row is None) != (a.argv is None):
            print("attr-cache: read takes --key, or --row with --argv", file=sys.stderr)
            return 2
        key = a.key if a.key is not None else derive_entry_key(a.row, derive_worktree_blob(a.argv))
        if not KEY_RE.match(key):
            return 1
        lines = read_entry(a.common, a.sha, key)
    except StoreError as e:
        print("attr-cache: %s" % e, file=sys.stderr)
        return 2
    if lines is None:
        return 1
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("utf-8", "surrogateescape"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

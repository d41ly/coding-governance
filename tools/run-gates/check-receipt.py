#!/usr/bin/env python3
"""check-receipt.py — the files the deployer installed here, against the hashes its receipt records.

WHAT THIS CHECKS. `.governance/install.json` lists every file a deployment wrote into this tree,
each with the sha256 of the bytes that landed. This reads that list and reds when an engine row's
file is missing, or is present and no longer hashes to its recorded value. That is the INTEGRITY
half of the deployer's own `check` verb, and the half is the whole point: `check` needs a gov
checkout beside this tree and is invoked automatically by nothing, so an adopter's own merge bar has
had no way at all to learn that an installed file drifted.

WHAT IT DOES NOT CHECK, said out loud because a structural check reads as a semantic one to
everyone who did not write it.

  - No DESCRIPTOR half and no PROVENANCE half. A row's `source`, `commit` and `gov_oid` resolve only
    against a gov checkout, which is exactly the thing an adopter does not have.
  - No `seed` row. That role's contract is that this tree OWNS the file after one copy, so hashing
    one would red every target that did what the role exists to permit.
  - No `merged`, `attributes` or `forked` row. A merged row's `sha256` covers the whole merged file
    while its real contract is only the marked block, which needs the extractor and the marker table.
  - No `.governance/install.sums`. The sidecar is written from EVERY row carrying `sha256`, seed rows
    included, so verifying it reds the population the bullet above deliberately exempts.
  - No VERDICT on the `evidence` state, though it is now READ. Rows carrying `unattributed` are
    counted and printed as a NOTE, and that count never moves the exit status: the remedy the note
    prints only began working in this same release, so redding on it here would hand an adopter a
    failure they have had no release in which to clear. The follow-up that turns the note into a
    leg failure is the release AFTER adopters have had one. Until then this arm only reports, and
    the integrity arm above is the only one that decides.
  - And it does not know whether a recorded hash is RIGHT, only whether the bytes still match it.
    A row whose raw bytes miss its `sha256` is graded once more, through the TARGET'S OWN clean
    filter: when `git hash-object` over the working file yields the row's `oid` and the raw bytes'
    blob does not, the only difference is one the target's filters remove, so the row counts as
    `eol-only` and clean — the rule `govkit check` applies. What still reds: a row with no `oid`
    (a receipt below schema 3), a real content edit, a CRLF copy no filter normalizes, a tampered
    `sha256` over bytes that ARE the blob, a tree with no `.git`, and any row when git refuses. A
    receipt written on a CRLF box and graded on an LF clone reds too, because there the raw bytes are
    the blob; that is what the receipt records, and the summary line names its schema for it.

WHERE THE INSTALL CAME FROM is graded beside the files (DEPL-dShippedRelease-25). From schema 5 on, a receipt names the
release, the kind of source and the address it came from, and `receipt_fields.py` beside this file says why the three
cannot all be true: a release-tag receipt that names no release, an address that is a path on somebody's disk or holds
a password, a token or a user name, where an ssh address keeps its user. Any of them is a `FAIL` and exit 1. Below
schema 5 the receipt says nothing of it, and one line says that nothing was graded. Whether the release exists, and
whether the address answers, is not asked.

THE ORDERS are graded too (DEPL-dShippedRelease-20): what the deployer left for this tree's owner to do, the receipt's
`orders` rows and each `.md` under `.governance/outbox/`. `open` has its file here, `discharged` reads `state = "applied"`,
`absent` has no file on this tree, as in a clone of an outbox nobody tracks, and `unrecorded` is a file no row names. One line
counts them and one names each that is open or unrecorded. No count moves the exit status: an owner may have read an order and
declined it. A row with no `path` is a `FAIL`. Whether an order was carried out is not asked.

NO RECEIPT IS A SKIP, AND IT SAYS SO. A tree that never adopted anything has nothing to verify, and
a skip that looks like a pass is indistinguishable from coverage. gov's own tree holds no receipt, or
a SOURCE-mode one whose unhashed rows are the same named skip (`derive_source_rows`), so that is the
path this takes on gov's bar, and the fixture arms below are what give the leg a verdict here rather
than a permanent silence.
"""
import contextlib
import hashlib
import io
import json
import os
import pathlib
import shutil
import stat
import subprocess
import sys
import tempfile

import receipt_fields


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


RECEIPT, OUTBOX = ".governance/install.json", ".governance/outbox"
# The environment `check_git_arms` sets for its whole body and restores exactly after it.
WINDOW_KEYS = ("HOME", "XDG_CONFIG_HOME", "GIT_CONFIG_GLOBAL", "GIT_ATTR_NOSYSTEM",
               "GIT_CONFIG_NOSYSTEM", "GIT_DEFAULT_HASH")


def read_receipt(tree):
    """The parsed receipt, or None when this tree holds none.

    Only ABSENCE returns None. A receipt that is present and does not parse raises, because the
    caller reds on it: folding a corrupt receipt into the absent case would announce a SKIP over a
    target whose record of itself is unreadable, which is the one tree that most needs a verdict.
    """
    path = tree / RECEIPT
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def check_engine_rows(tree, rows):
    """The findings over the rows this reader owns, and the count of rows it actually graded.

    A row with NO `role` key is an engine row. That is the receipt writer's own default and the
    existing integrity reader's; taking an absent key to mean some other role would silently drop
    the entire population of any receipt that omits it, and report the result as clean.

    The count comes back so the caller can assert its own liveness. A loop that graded nothing and a
    tree that is genuinely intact produce the same empty finding list, and only this number tells
    them apart. The third value is the eol-only count: rows whose raw bytes missed and whose bytes
    through the target's clean filter are the row's `oid` (the module docstring states the rule).
    Every such candidate goes to ONE `hash-object --stdin-paths` spawn after the loop, because a
    git spawn costs ~0.75 s on a Windows node and a per-row spawn over 65 rows is most of a minute.
    """
    findings, graded = [], 0
    candidates = []  # (path, raw bytes, the receipt's sha256, the row's oid)
    for row in rows:
        if (row.get("role") or "engine") != "engine":
            continue
        path = row.get("path")
        if not path:
            findings.append("MALFORMED  an engine row carries no `path`")
            continue
        graded += 1
        found = tree / path
        if not found.is_file():
            findings.append(f"MISSING   {path} — in the receipt and not on disk")
            continue
        want = row.get("sha256")
        if not want:
            continue
        data = found.read_bytes()
        if hashlib.sha256(data).hexdigest() != want:
            candidates.append((path, data, want, row.get("oid")))

    clean, why = {}, None
    asked = [c[0] for c in candidates if c[3] and "\n" not in c[0] and "\r" not in c[0]]
    if asked:
        clean, why = resolve_clean_oids(tree, asked)
    if why:
        findings.append(f"GIT       {why} — {len(asked)} mismatched row(s) graded on raw bytes alone")
    eol_only = 0
    for path, data, want, oid in candidates:
        # `derive_blob_oid(data) != oid` IS THE TAMPER GUARD: where the filter changes nothing the
        # raw bytes ARE the blob, so a clean oid that matches means the receipt's sha256 is wrong.
        if oid and clean.get(path) == oid and derive_blob_oid(data) != oid:
            eol_only += 1
            continue
        got = hashlib.sha256(data).hexdigest()
        note = " (a path carrying a line break cannot be normalized)" if oid and path not in asked else ""
        findings.append(f"DRIFTED   {path} — receipt {want[:12]}, disk {got[:12]}{note}")
    return findings, graded, eol_only


def derive_blob_oid(data):
    """Git's SHA-1 object name for these bytes, as `git hash-object --stdin --no-filters` prints it.

    Computed, not spawned: the header is `blob <length>` and a NUL, the same rule `govkit`'s
    `blob_oid` uses. A SHA-256 repository therefore keeps the raw-bytes reading (spec §3).
    """
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def resolve_clean_oids(tree, paths):
    """`({path: oid}, None)` for each path through the tree's own clean filter, or `({}, why)`.

    ONE spawn for the whole list: `--stdin-paths` applies each path's own attributes and filters and
    prints one oid per input line, in order. No `-w`, so it writes no object. Bytes on stdin, never
    text mode: Windows text mode would turn each newline into CRLF and every path would gain a CR.

    A tree with no `.git` is refused BEFORE spawning. Outside a repository `hash-object` does not
    fail — it hashes through the HOST's global and system config, which is not the target's filter,
    and on a `core.autocrlf=true` host it would call any CRLF copy clean.
    """
    if not (tree / ".git").exists():
        return {}, f"hash-object --stdin-paths not consulted: {tree.as_posix()} holds no .git, so there is no target clean filter"
    try:
        out = subprocess.run(["git", "-C", str(tree), "hash-object", "--stdin-paths"],
                             input="".join(p + "\n" for p in paths).encode("utf-8"), capture_output=True)
    except OSError as exc:
        return {}, f"hash-object --stdin-paths could not start git: {exc}"
    oids = out.stdout.decode("utf-8", "replace").split()
    if out.returncode != 0 or len(oids) != len(paths):
        err = out.stderr.decode("utf-8", "replace").strip().splitlines()
        return {}, f"hash-object --stdin-paths refused (exit {out.returncode}): {err[-1] if err else 'no message'}"
    return dict(zip(paths, oids)), None


def derive_source_rows(receipt):
    """`(the rows this reader grades, the unhashed rows it skips)` (TOOL-dSafePassage-8 S6).

    A SOURCE-mode receipt is gov's own: its rows record gov's planned destinations with no hash,
    because gov's files are their own sources, graded by gov's own gates. Those rows are a named
    skip, as no receipt is. A source row that DOES carry a `sha256` is graded as any row is, so the
    mode silences no hash it records. Every other receipt is graded whole."""
    rows = receipt.get("files") or []
    if receipt.get("mode") != "source":
        return rows, []
    return [r for r in rows if r.get("sha256")], [r for r in rows if not r.get("sha256")]


def print_source(receipt) -> bool:
    """One line on where the install came from; true when the receipt contradicts itself. The address is never
    printed: a receipt this reds over may hold a password in it."""
    if not receipt_fields.test_receipt_fields(receipt):
        print(f"receipt source: not graded, a schema {receipt.get('schema')} receipt does not say where its install "
              f"came from")
        return False
    why = receipt_fields.check_release_field(receipt)
    if why:
        print(f"FAIL  {why}")
        return True
    release, remote, came_from = receipt_fields.read_receipt_release(receipt)
    print(f"receipt source: {came_from} · release {release or 'none'} · its address {'recorded' if remote else 'not recorded'}")
    return False


def render_label(text):
    """`text` on one line, a `?` for each character that does not print: an order's id and a file name in the outbox may hold any."""
    return "".join(ch if ch.isprintable() else "?" for ch in str(text))[:300]


def check_orders(tree, receipt) -> bool:
    """The state of each order this tree holds, printed as the module docstring says; true where a row carries no `path`, which no
    state can be given to. A row's command is never printed, and nothing is run."""
    rows, box = receipt.get("orders") or [], tree / OUTBOX
    counts, lines, bad, claimed = dict.fromkeys(("open", "discharged", "absent", "unrecorded"), 0), [], [], set()
    for n, row in enumerate(rows if isinstance(rows, list) else [rows], 1):
        held = row if isinstance(row, dict) else {}
        path, who = held.get("path"), render_label(f"{held.get('kind') or 'no kind'} {held.get('id') or 'no id'}")
        if not isinstance(path, str) or not path:
            bad.append(f"MALFORMED  row {n} of the receipt's `orders` carries no `path` · {who}")
            continue
        rel, found = pathlib.PurePosixPath(path), tree / path
        claimed.add(rel.as_posix())
        here = ".." not in rel.parts and tree in found.parents and found.is_file()   # a path that leaves the tree is not on it
        state = "discharged" if held.get("state") == "applied" else "open" if here else "absent"
        counts[state] += 1
        if state == "open":
            lines.append(f"order open: {render_label(path)} · {who}")
    for found in sorted(box.rglob("*.md")):
        rel = found.relative_to(tree).as_posix()
        if found.is_file() and rel not in claimed:
            counts["unrecorded"] += 1
            lines.append(f"order unrecorded: {render_label(rel)}")
    said = " · ".join(f"{n} {state}" for state, n in counts.items())
    if not box.is_dir():
        said = "no outbox" + (f" · {said}" if any(counts.values()) else "")
    elif not rows and not counts["unrecorded"]:
        said = "none"
    print("\n".join([f"orders: {said}", *lines, *bad, *([f"FAIL  {len(bad)} row(s) of the receipt's `orders` carry no `path`"] if bad else [])]))
    return bool(bad)


def print_unattributed(rows):
    """A NOTE naming how many rows `govkit update` will never grade, or silence when there are none.

    Keyed on the exact value and NEVER on the key being absent. Absence is the synthesized-row
    state and is a different reading rather than a synonym, so widening this to field-absence would
    report a number the operator's own `update` run disagrees with — and that run's withheld
    re-stamp is the thing this note exists to predict. For the same reason the count is over EVERY
    row rather than over the engine rows this file grades.

    Silent on zero, deliberately, and that silence is not a skipped arm: the loop ran and found
    nothing. A line printed on every run carries no information and trains a reader straight past
    the one run where it says something.
    """
    count = sum(1 for row in rows if row.get("evidence") == "unattributed")
    if not count:
        return
    print(f'check-receipt: NOTE - {count} row(s) carry evidence "unattributed"; '
          "govkit update will not re-stamp")
    print("check-receipt: NOTE - clear them with: "
          "govkit adopt --re-adopt --pin <path>=<rev> --write")


def write_fixture(base, name, rows, body=b"engine bytes\n", drop_file=False):
    """One fixture tree under `base`, with its receipt rows written and its engine file placed.

    The hash in a row spelled `None` is filled in from the bytes actually written, so a clean arm
    cannot pass by comparing a constant against itself.
    """
    tree = base / name
    (tree / ".governance").mkdir(parents=True)
    for row in rows:
        if not row.get("path"):
            continue
        if not drop_file:
            (tree / row["path"]).write_bytes(body)
        if row.get("sha256", "") is None:
            row["sha256"] = hashlib.sha256(body).hexdigest()
    (tree / RECEIPT).write_text(json.dumps({"schema": 3, "files": rows}), encoding="utf-8")
    return tree


def check_fixtures():
    """The built-in arms, over receipts written into a temporary directory and, for the eol-only
    rule, over real git repositories (`check_git_arms`). The `fixtures:` line prints the total.

    They run on EVERY invocation and not only under the selftest flag. In a tree that holds no
    receipt the only other behaviour of this file is an announced skip, and a leg whose sole live
    behaviour is "nothing to do here" is the could-not-fail shape — gov's own tree is permanently in
    exactly that state, so without these arms the leg would grade nothing on the bar that ships it.
    """
    results = []
    with tempfile.TemporaryDirectory() as td:
        base = pathlib.Path(td)

        tree = write_fixture(base, "clean", [{"path": "a.txt", "role": "engine", "sha256": None}])
        findings, graded, _ = check_engine_rows(tree, json.loads((tree / RECEIPT).read_text(encoding="utf-8"))["files"])
        results.append(("an intact engine row grades clean", not findings and graded == 1))

        tree = write_fixture(base, "drifted", [{"path": "a.txt", "sha256": None}])
        rows = json.loads((tree / RECEIPT).read_text(encoding="utf-8"))["files"]
        rows[0]["sha256"] = "0" + rows[0]["sha256"][1:]
        findings, graded, _ = check_engine_rows(tree, rows)
        results.append(("a drifted sha256 is reported, on a row with no role key",
                        graded == 1 and len(findings) == 1 and findings[0].startswith("DRIFTED")
                        and "a.txt" in findings[0]))

        tree = write_fixture(base, "absent", [{"path": "a.txt", "role": "engine",
                                               "sha256": "0" * 64}], drop_file=True)
        findings, graded, _ = check_engine_rows(tree, json.loads((tree / RECEIPT).read_text(encoding="utf-8"))["files"])
        results.append(("a missing file is reported as missing and not as drift",
                        graded == 1 and len(findings) == 1 and findings[0].startswith("MISSING")))

        tree = write_fixture(base, "norows", [{"path": "a.txt", "role": "seed", "sha256": "0" * 64},
                                              {"path": "b.txt", "role": "merged"}])
        findings, graded, _ = check_engine_rows(tree, json.loads((tree / RECEIPT).read_text(encoding="utf-8"))["files"])
        results.append(("a receipt of seed and merged rows alone grades nothing",
                        not findings and graded == 0))

        tree = write_fixture(base, "ungraded", [{"path": "a.txt", "evidence": "unattributed"},
                                                {"path": "b.txt", "evidence": "unattributed"},
                                                {"path": "c.txt", "evidence": "apply"},
                                                {"path": "d.txt"}])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            print_unattributed(json.loads((tree / RECEIPT).read_text(encoding="utf-8"))["files"])
        out = buf.getvalue()
        results.append(("two `unattributed` rows count 2, with `apply` and an ABSENT field ignored",
                        "NOTE" in out and "2 row(s)" in out and "--pin" in out
                        and "--re-adopt --write" not in out))

        tree = write_fixture(base, "attributed", [{"path": "a.txt", "evidence": "apply"},
                                                  {"path": "b.txt"}])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            print_unattributed(json.loads((tree / RECEIPT).read_text(encoding="utf-8"))["files"])
        results.append(("no `unattributed` row prints nothing at all", buf.getvalue() == ""))

        # TOOL-dSafePassage-8 S6: a source-mode receipt's unhashed row is skipped even with its file
        # absent, and the same row carrying a `sha256` is graded and reds as missing.
        src_row = {"path": "a.txt", "kit": "k", "role": "engine", "source": "a.txt"}
        tree = write_fixture(base, "source", [dict(src_row)], drop_file=True)
        graded_rows, unhashed = derive_source_rows({"mode": "source", "files": [dict(src_row)]})
        findings, graded, _ = check_engine_rows(tree, graded_rows)
        results.append(("a source-mode receipt's unhashed row is skipped, its file absent",
                        len(unhashed) == 1 and not findings and graded == 0))
        graded_rows, unhashed = derive_source_rows({"mode": "source",
                                                    "files": [dict(src_row, sha256="0" * 64)]})
        findings, graded, _ = check_engine_rows(tree, graded_rows)
        results.append(("a source-mode row carrying a sha256 is graded: its absent file is MISSING",
                        not unhashed and graded == 1 and len(findings) == 1
                        and findings[0].startswith("MISSING") and "a.txt" in findings[0]))

        # The no-`.git` guard of `resolve_clean_oids`: CRLF bytes under a receipt naming the LF
        # bytes. Spawns nothing, so without the guard git would grade it through the HOST's filter.
        lf = b"line one\nline two\n"
        tree = write_fixture(base, "nogit", [{"path": "a.txt", "sha256": hashlib.sha256(lf).hexdigest(),
                                              "oid": derive_blob_oid(lf)}], body=lf.replace(b"\n", b"\r\n"))
        findings, graded, eol_only = check_engine_rows(tree, json.loads((tree / RECEIPT).read_text(encoding="utf-8"))["files"])
        results.append(("a tree with no .git consults no clean filter: one DRIFTED and one GIT finding",
                        graded == 1 and eol_only == 0
                        and sum(f.startswith("DRIFTED") for f in findings) == 1
                        and sum(f.startswith("GIT       hash-object --stdin-paths not consulted")
                                for f in findings) == 1))

        results.extend(check_order_arms(base))

    results.extend(check_source_arms())
    results.extend(check_git_arms())
    for label, ok in results:
        print(f"ARM {'ok  ' if ok else 'FAIL'}  {label}")
    bad = [label for label, ok in results if not ok]
    print(f"fixtures: {len(results) - len(bad)}/{len(results)} arm(s) ok")
    return len(bad)


def check_order_arms(base):
    """The arms over the orders (DEPL-dShippedRelease-20 S4), each a tree of its own graded whole by `check_tree`: every line that
    speaks of an order, and the exit status."""
    results = []

    def read_said(name, want, exit_wanted=0, orders=None, files=(), box=True, rows=None, mode=None):
        """One tree with `orders` in its receipt and `files` in its outbox, whose lines have to be `want`."""
        tree = write_fixture(base, name, [{"path": "a.txt", "sha256": None}] if rows is None else rows)
        receipt = json.loads((tree / RECEIPT).read_text(encoding="utf-8"))
        (tree / RECEIPT).write_text(json.dumps({**receipt, **({"mode": mode} if mode else {}), **({} if orders is None else {"orders": orders})}),
                                    encoding="utf-8")
        if box:
            (tree / OUTBOX).mkdir()
        for f in files:
            (tree / OUTBOX / f).write_bytes(b"an order\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            got = check_tree(tree)
        said = [ln for ln in buf.getvalue().splitlines() if "order" in ln]
        ok = (got, said) == (exit_wanted, want)
        results.append((f"orders: {name}" + ("" if ok else f" — got exit {got} and {said}"), ok))

    def build_row(name, **more):
        """A receipt's row for the order file `name`, `more` over it."""
        return {"kind": "hole", "id": name, "path": f"{OUTBOX}/{name}.md", **more}
    counted = "orders: 1 open · 1 discharged · 1 absent · 2 unrecorded"
    lines = [counted, f"order open: {OUTBOX}/a.md · hole a", f"order unrecorded: {OUTBOX}/update-rollback-b.md",
             f"order unrecorded: {OUTBOX}/update-rollback-c.md"]
    mixed, files = [build_row("a"), build_row("gone"), build_row("done", state="applied")], ("a.md", "done.md", "update-rollback-b.md", "update-rollback-c.md")
    lost = ["orders: 1 open · 0 discharged · 0 absent · 0 unrecorded", lines[1],
            "MALFORMED  row 2 of the receipt's `orders` carries no `path` · hole lost", "FAIL  1 row(s) of the receipt's `orders` carry no `path`"]
    read_said("each state once, and two files no row names", lines, orders=mixed, files=files)
    read_said("a source receipt says them too", lines, orders=mixed, files=files, rows=[{"path": "a.txt"}], mode="source")
    read_said("and a receipt with no engine row", lines, 1, orders=mixed, files=files, rows=[])
    read_said("no outbox", ["orders: no outbox"], box=False)
    read_said("a clone, whose outbox is not tracked", ["orders: no outbox · 0 open · 0 discharged · 1 absent · 0 unrecorded"],
              orders=[build_row("a")], box=False)
    read_said("an outbox with nothing in it", ["orders: none"], orders=[])
    read_said("no row, and a file of the update's own", ["orders: 0 open · 0 discharged · 0 absent · 1 unrecorded", f"order unrecorded: {OUTBOX}/b.md"],
              files=("b.md",))
    read_said("a row with no path is no open one", lost, 1, orders=[build_row("a"), {"kind": "hole", "id": "lost"}], files=("a.md",))
    read_said("orders that are no list", ["orders: 0 open · 0 discharged · 0 absent · 0 unrecorded",
                                          "MALFORMED  row 1 of the receipt's `orders` carries no `path` · no kind no id", lost[3]], 1, orders="a")
    read_said("a path that leaves the tree is not on it", ["orders: 0 open · 0 discharged · 2 absent · 0 unrecorded"],
              orders=[build_row("a", path="../each state once, and two files no row names/a.txt"), build_row("b", path=str(pathlib.Path(__file__).resolve()))])
    read_said("an id and a file name are one line each, and no command is printed", [
        "orders: 1 open · 0 discharged · 0 absent · 1 unrecorded", f"order open: {OUTBOX}/a.md · hole a?FAIL  red?[2J",
        f"order unrecorded: {OUTBOX}/b?.md"],
        orders=[build_row("a", id="a\nFAIL  red\x1b[2J", argv=["order", "a secret"], command="an order")], files=("a.md", "b\u202e.md"))
    return results


def check_source_arms():
    """The arms over the fields a schema-5 receipt says its source in, each the whole line it prints. One address stands for
    each line: the shapes a credential takes are one table in gov's own deployer suite, which no installed copy can read,
    and that suite reads every row of it through `receipt_fields.check_release_field`, the reader these arms call."""
    https, tag = "https://example.invalid/g", "gov/v2026-01-02.1"
    secret = "s3cr" + "etpw"  # in parts, so no scanner reads this file as holding one
    results = []

    def read_said(receipt):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            red = print_source(receipt)
        return red, buf.getvalue().strip()

    path = "FAIL  source_remote is no https, ssh or scp address, so it may be a path on somebody's disk"
    user = "FAIL  source_remote holds a user name, a token or a password ahead of a host"
    recorded = "receipt source: any-commit · release none · its address recorded"
    for what, schema, release, remote, came_from, want in (
            ("a release-tag receipt that names its release", 5, tag, https, "release-tag",
             f"receipt source: release-tag · release {tag} · its address recorded"),
            ("a release-tag receipt with no release", 5, None, https, "release-tag",
             "FAIL  install_from is release-tag, and the receipt names no release"),
            ("an any-commit receipt that names a release", 5, tag, None, "any-commit",
             f"FAIL  install_from is any-commit, and the receipt names the release {tag!r}"),
            ("a receipt with no install_from", 5, None, None, None,
             "FAIL  install_from is None, which is none of release-tag, any-commit, source"),
            ("an address that is a path", 5, None, "/srv/gov.git", "any-commit", path),
            ("an address on a Windows drive", 5, None, "C:/gov", "any-commit", path),
            ("`.` on a receipt that is not the kits' own", 5, None, ".", "any-commit", path),
            ("an address with a password", 5, None, f"https://u:{secret}@example.invalid/g", "any-commit", user),
            ("an ssh address with its user", 5, None, "ssh://git@example.invalid/g", "any-commit", recorded),
            ("the scp form and a later schema", 6, None, "git@example.invalid:g.git", "any-commit", recorded),
            ("the kits' own receipt", 5, None, ".", "source", "receipt source: source · release none · its address recorded"),
            ("a schema-3 receipt", 3, None, None, None,
             "receipt source: not graded, a schema 3 receipt does not say where its install came from")):
        fields = {"release": release, "source_remote": remote, "install_from": came_from}
        got = read_said({"schema": schema, **(fields if schema >= 5 else {})})
        results.append((f"{what} prints its one line" + ("" if got == (want.startswith("FAIL"), want) else f" — got {got}"),
                        got == (want.startswith("FAIL"), want)))
    got = receipt_fields.read_receipt_release({"schema": 5, "release": tag, "source_remote": https, "install_from": "release-tag"})
    results.append(("the one reader answers the three of a schema-5 receipt", got == (tag, https, "release-tag")))
    got = receipt_fields.read_receipt_release({"schema": 3, "release": tag})
    results.append(("the one reader answers any-commit below schema 5, whatever the receipt holds", got == (None, None, "any-commit")))
    return results


def run_fixture_git(repo, *args):
    """One git call inside a fixture repository; a refusal raises, carrying git's own message."""
    out = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if out.returncode != 0:
        raise RuntimeError(f"git {args[0]} refused: {out.stderr.decode('utf-8', 'replace').strip()}")


def seed_hostile_env(base):
    """`HOME`, `XDG_CONFIG_HOME` and `GIT_CONFIG_GLOBAL`, pointed at hostile files under `base`.

    Both homes' `git/attributes` say `* text=auto eol=lf` and the global config sets
    `init.defaultObjectFormat = sha256`: the two host states that turn arms (c) and (a) red where a
    pin is missing. The fixtures always run under this, so a pin that regresses reds on every host,
    not only on the rare one carrying the state (C14, a fixture inheriting ambient machine state).
    """
    home, xdg = base / "hostile-home", base / "hostile-xdg"
    for attrs in (home / ".config" / "git", xdg / "git"):
        attrs.mkdir(parents=True)
        (attrs / "attributes").write_bytes(b"* text=auto eol=lf\n")
    (home / "gitconfig").write_bytes(b"[init]\n\tdefaultObjectFormat = sha256\n")
    return {"HOME": str(home), "XDG_CONFIG_HOME": str(xdg), "GIT_CONFIG_GLOBAL": str(home / "gitconfig")}


def check_git_arms():
    """Four arms over real repositories, for the eol-only rule in the module docstring, and one
    liveness arm proving the hostile state they run under is real.

    Each fixture's settings are written into ITS OWN `.git/config`, never passed as `-c`: the graded
    `hash-object` spawn reads the repository's config like any git call, and local config beats a
    host's global and system values, which on a Windows node commonly set `core.autocrlf=true`.
    `safecrlf`, `gpgsign` and `hooksPath` are pinned for the same reason — a host default there
    would fail the setup rather than decide the arm. Each arm asserts it graded exactly one row, so
    an arm whose git call failed cannot pass by grading nothing, and a host where git cannot start
    fails all four with the cause named.

    WHAT IS PINNED (TOOL-aLevelledCopy-9). Config is not the only ambient input: gitattributes and
    the object format come from the host too. Each fixture's `core.attributesFile` names a file that
    does not exist, which replaces a host's global attributes file and the XDG default; and the
    whole body runs in an `os.environ` window setting `GIT_ATTR_NOSYSTEM=1`, `GIT_CONFIG_NOSYSTEM=1`
    and `GIT_DEFAULT_HASH=sha1`, restored in a `finally` so `main`'s grade of a real tree never sees
    it. A window and not an `env=` argument, because the graded spawn is `resolve_clean_oids`,
    production code that takes none. The same window points `HOME`, `XDG_CONFIG_HOME` and
    `GIT_CONFIG_GLOBAL` at `seed_hostile_env`'s files, so every run is a run on a hostile host. The
    system-attributes pin is set and NOT observed red: no node here has a system gitattributes rule
    reaching `f.txt`.

    WHAT IS NOT PINNED: the git version, the filesystem's CRLF and exec-bit semantics, and inherited
    `GIT_DIR`-family variables, which the hook boundary handles.
    """
    labels = ("(a) a CRLF copy committed LF under a later eol=lf pin grades clean, eol-only 1",
              "(b) that CRLF copy with one real byte changed is DRIFTED",
              "(c) a hand-written CRLF copy under autocrlf=false and no pin is DRIFTED",
              "(d) LF bytes that ARE the blob under a wrong sha256 are DRIFTED (the tamper half)")
    live = "(live) an unpinned probe repository under the hostile state reads eol lf and sha256"
    lf = b"line one\nline two\n"
    base = pathlib.Path(tempfile.mkdtemp())
    saved = {k: os.environ.get(k) for k in WINDOW_KEYS}
    try:
        os.environ.update(seed_hostile_env(base) | {"GIT_ATTR_NOSYSTEM": "1", "GIT_CONFIG_NOSYSTEM": "1",
                                                    "GIT_DEFAULT_HASH": "sha1"})
        try:
            probe_env = {k: v for k, v in os.environ.items() if k != "GIT_DEFAULT_HASH"}
            subprocess.run(["git", "-C", str(base), "init", "-q", "probe"], capture_output=True, env=probe_env)
            eol = subprocess.run(["git", "-C", str(base / "probe"), "check-attr", "eol", "--", "f.txt"],
                                 capture_output=True).stdout.decode("utf-8", "replace").strip()
            fmt = subprocess.run(["git", "-C", str(base / "probe"), "rev-parse", "--show-object-format"],
                                 capture_output=True).stdout.decode("utf-8", "replace").strip()
        except OSError as exc:
            eol, fmt = f"git could not start: {exc}", ""
        if fmt not in ("sha1", "sha256"):
            print(f"SKIP  {live}: its object-format half, which this git cannot report ({fmt or 'no output'})")
        live_ok = eol.endswith("eol: lf") and fmt != "sha1"
        results = [(live if live_ok else f"{live} — got eol {eol!r}, object format {fmt!r}", live_ok)]

        try:
            for name, autocrlf in (("pinned", "true"), ("bare", "false")):
                run_fixture_git(base, "init", "-q", name)
                with open(base / name / ".git" / "config", "a", encoding="utf-8") as fh:
                    fh.write(f"[core]\n\tautocrlf = {autocrlf}\n\tsafecrlf = false\n\thooksPath = no-hooks\n"
                             f"\tattributesFile = {(base / name / '.git' / 'no-such-attributes').as_posix()}\n"
                             "[commit]\n\tgpgsign = false\n"
                             "[user]\n\tname = check-receipt\n\temail = check-receipt@invalid\n")
            pinned, bare = base / "pinned", base / "bare"
            (pinned / "f.txt").write_bytes(lf)
            run_fixture_git(pinned, "add", "f.txt")
            run_fixture_git(pinned, "commit", "-q", "-m", "engine file, committed LF")
            (pinned / "f.txt").unlink()
            run_fixture_git(pinned, "checkout", "--", "f.txt")
            crlf = (pinned / "f.txt").read_bytes()
            if b"\r\n" not in crlf:
                raise RuntimeError("the re-checkout under autocrlf=true wrote no CR byte, so arm (a) would stage nothing")
            (pinned / ".gitattributes").write_bytes(b"f.txt text eol=lf\n")
            run_fixture_git(pinned, "add", ".gitattributes")
            run_fixture_git(pinned, "commit", "-q", "-m", "the eol=lf pin, after the checkout")
            (bare / "f.txt").write_bytes(lf.replace(b"\n", b"\r\n"))
        except (OSError, RuntimeError) as exc:
            return results + [(f"{label} — git could not build the fixture: {exc}", False) for label in labels]

        def run_grade(repo, sha=None):
            rows = [{"path": "f.txt", "sha256": sha or hashlib.sha256(lf).hexdigest(), "oid": derive_blob_oid(lf)}]
            return check_engine_rows(repo, rows)

        def check_drifted(got):
            return got[1] == 1 and got[2] == 0 and len(got[0]) == 1 and got[0][0].startswith("DRIFTED")

        got = []
        got.append((run_grade(pinned), lambda g: g == ([], 1, 1)))
        (pinned / "f.txt").write_bytes(crlf.replace(b"one", b"One", 1))
        got.append((run_grade(pinned), check_drifted))
        got.append((run_grade(bare), check_drifted))
        (pinned / "f.txt").write_bytes(lf)
        got.append((run_grade(pinned, sha=hashlib.sha256(b"not these bytes").hexdigest()), check_drifted))
        return results + [(label if ok(g) else f"{label} — got {g}", ok(g)) for label, (g, ok) in zip(labels, got)]
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        # ponytail: a leaked directory in the OS temp dir beats a red leg from a held handle on Windows,
        # so the removal raises nothing; git's read-only objects are made writable and retried.
        remove_tree(base)


def main(argv):
    bad = check_fixtures()
    if "--selftest" in argv:
        return 1 if bad else 0

    rest = [a for a in argv if not a.startswith("-")]
    if rest:
        tree = pathlib.Path(rest[0]).resolve()
    else:
        # DERIVED from this file's own location, never spelled. A checker that names its install
        # prefix by literal lands a dead path in every tree that installed it anywhere else, and an
        # EMPTY derivation refuses rather than falling back to the working directory — grading the
        # wrong tree silently is worse than grading none.
        out = subprocess.run(["git", "-C", str(pathlib.Path(__file__).resolve().parent),
                              "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8")
        root = out.stdout.strip()
        if out.returncode != 0 or not root:
            print("FAIL  this file is not inside a git work tree, so the tree to grade cannot be "
                  "derived; pass one as the single positional argument")
            return 2
        tree = pathlib.Path(root)
    return 1 if check_tree(tree) or bad else 0


def check_tree(tree) -> int:
    """`tree` graded, every line of it printed: 1 where its receipt does not parse, holds nothing to grade, or has a finding, else 0."""
    try:
        receipt = read_receipt(tree)
    except (ValueError, UnicodeDecodeError) as exc:
        print(f"FAIL  the receipt at {(tree / RECEIPT).as_posix()} does not parse: {exc}")
        return 1

    if receipt is None:
        print(f"SKIP  no receipt at {(tree / RECEIPT).as_posix()} — the deployer installed nothing "
              f"into this tree, so there is nothing here to verify. Written as a skip and not as a "
              f"pass: a clean report over a tree this reader never examined is worth nothing.")
        return 0

    rows = receipt.get("files") or []
    graded_rows, unhashed = derive_source_rows(receipt)
    if unhashed:
        print(f"SKIP  {len(unhashed)} unhashed row(s) of a source-mode receipt — gov's own files are "
              f"their own sources, graded by gov's own gates, so there is no installed hash here to "
              f"verify them against")
    findings, graded, eol_only = check_engine_rows(tree, graded_rows)
    print(f"receipt: schema {receipt.get('schema')} · {len(rows)} row(s) read · "
          f"{graded} engine row(s) graded · eol-only {eol_only}")
    red = print_source(receipt) | check_orders(tree, receipt)

    if not graded and unhashed:
        print_unattributed(rows)
        return int(red)
    if not graded:
        print("DEAD PROBE  the receipt parsed and yielded ZERO gradeable engine rows, so a clean "
              "report here would describe nothing that was looked at. Refusing to call this tree "
              "verified.")
        return 1

    for line in findings:
        print(line)
    print_unattributed(rows)
    if findings:
        n = sum(1 for line in findings if not line.startswith("GIT"))
        print(f"FAIL  {n} of {graded} graded engine row(s) no longer match the receipt")
        return 1
    print(f"ok  {graded} engine row(s) match the receipt · eol-only {eol_only}")
    return int(red)


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")   # a file name this console cannot print moves no exit status
    sys.exit(main(sys.argv[1:]))

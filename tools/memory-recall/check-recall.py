#!/usr/bin/env python3
"""Grade the committed question set against the declared recall floor, and exit non-zero below it.

    python check-recall.py [--data-dir DIR] [--repo ROOT] [--audit-fixture]

`bench.py` computes every metric this needs and ALWAYS returns 0 -- `main()` ends `return 0`, its
flag set is closed, and `verbatim.json` pins it byte-for-byte. This program is the exit code it
cannot have. It edits nothing in that file: it IMPORTS the scoring functions.

WHY NOT `bench.py --json`: that report is aggregate-only, so the per-id predicate below is not
computable from it at all -- `expected_by_target` DROPS an unresolvable target before `ceiling` is
counted, and no target-level data survives into the JSON. It also rounds to four decimals, which
turns a 0.9091 into 0.9090. One in-process path removes both problems.

THREE PRECONDITIONS stop the run; TWO PREDICATES both evaluate and both report. The split is
load-bearing: the two degradations that prove the floor and the per-id check are independent BOTH
red at per-id, so a short-circuiting program could never show the floor verdict they turn on.

  precondition 1  the fixture             absent / unparseable / no queries -> red, stop
  precondition 2  the pin                 absent / malformed / out-of-vocabulary -> red, stop
  precondition 3  the graded set          missing from the data dir, or empty -> red, stop
  predicate 4     per-id resolution       every expected id resolves, or red naming it
  predicate 5     the floor               r@k / ceiling vs the pin, or `not evaluated`

The numbers name roles, not run order: the pin is READ before the fixture, because the pin's head
decides which term lists a question owes.

`not evaluated` is an explicit rule, not a side effect of stopping early: with a `ceiling` of 0
there is nothing to divide, and printing that beats a 0/0 or a silent skip.

TWO PIN HEADS. `<set>:<substrate>:<metric>@<k>` ranks the bare question over one extracted set
through `bench.rank_with` -- a configuration no session is served. `served:<metric>@<k>` ranks
through `record find`'s own `record_find.query_expr` and `record_find.run_fusion` (memory-tree's,
which the CLI imports; TOOL-dTotalRecall-9 S4) over the rows
`query.load_served_set(root, untracked=False)` serves from the node's tag index, so a change to the
expression, the rollup or the fusion moves the floor. Under it every question owes two term lists,
and a graded ROW is one (question, slice) pair: `h`, `R` and the ceiling count rows, and each
slice's `h` and `R` print so a saturated slice is visible. `--data-dir` under it names an index
FILE, opened read-only, whose served pairs are its `tree_path` rows of the root's HEAD tree at the
current extraction digest; a file holding none refuses.

WHAT A `served` RUN STILL DOES NOT CHECK. Untracked files: the CLI serves untracked-not-ignored
notes and this grades tracked files only, at their working bytes. The `--budget` byte cut `emit` applies to the fused
list: this grades the ranked list, not the emitted text. And the `k`: the CLI's default is 20,
the pin's is whatever it names, so a pin at `@5` grades a shallower read than a default query.

`--spec-probes` IS A REPORT, NOT A FLOOR. It harvests the `query.py` question and `--terms` every
tracked spec's section 10 records, labels each with the foreign ids the same spec cites OUTSIDE
section 10 (any id section 10 cites is excluded: that is where the author wrote what the probe
returned), and prints hit@10 of the served path with `n` beside it. Nobody has checked those labels,
so it pins nothing. What it cannot see: a probe return the author never wrote into section 10
survives as a label; the corpus graded is today's, records written after the probe included; and
only ids in the conf's declared families are labels. An empty harvest, or none left after
de-contamination, prints DEAD PROBE naming the stage and exits 1.

PRECONDITION 3 REPLACED A CHECK THAT COULD NOT FAIL. The spec's rev-3 had it as a predicate asking
whether the pinned `<metric>@<k>` appeared in the report. Measured while building: `score()` emits
`r@k` and `f@k` for whatever `k` it is handed, and the pin grammar admits only those two metrics, so
the branch was green for every pin it could ever see -- `fixture-passes-by-finding-nothing` shipped
inside the gate that exists to close it. The reachable state is an absent or empty document set: a
`--data-dir` built without one. `spine` used to be the standing example, because `DURABLE` required
a directory segment this repo's flat memory root does not have and the set extracted to zero docs
here; the aTunedCompass build fixed the pattern, so that example is retired and the branch is now
reached by a genuinely absent set rather than by a live bug. (The spec id is not spelled, for the
reason the paragraph below gives.)

Contract: the build folder at memory/builds/aWalkedCorpus/ (the spec id is deliberately not spelled
here -- `non_terminal_specs_cited_by_product_source` runs at tolerance 0 and `tools/` is a product
glob, so a product file naming a spec that has not closed reds the bar).
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from collections import Counter

# ABOVE the sibling imports, not below: CPython writes a module's bytecode next to its SOURCE, which
# is inside the adopter's worktree. `extract.py` carries the same line for the same reason -- it is
# the whole of the kit's "a query writes nothing in your tree" property on this file.
sys.dont_write_bytecode = True

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import bench  # noqa: E402
import extract  # noqa: E402
import query  # noqa: E402
import recall_conf  # noqa: E402
import record_find  # noqa: E402  memory-tree's finder, on the path `extract` put that kit on
import contextlib
import os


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


KIT = pathlib.Path(__file__).resolve().parent
FIXTURE_NAME = "recall-fixture.json"

# The vocabularies the pin may name. Constraining these is what makes a one-character typo red at
# the PIN branch naming the key, rather than raising FileNotFoundError inside `bench.load` where no
# branch names anything.
SETS = ("spine", "records", "chunks")
SUBS = tuple(bench.LEXICAL) + tuple(bench.ROLLUP) + tuple(bench.DENSE) + tuple(bench.HYBRID)
# `r` (recall@k) and `f` (full@k) are the QUALITY metrics `score()` emits per k. `b` is bytes read --
# a cost axis, where a `>=` floor is satisfied by any corpus and would be a decoration. `MRR` has no
# `@k` and so cannot be spelled in this grammar at all.
METRICS = ("r", "f")

PIN_KEY = "RECALL_FLOOR"
PIN_RE = re.compile(
    r"^(?P<set>[a-z0-9]+):(?P<sub>[a-z0-9]+):(?P<metric>[a-z]+)@(?P<k>\d+)>=(?P<value>\d*\.?\d+)$"
)
# The `served` head: no set and no substrate, because the CLI's fused ranking is neither one set nor
# one `bench` substrate. Under it the floor ranks through `record_find.query_expr` and `record_find.run_fusion`.
SERVED_RE = re.compile(r"^served:(?P<metric>[a-z]+)@(?P<k>\d+)>=(?P<value>\d*\.?\d+)$")
# The two term lists a question carries under a `served` pin, each one graded ROW: `terms` is the
# rewrite a session writes after reading the corpus, `naive_terms` one written from the question
# alone. The naive slice is where the headroom lives; strong terms saturate.
SLICES = ("terms", "naive_terms")

# The anti-tautology threshold. A question written by reading what the index returns scores ~1.0
# here; the committed fixture measures min 0.125, mean 0.362, max 0.500, with none at or above 0.60.
# So 0.60 sits one step above the observed maximum -- tight enough that copied text cannot pass,
# loose enough that today's set is not sitting on the boundary. A MODULE constant rather than a conf
# key because nothing but this gate reads it, where `RECALL_FLOOR` is a number a person edits
# between releases.
OVERLAP_MAX = 0.60


class CheckRefused(Exception):
    """A precondition failed. The message is the whole report -- it names what was missing."""


def read_fixture(path: pathlib.Path, slices: tuple = ()) -> list[dict]:
    """Precondition 1. An empty question list is refused HERE rather than downstream.

    A fixture with no questions makes the per-id predicate vacuously green and leaves `substrates`
    empty, so the failure would surface as a missing cell three branches later and name the wrong
    thing. That is the `fixture-passes-by-finding-nothing` class arriving through its own gate.

    `slices` names the term lists every question owes -- `SLICES` under a `served` pin, none under a
    single-pair one. Each list's length must sit inside `query.TERM_BAND`, the band the CLI itself
    holds a session to, so a list the CLI would refuse is never graded here.
    """
    if not path.is_file():
        raise CheckRefused(f"fixture absent: {path.as_posix()}")
    try:
        blob = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise CheckRefused(f"fixture unreadable: {path.as_posix()} ({exc})") from exc
    queries = blob.get("queries") if isinstance(blob, dict) else blob
    if not isinstance(queries, list) or not queries:
        raise CheckRefused(f"fixture carries no queries: {path.as_posix()}")
    # The ELEMENTS, not just the container. Validating only the list let a hand edit reach
    # `bench.rank_with(..., q["query"])` and die on a KeyError three branches later, reported as
    # exit 1 -- this program's "a predicate failed" code -- so a malformed fixture was
    # indistinguishable from a genuine recall regression on the bar.
    for i, q in enumerate(queries, 1):
        if not isinstance(q, dict) or not isinstance(q.get("query"), str) or not q["query"].strip():
            raise CheckRefused(f"fixture question {i} carries no `query`: {path.as_posix()}")
        ids = q.get("expected_ids", [])
        if not isinstance(ids, list) or any(not isinstance(x, str) for x in ids):
            raise CheckRefused(
                f"fixture question {i} has a non-string `expected_ids`: {path.as_posix()}")
        lo, hi = query.TERM_BAND
        for name in slices:
            words = q.get(name)
            if not isinstance(words, list) or any(not isinstance(w, str) or not w.strip()
                                                  for w in words):
                raise CheckRefused(
                    f"fixture question {i} carries no `{name}` word list: {q['query']!r}")
            if not lo <= len(words) <= hi:
                raise CheckRefused(
                    f"fixture question {i} has {len(words)} `{name}`, outside TERM_BAND "
                    f"{lo}-{hi}: {q['query']!r}")
    return queries


def parse_pin(raw: str | None) -> dict:
    """Precondition 2. `served:<metric>@<k>>=<float>` or `<set>:<sub>:<metric>@<k>>=<float>`.

    Both heads parse, so a conf still carrying the single-pair shape grades as it always did.
    """
    if raw is None:
        raise CheckRefused(f"{PIN_KEY} is not declared in {recall_conf.CONF_NAME}")
    raw = raw.strip().strip('"').strip("'")
    if not raw:
        raise CheckRefused(f"{PIN_KEY} is empty in {recall_conf.CONF_NAME} -- there is no default")
    m = SERVED_RE.match(raw) or PIN_RE.match(raw)
    if not m:
        raise CheckRefused(
            f"{PIN_KEY} does not parse: {raw!r}; want served:<metric>@<k>>=<float> "
            f"or <set>:<substrate>:<metric>@<k>>=<float>"
        )
    served = m.re is SERVED_RE
    if not served:
        if m["set"] not in SETS:
            raise CheckRefused(f"{PIN_KEY} names set {m['set']!r}; known: {' '.join(SETS)}")
        if m["sub"] not in SUBS:
            raise CheckRefused(f"{PIN_KEY} names substrate {m['sub']!r}; known: {' '.join(SUBS)}")
    if m["metric"] not in METRICS:
        raise CheckRefused(f"{PIN_KEY} names metric {m['metric']!r}; known: {' '.join(METRICS)}")
    head = "served" if served else f"{m['set']}:{m['sub']}"
    return {
        "served": served, "set": "served" if served else m["set"],
        "sub": None if served else m["sub"], "metric": m["metric"],
        "k": int(m["k"]), "value": float(m["value"]),
        "cell": f"{head}:{m['metric']}@{m['k']}", "raw": raw,
    }


def build_data_dir(root: pathlib.Path) -> pathlib.Path:
    """Extract the repo's corpus into a throwaway dir at the size the CLI actually serves.

    `query.CHUNK_MAX` is IMPORTED, not restated: `extract.CHUNK_MAX` is 2400 and the live index is
    built at 600, so a graded corpus built at the extractor's default is not the corpus any session
    is served.
    """
    out = pathlib.Path(tempfile.mkdtemp(prefix="check-recall-"))
    proc = subprocess.run(
        [sys.executable, str(KIT / "extract.py"), str(root), str(out),
         "--chunk-max", str(query.CHUNK_MAX)],
        capture_output=True, text=True, cwd=str(root),
    )
    if proc.returncode != 0:
        remove_tree(out)
        # The LAST stderr line, not the whole stream. Embedding a subprocess traceback inside a
        # refusal makes the refusal read like a crash, which is the exact confusion this branch
        # exists to remove; the full trace is one `python extract.py <root> <dir>` away and the
        # message says so.
        tail = next((ln for ln in reversed(proc.stderr.strip().splitlines()) if ln.strip()), "")
        raise CheckRefused(
            f"extract.py failed ({proc.returncode}): {tail.strip()} "
            f"-- rerun `python {(KIT / 'extract.py').as_posix()} {root.as_posix()} <dir>` for the trace"
        )
    return out


def measure_run(data: pathlib.Path, queries: list[dict], pin: dict) -> dict:
    """One in-process pass: per-question targets, per-question hit, the cell, and the ceiling."""
    try:
        docs = bench.load(data, pin["set"])
        anchors = json.loads((data / "anchors.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise CheckRefused(f"graded set {pin['set']!r} unreadable under {data.as_posix()}: {exc}") from exc
    if not docs:
        raise CheckRefused(
            f"graded set {pin['set']!r} is EMPTY under {data.as_posix()} -- nothing to grade, and a "
            f"floor over an empty set is satisfied by any corpus"
        )
    dfreq: Counter = Counter()
    for r in docs:
        dfreq.update(set(bench.terms(r["text"])[:600]))
    db = bench.build_fts_rows(sqlite3.connect(":memory:"), "d", docs)
    ks = [pin["k"]]
    per, unresolved = [], []
    for q in queries:
        targets = bench.expected_by_target(docs, q, anchors)
        declared = [i.strip() for i in q.get("expected_ids", []) if i.strip()]
        missing = [i for i in declared if i not in targets]
        unresolved.extend(missing)
        ranked = bench.rank_with(pin["sub"], docs, db, dfreq, q["query"], pin["k"])
        row = bench.score(docs, ranked or [], targets, ks)
        per.append({"q": q, "targets": targets, "hit": row[f"{pin['metric']}@{pin['k']}"] == 1.0,
                    "resolves": bool(targets)})
    n = len(queries)
    resolved = sum(1 for p in per if p["resolves"])
    hits = sum(1 for p in per if p["hit"])
    return {
        "docs": docs, "per": per, "n": n,
        "unresolved": unresolved, "R": resolved, "h": hits,
        "ceiling": resolved / n, "cell_value": hits / n,
    }


def load_served_index(root: pathlib.Path):
    """The CLI's own rows for the root's TRACKED corpus at its working bytes: a connection whose
    `recall_view` holds `query.load_served_set(root, untracked=False)`'s pairs. Nothing about
    extraction or indexing is restated here; the caller closes it."""
    try:
        return query.load_served_set(root, untracked=False)["con"]
    except (OSError, ValueError, sqlite3.Error, subprocess.SubprocessError, SystemExit,
            query.T.TagError, query.UnbornHeadError) as exc:
        raise CheckRefused(f"serving the tracked corpus under {root.as_posix()} failed: {exc}") from exc


def load_index_file(root: pathlib.Path, path: pathlib.Path):
    """`--data-dir` under a served pin: the index file ``path``, opened READ-ONLY, its served pairs
    its `tree_path` rows of the root's HEAD tree that hold recall rows at the current digest. A file
    holding none refuses, so a stale or foreign file is never graded as an empty corpus."""
    try:
        tree = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD^{tree}"], capture_output=True,
                              text=True, encoding="utf-8", check=True).stdout.strip()
        con = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
        con.execute("CREATE TEMP TABLE recall_view(path TEXT, blob TEXT, digest TEXT, "
                    "PRIMARY KEY (path, blob, digest))")
        con.execute("INSERT OR IGNORE INTO recall_view SELECT t.path, t.blob, b.digest FROM tree_path t "
                    "JOIN fts_blob b ON b.path = t.path AND b.blob = t.blob WHERE t.tree = ? AND b.digest = ?",
                    (tree, query.derive_recall_digest()))
        (held,) = con.execute("SELECT COUNT(*) FROM recall_view").fetchone()
    except (OSError, ValueError, sqlite3.Error, subprocess.CalledProcessError) as exc:
        raise CheckRefused(f"index file {path.as_posix()} unreadable: {exc}") from exc
    if not held:
        con.close()
        raise CheckRefused(f"index file {path.as_posix()} holds no recall rows of tree {tree[:12]} at "
                           "the current digest -- nothing to grade")
    return con


def measure_served(con, queries: list[dict], pin: dict, slices: tuple = SLICES) -> dict:
    """One graded ROW per (question, slice), ranked by the CLI's own `query_expr` and `run_fusion`.

    ``con`` is `load_served_index`'s or `load_index_file`'s. `slices` defaults to both term lists;
    `--spec-probes` passes `("terms",)`, because a harvested probe carries only the terms its author
    ran.

    A fused hit satisfies an expected id by `bench.expected_by_target`'s two rules. The anchor map
    is the served `fts_record` rows, and a hit whose `id` column is EMPTY -- how `build_fts_rows`
    stores a chunk with no parent record -- loses that key before it is judged, so the anchor rule
    judges it rather than an empty-string comparison.
    """
    try:
        rows = con.execute(f"SELECT f.id, f.path, f.body FROM fts_record f {query.SERVED_JOIN} "
                           "WHERE f.id != '' ORDER BY f.rowid").fetchall()
    except sqlite3.Error as exc:
        raise CheckRefused(f"served set unreadable: {exc}") from exc
    if not rows:
        raise CheckRefused(
            "served set 'records' is EMPTY -- nothing to grade, and a "
            "floor over an empty set is satisfied by any corpus"
        )
    docs = [{"id": i, "path": p, "text": t} for i, p, t in rows]
    anchors: dict[str, list[str]] = {}
    for d in docs:
        anchors.setdefault(d["id"], []).append(d["path"])
    key = f"{pin['metric']}@{pin['k']}"
    per, unresolved = [], []
    counts = {s: {"h": 0, "R": 0} for s in slices}
    for q in queries:
        # Predicate 4 and the overlap audit read the RECORD-level resolution, once per question.
        targets = bench.expected_by_target(docs, q, anchors)
        declared = [i.strip() for i in q.get("expected_ids", []) if i.strip()]
        unresolved.extend(i for i in declared if i not in targets)
        for s in slices:
            expr = record_find.query_expr(q["query"], q[s])
            fused = record_find.run_fusion(con, expr, pin["k"]) if expr else []
            judged = [{k: v for k, v in h.items() if k != "id" or v} for h in fused]
            want = bench.expected_by_target(judged, q, anchors)
            # `and targets`: a row that cannot resolve is outside R, so it may not count toward h.
            hit = bool(targets) and bench.score(
                judged, list(range(len(judged))), want, [pin["k"]])[key] == 1.0
            per.append({"q": q, "slice": s, "targets": targets, "hit": hit,
                        "resolves": bool(targets)})
            counts[s]["R"] += bool(targets)
            counts[s]["h"] += hit
    n = len(per)
    resolved = sum(1 for p in per if p["resolves"])
    hits = sum(1 for p in per if p["hit"])
    return {
        "docs": docs, "per": per, "n": n, "slices": counts,
        "unresolved": unresolved, "R": resolved, "h": hits,
        "ceiling": resolved / n, "cell_value": hits / n,
    }


def measure_overlap(run: dict) -> list[dict]:
    """Per question: how much of its vocabulary it shares with the records that answer it.

    The denominator is the QUESTION's distinct content terms; the target text is the UNION of every
    document the RUN ITSELF resolved for that question. Reusing `measure_run`'s targets is
    load-bearing rather than tidy: an earlier cut re-implemented resolution as a records-only
    `id ->  doc` map, so a question the run could not resolve scored `overlap 0.000` — a PASS, and the
    most independent row in the table. Under a `chunks:` pin, where docs carry no `id` at all, EVERY
    row read 0.000 and the anti-tautology guard was vacuous for a whole in-vocabulary set. That is
    `memory/gotchas/fixture-passes-by-finding-nothing.md` inside the gate written to close it, and
    AGENTS.md's own rule is that a probe which cannot move prints DEAD PROBE, never a reassuring 0.

    A question with no resolved target therefore reports `overlap = None` — NOT MEASURED — which
    `check_audit` reds on and excludes from the summary, rather than averaging in as a perfect row.
    `bench.terms` is imported so the audit and the index agree on what a content word is.
    """
    rows = []
    for p in run["per"]:
        q = p["q"]
        idx = {d for hs in p["targets"].values() for d in hs}
        target_terms: set[str] = set()
        for i in idx:
            target_terms |= set(bench.terms(run["docs"][i]["text"]))
        qt = list(dict.fromkeys(bench.terms(q["query"])))
        overlap = (len([x for x in qt if x in target_terms]) / max(1, len(qt))) if idx else None
        # Under a `served` pin `hits` is keyed by slice; under a single-pair pin a keyed `hits`
        # declares nothing about that cell, so it is not compared.
        declared = q.get("hits")
        if isinstance(declared, dict):
            declared = declared.get(p["slice"]) if p.get("slice") else None
        rows.append({"ids": [i.strip() for i in q.get("expected_ids", []) if i.strip()],
                     "slice": p.get("slice") or "-", "homes": len(idx), "overlap": overlap,
                     "hit": p["hit"], "declared_hit": declared})
    return rows


def check_audit(run: dict, pin: dict) -> list[str]:
    """`--audit-fixture`. Prints what the spec's Inventory table states, and reds on a disagreement.

    Three claims in that table were hand-kept before this existed -- `homes`, `hits` and the `h`/`R`
    the pin is derived from -- in a repo whose own corpus moves. Measuring them here is what turns
    the table into documentation a gate keeps honest.
    """
    rows = measure_overlap(run)
    failures = []
    print(f"{'#':>3}  {'expected id':<28} {'slice':<11} {'homes':>5} {'hits':>5} {'overlap':>8}")
    for i, row in enumerate(rows, 1):
        tag = "yes" if row["hit"] else "no"
        shown = "NOT MEAS" if row["overlap"] is None else f"{row['overlap']:.3f}"
        print(f"{i:>3}  {(row['ids'] or ['-'])[0]:<28} {row['slice']:<11} {row['homes']:>5} "
              f"{tag:>5} {shown:>8}")
        if row["overlap"] is None:
            failures.append(
                f"question {i} resolves no target in {pin['set']!r} -- overlap is NOT MEASURED, "
                f"which is a DEAD PROBE rather than a passing 0.000"
            )
        elif row["overlap"] > OVERLAP_MAX:
            failures.append(
                f"question {i} overlaps its target at {row['overlap']:.3f} > OVERLAP_MAX "
                f"{OVERLAP_MAX:.2f} -- written from the record's own text?"
            )
        if row["declared_hit"] is not None and bool(row["declared_hit"]) != row["hit"]:
            failures.append(
                f"question {i} declares hits={row['declared_hit']} and measures {row['hit']}"
                + (f" in slice {row['slice']}" if row["slice"] != "-" else "")
            )
    for name, s in run.get("slices", {}).items():
        print(f"slice {name}: h={s['h']} R={s['R']}")
    h, R = run["h"], run["R"]
    headroom = (h - 1) / (R - 1) if R > 1 else float("nan")
    # Only MEASURED rows enter the summary. Averaging an unmeasured row in as 0.000 is what made the
    # earlier cut read healthiest exactly when it was measuring nothing.
    live = [r["overlap"] for r in rows if r["overlap"] is not None]
    if live:
        print(f"\noverlap: max {max(live):.3f} mean {sum(live) / len(live):.3f}  "
              f"over {len(live)}/{len(rows)} measured  (OVERLAP_MAX {OVERLAP_MAX:.2f})")
    else:
        print(f"\noverlap: NOT MEASURED on any of {len(rows)} question(s)")
    print(f"derivation: h={h} R={R}  (h-1)/(R-1) = {headroom:.4f}  "
          f"declared {PIN_KEY} {pin['value']:.2f}")
    if headroom == headroom and headroom < pin["value"]:
        failures.append(
            f"{PIN_KEY} {pin['value']:.2f} exceeds the one-retirement worst case {headroom:.4f}; "
            f"the fixture moved h or R and the pin was not re-derived"
        )
    return failures


# -------------------------------------------------------------- --spec-probes: a report, no floor

SPEC_PROBE_K = 10
SPEC_PROBE_BLIND = (
    "a REPORT that sets no floor: hit@10 of the served path over the query.py probes recorded in "
    "every tracked spec's section 10, labelled by the foreign ids the same spec cites outside it. "
    "It cannot see: a probe return the author never wrote into section 10 (it survives as a label); "
    "that the corpus graded is today's, including records written after the probe; and any id "
    "outside the conf's declared families (only those are labels)"
)
# The Reuse audit heading of either spec heading form at any ordinal (TOOL-dIndexedDesign-9 S6); `head` is
# empty where the match is a fenced block stepped over, since a heading inside a fence is none.
S10_RE = re.compile(r"^[ \t]*(```|~~~).*?(?:^[ \t]*\1|\Z)"
                    r"|^## (?P<head>[0-9]+[.]|\[section[.]reuse-audit\]) Reuse audit[ \t]*\r?$", re.M | re.S)
NEXT_H2_RE = re.compile(r"^##\s", re.M)
# The closing quote MATCHES the opening one. A character-class close cuts "a spec's question" at the
# apostrophe -- the rule node d's harvester for the retired lookup recorded; the rule is reused, not the code.
_QUOTED = r"(?:(?P<{0}d>[\"'])(?P<{0}>.{{1,800}}?)(?P={0}d)|“(?P<{0}c>.{{1,800}}?)”)"
PROBE_RE = re.compile(
    r"query\.py\s+" + _QUOTED.format("q")
    + r"(?:(?:\s+--(?!terms\b)[a-z-]+(?:[ =]\d+)?)*\s+--terms[ =]" + _QUOTED.format("t") + r")?"
)
RECALL_LINE_RE = re.compile(r"Recall terms used[^:\n]*:\s*(.+?)(?:\n[ \t]*\n|\Z)", re.S)


def read_spec_probes(root: pathlib.Path) -> list[dict]:
    """Every tracked spec under `<memory root>/builds/*/spec/` (any depth) holding a section-10 probe.

    One dict per spec: its path, build slug, section-10 body, the text OUTSIDE section 10, and its
    probes, each a question plus the `--terms` it ran -- or the section's `Recall terms used:` list
    when the invocation carries none, or None when neither exists (the CLI refuses that question).
    Hard wraps are flattened first; the question itself is the matched-delimiter span.
    """
    mem = extract.CONF.memory_root
    try:
        listed = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", f"{mem}/builds"],
                                capture_output=True, text=True, encoding="utf-8", check=True).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        raise CheckRefused(f"git ls-files under {root.as_posix()} failed: {exc}") from exc
    spec_re = re.compile(rf"^{re.escape(mem)}/builds/([^/]+)/spec/.+\.md$")
    specs = []
    for rel in sorted(filter(None, listed.split("\0"))):
        m = spec_re.match(rel)
        if not m or not (root / rel).is_file():
            continue
        text = (root / rel).read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
        head = next((m for m in S10_RE.finditer(text) if m["head"]), None)
        if not head:
            continue
        nxt = NEXT_H2_RE.search(text, head.end())
        stop = nxt.start() if nxt else len(text)
        body = text[head.end():stop]
        line = RECALL_LINE_RE.search(body)
        fallback = None
        if line and "query.py" not in line.group(1):
            fallback = re.findall(r"[^\s,;`\"']+", line.group(1)) or None
        probes: dict[tuple, dict] = {}
        for p in PROBE_RE.finditer(re.sub(r"\s+", " ", body)):
            question = (p["q"] or p["qc"]).strip()
            raw = p["t"] or p["tc"]
            terms = raw.split() if raw and raw.split() else fallback
            probes.setdefault((question, tuple(terms or ())), {"question": question, "terms": terms})
        if probes:
            specs.append({"path": rel, "slug": m.group(1), "s10": body,
                          "outside": text[:head.start()] + text[stop:],
                          "probes": list(probes.values())})
    return specs


def derive_probe_labels(spec: dict) -> list[str]:
    """The ids this spec cites OUTSIDE section 10, minus its own build's, minus any section 10 cites.

    Section 10 is where the author wrote down what the probe returned, so grading the probe on those
    ids is circular. Every probe of one spec shares this set. The build is read by the one id parser,
    through extract's import (TOOL-dTotalRecall-38 S3); an id it refuses names no build, so it stays.
    """
    inside = set(extract.ID_RE.findall(spec["s10"]))
    labels = []
    for i in dict.fromkeys(extract.ID_RE.findall(spec["outside"])):
        try:
            own = extract.id_grammar.parse_id_parts(i, None)[1] == spec["slug"]
        except ValueError:
            own = False
        if not own and i not in inside:
            labels.append(i)
    return labels


def print_spec_probes(root: pathlib.Path) -> int:
    """`--spec-probes`. One row per graded question, one summary line; DEAD PROBE when nothing grades."""
    specs = read_spec_probes(root)
    found = sum(len(s["probes"]) for s in specs)
    if not found:
        print("check-recall: DEAD PROBE -- the harvest stage found no query.py probe in any tracked "
              "spec's section 10; a figure over nothing is not a clean zero", file=sys.stderr)
        return 1
    con = load_served_index(root)
    try:
        try:
            known = {r[0] for r in con.execute(f"SELECT DISTINCT f.id FROM fts_record f "
                                               f"{query.SERVED_JOIN} WHERE f.id != ''")}
        except sqlite3.Error as exc:
            raise CheckRefused(f"served set unreadable: {exc}") from exc
        aside: Counter = Counter()
        unresolved: set[str] = set()
        queries = []
        for s in specs:
            labels = derive_probe_labels(s)
            unresolved.update(i for i in labels if i not in known)
            live = [i for i in labels if i in known]
            for p in s["probes"]:
                if not p["terms"]:
                    aside["no-terms"] += 1
                elif not live:
                    aside["no-label"] += 1
                else:
                    queries.append({"query": p["question"], "terms": p["terms"],
                                    "expected_ids": live, "path": s["path"]})
        drops = f"no-terms {aside['no-terms']} · no-label {aside['no-label']}"
        if not queries:
            print(f"check-recall: DEAD PROBE -- the de-contamination stage left no question with a "
                  f"label ({found} probes; {drops})", file=sys.stderr)
            return 1
        run = measure_served(con, queries, {"metric": "r", "k": SPEC_PROBE_K}, slices=("terms",))
        for p in run["per"]:
            print(f"{'hit ' if p['hit'] else 'miss'}  {p['q']['path']}  "
                  f"[{' '.join(p['q']['expected_ids'])}]  \"{p['q']['query']}\"")
        n = run["n"]
        print(f"check-recall: spec-probes -- probes {found} · set aside: {drops} · "
              f"unresolved ids {len(unresolved)} · n {n} · hit@{SPEC_PROBE_K} "
              f"{run['h'] / n:.4f} (h {run['h']}, n {n}) -- a report, no floor")
        return 0
    finally:
        con.close()


def main() -> int:
    ap = argparse.ArgumentParser(add_help=True, description=__doc__.splitlines()[0])
    ap.add_argument("--data-dir", default=None,
                    help="grade an already-built set instead of building one: an extract.py dir "
                         "under a single-pair pin (the arms' seam), an index file under served")
    ap.add_argument("--repo", default=None, help="repo root; defaults to the kit's own")
    ap.add_argument("--fixture", default=None, help="fixture path; defaults to the kit's own")
    ap.add_argument("--audit-fixture", action="store_true",
                    help="report per-question homes, hits and overlap; red above OVERLAP_MAX")
    ap.add_argument("--spec-probes", action="store_true", help=SPEC_PROBE_BLIND)
    args = ap.parse_args()

    root = pathlib.Path(args.repo).resolve() if args.repo else recall_conf.repo_root()
    if args.spec_probes:
        try:
            return print_spec_probes(root)
        except CheckRefused as exc:
            print(f"check-recall: REFUSED -- {exc}", file=sys.stderr)
            return 2
    fixture_path = pathlib.Path(args.fixture) if args.fixture else KIT / FIXTURE_NAME

    scratch = con = None
    try:
        # The pin is read FIRST because it decides which term lists a question owes.
        pin = parse_pin(recall_conf.load_conf(root).get(PIN_KEY))
        queries = read_fixture(fixture_path, SLICES if pin["served"] else ())
    except CheckRefused as exc:
        print(f"check-recall: REFUSED -- {exc}", file=sys.stderr)
        return 2

    try:
        try:
            if pin["served"]:
                con = (load_index_file(root, pathlib.Path(args.data_dir)) if args.data_dir
                       else load_served_index(root))
                run = measure_served(con, queries, pin)
            else:
                data = pathlib.Path(args.data_dir) if args.data_dir else build_data_dir(root)
                scratch = None if args.data_dir else data
                run = measure_run(data, queries, pin)
        except CheckRefused as exc:
            # ONE handler over BOTH preconditions. Splitting them left `build_data_dir`'s refusal
            # escaping as a traceback and exit 1. The builders are the branch the leg's own argv
            # reaches; the single-pair arms pass --data-dir and skip them, the served arms do not.
            print(f"check-recall: REFUSED -- {exc}", file=sys.stderr)
            return 2

        failures: list[str] = []

        if args.audit_fixture:
            failures.extend(check_audit(run, pin))
            for f in failures:
                print(f"check-recall: AUDIT RED -- {f}", file=sys.stderr)
            return 1 if failures else 0

        # -- predicate 4: per-id resolution. Reports FIRST so a retired record reads as a retired
        # record, and does NOT stop the run -- the floor still prints its own verdict below.
        if run["unresolved"]:
            failures.append("per-id")
            print(f"check-recall: per-id RED -- unresolved in {pin['set']}: "
                  f"{', '.join(sorted(set(run['unresolved'])))}")
        else:
            print(f"check-recall: per-id ok -- every expected id resolves in {pin['set']} "
                  f"({run['R']}/{run['n']} {'rows' if pin['served'] else 'questions'})")

        # -- predicate 5: the floor. `not evaluated` is a REPORTED state, never a silent skip.
        print(f"check-recall: cell {pin['cell']}  raw {run['cell_value']:.4f}  "
              f"ceiling {run['ceiling']:.4f}")
        for name, s in run.get("slices", {}).items():
            print(f"check-recall: slice {name} h={s['h']} R={s['R']}")
        if run["ceiling"] == 0:
            print(f"check-recall: {PIN_KEY} not evaluated -- ceiling is 0, nothing to divide")
        else:
            normalised = run["cell_value"] / run["ceiling"]
            if normalised + 1e-9 < pin["value"]:
                failures.append(PIN_KEY)
                print(f"check-recall: {PIN_KEY} RED -- normalised {normalised:.4f} < "
                      f"{pin['value']:.2f}")
            else:
                print(f"check-recall: {PIN_KEY} ok -- normalised {normalised:.4f} >= "
                      f"{pin['value']:.2f}")

        if failures:
            print(f"check-recall: FAILED ({', '.join(failures)})", file=sys.stderr)
            return 1
        return 0
    finally:
        if scratch is not None:
            remove_tree(scratch)
        if con is not None:
            con.close()


if __name__ == "__main__":
    raise SystemExit(main())

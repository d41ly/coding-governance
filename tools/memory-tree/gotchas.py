#!/usr/bin/env python3
"""gotchas.py — the bug-class catalogue's index and its per-diff checklist (memory-tree kit 1.5).

    python <prefix>/memory-tree/gotchas.py --check                 # checks 17-19 + INDEX freshness
    python <prefix>/memory-tree/gotchas.py --write                 # render INDEX.md
    python <prefix>/memory-tree/gotchas.py --report                # the counts the budget is measured on
    python <prefix>/memory-tree/gotchas.py --for-diff <base>..<head>   # STDOUT IS THE CHECKLIST
    python <prefix>/memory-tree/gotchas.py --for-paths [--base <rev>] <path>...   # the same checklist, no diff yet
    python <prefix>/memory-tree/gotchas.py --for-names <name>...   # the checklist of exactly the named classes
    python <prefix>/memory-tree/gotchas.py --observe <class>|--all  # run a class's leg clean and planted, write `observed:`
    python <prefix>/memory-tree/gotchas.py --front-matter          # each class record's from: and its line, JSON
    python <prefix>/memory-tree/gotchas.py --leg-names             # LEG_MANIFEST's leg names, one per line
    python <prefix>/memory-tree/gotchas.py --selftest

A CLASS'S GATE STATUS IS DERIVED, NEVER DECLARED (TOOL-dLinkedLibrary-24). A class is `gated` only
where its `gate:` names a leg of `LEG_MANIFEST` and its `planted:` diff is seen to be refused by that
leg, the `observed:` line `--observe` writes, current at the plant's index blob and the leg's argv;
`partly-gated` or `ungated` otherwise (`derive_gate_status`). A gated class leaves every checklist.

`--for-diff`'s STDOUT IS THE CHECKLIST. That is the point: a reviewer is handed the classes their
diff can actually hit instead of being pointed at a catalogue and trusted to remember which entries
apply. A checklist nobody can finish is not a checklist.

A BUILDER'S CLASSES ARE NAMED, NEVER SELECTED (TOOL-dFurnishedOrders-4). `--for-names` prints the classes a
spec names under `### Bug classes`, after the universals, and reads no anchor: the paths a change
touches selected the class it went on to hit too rarely to be worth a run. A named class prints whether
or not its gate holds; a name with no class record is refused.

ANCHORS ARE DERIVED, NOT DECLARED. A record's anchors are the backtick-quoted path-like tokens in its
body. An authored `anchors:` list is a second copy of what the body already says, and this catalogue
has an entry for exactly that. The trade is stated rather than discovered: derivation is
recall-biased, so `--for-diff` OVER-selects, and a record naming no path at all matches nothing and
is REPORTED as unanchored rather than silently never firing.

AN INVARIANT IS THE OTHER HALF OF A REVIEWER'S BRIEF (TOOL-aGraftedHelix-3). A `kind: invariant` record
names a ruling a reviewer keeps mistaking for a bug, by its `decision:` id, in five sections. It is
selected by the same anchors, and printed AFTER the checklist as the by-design block
(`# by design — <n> invariant(s) this selection touches`, the head printed on every non-empty
selection, `0` included). The review harness cuts the block back out of `checklist` and hands it to
every lens and skeptic as `byDesign`.

THE BLOCK IS READ AT THE SUBJECT'S BASE (TOOL-aGraftedHelix-29). Read from the tree under review, a
range that added or edited an invariant handed its own review an instruction to refute whatever that
ruling covers. `--for-diff` reads the block from the records as they stood at the commit its range
diffs from, and `--for-paths --base <rev>` at that revision. An invariant the subject adds, edits or
takes out is never by design there: it prints as a `NEW/CHANGED invariant` checklist item, because
an item can only widen a review. `--for-paths` with no base reads the working tree and says so on a
header line. Classes keep reading the working tree for the same reason.

THREE UPSTREAM HARVEST DEFECTS ARE CARRIED, each with its own arm in --selftest — TWO as behaviour
this implementation shares, ONE as a difference:
  1. SHARED   — a token containing `::` inside backticks harvests to nothing.
  2. NOT HERE — upstream required a non-empty tail after the slash, so a directory anchor written
                `<prefix>/memory-tree/` harvested to nothing and its record was silently unanchored.
                Here the tail may be empty, the directory token IS harvested, and it selects
                everything beneath it. The arm pins the DIFFERENCE, so a future tightening of the
                pattern reintroduces the upstream defect loudly instead of quietly.
  3. SHARED   — an anchor's BASENAME matches tree-wide, however much path precedes it. Kept: it is
                what makes short-form anchors usable at all.
Documented behaviour that no test pins is indistinguishable from a bug nobody has noticed. A future
change that "fixes" one of these must fail loudly and be made deliberately.
"""
from __future__ import annotations

import os
import pathlib
import re
import signal
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
HYGIENE = HERE / "check-memory-hygiene.sh"
BEGIN, END = "<!-- BEGIN GENERATED -->", "<!-- END GENERATED -->"
# The front-matter pattern is `tree_lib.FM_RE`, imported below with the conf parser
# (TOOL-aGraftedHelix-9): `row_grammar.py` reads the same block for check 27.
# A path-ish token inside backticks: at least one `/`, or a known source extension.
ANCHOR_RE = re.compile(r"`([^`\s]+(?:/[^`\s]*|\.(?:md|py|sh|js|json|ts|toml|yml|yaml|conf|txt)))`")
# `note` left the set (TOOL-dLinkedLibrary-25 S8): no record carried it, and `parse_front_matter`
# names its remedy, `kind: class`, to a record that still does (TOOL-dLinkedLibrary-52 S29).
KINDS = ("class", "superseded", "invariant")
# TOOL-dLinkedLibrary-22 S1 — a class's four front-matter fields and their closed sets. `CAUSES` is
# the compatibility research's cause table plus `concurrency`, `logic` and `method`; `none` as a
# language marks a `method` class. `platform` is `any` or one lowercase token: its membership in the
# policy kit's `platforms.supported` set waits for `policy.py get --allowed`, and a run that grades a
# platform says so once. The policy list key `gotchas.fields` names the keys every class must carry.
CAUSES = ("line-endings", "quoting", "shell", "process-cost", "interpreter-discovery", "paths",
          "encoding", "concurrency", "logic", "method")
LANGUAGES = ("python", "bash", "javascript", "powershell", "awk", "any", "none")
CLASS_FIELDS = ("cause", "language", "platform", "from")
PLATFORM_RE = re.compile(r"any|[a-z][a-z0-9-]*")
FROM_ITEM_RE = re.compile(r"(?P<stem>[0-9]{4}-[0-9]{2}-[0-9]{2}-review-[^#\s,]+)#(?P<finding>[A-Za-z0-9][A-Za-z0-9.-]*)")
FROM_NONE = "none — "
PLATFORM_UNCHECKED = "gotchas: platform values unchecked — policy.py get --allowed is not built"
FIELDS_BLANK = "gotchas: gotchas.fields is empty — no class field is required"
# TOOL-dLinkedLibrary-24 S1 — a class's gate keys, read beside `CLASS_FIELDS` and never joining it, so
# no conf can require a class to claim a gate. `observed:` is `--observe`'s alone to write.
SHAPES = ("syntactic", "judgement")
OBSERVED_RE = re.compile(r"(?P<verdict>refused|passed|unobservable) (?P<blob>[0-9a-f]{8}) (?P<argv>[0-9a-f]{8}) "
                         r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
# The reasons `derive_gate_status` gives, one per row of the spec's §4 table; check 18 reds on the two
# in GATE_RED and counts every other `partly-gated` class on one line.
REASON_NO_GATE = "names no gate"
REASON_BLANK = "LEG_MANIFEST is blank"
REASON_ABSENT = "names a leg absent from the manifest"
REASON_NO_PLANT = "no tracked plant"
REASON_STALE = "not observed at the plant's current blob and the leg's current argv — run gotchas.py --observe"
REASON_UNOBSERVABLE = "neither a refusal nor a pass was observed — gotchas.py --observe prints why"
REASON_PASSED = "the planted case passes the leg"
REASON_REFUSED = "the leg refuses the planted case"
GATE_RED = (REASON_ABSENT, REASON_PASSED)
# TOOL-dLinkedLibrary-49 S2 — the bound on an observed run whose leg row carries no `ceiling`: the
# `gotchas selftest` leg's own ceiling in the manifest (PINNED).
OBSERVE_CEILING = 300
# The checklist's ORDER and CUT (TOOL-aMendedFleet-16). A selected class is ranked by how specifically
# its best anchor matched a changed path; whole tiers print in full while they fit the budget, and from
# the first tier that does not, every class prints as one line. No class ever leaves the checklist.
# An invariant is never ranked: it is not an item, it rides the by-design block. An anchor under the
# memory root ranks last, in `record` (TOOL-dLinkedLibrary-105 S1): it records where a class bit.
TIER_NAMES = ("path", "directory", "basename", "record")
CHECKLIST_FULL_BUDGET = 12
# TOOL-aGraftedHelix-3 — an INVARIANT is a ruling a reviewer keeps mistaking for a bug: intended
# behaviour, cited by its decision id, selected by the same anchors a class is. Its five body sections
# (I5), each graded present and non-empty by check 18, and the head of the by-design block `--for-diff`
# and `--for-paths` print after the checklist (I4), which the review harness cuts back out of
# `checklist` and hands its lenses as `byDesign`. One spelling of the head: the harness matches it.
INVARIANT_SECTIONS = ("Looks wrong", "Actually", "Do", "Do not", "Guarded by")
BY_DESIGN_HEAD = "# by design — {n} invariant(s) this selection touches"
# TOOL-aGraftedHelix-29 — where the block was read from, said on every checklist. Each opens `# `, so
# the review harness reads it as preamble and the build harness's union as a head line; none opens
# `# by design —`, so no pattern takes it for the block's head.
INVARIANTS_AT_BASE = ("# invariants are read at {sha}; {n} that this subject adds, edits or takes out "
                      "are listed as items, never by design")
INVARIANTS_UNPINNED = ("# invariants are read from the working tree; with no --base, a record this "
                       "subject adds or edits can stand as by design")
INVARIANTS_UNPARSED = "# {n} record(s) at {sha} did not parse, so none of them is by design: {paths}"
MOVED_INVARIANT_ITEM = "- [ ] NEW/CHANGED invariant {name} — verify the ruling before treating it as by design"
GUARD_TOKEN_RE = re.compile(r"`([^`]+)`")
# TOOL-dLinkedLibrary-52 S30 — the sentence a leg-named class names its leg in (R28's predicate).
LEG_NAMED_RE = re.compile(r"\bgated (?:by|in|at)\b", re.I)


class Problem(Exception):
    """A named, user-facing failure. Never a traceback."""


def run(*argv, cwd=None):
    return subprocess.run(argv, cwd=cwd, capture_output=True, text=True, encoding="utf-8", check=True).stdout


def read(path) -> str:
    with open(path, "rb") as fh:
        return fh.read().decode("utf-8", "replace").replace("\r\n", "\n")


def write(path, text):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))


# TOOL-aWeldedTribunal-5 -- ONE `.memory-tree.conf` parser for the whole kit. Six readers held an
# identical naive body while the shell gate SOURCES the same file, so a legal spelling bash accepts
# and the python half mis-read REMOVED coverage with the gate still green. TOOL-aRepatriatedFork-9
# moved it into `tree_lib.py`, so this engine no longer needs a sibling ENGINE to import.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tree_lib import FM_RE, kit_rel, parse_conf, parse_leg_rows, read_policy_value  # noqa: E402  the kit's ONE conf parser

def load_conf(root: str) -> dict:
    conf = {"MEMORY_ROOT": "memory", "UNIVERSAL_BUDGET": "", "LEG_MANIFEST": ""}
    p = os.path.join(root, ".memory-tree.conf")
    if os.path.isfile(p):
        parse_conf(read(p), conf)
    return conf


# TOOL-aHastenedSweep-4 S3: the corpus_ids module `--check-with-ids` loaded and switched its walk memo
# on in. None at import and outside that verb, so every other caller loads a module of its own.
_SHARED_CORPUS_IDS = None


def _load_corpus_ids():
    """A fresh `corpus_ids` module, loaded from beside this file: the one load both askers spell."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("corpus_ids", HERE / "corpus_ids.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def append_only_re(root: str) -> re.Pattern:
    """The append-only classification, ASKED of the script that owns it — never retyped here.

    The sibling raises ITS OWN `Problem` class, which this module's `except Problem` cannot catch —
    two classes with one name are two classes. Every failure crossing this boundary is re-raised as
    ours, so a hygiene gate never emits a traceback.
    """
    src = HERE / "corpus_ids.py"
    if not src.is_file():
        raise Problem(f"gotchas: {src} is missing — it owns the append-only classification "
                      f"checks 17-19 read")
    try:
        mod = _load_corpus_ids()
        return re.compile(mod.ask_shell("--print-append-only-ere", root).strip() or r"(?!)")
    except Problem:
        raise
    except Exception as exc:  # noqa: BLE001 — including the sibling's own Problem, a different class
        raise Problem(f"gotchas: could not ask corpus_ids for the append-only classification: "
                      f"{type(exc).__name__}: {exc}") from None


def load_defined_ids(root: str, grammar_dir=None):
    """`(ids, None)`: every id this corpus DEFINES, from `corpus_ids`' one walk — or `(None, why)` when
    the id grammar's module is absent, which check 18 ANNOUNCES rather than reds (TOOL-aGraftedHelix-3).

    The set `corpus_ids.py --print-defined-ids` prints, reached in-process the way `append_only_re`
    reaches its sibling, so there is still ONE id grammar: a decision recorded as a spec H1 or a backlog
    row resolves exactly as a decision-log row does. `grammar_dir` exists for the self-test's
    absent-kit arm and points the loaded module at a directory holding no grammar.
    """
    src = HERE / "corpus_ids.py"
    if not src.is_file():
        raise Problem(f"gotchas: {src} is missing — it owns the defined-id set check 18 resolves "
                      f"an invariant's decision against")
    try:
        # The one-process verb's own module, whose walk is memoized, unless the self-test's absent-kit
        # arm needs a module of its own to point at a directory holding no grammar.
        mod = _SHARED_CORPUS_IDS if _SHARED_CORPUS_IDS is not None and grammar_dir is None else _load_corpus_ids()
        if grammar_dir is not None:
            mod.GRAMMAR_DIR = pathlib.Path(grammar_dir)
        if not (mod.GRAMMAR_DIR / "id_grammar.py").is_file():
            return None, "the id grammar lives in id_grammar.py, which is not installed beside this module"
        return set(mod.walk(root, mod.load_conf(root))["defs"]), None
    except Exception as exc:  # noqa: BLE001 — the sibling's own Problem is a different class
        raise Problem(f"gotchas: could not ask corpus_ids for the defined-id set: "
                      f"{type(exc).__name__}: {exc}") from None


def load_leg_names(root: str, conf: dict):
    """The manifest `LEG_MANIFEST`'s rows keyed by leg name, or None when the key is blank. A `t in legs`
    reader answers as it did over the name set; `derive_gate_status` reads a leg's argv from its row.

    Blank is legal and ANNOUNCED by the caller: a guard token that is no tracked path then cannot be
    judged, and saying so beats both a false red and a silent pass. A SET key naming a file that does
    not read as a list of `{name: ...}` rows is a named failure, never a traceback.
    """
    rel = conf.get("LEG_MANIFEST", "").strip()
    if not rel:
        return None
    try:
        return parse_leg_rows(read(os.path.join(root, rel)))   # the kit's one manifest parser
    except (OSError, ValueError) as exc:
        raise Problem(f"gotchas: LEG_MANIFEST names {rel}, which cannot be read as a leg manifest "
                      f"({type(exc).__name__}: {exc}) — fix the path, or blank the key so a leg-name "
                      f"guard is announced unresolved instead") from None


# ------------------------------------------------------------------------------------------ records
def parse_sections(body: str) -> dict:
    """`## <heading>` -> the lines of that section's FIRST paragraph, stripped, blank lines before it
    skipped. A heading inside a fenced block is read as a heading — ponytail: no record needs one."""
    out, cur, para = {}, None, None
    for line in body.split("\n"):
        if line.startswith("## "):
            cur = line[3:].strip()
            out[cur] = para = []
            continue
        if cur is None:
            continue
        s = line.strip()
        if s:
            if para is not None:
                para.append(s)
        elif para:
            para = None          # the first paragraph ended; the rest of the section is not read
    return out
def parse_front_matter(path: str, text: str) -> dict:
    m = FM_RE.match(text)
    if not m:
        raise Problem(f"{path}: no front matter — a record opens with a '---' block at line 1")
    fm = {}
    for i, line in enumerate(m.group(1).split("\n"), 2):
        if not line.strip():
            continue
        if line[:1].isspace():
            # A key indented under a parent (`metadata:` / `nested:`) is SILENTLY DROPPED by every
            # simple parser, and a dropped `kind` or `universal` changes what the checklist emits.
            raise Problem(f"{path}:{i}: front-matter key is indented — keys live at COLUMN 0, and an "
                          f"indented key is dropped without a word")
        if ":" not in line:
            raise Problem(f"{path}:{i}: front-matter line is not 'key: value'")
        k, _, v = line.partition(":")
        fm[k.strip()] = v.strip()
    for key in ("name", "description"):
        if key not in fm:
            raise Problem(f"{path}: front matter is missing required key '{key}'")
    kind = fm.get("kind", "class")
    if kind == "note":
        raise Problem(f"{path}: kind 'note' is retired — write `kind: class`; a class with no `gate:` "
                      f"reads ungated (TOOL-dLinkedLibrary-52 S29)")
    if kind not in KINDS:
        raise Problem(f"{path}: kind '{kind}' is not one of {' '.join(KINDS)}")
    fm["kind"] = kind
    fm["universal"] = fm.get("universal", "").lower() in ("true", "yes", "1")
    return fm


def build_record(rel: str, text: str) -> dict:
    """ONE record from its repo-relative path and its LF-folded text: the shape `records` builds from
    the working tree and `load_records_at` from a commit (TOOL-aGraftedHelix-29). `text` is kept so the
    two can be compared. A record that does not parse raises `Problem`."""
    fm = parse_front_matter(rel, text)
    body = text[FM_RE.match(text).end():]
    return {
        "path": rel, "name": fm["name"], "description": fm["description"],
        "kind": fm["kind"], "universal": fm["universal"],
        "anchors": sorted(set(ANCHOR_RE.findall(body))),
        # Read for an invariant only; a class carries neither key's meaning.
        "decision": fm.get("decision", ""),
        "sections": parse_sections(body) if fm["kind"] == "invariant" else {},
        # A class's four fields (TOOL-dLinkedLibrary-22 S1), None where the record does not write one.
        "cause": fm.get("cause"), "language": fm.get("language"),
        "platform": fm.get("platform"), "from": fm.get("from"),
        # Its gate keys (TOOL-dLinkedLibrary-24 S1), outside CLASS_FIELDS, None where it writes none.
        "gate": fm.get("gate"), "planted": fm.get("planted"),
        "shape": fm.get("shape"), "observed": fm.get("observed"),
        "text": text,
    }


def records(root: str, m: str, unparsed: list | None = None) -> list:
    """Every record of the catalogue, by file name. A record that does not parse raises `Problem`, or, given
    `unparsed`, is appended to it and passed over (TOOL-dLinkedLibrary-17 S2)."""
    d = os.path.join(root, m, "gotchas")
    out = []
    if not os.path.isdir(d):
        return out
    for name in sorted(os.listdir(d)):
        if not name.endswith(".md") or name == "INDEX.md":
            continue
        try:
            out.append(build_record(f"{m}/gotchas/{name}", read(os.path.join(d, name))))
        except Problem as exc:
            if unparsed is None:
                raise
            unparsed.append(exc)
    return out


def cmd_front_matter(root: str, conf: dict) -> int:
    """`--front-matter` (TOOL-dLinkedLibrary-17 S2): one JSON object per class record `records` reads, its
    `path`, `name`, `from` and `line`, the 1-based line of its `from:` key, `from` and `line` None where it
    writes none. Every record that parses is printed; each that does not is named on stderr, exit 1."""
    import json
    unparsed = []
    for r in records(root, conf["MEMORY_ROOT"], unparsed):
        if r["kind"] != "class":
            continue
        head = FM_RE.match(r["text"]).group(1).split("\n")
        line = next((n for n, ln in enumerate(head, 2) if ln.partition(":")[0].strip() == "from"), None)
        print(json.dumps({"path": r["path"], "name": r["name"], "from": r["from"], "line": line}, ensure_ascii=False))
    for exc in unparsed:
        print(f"gotchas: --front-matter: {exc}", file=sys.stderr)
    return 1 if unparsed else 0


def load_records_at(root: str, m: str, sha: str) -> tuple:
    """`(records, unparsed)`: the catalogue as it stood at commit `sha` (TOOL-aGraftedHelix-29).

    ONE `git ls-tree` lists it and ONE `git cat-file --batch` reads every record, never a spawn per
    record. The batch is parsed as BYTES by each header's size field, then decoded and LF-folded as
    `read` does: a text-mode read misaligns the sizes on any multibyte character. A base with no
    catalogue holds zero records. A base record that does not parse is named in `unparsed`; it
    exempts nothing and never refuses the checklist.
    """
    try:
        listing = subprocess.run(["git", "ls-tree", "-z", sha, "--", f"{m}/gotchas/"], cwd=root,
                                 capture_output=True, check=True).stdout
        want = []
        for entry in listing.split(b"\0"):
            meta, tab, path = entry.partition(b"\t")
            name = path.decode("utf-8", "replace").rsplit("/", 1)[-1]
            if tab and meta.split()[1:2] == [b"blob"] and name.endswith(".md") and name != "INDEX.md":
                want.append((f"{m}/gotchas/{name}", meta.split()[2]))
        batch = subprocess.run(["git", "cat-file", "--batch"], cwd=root, capture_output=True, check=True,
                               input=b"".join(oid + b"\n" for _, oid in want)).stdout if want else b""
    except subprocess.CalledProcessError as exc:
        raise Problem(f"gotchas: could not read the catalogue at {sha[:12]} — "
                      f"{exc.stderr.decode('utf-8', 'replace').strip()}") from None
    recs, unparsed, pos = [], [], 0
    for rel, oid in want:
        try:
            nl = batch.index(b"\n", pos)
            size = int(batch[pos:nl].split()[2])
        except (ValueError, IndexError):
            raise Problem(f"gotchas: git cat-file returned no blob for {rel} at {sha[:12]}") from None
        text = batch[nl + 1:nl + 1 + size].decode("utf-8", "replace").replace("\r\n", "\n")
        pos = nl + 1 + size + 1
        try:
            recs.append(build_record(rel, text))
        except Problem:
            unparsed.append(rel)
    return recs, unparsed


_BASENAMES: dict = {}   # path -> os.path.basename(path), once per process (TOOL-aHastenedSweep-2 S1)


def selectable(anchor: str, paths, m: str) -> set:
    """The paths an anchor can select. THE ONE COPY of the selection predicate.

    Substring both ways plus a BASENAME equality — the basename arm is harvest defect 3, kept
    deliberately: `check-memory-hygiene.sh` in a record selects that file wherever it lives, which is
    what makes short forms usable at all.

    The catalogue EXCLUDES ITSELF. Every record cites paths under `gotchas/` while describing its own
    class, and with basename matching a record naming `INDEX.md` would select every `INDEX.md` in the
    tree — so a diff that touches the catalogue would emit most of the catalogue. Noise on a
    checklist is how reviewers learn to skip it.

    Each path's basename is read from `_BASENAMES`, computed once per process, and the anchor's once
    per call, so the tests and their order are the expression's they replaced.
    """
    skip = f"{m}/gotchas/"
    base = os.path.basename(anchor)
    out = set()
    for p in paths:
        if p.startswith(skip):
            continue
        if anchor in p or p in anchor:
            out.add(p)
            continue
        b = _BASENAMES.get(p)
        if b is None:
            b = _BASENAMES[p] = os.path.basename(p)
        if b == base:
            out.add(p)
    return out


def derive_anchor_tier(anchor: str, path: str, m: str) -> int:
    """How specifically an anchor names a path `selectable` ALREADY admitted: an index into TIER_NAMES.

    3 `record` — the anchor is under the memory root `m`: a record names where a class bit, so a
      build's later review of its own records never meets the classes it filed at `path` tier
      (TOOL-dLinkedLibrary-105 S1). Tested first, so it outranks every arm below.
    0 `path` — the anchor is the file, whole or as a trailing suffix of two or more segments.
    1 `directory` — the anchor is a LEADING directory of the path, ending at a segment boundary.
    2 `basename` — every other admitted pair: the basename arm, or a floating segment such as
      `/spec/`, which names a directory nowhere in particular.
    It only ORDERS; membership stays `selectable`'s, so the one selection predicate stays one.
    """
    if anchor.startswith(m + "/"):
        return 3
    if anchor == path or ("/" in anchor and not anchor.endswith("/") and path.endswith("/" + anchor)):
        return 0
    d = anchor.rstrip("/")
    if d and path.startswith(d + "/"):
        return 1
    return 2


def inert_only(rec: dict, paths, m: str, append_only: re.Pattern) -> bool:
    """True when every tracked path this record's anchors can REACH is append-only.

    Resolve THEN classify, never string-match the anchor token: an anchor is judged by what it
    selects. Upstream matched the append-only pattern against the raw token and the arm went green
    for every short-form anchor in the corpus.
    """
    hits = set()
    for a in rec["anchors"]:
        hits |= selectable(a, paths, m)
    return bool(hits) and all(append_only.match(p) for p in hits)


def scan_dead_anchors(recs: list, paths, m: str) -> list:
    """Every `(record path, anchor)` of a non-universal class record that `selectable` maps to NO
    tracked path. ADVISORY, never gating: a dead anchor beside a live one leaves the record firing,
    and the standing population holds glob and example tokens an author meant as illustration.

    Universal records are skipped because selection never reads their anchors. Resolution is
    `selectable`'s, never a second matcher.
    """
    return [(r["path"], a) for r in recs if r["kind"] == "class" and not r["universal"]
            for a in r["anchors"] if not selectable(a, paths, m)]


def check_gate_token(t: str, tracked: set, legs):
    """Does backticked token `t` name a gate? One of three states: True, resolved, for a tracked path, a
    directory over tracked paths, or a leg name; None, unresolved because `legs is None`, so a leg name
    cannot be checked; False, unresolved. `check_invariant` keeps its note on the None state.
    """
    if t in tracked or any(x.startswith(t.rstrip("/") + "/") for x in tracked):
        return True
    if legs is None:
        return None
    return t in legs


def read_plant_blobs(root: str, recs: list) -> dict:
    """Each tracked plant a class's `planted:` names -> its INDEX blob, from ONE `git ls-files -s` over
    those plants (TOOL-dLinkedLibrary-24 S2). The index's blob, so every platform reads one value
    whatever its line-ending conversion. Not run at all when no class carries `gate:`."""
    plants = sorted({r["planted"] for r in recs if r["kind"] == "class" and r.get("gate") and r.get("planted")})
    if not plants:
        return {}
    out = {}
    for line in run("git", "ls-files", "-s", "-z", "--", *plants, cwd=root).split("\0"):
        meta, tab, path = line.partition("\t")
        if tab:
            out[path] = meta.split()[1]
    return out


def derive_argv_hash(row: dict) -> str:
    """The first eight hex digits of the SHA-256 of a leg's argv as the manifest spells it."""
    import hashlib
    import json

    return hashlib.sha256(json.dumps(row.get("argv"), separators=(",", ":")).encode("utf-8")).hexdigest()[:8]


def derive_gate_status(rec: dict, legs, blobs: dict) -> tuple:
    """`(status, reason)` for ONE class: `gated`, `partly-gated` or `ungated`, by the table of
    TOOL-dLinkedLibrary-24 §4. `legs` is `load_leg_names`'s dict, None when `LEG_MANIFEST` is blank;
    `blobs` is `read_plant_blobs`'s. An observation counts only at the plant's current blob and the
    leg's current argv; any other is stale and reads `partly-gated`.

    WHAT THIS DOES NOT CHECK: that the plant stages the class's mistake rather than any break the leg
    refuses, and that `observed:` was written by `--observe` and not by hand — the record reviewer's
    question and the record diff's."""
    leg = rec.get("gate")
    if not leg:
        return "ungated", REASON_NO_GATE
    if legs is None:
        return "partly-gated", REASON_BLANK
    if leg not in legs:
        return "ungated", REASON_ABSENT
    blob = blobs.get(rec.get("planted") or "")
    if not blob:
        return "partly-gated", REASON_NO_PLANT
    m = OBSERVED_RE.fullmatch(rec.get("observed") or "")
    if not m or m["blob"] != blob[:8] or m["argv"] != derive_argv_hash(legs[leg]):
        return "partly-gated", REASON_STALE
    if m["verdict"] == "refused":
        return "gated", REASON_REFUSED
    return "partly-gated", REASON_UNOBSERVABLE if m["verdict"] == "unobservable" else REASON_PASSED


def check_class_tags(recs: list, legs) -> list:
    """TOOL-dLinkedLibrary-52 S31, one direction: each `class.<name>` in a leg's `tests` whose class record is
    absent, or whose `gate:` names another leg, is a check 18 finding. WHAT THIS DOES NOT CHECK: a class whose
    `gate:` names a leg lacking its tag (§8 F6 of that spec), so a manifest tagging no class reads no row."""
    classes = {r["name"]: r for r in recs if r["kind"] == "class"}
    bad = []
    for leg, row in sorted((legs or {}).items()):
        for tag in row.get("tests") or []:
            if not (isinstance(tag, str) and tag.startswith("class.")):
                continue
            rec = classes.get(tag[len("class."):])
            if rec is None:
                bad.append(f"check 18: leg `{leg}` tests `{tag}`, which no class record names")
            elif rec["gate"] and rec["gate"] != leg:
                bad.append(f"check 18: leg `{leg}` tests `{tag}`, whose {rec['path']} `gate:` names `{rec['gate']}`")
    return bad


def derive_leg_named(classes: list, legs) -> list:
    """TOOL-dLinkedLibrary-52 S30: the stems of the classes whose prose holds a backticked leg name of
    `legs` in a sentence saying `gated by`, `gated in` or `gated at`, sorted; [] when `legs` is None."""
    if legs is None:
        return []
    out = []
    for r in classes:
        body = r["text"][FM_RE.match(r["text"]).end():]
        for sentence in re.split(r"(?<=[.!?])\s+", body):
            if LEG_NAMED_RE.search(sentence) and any(t in legs for t in GUARD_TOKEN_RE.findall(sentence)):
                out.append(os.path.basename(r["path"])[:-3])
                break
    return sorted(out)


def check_invariant(rec: dict, tracked: set, legs, defined, why_undefined: str) -> tuple:
    """Check 18 over ONE invariant record: `(findings, announcements)`.

    `legs` is None when `LEG_MANIFEST` is blank and `defined` is None when the id grammar's kit is
    absent; each turns its arm into an ANNOUNCEMENT, printed at exit 0, rather than a red. WHAT THIS
    DOES NOT CHECK: that the ruling still describes the code, or that the guard named actually pins
    it — a resolving token proves the name exists, not that the gate asserts this behaviour.
    """
    p, bad, notes = rec["path"], [], []
    dec = rec["decision"]
    if not dec:
        bad.append(f"check 18: {p} is an invariant with no `decision:` — an invariant cites the ruling "
                   f"that makes it intended, or it is an opinion")
    elif defined is None:
        notes.append(f"gotchas: {p} decision {dec} NOT resolved — {why_undefined}")
    elif dec not in defined:
        bad.append(f"check 18: {p} names decision {dec}, which no record in this corpus defines")
    for h in INVARIANT_SECTIONS:
        if not rec["sections"].get(h):
            bad.append(f"check 18: {p} has no non-empty `## {h}` section — an invariant carries all of "
                       f"{', '.join(INVARIANT_SECTIONS)}")
    guard = rec["sections"].get("Guarded by") or []
    if guard:
        line = guard[0]
        toks = GUARD_TOKEN_RE.findall(line)
        rest = GUARD_TOKEN_RE.sub("", line)
        if line.rstrip(".").strip().lower() == "no machine gate":
            pass
        elif not toks or not re.fullmatch(r"(?:[\s,;·]|and)*", rest):
            bad.append(f"check 18: {p}'s `## Guarded by` opens with neither `no machine gate` nor backticked "
                       f"tokens alone: {line}")
        else:
            for t in toks:
                ok = check_gate_token(t, tracked, legs)
                if ok is None:
                    notes.append(f"gotchas: {p} guard `{t}` NOT resolved — LEG_MANIFEST is blank, so a "
                                 f"token that is not a tracked path cannot be checked against a leg name")
                elif not ok:
                    bad.append(f"check 18: {p} guard `{t}` is neither a tracked path nor a leg name in "
                               f"the leg manifest")
    if rec["universal"]:
        bad.append(f"check 19: {p} is an invariant marked universal — a by-design line on every review "
                   f"skips the selection and the universal budget alike")
    return bad, notes


# ---------------------------------------------------------------------------------------- rendering
def read_required_fields(root, words=None) -> list:
    """The keys the policy list key `gotchas.fields` requires of every class, read at `root`'s HEAD in its
    order, or `words` where a caller hands them (TOOL-dLinkedLibrary-52 S27); [] when empty, or, its
    catalogue default, where no policy kit resolves. A word outside `CLASS_FIELDS` is a named failure,
    never a key silently required of nobody, and so is the policy reader's refusal."""
    if words is None:
        try:
            words = read_policy_value("gotchas.fields", root, many=True, rev="HEAD")
        except LookupError:
            words = []
        except ValueError as exc:
            raise Problem(f"gotchas: {exc}") from None
    stray = [w for w in words if w not in CLASS_FIELDS]
    if stray:
        raise Problem(f"gotchas: gotchas.fields names {' '.join(stray)}, which is not one of "
                      f"{' '.join(CLASS_FIELDS)}")
    return words


def check_class_fields(rec: dict, required: list, reviews: dict, read_review) -> tuple:
    """`(findings, graded_platform)` for ONE class record's four fields (TOOL-dLinkedLibrary-22 S1, S2),
    and its `shape:` and `observed:` keys where it writes them (TOOL-dLinkedLibrary-24 S1).

    A key `required` names and the record lacks is a finding; a value present is graded either way.
    `reviews` maps each tracked review record's stem to its path, `read_review(path)` its text: a
    `from` item resolves only to a tracked review whose text holds the finding id. `graded_platform`
    says a platform value was graded, which the caller announces as unchecked membership once."""
    p, bad = rec["path"], []
    missing = [k for k in required if not rec.get(k)]
    if missing:
        bad.append(f"class fields: {p} lacks {', '.join(missing)}, which gotchas.fields requires of every class")
    cause, lang, plat, src = rec.get("cause"), rec.get("language"), rec.get("platform"), rec.get("from")
    if cause and cause not in CAUSES:
        bad.append(f"class fields: {p} cause: '{cause}' is not one of {', '.join(CAUSES)}")
    if lang and lang not in LANGUAGES:
        bad.append(f"class fields: {p} language: '{lang}' is not one of {', '.join(LANGUAGES)}")
    if plat and not PLATFORM_RE.fullmatch(plat):
        bad.append(f"class fields: {p} platform: '{plat}' is neither `any` nor one lowercase token [a-z][a-z0-9-]*")
    # TOOL-dLinkedLibrary-24 S1 — the gate keys `shape:` and `observed:`, graded where a record writes them.
    shape, seen = rec.get("shape"), rec.get("observed")
    if shape and shape not in SHAPES:
        bad.append(f"class fields: {p} shape: '{shape}' is not one of {', '.join(SHAPES)}")
    if seen and not OBSERVED_RE.fullmatch(seen):
        bad.append(f"class fields: {p} observed: '{seen}' is not `<refused|passed|unobservable> <plant blob8> "
                   f"<argv hash8> <YYYY-MM-DD>`")
    if src:
        if src.startswith("none"):
            if not (src.startswith(FROM_NONE) and src[len(FROM_NONE):].strip()):
                bad.append(f"class fields: {p} from: '{src}' is not `none — <reason>`, its reason non-empty")
        else:
            for item in (s.strip() for s in src.split(",")):
                m = FROM_ITEM_RE.fullmatch(item)
                if not m:
                    bad.append(f"class fields: {p} from: '{item}' is not <review record stem>#<finding id>")
                elif m["stem"] not in reviews:
                    bad.append(f"class fields: {p} from: '{item}' names a review record no tracked file "
                               f"under builds/*/reviews/ carries")
                elif not re.search(r"(?<![A-Za-z0-9])" + re.escape(m["finding"]) + r"(?![A-Za-z0-9])",
                                   read_review(reviews[m["stem"]])):
                    bad.append(f"class fields: {p} from: '{item}' names finding {m['finding']}, which "
                               f"{reviews[m['stem']]} does not hold")
    return bad, bool(plat)


def render(recs: list, m: str) -> str:
    head = [
        f"# {m}/gotchas/ — the recurring bug-class catalogue",
        "",
        "One authored record per class. The table below is GENERATED from each record's front matter",
        "and its DERIVED anchors — do not hand-edit between the markers.",
        "",
        # TOOL-dFairHearing-27 S29: the review harness acquires the checklist itself on the diff kind.
        "The review harness acquires the classes a diff can hit on the diff kind, so a reviewer is",
        "handed them without a lookup. For a reader who wants the checklist:",
        "",
        "```bash",
        # THIS install's path, derived, because INDEX.md is committed in the adopter's tree (S5).
        f"python {kit_rel()}/gotchas.py --for-diff <base>..<head>",
        f"python {kit_rel()}/gotchas.py --for-paths <path>...",
        "```",
        "",
        BEGIN,
        "",
        # TOOL-dLinkedLibrary-105 S3: a class's anchors record where it bit, never what triggers it.
        "| Class | Kind | Bit at | Universal | Description |",
        "|---|---|---:|---|---|",
    ]
    for r in recs:
        head.append(f"| [{r['name']}]({os.path.basename(r['path'])}) | {r['kind']} | "
                    f"{len(r['anchors'])} | {'yes' if r['universal'] else ''} | {_cell(r['description'])} |")
    classes = [r for r in recs if r["kind"] == "class"]
    head += [
        "",
        f"{len(recs)} record(s): {len(classes)} class, "
        f"{sum(1 for r in recs if r['kind'] == 'invariant')} invariant, "
        f"{sum(1 for r in recs if r['kind'] == 'superseded')} superseded · "
        f"{sum(1 for r in classes if r['universal'])} universal · "
        f"{sum(1 for r in classes if not r['anchors'] and not r['universal'])} unanchored",
        "",
        END,
        "",
    ]
    return "\n".join(head)


def _cell(s: str) -> str:
    """A pipe inside a cell ends the cell — GFM drops the rest of the row silently."""
    return s.replace("|", "\\|").strip()


# ------------------------------------------------------------------------------------------- checks
def read_universal_cap(root: str, conf: dict) -> tuple:
    """`(value, mode, rule)` of the census cap `universal-gotchas` (TOOL-dGroundRules-9): the policy
    kit's `budgets.resolve_caps`, handed UNIVERSAL_BUDGET as `legacy:` where the conf sets it, so a
    `budgets.universal-gotchas` in the policy file takes its place where it does not, and a value in
    both refuses. The kit is found by this kit's inlined resolver, backlog.py's. No kit, or any
    refusal of the reader, keeps the conf's value under `refuse`, as before, the rule saying why; a
    value of none is unchecked."""
    raw = (conf.get("UNIVERSAL_BUDGET") or "").strip()
    held = int(raw) if raw.isdigit() else None
    request = "universal-gotchas" + (f"=legacy:{held}" if held is not None else "")
    try:
        import backlog  # the kit's own module beside this file, carrying resolve_kit_dir inline
        kit = str(backlog.resolve_kit_dir("policy", "budgets.py", pathlib.Path(__file__).resolve().parent))
        if kit not in sys.path:
            sys.path.insert(0, kit)
        import budgets  # the policy kit's caps module, found above
        try:
            a = budgets.resolve_caps([request], root)["universal-gotchas"]
            return a.value, a.mode, a.rule
        except budgets.policy.Refusal as exc:
            why = f"the policy reader refused: {exc}"
    except (LookupError, ImportError) as exc:
        why = f"no policy kit answered: {exc}"
    return held, "refuse", f"{why}; a breach refuses as before"


def cmd_check(root: str, conf: dict) -> int:
    m = conf["MEMORY_ROOT"]
    recs = records(root, m)
    bad = []
    advisory = ""
    # 17 — INDEX freshness.
    idx = os.path.join(root, m, "gotchas", "INDEX.md")
    want = render(recs, m)
    if recs or os.path.exists(idx):
        if not os.path.exists(idx):
            bad.append(f"check 17: {m}/gotchas/INDEX.md is missing — run gotchas.py --write")
        elif read(idx) != want:
            bad.append(f"check 17: {m}/gotchas/INDEX.md is stale — run gotchas.py --write")
    notes, marks = [], {}
    if recs:
        paths = [p for p in run("git", "ls-files", cwd=root).split("\n") if p]
        ao = append_only_re(root)
        # TOOL-aGraftedHelix-3 — the invariant arms' two inputs, read only when an invariant exists:
        # the defined-id walk costs a corpus pass, and a catalogue of classes alone pays nothing.
        invs = [r for r in recs if r["kind"] == "invariant"]
        # TOOL-dLinkedLibrary-24 S4 — the manifest is read whenever a class carries `gate:` too, and
        # TOOL-dLinkedLibrary-52 S31 reads it whenever the conf names one, for its `class.<name>` tags.
        legs = load_leg_names(root, conf)
        bad += check_class_tags(recs, legs)
        blobs = read_plant_blobs(root, recs)
        partly = 0
        # TOOL-dLinkedLibrary-105 S4 — read once, before the arms: a class whose every anchor is dead
        # can never be selected, and the advisory below counts the same pairs.
        dead = scan_dead_anchors(recs, paths, m)
        dead_per = {}
        for p, _ in dead:
            dead_per[p] = dead_per.get(p, 0) + 1
        if invs:
            defined, why_undefined = load_defined_ids(root)
            tracked = set(paths)
        # TOOL-dLinkedLibrary-22 S1, S2 — the class fields' inputs: the required keys, and the tracked
        # review records a `from` resolves against, read from the listing above, each text read once.
        required = read_required_fields(root)
        review_re = re.compile(re.escape(m) + r"/builds/[^/]+/reviews/[^/]+\.md")
        reviews = {os.path.basename(x)[:-3]: x for x in paths if review_re.fullmatch(x)}
        review_texts = {}

        def read_review(rel):
            if rel not in review_texts:
                review_texts[rel] = read(os.path.join(root, rel))
            return review_texts[rel]
        graded_platform = False
        if not required and any(r["kind"] == "class" for r in recs):
            notes.append(FIELDS_BLANK)
        for r in recs:
            if r["kind"] == "invariant":
                b, n = check_invariant(r, tracked, legs, defined, why_undefined)
                bad += b
                notes += n
                # 19 for an invariant: no universal escape, so an unanchored one is always a finding.
                if not r["anchors"]:
                    bad.append(f"check 19: {r['path']} derives no anchor — an invariant reaches a review "
                               f"only through its anchors, so it can never be handed to one")
                elif inert_only(r, paths, m, ao):
                    bad.append(f"check 19: {r['path']} has INERT anchors — every path they reach is "
                               f"append-only, so the record is reachable on paper and dead in practice")
                continue
            if r["kind"] != "class":
                continue
            # 18 — the derived gate status (TOOL-dLinkedLibrary-24 S4): an absent leg and a plant the leg
            # passes red; every other `partly-gated` class is counted on one line.
            if r["gate"]:
                status, reason = derive_gate_status(r, legs, blobs)
                if reason in GATE_RED:
                    bad.append(f"check 18: {r['path']} gate `{r['gate']}` — {reason}")
                elif status == "partly-gated":
                    partly += 1
            b, plat = check_class_fields(r, required, reviews, read_review)
            bad += b
            graded_platform = graded_platform or plat
            # 19 — the INERT-ANCHOR arm.
            if not r["anchors"] and not r["universal"]:
                bad.append(f"check 19: {r['path']} derives no anchor and is not marked universal — "
                           f"it can never appear on a checklist")
            elif r["anchors"] and inert_only(r, paths, m, ao):
                bad.append(f"check 19: {r['path']} has INERT anchors — every path they reach is "
                           f"append-only, so the record is reachable on paper and dead in practice")
            # A gated class is exempt: it leaves every checklist anyway (TOOL-dLinkedLibrary-105 S4).
            elif (r["anchors"] and dead_per.get(r["path"]) == len(r["anchors"])
                  and derive_gate_status(r, legs, blobs)[0] != "gated"):
                bad.append(f"check 19: {r['path']} has no anchor that selects a tracked path and is not "
                           f"gated — it can never appear on a checklist")
        if graded_platform:
            notes.append(PLATFORM_UNCHECKED)
        if partly:
            notes.append(f"gotchas: {partly} class(es) partly-gated — gotchas.py --report lists them")
        budget, mode, rule = read_universal_cap(root, conf)
        if budget:
            n = sum(1 for r in recs if r["kind"] == "class" and r["universal"])
            if n > budget and mode == "warn":
                notes.append(f"BUDGET WARN — universal-gotchas · {m}/gotchas · {n} count over {budget} · {rule}")
                # The runner's `gate-warn` marker, printed after its note where the notes print (TOOL-dWitnessedBar-29
                # S2); the policy kit's module is loaded, since only it answers `warn`.
                import budgets
                marks[notes[-1]] = budgets.render_warn_marker(f"{m}/gotchas", f"universal-gotchas · {n} count over {budget}")
            elif n > budget:
                bad.append(f"check 19: {n} universal record(s) against a budget of {budget} — every one "
                           f"is emitted on EVERY checklist, so raise the budget in a commit that says why ({rule})")
        # 19 — the DEAD-ANCHOR advisory. One line, never the exit status (TOOL-aMendedFleet-23).
        if dead:
            graded = sum(len(r["anchors"]) for r in recs if r["kind"] == "class" and not r["universal"])
            advisory = (f"HYGIENE advisory check 19: {len(dead)} of {graded} anchor(s) in "
                        f"{len({p for p, _ in dead})} class record(s) select no tracked path — "
                        f"gotchas.py --report lists them")
    # Announcements first and never prefixed `HYGIENE`: they print at exit 0, and the engine shows a
    # green run's output (TOOL-aGraftedHelix-3 S7) so a skip is never mistaken for a pass.
    for line in notes:
        print(line)
        if line in marks:
            print(marks[line])
    for line in bad:
        print("HYGIENE " + line)
    if advisory:
        print(advisory)
    return 1 if bad else 0


def cmd_check_with_ids() -> int:
    """Checks 13-16 and then 17-19 in ONE interpreter over ONE walk (TOOL-aHastenedSweep-4 S4).

    Runs `corpus_ids.py --check` and then this module's `--check`, each through its own `main` and argv,
    with corpus_ids' walk memo switched on and that module shared with `load_defined_ids`. Each verb
    writes into buffers of its own and is framed as `<stderr><stdout>\\x1d<rc>\\n`. Neither `--check`
    writes stderr on a clean run. On a crash the frame holds the in-process traceback, which starts at
    this function's frame rather than the standalone `<module>` frame, is written in this process's
    stream encoding, and sits ahead of all of the verb's stdout, at rc 1 (TOOL-aHastenedSweep-6).
    Exits 0; the hygiene shell splits the two frames and keeps each check's print, status and
    offender lines.
    """
    global _SHARED_CORPUS_IDS
    import contextlib
    import io
    import traceback

    ids = _load_corpus_ids()
    ids._WALK_MEMO = {}
    _SHARED_CORPUS_IDS = ids
    try:
        for argv, verb in ((["corpus_ids.py", "--check"], ids.main), (["gotchas.py", "--check"], main)):
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                try:
                    rc = verb(argv)
                except Exception:  # noqa: BLE001 — the in-process traceback, from this frame, ahead of the verb's stdout
                    traceback.print_exc()
                    rc = 1
            sys.stdout.write(f"{err.getvalue()}{out.getvalue()}\x1d{rc}\n")
    finally:
        _SHARED_CORPUS_IDS = None
    return 0


def cmd_write(root: str, conf: dict) -> int:
    m = conf["MEMORY_ROOT"]
    recs = records(root, m)
    idx = os.path.join(root, m, "gotchas", "INDEX.md")
    if not recs and not os.path.isdir(os.path.dirname(idx)):
        print("gotchas: no catalogue to render")
        return 0
    write(idx, render(recs, m))
    print(f"gotchas: wrote {m}/gotchas/INDEX.md ({len(recs)} record(s))")
    return 0


def cmd_report(root: str, conf: dict) -> int:
    m = conf["MEMORY_ROOT"]
    recs = records(root, m)
    classes = [r for r in recs if r["kind"] == "class"]
    print(f"records          : {len(recs)}")
    print(f"classes          : {len(classes)}")
    print(f"invariants       : {sum(1 for r in recs if r['kind'] == 'invariant')}")
    print(f"universal        : {sum(1 for r in classes if r['universal'])}  "
          f"(budget {conf.get('UNIVERSAL_BUDGET') or 'unset'})")
    print(f"unanchored       : {sum(1 for r in classes if not r['anchors'] and not r['universal'])}")
    # TOOL-dLinkedLibrary-22 §5: the classes per cause, in `CAUSES` order, then those writing none.
    print("causes           : " + " · ".join(
        f"{c} {n}" for c, n in [(c, sum(1 for r in classes if r["cause"] == c)) for c in CAUSES]
        + [("unset", sum(1 for r in classes if not r["cause"]))] if n))
    # TOOL-dLinkedLibrary-24 S10: the derived gate status's one summary, each partly-gated class's reason.
    legs = load_leg_names(root, conf)
    blobs = read_plant_blobs(root, recs)
    status = [(r["name"], *derive_gate_status(r, legs, blobs)) for r in classes]
    print("gate status      : " + " · ".join(f"{s} {sum(1 for _, x, _ in status if x == s)}"
                                            for s in ("gated", "partly-gated", "ungated")))
    for name, s, why in status:
        if s == "partly-gated":
            print(f"    {name} — {why}")
    # TOOL-dLinkedLibrary-52 S30: the leg-named classes, a derived population and an observation, never a red.
    named = derive_leg_named(classes, legs)
    print(f"leg-named classes — {len(named)}:" + "".join(f" {s}" for s in named))
    ungated = {os.path.basename(r["path"])[:-3] for r in classes if derive_gate_status(r, legs, blobs)[0] == "ungated"}
    for stem in named:
        if stem in ungated:
            print(f"leg-named ungated — {stem}")
    for r in recs:
        print(f"    {r['kind']:<10} {len(r['anchors']):>2} anchor(s)  {r['name']}")
    paths = [p for p in run("git", "ls-files", cwd=root).split("\n") if p] if recs else []
    dead = scan_dead_anchors(recs, paths, m)
    graded = sum(len(r["anchors"]) for r in classes if not r["universal"])
    print(f"dead anchors     : {len(dead)} of {graded} in {len({p for p, _ in dead})} class record(s)")
    last = None
    for p, a in dead:
        if p != last:
            print(f"    {p}")
            last = p
        print(f"        {a}")
    return 0


def cmd_leg_names(root: str, conf: dict) -> int:
    """`--leg-names` (TOOL-dLinkedLibrary-52 S42): `load_leg_names`' set, one name per line, sorted, the
    read the codebase-map kit's house index runs as a subprocess; exit 3 with one line when blank."""
    legs = load_leg_names(root, conf)
    if legs is None:
        print(f"gotchas: {REASON_BLANK}, so there is no leg name to print")
        return 3
    for name in sorted(legs):
        print(name)
    return 0


def normalise_paths(root: str, paths) -> list:
    """Caller-supplied paths to the repo-relative POSIX shape `selectable` was written against.

    A no-op for the git-derived caller, which is the point: BOTH callers pass through it, so this is
    ONE normalising entry rather than a guard bolted onto the new one. It closes two defects that were
    unreachable until a path-based verb existed, because `git diff --name-only` emits neither shape:

    - `selectable`'s basename arm calls `os.path.basename`, which is PLATFORM-DEPENDENT. A backslash
      path matches on Windows (`ntpath` splits it) and silently does not on POSIX (`posixpath` returns
      the whole string). Same code, two answers, and the CI answer is the wrong one.
    - The catalogue's self-exclusion is a repo-RELATIVE prefix test, so an ABSOLUTE path under
      `<memory>/gotchas/` slips past it and the catalogue starts selecting itself — the exact noise
      this module's docstring says destroys a checklist.

    No subprocess: `run` sets `check=True` and `main` catches only `Problem`, so shelling out to git
    here would turn an unexpected failure into a traceback out of a gate.
    """
    out = []
    for p in paths:
        q = p.replace("\\", "/").strip()
        if os.path.isabs(q) or (len(q) > 1 and q[1] == ":"):
            try:
                q = os.path.relpath(q, root).replace("\\", "/")
            except ValueError:      # a different drive on Windows: not in this repo, so unselectable
                continue
        while q.startswith("./"):
            q = q[2:]
        # A path that normalises to the repo root selects EVERY anchor through the substring arm, so
        # the checklist becomes the whole catalogue and stops meaning anything. Refused by name
        # rather than emitted as noise nobody will read.
        if q in ("", ".", "/", ".."):
            raise Problem(f"gotchas: '{p}' selects the whole tree — pass the paths a change touches, "
                          f"not the root")
        q = q.rstrip("/")
        if q:
            out.append(q)
    return out


def derive_class_ranking(recs: list, paths, m: str, gated) -> tuple:
    """`(ranked, cut)` of the non-universal classes of `recs` an anchor selects for `paths`
    (TOOL-dIndexedDesign-14 S1): `ranked` one `(tier, -reach, name, record, bit)` per class whose name is not
    in `gated`, by its best anchor tier, then by the paths it reaches at that tier, most first, then by name,
    `bit` the first anchor in record order to reach that tier; `cut` the gated ones, in record order. `paths` are
    `normalise_paths`' and `gated` is the caller's reading of `derive_gate_status`."""
    ranked, cut = [], []
    for r in recs:
        if r["kind"] != "class" or r["universal"]:
            continue
        best, reach, bit = None, set(), None
        for a in r["anchors"]:
            for p in selectable(a, paths, m):
                t = derive_anchor_tier(a, p, m)
                if best is None or t < best:
                    best, reach, bit = t, {p}, a
                elif t == best:
                    reach.add(p)
        if best is not None and r["name"] in gated:
            cut.append(r)
        elif best is not None:
            ranked.append((best, -len(reach), r["name"], r, bit))
    ranked.sort(key=lambda h: h[:3])
    return ranked, cut


def cmd_for_paths(root: str, conf: dict, paths, label: str = None, noun: str = "file",
                  base: str = None, changed=None) -> int:
    """STDOUT IS THE CHECKLIST. The ONE selection path; `cmd_for_diff` delegates into it.

    With `base`, a full sha, the by-design block is read from the invariant records AT THAT COMMIT,
    less every record the subject changed, and each invariant the subject moved prints as a checklist
    item instead (TOOL-aGraftedHelix-29). `changed` is the range's paths under `--for-diff`; under
    `--for-paths --base` it is derived here: every record whose text differs between the base and the
    working tree, exists on one side only, or did not parse at the base. Without `base` the block is
    read from the working tree and a header line says so. Classes always read the working tree.
    """
    m = conf["MEMORY_ROOT"]
    recs = records(root, m)
    paths = normalise_paths(root, paths)
    if not paths:
        print(f"gotchas: {label or 'those paths'} selects no file — nothing to check")
        return 0
    # TOOL-dLinkedLibrary-24 S5 — THE CUT: a `gated` class the selection reaches leaves the checklist,
    # a universal one too, before anything is counted, so the selection line states the classes listed.
    legs = load_leg_names(root, conf) if any(r["kind"] == "class" and r["gate"] for r in recs) else None
    blobs = read_plant_blobs(root, recs)
    gated = {r["name"] for r in recs if r["kind"] == "class" and derive_gate_status(r, legs, blobs)[0] == "gated"}
    hit, cut = derive_class_ranking(recs, paths, m, gated)
    reached = {r["path"] for r in cut}
    uni = [r for r in recs if r["kind"] == "class" and r["universal"] and r["name"] not in gated]
    inv = [r for r in recs if r["kind"] == "invariant" and any(selectable(a, paths, m) for a in r["anchors"])]
    left_off = [r for r in recs if r["path"] in reached
                or r["kind"] == "class" and r["universal"] and r["name"] in gated]
    counts = [sum(1 for h in hit if h[0] == t) for t in range(len(TIER_NAMES))]
    # The cut never splits a tier and never compacts the first one; universals sit outside the budget.
    full, shown = set(), 0
    for t, n in enumerate(counts):
        if n and (not shown or shown + n <= CHECKLIST_FULL_BUDGET):
            full.add(t)
            shown += n
        elif n:
            break
    head, moved = [INVARIANTS_UNPINNED], []
    if base:
        at_base, unparsed = load_records_at(root, m, base)
        if changed is None:
            now = {r["path"]: r["text"] for r in recs}
            then = {r["path"]: r["text"] for r in at_base}
            changed = {p for p in set(now) | set(then) if now.get(p) != then.get(p)} | set(unparsed)
        changed = set(normalise_paths(root, changed))
        moved = derive_moved_invariants(recs, at_base, changed, paths, m)
        inv = [r for r in at_base if r["kind"] == "invariant" and r["path"] not in changed
               and any(selectable(a, paths, m) for a in r["anchors"])]
        head = [INVARIANTS_AT_BASE.format(sha=base[:12], n=len(moved))]
        if unparsed:
            head.append(INVARIANTS_UNPARSED.format(n=len(unparsed), sha=base[:12], paths=" ".join(unparsed)))
    print(f"# recurring-bug-class checklist for {label or f'{len(paths)} path(s)'} ({len(paths)} {noun}(s))")
    print(f"# {len(hit)} class(es) selected by an anchor + {len(uni)} universal")
    names = ", ".join(r["name"] for r in left_off)
    print(f"# {len(left_off)} gated class(es) left off" + (f": {names}" if names else ""))
    print("# by anchor specificity: " + " · ".join(f"{n} {TIER_NAMES[t]}" for t, n in enumerate(counts))
          + "; a cut tier prints one line per class")
    for line in head:
        print(line)
    for r in uni:
        print(f"\n- [ ] {r['name']} (universal)\n      {r['description']}\n      {r['path']}")
    # Each item's first line ends with where the class bit (TOOL-dLinkedLibrary-105 S2), in both forms.
    for t, _, _, r, bit in hit:
        if t in full:
            print(f"\n- [ ] {r['name']} ({TIER_NAMES[t]}) · bit at {bit}\n      {r['description']}\n      {r['path']}")
        else:
            print(f"\n- [ ] {r['name']} ({TIER_NAMES[t]}) · {r['path']} · bit at {bit}")
    # Moved invariants are never ranked or cut: an item that widens a review is never compacted away.
    for r in moved:
        print(f"\n{MOVED_INVARIANT_ITEM.format(name=r['name'])}\n      {r['description']}\n      {r['path']}")
    # The block stays LAST: the review harness ends it at the first line not opening `- `.
    for line in render_by_design(inv):
        print(line)
    return 0


def cmd_for_names(root: str, conf: dict, names) -> int:
    """STDOUT IS THE CHECKLIST of exactly the named classes (TOOL-dFurnishedOrders-4 S3): every ungated
    universal as `cmd_for_paths` prints it, then each named class once, in the order given. Selection is
    by name, never by anchor. A name with no record, or whose record is not `kind: class`, raises `Problem`
    before anything prints, so an unknown name is never an empty checklist."""
    recs = records(root, conf["MEMORY_ROOT"])
    by_name = {r["name"]: r for r in recs}
    names = list(dict.fromkeys(names))
    for name in names:
        kind = by_name[name]["kind"] if name in by_name else None
        if kind != "class":
            raise Problem(f"gotchas: --for-names: {name}: "
                          + (f"its record is kind: {kind}, not a class" if kind else "no record carries this name"))
    legs = load_leg_names(root, conf) if any(r["kind"] == "class" and r["gate"] for r in recs) else None
    blobs = read_plant_blobs(root, recs)
    uni = [r for r in recs if r["kind"] == "class" and r["universal"] and r["name"] not in names
           and derive_gate_status(r, legs, blobs)[0] != "gated"]
    print(f"# recurring-bug-class checklist for {len(names)} named class(es) + {len(uni)} universal")
    for r, how in [(r, "universal") for r in uni] + [(by_name[n], "named") for n in names]:
        print(f"\n- [ ] {r['name']} ({how})\n      {r['description']}\n      {r['path']}")
    return 0


def derive_moved_invariants(recs: list, at_base: list, changed, paths, m: str) -> list:
    """The invariants a subject MOVED, to print as items (TOOL-aGraftedHelix-29): every record of kind
    `invariant` at either end whose path is in `changed`, and whose own path is one of `paths` or
    whose anchors at either end select one. The own-path clause is what keeps the anchors from
    deciding: under `--for-diff` a moved record's path is always one of `paths`, so a range cannot
    write anchors that keep its own ruling off its review. Named from the working tree's record where
    one exists, else from the base's; sorted by path. `m` is the memory root `selectable` excludes."""
    now = {r["path"]: r for r in recs if r["kind"] == "invariant"}
    then = {r["path"]: r for r in at_base if r["kind"] == "invariant"}
    out = []
    for p in sorted((set(now) | set(then)) & set(changed)):
        ends = [r for r in (now.get(p), then.get(p)) if r]
        if p in paths or any(selectable(a, paths, m) for r in ends for a in r["anchors"]):
            out.append(ends[0])
    return out


def resolve_range_base(root: str, rng: str) -> str:
    """The full sha a range DIFFS FROM (TOOL-aGraftedHelix-29): the merge base of `A...B`, the left side
    of `A..B`, and the revision itself for a single revision, an empty side read as `HEAD` as git
    reads it. A range or side opening `-` is refused before any git call, because git would read it
    as an option; a value git cannot resolve is a named `Problem`, never a traceback."""
    sep = "..." if "..." in rng else ".." if ".." in rng else None
    sides = [s or "HEAD" for s in rng.split(sep, 1)] if sep else [rng]
    if any(s.startswith("-") for s in [rng] + sides):
        raise Problem(f"gotchas: '{rng}' opens with '-', which git would read as an option — pass a "
                      f"range or a revision")
    try:
        if sep == "...":
            return run("git", "merge-base", sides[0], sides[1], cwd=root).strip()
        return run("git", "rev-parse", "--verify", sides[0] + "^{commit}", cwd=root).strip()
    except subprocess.CalledProcessError as exc:
        raise Problem(f"gotchas: '{rng}' does not resolve to a base commit — "
                      f"{((exc.stderr or '').strip().splitlines() or [f'git exited {exc.returncode}'])[0]}") from None


def render_by_design(inv: list) -> list:
    """The by-design block (I4): its head ALWAYS, `0` included, so a reader can tell "no invariant
    touched" from a kit that predates the block; then one line per selected invariant, built from the
    first paragraph of its `## Looks wrong` and `## Actually` sections."""
    out = ["", BY_DESIGN_HEAD.format(n=len(inv))]
    for r in inv:
        s = r["sections"]
        out.append(f"- {r['name']} — {' '.join(s.get('Looks wrong') or [])} → "
                   f"{' '.join(s.get('Actually') or [])} ({r['decision']})")
    return out


def cmd_for_diff(root: str, conf: dict, rng: str) -> int:
    """STDOUT IS THE CHECKLIST. Derives the paths from git, then delegates.

    `noun` keeps this caller's header BYTE-IDENTICAL to what it printed before the split. A refactor
    is not allowed to change existing output, and an arm asserts it rather than trusting it.

    The by-design block is read at the commit the range diffs from (TOOL-aGraftedHelix-29). A range
    opening `-` is refused before `git diff` sees it, since `--output=<file>` would write a file, and a
    range git refuses is a named `Problem` where it was a traceback.

    The touched set names BOTH sides of a rename (TOOL-aGraftedHelix-36 S1): porcelain `git diff`
    detects renames and names only the destination, which left a renamed invariant's base record
    outside `changed` and so inside the by-design block, exempting the very ruling the range moved.
    NUL-separated, so a path carrying a newline or a space is one entry.
    """
    if rng.startswith("-"):
        raise Problem(f"gotchas: '{rng}' opens with '-', which git would read as an option — pass a range")
    try:
        changed = [p for p in run("git", "diff", "--no-renames", "--name-only", "-z", rng, cwd=root).split("\0") if p]
    except subprocess.CalledProcessError as exc:
        raise Problem(f"gotchas: git diff cannot read the range '{rng}' — "
                      f"{((exc.stderr or '').strip().splitlines() or [f'git exited {exc.returncode}'])[0]}") from None
    if not changed:
        print(f"gotchas: {rng} touches no file — nothing to check")
        return 0
    base = resolve_range_base(root, rng)
    return cmd_for_paths(root, conf, changed, label=rng, noun="changed file", base=base, changed=changed)


# >>> run_tree_kill_py -- canonical copy: run_tree_kill.py in the gov lib dir (byte-identical; gated)
def run_tree_kill(proc):
    """Kill a timed-out child and what it started, then reap it: `taskkill /T` on Windows, the child's
    own process group on POSIX. Each step is best-effort, because the child may already be gone."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=30)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        proc.kill()
    except OSError:
        pass
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        pass
# <<< run_tree_kill_py


def run_bounded(argv: list, cwd: str, ceiling) -> int | None:
    """One observed run's return code, or None when it ran past `ceiling` seconds and its whole process
    tree was killed (TOOL-dLinkedLibrary-49 S2, TOOL-dLinkedLibrary-61 S2). OUTPUT THROUGH A FILE, NEVER
    A PIPE, as the run-gates kit's `regen.py#run_command` runs a bounded command: on Windows a pipe a
    grandchild holds kept the post-kill read waiting past the bound. The output is discarded. WHAT THIS
    DOES NOT CHECK: an MSYS orphan that escaped `taskkill /T` is left running, though the call returns."""
    with tempfile.TemporaryFile() as sink:
        proc = subprocess.Popen(argv, cwd=cwd, stdin=subprocess.DEVNULL, stdout=sink, stderr=subprocess.STDOUT,
                                **({} if os.name == "nt" else {"start_new_session": True}))
        try:
            return proc.wait(timeout=ceiling)
        except subprocess.TimeoutExpired:
            run_tree_kill(proc)
            return None


def derive_observe_verdict(clean, planted, ceiling) -> tuple:
    """`(verdict, reason)` for one observation by TOOL-dLinkedLibrary-49 §4's table: `clean` and
    `planted` are return codes, None for a run past the bound; `planted` is read only when `clean` is 0.
    Only a planted exit of 1, the house's failing status, is `refused`; 0 is `passed`; every other
    outcome is `unobservable` with the reason `--observe` prints, one string per row of 49's table: a
    clean run past the bound `clean past <n>s`, a planted one `past <n>s` (TOOL-dLinkedLibrary-64 S17)."""
    if clean is None:
        return "unobservable", f"clean past {ceiling}s"
    if clean == 0 and planted is None:
        return "unobservable", f"past {ceiling}s"
    if clean:
        return "unobservable", f"clean exit {clean}"
    if planted == 1:
        return "refused", ""
    if planted == 0:
        return "passed", ""
    return "unobservable", f"planted exit {planted}"


def resolve_observed_argv(argv: list) -> list:
    """A copy of `argv` whose leading `bash` is the kit's `corpus_ids.resolve_bash()` and whose leading
    `python` or `python3` is `sys.executable`, every other element unchanged (TOOL-dLinkedLibrary-67 S1):
    no observed run starts from a name `PATH` resolves, since on a Windows node with WSL a bare `bash` is
    the System32 launcher and runs the leg under another filesystem. `regen.py#run_command` is the
    precedent. A resolver failure is raised as this module's `Problem`, its text kept."""
    if not argv:
        return []
    head = argv[0]
    if head == "bash":
        mod = _load_corpus_ids()
        try:
            head = mod.resolve_bash()
        except mod.Problem as exc:  # the sibling's own Problem, a different class
            raise Problem(str(exc)) from None
    elif head in ("python", "python3"):
        head = sys.executable
    return [head, *argv[1:]]


def cmd_observe(root: str, conf: dict, target: str) -> int:
    """`--observe <class>|--all` (TOOL-dLinkedLibrary-24 S3): for each class carrying `gate:` and
    `planted:`, clone HEAD into a scratch directory under the temp root, run the leg's argv from the
    manifest there, its first word resolved by `resolve_observed_argv` (a resolver failure read
    `unobservable` with its text, nothing run), clean, then with the plant's index blob applied by `git apply`, and write the verdict
    into the record's `observed:` line. Each run is bounded by the leg row's `ceiling`, else
    `OBSERVE_CEILING`, and read by `derive_observe_verdict` (TOOL-dLinkedLibrary-49): `refused` only on a
    planted exit of 1 after a clean exit 0, `passed` on 0, and every other outcome, a plant that does
    not apply included, `unobservable` with its reason printed below the verdict line and not recorded.
    Every named plant is checked tracked, and every leg present, before any run. The working tree is
    never a leg's cwd."""
    import datetime
    from coverage_join import resolve_prefix_token  # the kit's carrier of the inlined resolver, beside this file
    from deviation_join import build_scratch_dir  # the kit's read-only-safe scratch directory

    m = conf["MEMORY_ROOT"]
    recs = [r for r in records(root, m) if r["kind"] == "class" and r["gate"] and r["planted"]
            and target in ("--all", r["name"])]
    if not recs:
        raise Problem(f"gotchas: --observe {target} names no class carrying both `gate:` and `planted:`")
    legs = load_leg_names(root, conf)
    if legs is None:
        raise Problem("gotchas: --observe reads a leg's argv from LEG_MANIFEST, which is blank")
    blobs = read_plant_blobs(root, recs)
    for r in recs:
        if r["gate"] not in legs:
            raise Problem(f"gotchas: {r['path']} gate `{r['gate']}` {REASON_ABSENT} — nothing ran")
        if r["planted"] not in blobs:
            raise Problem(f"gotchas: {r['path']} planted: {r['planted']} is not tracked — `git ls-files -s` "
                          f"does not list it, so nothing ran")
    troot = derive_install_prefix().rstrip("/")
    head = run("git", "rev-parse", "HEAD", cwd=root).strip()
    for r in recs:
        row = legs[r["gate"]]
        argv = [resolve_prefix_token(a, troot) for a in row.get("argv") or []]
        if not argv:
            raise Problem(f"gotchas: leg `{r['gate']}` carries no argv in LEG_MANIFEST")
        try:
            argv, unstartable = resolve_observed_argv(argv), ""   # resolved once, both runs reuse it
        except Problem as exc:
            unstartable = str(exc)
        plant = subprocess.run(["git", "cat-file", "blob", blobs[r["planted"]]], cwd=root,
                               capture_output=True, check=True).stdout
        ceiling = row.get("ceiling") or OBSERVE_CEILING
        try:
            if unstartable:
                # A run that cannot start reads `unobservable`, as 49's table reads every non-verdict outcome.
                verdict, why = "unobservable", unstartable
            else:
                # The kit's read-only-safe scratch: a clone's objects are read-only on Windows.
                with build_scratch_dir(prefix="gotchas-observe-") as scratch:
                    clone = os.path.join(scratch, "c")
                    run("git", "clone", "-q", "--no-checkout", root, clone)
                    run("git", "-c", "advice.detachedHead=false", "checkout", "-q", head, cwd=clone)
                    clean = run_bounded(argv, clone, ceiling)
                    ap = subprocess.run(["git", "apply"], cwd=clone, input=plant, capture_output=True) if clean == 0 else None
                    if ap is not None and ap.returncode:
                        verdict = "unobservable"
                        why = "git apply: " + ap.stderr.decode("utf-8", "replace").strip().replace("\n", " ")
                    else:
                        planted = run_bounded(argv, clone, ceiling) if ap is not None else None
                        verdict, why = derive_observe_verdict(clean, planted, ceiling)
                if why.startswith(("past ", "clean past ")):
                    why += f"\n    resolved: {argv[0]}"   # the head that ran past its bound
        except subprocess.CalledProcessError as exc:
            raise Problem(f"gotchas: --observe could not clone HEAD for {r['name']} — "
                          f"{(exc.stderr or '').strip() or f'git exited {exc.returncode}'}") from None
        except OSError as exc:
            raise Problem(f"gotchas: leg `{r['gate']}` could not start: {exc}") from None
        line = f"{verdict} {blobs[r['planted']][:8]} {derive_argv_hash(row)} {datetime.date.today().isoformat()}"
        path = os.path.join(root, r["path"])
        with open(path, "rb") as fh:
            raw = fh.read().decode("utf-8")
        text = raw.replace("\r\n", "\n")
        fm = FM_RE.match(text)
        keys = [k for k in fm.group(1).split("\n") if not k.startswith("observed:")] + [f"observed: {line}"]
        text = text[:fm.start(1)] + "\n".join(keys) + text[fm.end(1):]
        write(path, text.replace("\n", "\r\n") if "\r\n" in raw else text)
        print(f"observed — {r['name']} · {r['gate']} · {verdict}")
        if why:
            print(f"    {why}")
    return 0


# ----------------------------------------------------------------------------------------- selftest
def _rec(name, desc, body, kind=None, universal=None, indent=False):
    fm = [f"name: {name}", f"description: {desc}"]
    if kind:
        fm.append(f"kind: {kind}")
    if universal is not None:
        fm.append(f"universal: {'true' if universal else 'false'}")
    if indent:
        fm.append("  nested: dropped-without-a-word")
    return "---\n" + "\n".join(fm) + "\n---\n\n" + body


def _scratch(tmp: str, recs: dict, extra=None):
    PFX = derive_install_prefix()   # TOOL-aRepatriatedFork-28
    # On master, PINNED (TOOL-dGroundRules-9): check 19's universal budget obeys the policy kit's size
    # switch, read at the landed revision, which with no remote is local main, so a fixture with no
    # main refuses as before whatever the node's init.defaultBranch says.
    run("git", "-c", "init.defaultBranch=master", "init", "-q", "--template=", ".", cwd=tmp)
    write(os.path.join(tmp, ".memory-tree.conf"),
          'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nUNIVERSAL_BUDGET="1"\n')
    write(os.path.join(tmp, "memory", "HYGIENE.md"), "sentinel\n")
    write(os.path.join(tmp, "memory", "README.md"), "# r\n")
    # A POPULATED append-only area: check 19's inert arm can only fire when an anchor is able to
    # reach one, so on a tree with an empty append-only area the rule ships green forever.
    write(os.path.join(tmp, "memory", "DECISIONS.md"), "# d\n\n- ARCH-tOne-1 · a decision\n")
    write(os.path.join(tmp, "memory", "archive", "OLD.2026-01-01.md"), "frozen\n")
    write(os.path.join(tmp, PFX, "some-gate.sh"), "#!/usr/bin/env bash\n")
    write(os.path.join(tmp, "deep", "nested", "some-gate.sh"), "#!/usr/bin/env bash\n")
    for name, text in recs.items():
        write(os.path.join(tmp, "memory", "gotchas", name), text)
    for rel, text in (extra or {}).items():
        write(os.path.join(tmp, rel), text)
    run("git", "add", "-A", cwd=tmp)
    run("git", "commit", "-q", "-m", "f", "--no-verify", cwd=tmp)
    return load_conf(tmp)


def derive_install_prefix() -> str:
    """The install prefix WITH its trailing slash, derived from where this file sits and empty at a
    root install. Every fixture and host path the self-test builds is spelled through it, never
    through a literal prefix (TOOL-aRepatriatedFork-28)."""
    import pathlib
    here = pathlib.Path(__file__).resolve().parent
    for anc in here.parents:
        if (anc / ".git").exists():
            rel = here.parent.relative_to(anc).as_posix()
            return "" if rel == "." else rel + "/"
    raise SystemExit(f"{pathlib.Path(__file__).name}: not inside a git repository, so there is no "
                     "install prefix to derive")


def cmd_selftest() -> int:
    PFX = derive_install_prefix()   # TOOL-aRepatriatedFork-28
    import io
    import contextlib

    fails = []

    def arm(label, want, fn):
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = fn()
            got = buf.getvalue() + f"[rc={rc}]"
        except Problem as exc:
            got = str(exc)
        except Exception as exc:  # noqa: BLE001 — a traceback here IS the finding
            got = f"UNEXPECTED {type(exc).__name__}: {exc}"
        ok = (want in got) if want else ("[rc=0]" in got)
        print(("arm ok    " if ok else "arm FAIL  ") + label + ("" if ok else f" — expected {want!r}, got: {got.strip()}"))
        if not ok:
            fails.append(label)

    GOOD = _rec("good-class", "a real class", f"Fires on `{PFX}some-gate.sh`. Gated by the hygiene gate.\n")
    with tempfile.TemporaryDirectory() as base:
        t = os.path.join(base, "clean"); os.makedirs(t)
        c = _scratch(t, {"good-class.md": GOOD})
        cmd_write(t, c)
        run("git", "add", "-A", cwd=t); run("git", "commit", "-q", "-m", "idx", "--no-verify", cwd=t)
        arm("a rendered catalogue is clean", None, lambda: cmd_check(t, c))

        # 17 — freshness.
        write(os.path.join(t, "memory", "gotchas", "INDEX.md"), "hand-edited\n")
        arm("check 17 catches a stale INDEX", "INDEX.md is stale", lambda: cmd_check(t, c))

        # 18 — the prose demand is retired (TOOL-dLinkedLibrary-24 AC13): a class that neither names a gate
        # nor says it has none is clean. RED against the `declares()` arm, which redded it.
        t2 = os.path.join(base, "nogate"); os.makedirs(t2)
        c2 = _scratch(t2, {"x.md": _rec("x", "d", f"Fires on `{PFX}some-gate.sh`. Nothing said about a gate.\n")})
        cmd_write(t2, c2); run("git", "add", "-A", cwd=t2); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=t2)
        arm("check 18 no longer asks a class to name a gate in prose", None, lambda: cmd_check(t2, c2))

        # 19 — inert anchors, and the unanchored case.
        t3 = os.path.join(base, "inert"); os.makedirs(t3)
        c3 = _scratch(t3, {"i.md": _rec("i", "d", "Only ever touches `memory/archive/OLD.2026-01-01.md`. Gated by nothing.\n")})
        cmd_write(t3, c3); run("git", "add", "-A", cwd=t3); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=t3)
        arm("check 19 catches INERT anchors", "has INERT anchors", lambda: cmd_check(t3, c3))
        t4 = os.path.join(base, "unanch"); os.makedirs(t4)
        c4 = _scratch(t4, {"u.md": _rec("u", "d", "Applies everywhere. No machine gate.\n")})
        cmd_write(t4, c4); run("git", "add", "-A", cwd=t4); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=t4)
        arm("check 19 catches an unanchored non-universal record", "derives no anchor",
            lambda: cmd_check(t4, c4))
        t5 = os.path.join(base, "uni"); os.makedirs(t5)
        c5 = _scratch(t5, {"u.md": _rec("u", "d", "Applies everywhere. No machine gate.\n", universal=True)})
        cmd_write(t5, c5); run("git", "add", "-A", cwd=t5); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=t5)
        arm("a universal record needs no anchor", None, lambda: cmd_check(t5, c5))

        # ---- TOOL-dFurnishedOrders-4 AC2 --for-names: by name, never by anchor. RED with the mode handed to
        # ---- `cmd_for_paths`, which selects nothing by a bare name and exits 0 on an unknown one.
        tn = os.path.join(base, "names"); os.makedirs(tn)
        cn = _scratch(tn, {"good-class.md": GOOD,
                           "other-class.md": _rec("other-class", "d", f"Fires on `{PFX}some-gate.sh`. No machine gate.\n"),
                           "uni-class.md": _rec("uni-class", "d", "Applies everywhere. No machine gate.\n", universal=True),
                           "old-class.md": _rec("old-class", "d", "Gone.\n", kind="superseded")})
        arm("TOOL-dFurnishedOrders-4 --for-names prints the named class", "\n- [ ] good-class (named)\n      a real class\n"
            "      memory/gotchas/good-class.md\n[rc=0]", lambda: cmd_for_names(tn, cn, ["good-class"]))
        arm("TOOL-dFurnishedOrders-4 --for-names prints every universal first", "# recurring-bug-class checklist for 1 named "
            "class(es) + 1 universal\n\n- [ ] uni-class (universal)\n", lambda: cmd_for_names(tn, cn, ["good-class"]))

        def run_unnamed():
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                cmd_for_names(tn, cn, ["good-class"])
            print(out.getvalue())
            return 0 if "good-class (named)" in out.getvalue() and "other-class" not in out.getvalue() else 1
        arm("TOOL-dFurnishedOrders-4 --for-names leaves off an unnamed class anchored on the same path", None, run_unnamed)
        arm("TOOL-dFurnishedOrders-4 --for-names refuses an unknown name", "gotchas: --for-names: no-such-class: no record "
            "carries this name", lambda: cmd_for_names(tn, cn, ["good-class", "no-such-class"]))
        arm("TOOL-dFurnishedOrders-4 --for-names refuses a record that is no class", "gotchas: --for-names: old-class: its "
            "record is kind: superseded, not a class", lambda: cmd_for_names(tn, cn, ["old-class"]))

        # 19 — the dead-anchor ADVISORY (TOOL-aMendedFleet-23): one live anchor, one dead, exit 0.
        td = os.path.join(base, "dead"); os.makedirs(td)
        cd = _scratch(td, {"d.md": _rec("d", "d", f"Fires on `{PFX}some-gate.sh` and `no/such/thing.sh`. "
                                                  "Gated by the hygiene gate.\n")})
        cmd_write(td, cd); run("git", "add", "-A", cwd=td); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=td)
        arm("check 19 advises on a dead anchor and keeps exit 0",
            "HYGIENE advisory check 19: 1 of 2 anchor(s) in 1 class record(s) select no tracked path — "
            "gotchas.py --report lists them\n[rc=0]", lambda: cmd_check(td, cd))
        arm("--report lists the dead anchor under its record",
            "dead anchors     : 1 of 2 in 1 class record(s)\n    memory/gotchas/d.md\n        no/such/thing.sh\n",
            lambda: cmd_report(td, cd))
        # TOOL-dLinkedLibrary-105 AC2: every anchor dead and not gated — the class can never fire, so red.
        # RED with S4's arm dropped from `cmd_check`, which leaves only the advisory at exit 0.
        tnf = os.path.join(base, "never-fires"); os.makedirs(tnf)
        cnf = _scratch(tnf, {"nf.md": _rec("nf", "d", "Fires on `no/such/thing.sh`. Gated by the hygiene gate.\n")})
        cmd_write(tnf, cnf); run("git", "add", "-A", cwd=tnf); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=tnf)
        arm("TOOL-dLinkedLibrary-105 AC2: check 19 reds a class whose every anchor selects no tracked path",
            "HYGIENE check 19: memory/gotchas/nf.md has no anchor that selects a tracked path and is not gated",
            lambda: cmd_check(tnf, cnf))

        # the universal BUDGET.
        t6 = os.path.join(base, "budget"); os.makedirs(t6)
        c6 = _scratch(t6, {
            "u1.md": _rec("u1", "d", "Everywhere. No machine gate.\n", universal=True),
            "u2.md": _rec("u2", "d", "Everywhere too. No machine gate.\n", universal=True)})
        cmd_write(t6, c6); run("git", "add", "-A", cwd=t6); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=t6)
        arm("the universal budget is enforced", "against a budget of 1", lambda: cmd_check(t6, c6))

        # front matter: an indented key is NAMED, not dropped.
        t7 = os.path.join(base, "indent"); os.makedirs(t7)
        c7 = _scratch(t7, {"n.md": _rec("n", "d", f"Body cites `{PFX}some-gate.sh`. No machine gate.\n", indent=True)})
        arm("an indented front-matter key is named", "keys live at COLUMN 0", lambda: cmd_check(t7, c7))
        # TOOL-dLinkedLibrary-25 S8: the retired `note` kind is refused naming the record and its remedy.
        t7n = os.path.join(base, "notekind"); os.makedirs(t7n)
        c7n = _scratch(t7n, {"n.md": _rec("n", "d", f"Body cites `{PFX}some-gate.sh`. No machine gate.\n", kind="note")})
        arm("a `kind: note` record is refused, naming `kind: class`", "n.md: kind 'note' is retired — write `kind: class`",
            lambda: cmd_check(t7n, c7n))

        # ---- the THREE CARRIED HARVEST DEFECTS. Each is asserted as OBSERVED behaviour so that a
        # ---- future "fix" fails loudly and has to be made deliberately.
        d1 = ANCHOR_RE.findall("a `Class::method` reference\n")
        arm("harvest defect 1: `::` inside backticks harvests to nothing", "[rc=0]",
            lambda: 0 if d1 == [] else 1)
        # Defect 2 is the one this implementation does NOT share, and the arm says so rather than
        # asserting upstream's behaviour out of deference. Upstream's token pattern required a
        # non-empty tail after the slash, so a directory-only kit token harvested to nothing and a record
        # written that way was silently unanchored. Here the tail may be empty, the directory token
        # IS harvested, and it selects everything beneath it. The arm pins the DIFFERENCE, so a
        # future tightening of the pattern reintroduces the upstream defect loudly.
        d2 = ANCHOR_RE.findall(f"a directory `{PFX}{HERE.name}/` reference\n")
        arm("harvest defect 2 does NOT apply here: a trailing slash harvests the directory", "[rc=0]",
            lambda: 0 if d2 == [f"{PFX}{HERE.name}/"] else 1)
        arm("...and that directory anchor selects everything beneath it", "[rc=0]",
            lambda: 0 if selectable(f"{PFX}{HERE.name}/", [f"{PFX}{HERE.name}/gotchas.py"], "memory")
            == {f"{PFX}{HERE.name}/gotchas.py"} else 1)
        paths = [f"{PFX}some-gate.sh", "deep/nested/some-gate.sh", "memory/README.md"]
        sel = selectable("some-gate.sh", paths, "memory")
        arm("harvest defect 3: a basename selects tree-wide", "[rc=0]",
            lambda: 0 if sel == {f"{PFX}some-gate.sh", "deep/nested/some-gate.sh"} else 1)
        arm("the catalogue never selects itself", "[rc=0]",
            lambda: 0 if selectable("INDEX.md", ["memory/gotchas/INDEX.md"], "memory") == set() else 1)

        # A failure crossing the corpus_ids boundary is NAMED, not a traceback. The sibling raises
        # its OWN Problem class, which this module's `except Problem` cannot catch — two classes
        # with one name are two classes, and the first run of this arm printed a WinError stack out
        # of a hygiene gate.
        t9 = os.path.join(base, "boundary"); os.makedirs(t9)
        c9 = _scratch(t9, {"g.md": GOOD})
        cmd_write(t9, c9); run("git", "add", "-A", cwd=t9); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=t9)
        old_bash = os.environ.get("GOV_BASH")
        os.environ["GOV_BASH"] = os.path.join(base, "no-such-bash")
        try:
            arm("a failure crossing the corpus_ids boundary is named, not a traceback",
                "could not ask corpus_ids", lambda: cmd_check(t9, c9))
        finally:
            if old_bash is None:
                del os.environ["GOV_BASH"]
            else:
                os.environ["GOV_BASH"] = old_bash

        # --for-diff: anchors that intersect, plus universal, and nothing else.
        t8 = os.path.join(base, "diff"); os.makedirs(t8)
        c8 = _scratch(t8, {
            "hit.md": _rec("hit", "d", f"Fires on `{PFX}some-gate.sh`. Gated by the hygiene gate.\n"),
            "miss.md": _rec("miss", "d", "Fires on `memory/README.md`. Gated by the hygiene gate.\n"),
            "uni.md": _rec("uni", "d", "Everywhere. No machine gate.\n", universal=True),
            "retired.md": _rec("retired", "d", f"A superseded class. Touches `{PFX}some-gate.sh`. No machine gate.\n",
                               kind="superseded")})
        cmd_write(t8, c8); run("git", "add", "-A", cwd=t8); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=t8)
        write(os.path.join(t8, PFX, "some-gate.sh"), "#!/usr/bin/env bash\n# edited\n")
        run("git", "add", "-A", cwd=t8); run("git", "commit", "-q", "-m", "edit", "--no-verify", cwd=t8)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cmd_for_diff(t8, c8, "HEAD~1..HEAD")
        text = out.getvalue()
        arm("--for-diff emits the anchored hit", "[rc=0]", lambda: 0 if "- [ ] hit" in text else 1)
        arm("--for-diff emits every universal record", "[rc=0]", lambda: 0 if "- [ ] uni (universal)" in text else 1)
        arm("--for-diff omits a record whose anchors miss", "[rc=0]", lambda: 0 if "- [ ] miss" not in text else 1)

        # ---- --for-paths: the same predicate, reached without a diff --------------------------------
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cmd_for_paths(t8, c8, [f"{PFX}some-gate.sh"])
        ptext = out.getvalue()
        arm("--for-paths emits the anchored hit", "[rc=0]", lambda: 0 if "- [ ] hit" in ptext else 1)
        arm("--for-paths omits a record whose anchors miss", "[rc=0]",
            lambda: 0 if "- [ ] miss" not in ptext else 1)

        # THE ARM THAT FAILS WITHOUT normalise_paths. `os.path.basename` is platform-dependent, so a
        # backslash path matches on Windows and silently does not on POSIX. A path-based verb is the
        # FIRST caller that can receive one — git diff emits none — so this is the only place the split
        # is reachable at all, and CI is the side that would have been silently wrong.
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cmd_for_paths(t8, c8, [f"{PFX}some-gate.sh".replace("/", "\\")])
        btext = out.getvalue()
        arm("--for-paths reads a backslash path identically to a forward-slash one", "[rc=0]",
            lambda: 0 if btext == ptext else 1)

        # An ABSOLUTE path under the catalogue must not defeat the self-exclusion, which is a
        # repo-relative prefix test: without normalisation the catalogue starts selecting itself.
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cmd_for_paths(t8, c8, [os.path.join(t8, "memory", "gotchas", "INDEX.md")])
        atext = out.getvalue()
        arm("--for-paths: an absolute catalogue path does not select the catalogue", "[rc=0]",
            lambda: 0 if "- [ ] hit" not in atext and "- [ ] miss" not in atext else 1)

        arm("--for-paths refuses a path that selects the whole tree", "selects the whole tree",
            lambda: cmd_for_paths(t8, c8, ["."]))
        arm("--for-diff omits a non-class record", "[rc=0]", lambda: 0 if "- [ ] retired" not in text else 1)

        # ---- TOOL-aMendedFleet-16: order by anchor specificity, cut in whole tiers ------------------
        # File names put the catalogue in the REVERSE of tier order, so catalogue order reds the arm.
        tgt = f"{PFX}sub/target.sh"
        G = "Gated by the hygiene gate.\n"
        three = {"a-base.md": _rec("a-base", "d", f"Fires on `elsewhere/target.sh`. {G}"),
                 "b-dir.md": _rec("b-dir", "d", f"Fires on `{PFX}sub/`. {G}"),
                 "c-path.md": _rec("c-path", "d", f"Fires on `{tgt}`. {G}"),
                 "u.md": _rec("u", "d", "Everywhere. No machine gate.\n", universal=True)}
        cut = {f"p{i}.md": _rec(f"p{i}", "d", f"Fires on `{tgt}`. {G}") for i in (1, 2)}
        cut.update({f"d{i:02}.md": _rec(f"d{i:02}", "d", f"Fires on `{PFX}sub/`. {G}") for i in range(1, 12)})
        want3 = ["- [ ] u (universal)", f"- [ ] c-path (path) · bit at {tgt}", f"- [ ] b-dir (directory) · bit at {PFX}sub/",
                 "- [ ] a-base (basename) · bit at elsewhere/target.sh"]
        wantc = ([f"- [ ] p1 (path) · bit at {tgt}", f"- [ ] p2 (path) · bit at {tgt}"]
                 + [f"- [ ] d{i:02} (directory) · memory/gotchas/d{i:02}.md · bit at {PFX}sub/" for i in range(1, 12)])
        for tag, recs_, want in (("three tiers", three, want3), ("2 path + 11 directory", cut, wantc)):
            tt = os.path.join(base, tag.replace(" ", "-").replace("+", "")); os.makedirs(tt)
            ct = _scratch(tt, recs_, {tgt: "#!/usr/bin/env bash\n"})
            write(os.path.join(tt, tgt), "#!/usr/bin/env bash\n# edited\n")
            run("git", "add", "-A", cwd=tt); run("git", "commit", "-q", "-m", "edit", "--no-verify", cwd=tt)
            for verb in ("--for-diff", "--for-paths"):
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    if verb == "--for-diff":
                        cmd_for_diff(tt, ct, "HEAD~1..HEAD")
                    else:
                        cmd_for_paths(tt, ct, [tgt])
                got = [ln for ln in out.getvalue().split("\n") if ln.startswith("- [ ] ")]
                arm(f"{verb} ranks by specificity and cuts whole tiers: {tag}", "[rc=0]",
                    lambda got=got, want=want: 0 if got == want else 1)
        arm("the third header line counts each tier", "# by anchor specificity: 2 path · 11 directory · "
            "0 basename · 0 record; a cut tier prints one line per class", lambda: cmd_for_paths(tt, ct, [tgt]))

        # ---- TOOL-dLinkedLibrary-105 AC1: a class anchored only on a build record under the memory root
        # ---- ranks last, at tier `record`, behind a tool-path class, and each item ends with the anchor
        # ---- that ranked it. RED with `derive_anchor_tier`'s record arm dropped (the record reads `path`)
        # ---- or with the `bit at` suffix dropped.
        rec_p = "memory/builds/bOne/reviews/r.md"
        trec = os.path.join(base, "record-tier"); os.makedirs(trec)
        crec = _scratch(trec, {"a-rec.md": _rec("a-rec", "d", f"Bit on `{rec_p}`. {G}"),
                               "b-tool.md": _rec("b-tool", "d", f"Fires on `{tgt}`. {G}")}, {rec_p: "r\n", tgt: "x\n"})
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cmd_for_paths(trec, crec, [rec_p, tgt])
        rtext = out.getvalue()
        arm("TOOL-dLinkedLibrary-105 AC1: a record-path anchor ranks last at `record`, each item `bit at` its anchor",
            "[rc=0]", lambda: (print(rtext), 0 if [ln for ln in rtext.split("\n") if ln.startswith("- [ ] ")]
                               == [f"- [ ] b-tool (path) · bit at {tgt}", f"- [ ] a-rec (record) · bit at {rec_p}"]
                               and "\n# by anchor specificity: 1 path · 0 directory · 0 basename · 1 record;" in rtext
                               else 1)[1])

        # ---- TOOL-aGraftedHelix-3: the invariant kind (I5), its check 18/19 arms, and the by-design
        # ---- block (I4). The decision `ARCH-tOne-1` is DEFINED by the fixture's decision-log row, so
        # ---- the clean arms resolve it through the real walk rather than a stubbed set.
        conf_text = 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nUNIVERSAL_BUDGET="1"\n'
        legs = {".memory-tree.conf": conf_text + 'LEG_MANIFEST="legs.json"\n',
                "legs.json": '[{"name": "fixture leg"}]\n'}

        def build_invariant(name, over=None, decision="ARCH-tOne-1", universal=False):
            secs = {"Looks wrong": f"It looks wrong in `{PFX}some-gate.sh`.", "Actually": "It is the ruling.",
                    "Do": "Keep it.", "Do not": "Change it.", "Guarded by": "no machine gate"}
            secs.update(over or {})
            fm = [f"name: {name}", "description: an invariant", "kind: invariant"]
            fm += [f"decision: {decision}"] if decision else []
            fm += ["universal: true"] if universal else []
            return ("---\n" + "\n".join(fm) + "\n---\n\n" +
                    "".join(f"## {h}\n{t}\n\n" for h, t in secs.items() if t is not None))

        def build_tree(label, recs, extra=None):
            t = os.path.join(base, label); os.makedirs(t)
            c = _scratch(t, recs, extra)
            cmd_write(t, c); run("git", "add", "-A", cwd=t); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=t)
            return t, c

        # ---- TOOL-aHastenedSweep-4 AC1 AC2: `--check-with-ids` frames each verb's own output and exit
        # ---- code, corpus_ids first, and the two verbs walk once. Checks 13-16 are clean and check 19
        # ---- reds an unanchored class, so RED with the frame's rc fields swapped; and RED with the verb's `_WALK_MEMO = {}`
        # ---- removed, which takes three `git ls-files` calls of the loaded corpus_ids where one walk takes two.
        tw, _cw = build_tree("with-ids", {
            "x.md": _rec("x", "d", "Applies nowhere in particular, and names no path.\n"),
            "inv.md": build_invariant("inv")},
            {".memory-tree.conf": conf_text + 'CHARTER="AGENTS.md"\n',
             # The orphan waiver, empty, arms checks 13 and 14 (TOOL-dWitnessedBar-17 S4).
             "memory/project/id-orphan-waiver.txt": "",
             "AGENTS.md": "# charter\n\nRead `memory/README.md` first.\n"})

        def run_framed(loader):
            """`cmd_check_with_ids` in `tw` with `loader` as its corpus_ids loader: the captured frames."""
            buf, real, here = io.StringIO(), _load_corpus_ids, os.getcwd()
            os.chdir(tw)
            globals()["_load_corpus_ids"] = loader
            try:
                with contextlib.redirect_stdout(buf):
                    cmd_check_with_ids()
            finally:
                globals()["_load_corpus_ids"] = real
                os.chdir(here)
            return buf.getvalue()

        def run_alone(verb, argv):
            out, err, here = io.StringIO(), io.StringIO(), os.getcwd()
            os.chdir(tw)
            try:
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    rc = verb(argv)
            finally:
                os.chdir(here)
            return f"{err.getvalue()}{out.getvalue()}\x1d{rc}\n"

        def load_with_main(fn):
            """A loader whose corpus_ids has `main` replaced by `fn`, so `fn` runs in the per-verb loop."""
            mod = _load_corpus_ids()
            mod.main = fn
            return lambda: mod

        def check_framed_with_ids():
            calls, real = [], _load_corpus_ids

            def load_counted():
                mod = real()
                inner = mod.run

                def run_counted(*argv, cwd=None):
                    if argv[:2] == ("git", "ls-files"):
                        calls.append(argv)
                    return inner(*argv, cwd=cwd)
                mod.run = run_counted
                return mod

            text = run_framed(load_counted)
            want = run_alone(real().main, ["corpus_ids.py", "--check"]) + run_alone(main, ["gotchas.py", "--check"])
            rcs = re.findall(r"\x1d([0-9]+)\n", text)
            print("with-ids", *rcs, "same" if text == want else "DIFFERENT", "· ls-files", len(calls))
            return 0
        arm("--check-with-ids frames corpus_ids then gotchas with each verb's own rc, over one walk",
            "with-ids 0 1 same · ls-files 2", check_framed_with_ids)

        # ---- TOOL-aHastenedSweep-6 AC3: a verb's stderr leads its frame, then its stdout, at its own rc.
        # ---- RED with `err.getvalue()` dropped from the frame write, or with stdout put ahead of it.
        # The arm runs the frames itself, so a raise escaping the per-verb loop reads UNEXPECTED here.
        alone = run_alone(main, ["gotchas.py", "--check"])
        arm("--check-with-ids frames a verb's stderr ahead of its stdout, at the verb's rc",
            "with-ids err-first 3 · second same",
            lambda: (lambda f: print(
                "with-ids", "err-first" if f[:1] == [("with-ids stderr line\nwith-ids stdout line\n", "3")]
                else f"frame-one {f[:1]!r}", f[0][1] if f else "-", "· second",
                "same" if len(f) == 2 and "%s\x1d%s\n" % f[1] == alone else "DIFFERENT") or 0)(
                re.findall(r"(.*?)\x1d([0-9]+)\n", run_framed(load_with_main(
                    lambda argv: print("with-ids stderr line", file=sys.stderr) or print("with-ids stdout line") or 3)),
                    re.S)))

        # ---- TOOL-aHastenedSweep-6 AC4: a verb that raises in the per-verb loop is framed as the
        # ---- in-process traceback at rc 1, and the next verb still runs. RED with `traceback.print_exc()`
        # ---- moved after the redirect; with `except Exception` narrowed, the arm reads UNEXPECTED.
        arm("--check-with-ids frames a raising verb as its in-process traceback at rc 1, then runs the next",
            "with-ids raise 1 traceback · second same",
            lambda: (lambda f: print(
                "with-ids raise", f[0][1] if f else "-",
                "traceback" if ((tb := f[0][0] if f else "").startswith("Traceback (most recent call last):")
                                and "in cmd_check_with_ids" in tb
                                and "RuntimeError: staged in the with-ids arm" in tb and "in <module>" not in tb)
                else f"NO-TRACEBACK {tb[:80]!r}",
                "· second", "same" if len(f) == 2 and "%s\x1d%s\n" % f[1] == alone else "DIFFERENT") or 0)(
                re.findall(r"(.*?)\x1d([0-9]+)\n", run_framed(load_with_main(
                    lambda argv: (_ for _ in ()).throw(RuntimeError("staged in the with-ids arm")))), re.S)))

        ti, ci = build_tree("inv", {"inv.md": build_invariant("inv-one")})
        arm("an invariant with five sections, a defined decision and a declared guard is clean", None,
            lambda: cmd_check(ti, ci))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cmd_for_paths(ti, ci, [f"{PFX}some-gate.sh"])
        itext = out.getvalue()
        want_line = f"- inv-one — It looks wrong in `{PFX}some-gate.sh`. → It is the ruling. (ARCH-tOne-1)"
        arm("--for-paths ends with the by-design block on a hit", "[rc=0]",
            lambda: 0 if itext.rstrip("\n").endswith(BY_DESIGN_HEAD.format(n=1) + "\n" + want_line) else 1)
        arm("...and the invariant is never a checklist item", "[rc=0]", lambda: 0 if "- [ ] inv-one" not in itext else 1)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cmd_for_paths(ti, ci, ["memory/README.md"])
        mtext = out.getvalue()
        arm("--for-paths prints the 0 header on a miss", "[rc=0]",
            lambda: 0 if mtext.rstrip("\n").endswith(BY_DESIGN_HEAD.format(n=0)) else 1)

        # The two announcements: printed at exit 0, never a red.
        tb, cb = build_tree("inv-blank", {"b.md": build_invariant("b", over={"Guarded by": "`fixture leg`"})})
        arm("a leg-name guard under a blank LEG_MANIFEST is announced and exits 0",
            "LEG_MANIFEST is blank, so a token that is not a tracked path cannot be checked against a leg name\n[rc=0]",
            lambda: cmd_check(tb, cb))
        real_load = load_defined_ids
        globals()["load_defined_ids"] = lambda root: real_load(root, grammar_dir=os.path.join(base, "no-grammar"))
        try:
            arm("an absent id-grammar kit is announced NOT resolved and exits 0",
                "decision ARCH-tOne-1 NOT resolved — the id grammar lives in id_grammar.py, which is "
                "not installed beside this module\n[rc=0]", lambda: cmd_check(ti, ci))
        finally:
            globals()["load_defined_ids"] = real_load
        # PLAY-dOrderedCharter-17 AC2: check 18's grammar is this kit's own, so a tree with no recall
        # kit still resolves ids — an undefined decision reds by name, and nothing is announced absent.
        tn, cn = build_tree("inv-norecall", {"n.md": build_invariant("n", decision="ARCH-tNone-9")})
        # PLAY-dOrderedCharter-70 S18: run from a COPY of this kit with no memory-recall sibling, so an import that
        # regains the recall kit fails here rather than resolving against the real install beside this file.
        import shutil
        here = os.path.dirname(os.path.abspath(__file__))  # the copy sits at this kit's last two segments
        kit_copy = os.path.join(tn, os.path.basename(os.path.dirname(here)), os.path.basename(here))
        # the whole kit, not its *.py alone: corpus_ids asks check-memory-hygiene.sh for its sets
        shutil.copytree(here, kit_copy,
                        ignore=shutil.ignore_patterns("__pycache__"))

        def run_kit_copy():
            p = subprocess.run([sys.executable, os.path.join(kit_copy, "gotchas.py"), "--check"], cwd=tn,
                               capture_output=True, text=True, encoding="utf-8")
            print(p.stdout + p.stderr, end="")
            return p.returncode
        arm("with no recall kit, check 18 reds an undefined decision by name", "names decision ARCH-tNone-9, "
            "which no record in this corpus defines", run_kit_copy)
        arm("...and announces no grammar kit absent", "[rc=0]",
            lambda: 0 if load_defined_ids(tn)[1] is None else 1)

        # A leg name resolves through a fixture manifest, and the reds a SET manifest makes possible.
        tl, cl = build_tree("inv-leg", {"l.md": build_invariant("l", over={"Guarded by": "`fixture leg`"})}, legs)
        arm("a leg name in the LEG_MANIFEST fixture resolves", None, lambda: cmd_check(tl, cl))
        # TOOL-dLinkedLibrary-52 AC15, the `class-tag` arm: a leg tagging `class.x` while x's `gate:` names another
        # leg reds, and so does a tag naming no class. RED with `check_class_tags`' call dropped from `cmd_check`.
        gated_x = ("---\nname: x\ndescription: d\ngate: other leg\n---\n\n"
                   f"Fires on `{PFX}some-gate.sh`. It is gated by `other leg`.\n")
        tagged = {".memory-tree.conf": conf_text + 'LEG_MANIFEST="legs.json"\n',
                  "legs.json": '[{"name": "fixture leg", "tests": ["class.x", "class.y"]}, {"name": "other leg"}]\n'}
        tt, ct = build_tree("class-tag", {"x.md": gated_x}, tagged)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            trc = cmd_check(tt, ct)
        ttext = out.getvalue()
        arm("class-tag: a `class.x` tag on a leg x's `gate:` does not name reds", "[rc=0]",
            lambda: 0 if trc == 1 and "leg `fixture leg` tests `class.x`, whose memory/gotchas/x.md `gate:` names "
                         "`other leg`" in ttext and "tests `class.y`, which no class record names" in ttext else 1)
        arm("class-tag: --report counts x as leg-named", "leg-named classes — 1: x\n", lambda: cmd_report(tt, ct))
        tr, cr = build_tree("inv-red", {
            "dec.md": build_invariant("dec", decision="ARCH-tNone-9"),
            "sec.md": build_invariant("sec", over={"Do not": None}),
            "path.md": build_invariant("path", over={"Guarded by": f"`{PFX}no-such-gate.sh`"}),
            "leg.md": build_invariant("leg", over={"Guarded by": "`no such leg`"}),
            "una.md": build_invariant("una", over={"Looks wrong": "It looks wrong."}),
            "uni.md": build_invariant("uni", universal=True),
            "ine.md": build_invariant("ine", over={"Looks wrong": "It reads `memory/DECISIONS.md`."})}, legs)
        # ONE check run over the seven offenders, each arm reading its own line out of it: a walk per arm
        # would cost seven corpus passes to ask one question.
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rrc = cmd_check(tr, cr)
        rtext = out.getvalue()
        for label, want in (
                ("check 18 reds an unresolved decision", "dec.md names decision ARCH-tNone-9, which no record"),
                ("check 18 reds a missing section", "sec.md has no non-empty `## Do not` section"),
                ("check 18 reds a guard path that is not tracked", f"path.md guard `{PFX}no-such-gate.sh` is neither"),
                ("check 18 reds a leg name the manifest lacks", "leg.md guard `no such leg` is neither"),
                ("check 19 reds an unanchored invariant", "una.md derives no anchor"),
                ("check 19 reds a universal invariant", "uni.md is an invariant marked universal"),
                ("check 19 reds an invariant anchored only on the decision log", "ine.md has INERT anchors")):
            arm(label, want, lambda: (print(rtext, end=""), rrc)[1])

        # A SET manifest naming a missing file: the PROCESS prints one HYGIENE line, never a traceback.
        tm, _ = build_tree("inv-missing", {"m.md": build_invariant("m", over={"Guarded by": "`fixture leg`"})},
                           {".memory-tree.conf": conf_text + 'LEG_MANIFEST="missing.json"\n'})
        pm = subprocess.run([sys.executable, os.path.abspath(__file__), "--check"], cwd=tm,
                            capture_output=True, text=True, encoding="utf-8")
        arm("a LEG_MANIFEST naming a missing file is a HYGIENE line, not a traceback", "[rc=0]",
            lambda: 0 if pm.returncode == 1 and pm.stdout.startswith("HYGIENE gotchas: LEG_MANIFEST names missing.json")
            and "Traceback" not in pm.stdout + pm.stderr else 1)

        # ---- TOOL-aGraftedHelix-29: the by-design block is read at the subject's BASE, and an invariant
        # ---- the subject moved is a checklist ITEM. Each arm read `arm FAIL` against the parent's
        # ---- checker with these arms grafted in, which read every invariant from the working tree.
        def run_capture(fn):
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf):
                    fn()
            except Exception as exc:  # noqa: BLE001 — a grafted parent's TypeError is the arm's finding
                buf.write(f"\nUNEXPECTED {type(exc).__name__}: {exc}\n")
            return buf.getvalue()

        def write_commit(t, files):
            for rel, text in files.items():
                if text is None:
                    os.remove(os.path.join(t, rel))
                else:
                    write(os.path.join(t, rel), text)
            run("git", "add", "-A", cwd=t); run("git", "commit", "-q", "-m", "c", "--no-verify", cwd=t)

        def extract_block(text):
            lines = text.rstrip("\n").split("\n")
            at = [i for i, line in enumerate(lines) if line.startswith("# by design — ")]
            return lines[at[0]:] if at else ["(no block)"]

        gate, cat, item = f"{PFX}some-gate.sh", "memory/gotchas/", "- [ ] NEW/CHANGED invariant "
        head0, head1 = BY_DESIGN_HEAD.format(n=0), BY_DESIGN_HEAD.format(n=1)

        def run_cli(t, *args):
            return subprocess.run([sys.executable, os.path.abspath(__file__), *args], cwd=t,
                                  capture_output=True, text=True, encoding="utf-8")

        # --for-paths --base over a working tree holding an UNCOMMITTED invariant; then with no base.
        tb, cb = build_tree("bd-base", {"inv-one.md": build_invariant("inv-one")})
        x = run("git", "rev-parse", "HEAD", cwd=tb).strip()
        write(os.path.join(tb, cat, "inv-new.md"), build_invariant("inv-new"))
        ptext = run_capture(lambda: cmd_for_paths(tb, cb, [gate], base=x))
        arm("--for-paths --base: an uncommitted invariant is an item, and the block holds the base's alone", "[rc=0]",
            lambda: 0 if extract_block(ptext) == [head1, want_line]
            and item + "inv-new" in ptext.split("# by design")[0] else 1)
        utext = run_capture(lambda: cmd_for_paths(tb, cb, [gate]))
        arm("--for-paths with no base says the block was read from the working tree", "[rc=0]",
            lambda: 0 if "\n# invariants are read from the working tree; with no --base" in utext else 1)
        os.remove(os.path.join(tb, cat, "inv-new.md"))
        pu = run_cli(tb, "--for-paths", "--base")
        arm("--for-paths --base with no revision is the usage line at exit 2", "[rc=0]",
            lambda: 0 if pu.returncode == 2 and pu.stdout.startswith("usage: gotchas.py --for-paths [--base <rev>]") else 1)

        # A range touching only the script, beside an UNCOMMITTED edit to the base's ruling.
        write_commit(tb, {gate: "#!/usr/bin/env bash\n# edit 1\n"})
        write(os.path.join(tb, cat, "inv-one.md"), build_invariant("inv-one", over={"Actually": "UNCOMMITTED ruling."}))
        dtext = run_capture(lambda: cmd_for_diff(tb, cb, "HEAD~1..HEAD"))
        arm("--for-diff: a block line carries the base's committed text, never a working-tree edit", "[rc=0]",
            lambda: 0 if extract_block(dtext) == [head1, want_line] else 1)
        run("git", "checkout", "-q", "--", f"{cat}inv-one.md", cwd=tb)

        # A range that EDITS the ruling, then one that TAKES IT OUT, each beside a script edit.
        write_commit(tb, {gate: "#!/usr/bin/env bash\n# edit 2\n",
                          f"{cat}inv-one.md": build_invariant("inv-one", over={"Actually": "It is the edited ruling."})})
        etext = run_capture(lambda: cmd_for_diff(tb, cb, "HEAD~1..HEAD"))
        arm("--for-diff: an invariant the range EDITS is an item and never in the block", "[rc=0]",
            lambda: 0 if extract_block(etext) == [head0] and item + "inv-one" in etext else 1)
        write_commit(tb, {gate: "#!/usr/bin/env bash\n# edit 3\n", f"{cat}inv-one.md": None})
        rtext = run_capture(lambda: cmd_for_diff(tb, cb, "HEAD~1..HEAD"))
        arm("--for-diff: an invariant the range TAKES OUT is an item named from the base's text", "[rc=0]",
            lambda: 0 if extract_block(rtext) == [head0] and item + "inv-one" in rtext else 1)

        # A range that RENAMES the ruling with a small edit (TOOL-aGraftedHelix-36 S1). Porcelain diff
        # names only the destination, so the read without `--no-renames` left the base's inv-one in
        # the block as an exemption; read red against that touched set.
        tr2, cr2 = build_tree("bd-mv", {"inv-one.md": build_invariant("inv-one")})
        write_commit(tr2, {gate: "#!/usr/bin/env bash\n# rename\n", f"{cat}inv-one.md": None,
                           f"{cat}inv-two.md": build_invariant("inv-two", over={"Actually": "It is the moved ruling."})})
        mtext = run_capture(lambda: cmd_for_diff(tr2, cr2, "HEAD~1..HEAD"))
        arm("--for-diff: an invariant the range RENAMES is two items and never in the block", "[rc=0]",
            lambda: 0 if extract_block(mtext) == [head0] and item + "inv-one" in mtext
            and item + "inv-two" in mtext else 1)

        # Two refusals, through the process: a range git cannot resolve, and one git would read as an option.
        pb = run_cli(tb, "--for-diff", "nosuchrev..HEAD")
        arm("--for-diff over a range git cannot resolve is a HYGIENE line at exit 1, not a traceback", "[rc=0]",
            lambda: 0 if pb.returncode == 1 and pb.stdout.startswith("HYGIENE gotchas:")
            and "Traceback" not in pb.stdout + pb.stderr else 1)
        target = os.path.join(tb, "injected.txt")
        po = run_cli(tb, "--for-diff", f"--output={target}")
        arm("--for-diff refuses a range opening '-' before git can read it as an option", "[rc=0]",
            lambda: 0 if po.returncode == 1 and po.stdout.startswith("HYGIENE gotchas:")
            and not os.path.exists(target) else 1)

        # A range that ADDS an invariant; then a three-dot range from a side branch over that tree.
        tc, cc = build_tree("bd-add", {"inv-one.md": build_invariant("inv-one")})
        write_commit(tc, {gate: "#!/usr/bin/env bash\n# add\n", f"{cat}inv-new.md": build_invariant("inv-new")})
        atext = run_capture(lambda: cmd_for_diff(tc, cc, "HEAD~1..HEAD"))
        arm("--for-diff: an invariant the range ADDS is an item before the block, which holds the base's", "[rc=0]",
            lambda: 0 if extract_block(atext) == [head1, want_line]
            and item + "inv-new" in atext.split("# by design")[0] else 1)
        run("git", "branch", "side", cwd=tc)
        write_commit(tc, {f"{cat}inv-one.md": build_invariant("inv-one", over={"Actually": "It is the newer ruling."})})
        left = run("git", "rev-parse", "HEAD", cwd=tc).strip()
        run("git", "checkout", "-q", "side", cwd=tc)
        write_commit(tc, {gate: "#!/usr/bin/env bash\n# side\n", f"{cat}inv-side.md": build_invariant("inv-side")})
        sblk = extract_block(run_capture(lambda: cmd_for_diff(tc, cc, f"{left}...HEAD")))
        arm("--for-diff A...B reads the block at the merge base, never at the left side", "[rc=0]",
            lambda: 0 if want_line in sblk and not any("inv-side" in s or "newer" in s for s in sblk) else 1)

        # A base with no catalogue at all; then a base record whose front matter does not parse.
        td = os.path.join(base, "bd-none"); os.makedirs(td)
        cd = _scratch(td, {})
        write_commit(td, {gate: "#!/usr/bin/env bash\n# first\n", f"{cat}inv-new.md": build_invariant("inv-new")})
        ntext = run_capture(lambda: cmd_for_diff(td, cd, "HEAD~1..HEAD"))
        arm("--for-diff over a base with no catalogue prints a block of 0 and itemises the invariant", "[rc=0]",
            lambda: 0 if extract_block(ntext) == [head0] and item + "inv-new" in ntext else 1)
        te = os.path.join(base, "bd-bad"); os.makedirs(te)
        ce = _scratch(te, {"inv-bad.md": "---\nname: inv-bad\nkind: invariant\n---\n\nno description key\n"})
        write_commit(te, {gate: "#!/usr/bin/env bash\n# fixed\n", f"{cat}inv-bad.md": build_invariant("inv-bad")})
        ftext = run_capture(lambda: cmd_for_diff(te, ce, "HEAD~1..HEAD"))
        arm("--for-diff: a base record that does not parse is announced, exempts nothing and is an item", "[rc=0]",
            lambda: 0 if any(s.startswith("# 1 record(s) at ") and s.endswith(f": {cat}inv-bad.md")
                             for s in ftext.split("\n"))
            and extract_block(ftext) == [head0] and item + "inv-bad" in ftext else 1)

        # ---- the reconcile of TOOL-aMendedFleet-16 with TOOL-aGraftedHelix-3/29: ONE checklist carries
        # ---- both. Universals, then ranked classes, then moved invariants, then the block LAST; the
        # ---- invariant is never ranked and the tier line counts classes alone.
        tk, ck = build_tree("tier-inv", {"c-path.md": _rec("c-path", "d", f"Fires on `{gate}`. {G}"),
                                         "u.md": _rec("u", "d", "Everywhere. No machine gate.\n", universal=True),
                                         "inv-one.md": build_invariant("inv-one")})
        write_commit(tk, {gate: "#!/usr/bin/env bash\n# both\n", f"{cat}inv-new.md": build_invariant("inv-new")})
        ktext = run_capture(lambda: cmd_for_diff(tk, ck, "HEAD~1..HEAD"))
        kitems = [ln for ln in ktext.split("\n") if ln.startswith("- ")]
        arm("one checklist: universal, ranked class, moved invariant, then the by-design block last", "[rc=0]",
            lambda: 0 if kitems == ["- [ ] u (universal)", f"- [ ] c-path (path) · bit at {gate}",
                                    MOVED_INVARIANT_ITEM.format(name="inv-new"), want_line]
            and extract_block(ktext) == [head1, want_line]
            and "\n# by anchor specificity: 1 path · 0 directory · 0 basename · 0 record;" in ktext else 1)

        # ---- TOOL-dLinkedLibrary-22 AC1-AC3: a class's four fields, each value graded against its set,
        # ---- a `from` resolved against the tracked review records, and gotchas.fields as the switch.
        conf_base = 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nUNIVERSAL_BUDGET="1"\n'
        review = "memory/builds/bFix/reviews/2026-01-01-review-ARCH-tFix-1-diff-round1.md"

        def build_fields(name, fields, gfields=""):
            t = os.path.join(base, name); os.makedirs(t)
            recs = {f"{k}.md": "---\nname: " + k + "\ndescription: d\n" + "".join(f"{a}: {b}\n" for a, b in v)
                    + f"---\n\nFires on `{PFX}some-gate.sh`. Gated by the hygiene gate.\n" for k, v in fields.items()}
            plant = {".memory-tree.conf": conf_base, review: "## Verdict: CLEAN\n\n### M3 — a finding\n"}
            if gfields:
                plant[".governance/policy.toml"] = "[gotchas]\nfields = [%s]\n" % ", ".join(f'"{w}"' for w in gfields.split())
            c = _scratch(t, recs, plant)
            cmd_write(t, c); run("git", "add", "-A", cwd=t); run("git", "commit", "-q", "-m", "i", "--no-verify", cwd=t)
            return t, c

        def run_capture_rc(t, c):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = cmd_check(t, c)
            return buf.getvalue() + f"[rc={rc}]"
        legal = [("cause", "logic"), ("language", "python"), ("platform", "any"), ("from", "none — filed from an incident")]
        tv, cv = build_fields("fields-out", {"c-weather": [("cause", "weather")], "c-cobol": [("language", "cobol")],
                                             "c-amiga": [("platform", "Amiga OS")]})
        vtext = run_capture_rc(tv, cv)
        arm("class fields: a value outside its set and a malformed platform each red naming record, key and value",
            "[rc=0]", lambda: 0 if all(s in vtext for s in (
                "c-weather.md cause: 'weather'", "c-cobol.md language: 'cobol'", "c-amiga.md platform: 'Amiga OS'",
                "[rc=1]")) else 1)
        tl, cl = build_fields("fields-legal", {"c-legal": legal[:2] + [("platform", "amiga"), legal[3]]})
        ltext = run_capture_rc(tl, cl)
        arm("class fields: legal values pass, and a graded platform announces its membership unchecked",
            "[rc=0]", lambda: 0 if "[rc=0]" in ltext and ltext.count(PLATFORM_UNCHECKED) == 1 else 1)
        tf, cf = build_fields("fields-from", {
            "c-nostem": [("from", "2026-01-01-review-ARCH-tFix-9-diff-round1#M3")],
            "c-nofinding": [("from", "2026-01-01-review-ARCH-tFix-1-diff-round1#H7")],
            "c-found": [("from", "2026-01-01-review-ARCH-tFix-1-diff-round1#M3")],
            "c-none": [("from", "none — filed from an incident")]})
        ftext = run_capture_rc(tf, cf)
        arm("class fields: an unresolving review stem and an absent finding red; a held finding and `none` pass",
            "[rc=0]", lambda: 0 if "c-nostem.md from:" in ftext and "c-nofinding.md from:" in ftext
            and "c-found.md" not in ftext and "c-none.md" not in ftext and "[rc=1]" in ftext else 1)
        tb, cb = build_fields("fields-blank", {"c-bare": []})
        btext = run_capture_rc(tb, cb)
        arm("gotchas.fields empty: a class with no field passes and the blank switch is announced", "[rc=0]",
            lambda: 0 if "[rc=0]" in btext and FIELDS_BLANK in btext else 1)
        ts, cs = build_fields("fields-set", {"c-bare": []}, "cause language platform from")
        arm("gotchas.fields set: the same class is refused naming the four missing keys",
            "c-bare.md lacks cause, language, platform, from", lambda: run_capture_rc(ts, cs))

        # ---- TOOL-dLinkedLibrary-24 AC1-AC6 AC12 AC13: the gate status derived from a stub leg seen to
        # ---- refuse a planted diff, the check over it, the cut and the report line, and `--declares` gone.
        plant_rel = "memory/gotchas/planted/stub.patch"
        plant = ("diff --git a/target.txt b/target.txt\n--- a/target.txt\n+++ b/target.txt\n"
                 "@@ -1 +1 @@\n-ok\n+BROKEN\n")
        stub = {".memory-tree.conf": conf_text + 'LEG_MANIFEST="legs.json"\n',
                "legs.json": '[{"name": "stub leg", "argv": ["python", "stub.py"]},'
                             ' {"name": "lax leg", "argv": ["python", "-c", "pass"]},'
                             ' {"name": "usage leg", "argv": ["python", "usage.py"]},'
                             ' {"name": "hang leg", "argv": ["python", "hang.py"], "ceiling": 2}]\n',
                "stub.py": 'import sys\nsys.exit(1 if "BROKEN" in open("target.txt", encoding="utf-8").read() else 0)\n',
                "usage.py": 'import sys\nsys.exit(2 if "BROKEN" in open("target.txt", encoding="utf-8").read() else 0)\n',
                "hang.py": 'import sys, time\nif "BROKEN" in open("target.txt", encoding="utf-8").read():\n'
                           '    time.sleep(10)\n    sys.exit(1)\n',
                "target.txt": "ok\n", plant_rel: plant}

        def gate_rec(name, anchor, **keys):
            return ("---\nname: " + name + "\ndescription: d\n" + "".join(f"{k}: {v}\n" for k, v in keys.items())
                    + f"---\n\nFires on `{anchor}`.\n")
        ta, ca = build_tree("gate-ok", {
            "c-gated.md": gate_rec("c-gated", gate, gate="stub leg", planted=plant_rel, shape="syntactic"),
            "c-ungated.md": gate_rec("c-ungated", gate),
            "c-noplant.md": gate_rec("c-noplant", "memory/README.md", gate="stub leg")}, stub)
        otext = run_capture(lambda: cmd_observe(ta, ca, "c-gated"))
        arm("AC4 --observe records `refused` for a plant the stub leg refuses on a clean-passing tree", "[rc=0]",
            lambda: (print(otext), 0 if "observed — c-gated · stub leg · refused" in otext
                     and "\nobserved: refused " in read(os.path.join(ta, cat, "c-gated.md")) else 1)[1])

        def read_status(t, c, name):
            recs = records(t, "memory")
            return derive_gate_status(next(r for r in recs if r["name"] == name), load_leg_names(t, c),
                                      read_plant_blobs(t, recs))
        arm("AC4 the observed class derives `gated`", "('gated',", lambda: print(read_status(ta, ca, "c-gated")) or 0)
        arm("AC3 --check exits 0 counting the real-leg class with no plant on one line",
            "gotchas: 1 class(es) partly-gated — gotchas.py --report lists them\n[rc=0]", lambda: cmd_check(ta, ca))
        arm("AC12 --report prints the gate status after the causes line, and the partly-gated class's reason",
            "gate status      : gated 1 · partly-gated 1 · ungated 1\n    c-noplant — no tracked plant\n",
            lambda: cmd_report(ta, ca))
        ctext = run_capture(lambda: cmd_for_paths(ta, ca, [gate]))
        arm("AC6 the cut: a gated class leaves the checklist, named on a header line, and is not counted", "[rc=0]",
            lambda: (print(ctext), 0 if "- [ ] c-ungated" in ctext and "- [ ] c-gated" not in ctext
                     and "\n# 1 class(es) selected by an anchor + 0 universal\n# 1 gated class(es) left off: c-gated\n"
                     in ctext and ctext.index("# 1 gated") < ctext.index("\n- ") else 1)[1])
        # ---- TOOL-dIndexedDesign-14 AC1: the checklist's order is `derive_class_ranking`'s, over a path class
        # ---- reaching one path and two directory classes, one of them both. RED with reach sorted before tier.
        trk = os.path.join(base, "class-ranking"); os.makedirs(trk)
        pair = [tgt, f"{PFX}sub/deep/other.sh"]
        crk = _scratch(trk, {"a-one.md": _rec("a-one", "d", f"Fires on `{PFX}sub/deep/`. {G}"),
                             "b-both.md": _rec("b-both", "d", f"Fires on `{PFX}sub/`. {G}"),
                             "c-path.md": _rec("c-path", "d", f"Fires on `{tgt}`. {G}")}, dict.fromkeys(pair, "x\n"))

        def check_ranking_order(t, c, paths, gated, want, want_cut):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                cmd_for_paths(t, c, paths)
            items = [ln.split()[3] for ln in out.getvalue().split("\n") if ln.startswith("- [ ] ")]
            ranked, cut = derive_class_ranking(records(t, "memory"), paths, "memory", gated)
            got = (items, [h[2] for h in ranked], [r["name"] for r in cut])
            print(got)
            return 0 if got == (want, want, want_cut) else 1
        arm("TOOL-dIndexedDesign-14 AC1: the checklist lists the classes in derive_class_ranking's order, tier before "
            "reach", "[rc=0]", lambda: check_ranking_order(trk, crk, pair, set(), ["c-path", "b-both", "a-one"], []))
        arm("TOOL-dIndexedDesign-14 AC1: a gated class is in the ranking's cut and in no item", "[rc=0]",
            lambda: check_ranking_order(ta, ca, [gate], {"c-gated"}, ["c-ungated"], ["c-gated"]))
        # TOOL-dLinkedLibrary-105 AC2: the same never-fires shape on the GATED class passes — its anchor
        # moved to a dead path, its observation untouched. RED with the `gated` exemption dropped.
        gated_rel = os.path.join(ta, cat, "c-gated.md")
        gated_text = read(gated_rel)
        write(gated_rel, gated_text.replace(f"`{gate}`", "`no/such/thing.sh`"))
        try:
            dtext = run_capture_rc(ta, ca)
        finally:
            write(gated_rel, gated_text)
        arm("TOOL-dLinkedLibrary-105 AC2: a gated class whose every anchor is dead passes check 19", "[rc=0]",
            lambda: (print(dtext), 0 if "[rc=0]" in dtext and "c-gated.md has no anchor" not in dtext
                     # the advisory proves the moved anchor IS dead, so the arm cannot pass by finding nothing
                     and "1 class record(s) select no tracked path" in dtext
                     and read_status(ta, ca, "c-gated")[0] == "gated" else 1)[1])
        write(os.path.join(ta, plant_rel), plant.replace("BROKEN", "BROKEn"))
        run("git", "add", "--", plant_rel, cwd=ta)
        arm("AC4 one byte of the plant edited and staged makes the observation stale", f"('partly-gated', {REASON_STALE!r})",
            lambda: print(read_status(ta, ca, "c-gated")) or 0)

        tg, cg = build_tree("gate-red", {
            "c-lax.md": gate_rec("c-lax", gate, gate="lax leg", planted=plant_rel),
            "c-absent.md": gate_rec("c-absent", gate, gate="no such leg", planted=plant_rel),
            "c-shape.md": gate_rec("c-shape", gate, shape="lexical"),
            "c-legal.md": gate_rec("c-legal", gate, gate="stub leg", planted=plant_rel, shape="syntactic",
                                   observed="refused 00000000 00000000 2026-01-01")}, stub)
        ltext = run_capture(lambda: cmd_observe(tg, cg, "c-lax"))
        gtext = run_capture_rc(tg, cg)
        for label, want in (
                ("AC5 --observe records `passed` for a plant the leg does not refuse", "observed — c-lax · lax leg · passed"),
                ("AC5 check 18 reds the planted case the leg passes", "c-lax.md gate `lax leg` — the planted case passes the leg"),
                ("AC2 check 18 reds a class naming a leg absent from the manifest",
                 "c-absent.md gate `no such leg` — names a leg absent from the manifest"),
                ("AC1 a malformed shape is a class-fields finding naming the value", "class fields: memory/gotchas/c-shape.md shape: 'lexical'")):
            arm(label, want, lambda: (print(ltext + gtext), 0)[1])
        arm("AC1 well-formed gate keys draw no class-fields finding, and the red run exits 1", "[rc=0]",
            lambda: (print(gtext), 0 if "c-legal.md" not in gtext and "[rc=1]" in gtext else 1)[1])
        arm("AC1 gotchas.fields cannot require `gate`", "gotchas.fields names gate",
            lambda: read_required_fields(None, ["cause", "gate"]) and 0)
        pd = run_cli(tg, "--declares")
        arm("AC13 the retired --declares answers the usage line at exit 2", "[rc=0]",
            lambda: 0 if pd.returncode == 2 and pd.stdout.startswith("usage: gotchas.py [") else 1)

        # ---- TOOL-dLinkedLibrary-49 AC2 AC3 AC4: a planted exit of 2, and a planted run past its leg's
        # ---- ceiling, each read `unobservable` with its reason printed and `partly-gated`, never `refused`.
        tu, cu = build_tree("gate-unobservable", {
            "c-usage.md": gate_rec("c-usage", gate, gate="usage leg", planted=plant_rel),
            "c-hang.md": gate_rec("c-hang", gate, gate="hang leg", planted=plant_rel)}, stub)
        for name, leg, reason in (("c-usage", "usage leg", "planted exit 2"), ("c-hang", "hang leg", "past 2s")):
            utext = run_capture(lambda: cmd_observe(tu, cu, name))
            seen = next(r for r in records(tu, "memory") if r["name"] == name).get("observed") or ""
            arm(f"TOOL-dLinkedLibrary-49 --observe reads the {leg}'s planted run `unobservable`, its reason "
                f"printed, the record line graded, the class partly-gated", "[rc=0]",
                lambda: (print(utext), 0 if f"observed — {name} · {leg} · unobservable\n    {reason}\n" in utext
                         and OBSERVED_RE.fullmatch(seen) and seen.startswith("unobservable ")
                         and read_status(tu, cu, name) == ("partly-gated", REASON_UNOBSERVABLE) else 1)[1])
        # ---- TOOL-dLinkedLibrary-64 AC14 observe-clean-hang: a clean run past the bound and a planted one
        # ---- each have their own spelling, one per row of 49's table. RED with the single `past <n>s`.
        arm("TOOL-dLinkedLibrary-64 observe-clean-hang: a clean run past the bound reads `clean past 2s`, a "
            "planted one `past 2s`", "[rc=0]",
            lambda: (print(derive_observe_verdict(None, None, 2), derive_observe_verdict(0, None, 2)),
                     0 if derive_observe_verdict(None, None, 2) == ("unobservable", "clean past 2s")
                     and derive_observe_verdict(0, None, 2) == ("unobservable", "past 2s") else 1)[1])

        # ---- TOOL-dLinkedLibrary-61 AC1 observe-tree-hang: the planted run's grandchild holds the output
        # ---- and sleeps 10 s under a ceiling of 2, so only a tree kill with file-routed output returns
        # ---- within 5 s and leaves it dead. RED with HEAD's `subprocess.run(capture_output=True)` body.
        # ---- TOOL-dLinkedLibrary-67 S3: the leading `bash` is `resolve_observed_argv`'s to resolve, and
        # ---- the grandchild names its interpreter by path, so nothing in the plant resolves through PATH.
        import json
        import shlex
        import time
        pidfile = os.path.join(base, "tree-hang.pid").replace("\\", "/")
        py = shlex.quote(sys.executable.replace("\\", "/"))
        script = (f"grep -q BROKEN target.txt || exit 0; {py} -c \"import os, sys, time; "
                  "f = open(sys.argv[1], 'w', encoding='utf-8'); f.write(str(os.getpid())); f.close(); "
                  f"time.sleep(10)\" '{pidfile}'; true")
        tree_leg = {"name": "tree hang leg", "argv": ["bash", "-c", script], "ceiling": 2}
        tt, ct = build_tree("gate-tree-hang", {
            "c-tree.md": gate_rec("c-tree", gate, gate="tree hang leg", planted=plant_rel)},
            dict(stub, **{"legs.json": json.dumps([tree_leg]) + "\n"}))

        def read_pid_alive(pid):
            if os.name != "nt":
                try:
                    os.kill(pid, 0)
                except ProcessLookupError:
                    return False
                return True
            # `os.kill` on Windows terminates the process, so the liveness read is a `tasklist` filter.
            out = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True,
                                 encoding="utf-8", errors="replace").stdout
            return str(pid) in out.split()
        heads, real_run = [], run_bounded

        def run_spied(argv, cwd, ceiling):
            heads.append(argv[0])   # the head each observed run hands `Popen`
            return real_run(argv, cwd, ceiling)
        globals()["run_bounded"] = run_spied
        try:
            t0 = time.monotonic()
            ttext = run_capture(lambda: cmd_observe(tt, ct, "c-tree"))
            took = time.monotonic() - t0
        finally:
            globals()["run_bounded"] = real_run
        time.sleep(1)
        # ---- TOOL-dLinkedLibrary-67 AC1 AC2 observe-resolves: both runs of the bash-led leg reach `Popen`
        # ---- headed by the kit's resolved bash, never a bare `bash` or one under System32; a leading
        # ---- python3 is the running interpreter and any other head is untouched. RED with the
        # ---- `resolve_observed_argv` call dropped from `cmd_observe`, which hands `Popen` a bare `bash`.
        want_bash = _load_corpus_ids().resolve_bash()
        arm("TOOL-dLinkedLibrary-67 observe-resolves: --observe hands Popen the kit's resolved bash, not one "
            "under System32, and a leading python3 the running interpreter", "[rc=0]",
            lambda: (print(heads, want_bash), 0 if heads == [want_bash, want_bash]
                     and "system32" not in want_bash.lower().replace("\\", "/").split("/")
                     and resolve_observed_argv(["python3", "x.py"]) == [sys.executable, "x.py"]
                     and resolve_observed_argv(["git", "status"]) == ["git", "status"] else 1)[1])
        arm("TOOL-dLinkedLibrary-61 observe-tree-hang: a planted run whose grandchild sleeps past the 2 s "
            "ceiling returns within 5 s, reads `unobservable` past 2s, and leaves the grandchild dead", "[rc=0]",
            lambda: (print(ttext + f"took {took:.1f}s"), 0 if took < 5
                     and "observed — c-tree · tree hang leg · unobservable\n    past 2s\n" in ttext
                     and not read_pid_alive(int(read(pidfile).strip())) else 1)[1])

    if fails:
        print(f"FAIL — {len(fails)} arm(s) failed")
        return 1
    print("PASS — gotchas: all arms held")
    return 0


def main(argv: list) -> int:
    # UTF-8 BEFORE ANYTHING PRINTS (TOOL-aGraftedHelix-3 S4). The by-design block carries `→`, which
    # cp1252 cannot encode, and a piped stdout takes the locale codec on a node without PYTHONUTF8=1.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    mode = argv[1] if len(argv) > 1 else "--check"
    if mode == "--selftest":
        # TOOL-aSparedSpawn-9 S1: the fixtures' identity and line endings, once for every git the
        # selftest runs, in place of two to four `git config` processes per fixture repository.
        os.environ.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t.test", GIT_COMMITTER_NAME="t",
                          GIT_COMMITTER_EMAIL="t@t.test", GIT_CONFIG_COUNT="1",
                          GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")
        return cmd_selftest()
    if mode == "--check-with-ids":
        return cmd_check_with_ids()   # each verb resolves its own root, as it does standalone
    try:
        root = run("git", "rev-parse", "--show-toplevel").strip()
    except Exception:  # noqa: BLE001
        print("gotchas: not a git repo")
        return 2
    conf = load_conf(root)
    try:
        if mode == "--check":
            return cmd_check(root, conf)
        if mode == "--write":
            return cmd_write(root, conf)
        if mode == "--report":
            return cmd_report(root, conf)
        if mode == "--for-diff":
            if len(argv) < 3:
                print("usage: gotchas.py --for-diff <base>..<head>")
                return 2
            return cmd_for_diff(root, conf, argv[2])
        if mode == "--for-paths":
            args, base = argv[2:], None
            if args[:1] == ["--base"]:
                if len(args) < 3:
                    print("usage: gotchas.py --for-paths [--base <rev>] <path>...")
                    return 2
                base, args = resolve_range_base(root, args[1]), args[2:]
            if not args:
                print("usage: gotchas.py --for-paths [--base <rev>] <path>...")
                return 2
            return cmd_for_paths(root, conf, args, base=base)
        if mode == "--for-names":
            if len(argv) < 3:
                print("usage: gotchas.py --for-names <name>...")
                return 2
            return cmd_for_names(root, conf, argv[2:])
        if mode == "--observe" and len(argv) == 3:
            return cmd_observe(root, conf, argv[2])
        if mode == "--front-matter" and len(argv) == 2:
            return cmd_front_matter(root, conf)
        if mode == "--leg-names" and len(argv) == 2:
            return cmd_leg_names(root, conf)
        print("usage: gotchas.py [--check|--check-with-ids|--write|--report|--for-diff <range>|"
              "--for-paths [--base <rev>] <path>...|--for-names <name>...|--observe <class|--all>|--front-matter|--leg-names|--selftest]")
        return 2
    except Problem as exc:
        print(f"HYGIENE {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

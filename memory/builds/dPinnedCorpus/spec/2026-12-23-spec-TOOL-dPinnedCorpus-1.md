# TOOL-dPinnedCorpus-1 — extract.py reads every corpus blob of a revision through one held-open cat-file process

**Status:** INPROGRESS · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dPinnedCorpus-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-1-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dPinnedCorpus-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-1-agent-ledger.md) | log | TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-3 TOOL-dPinnedCorpus-4 |
| [2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe.md) | research | TOOL-dPinnedCorpus-2 |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-1-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-1-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-1-brief.md) | research | TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-3 |
| [2026-12-23-review-TOOL-dPinnedCorpus-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dPinnedCorpus-1-diff-review-round1.md) | diff-review | TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-3 |

<!-- /gen:spec-records -->

## 1. Goal

Under `--rev`, `extract.py` spawns one `git show` per corpus file, so one extraction of the e0f261ed
corpus took 418 seconds on node d (PINNED 2026-12-23). This unit answers every one of those reads
from one held-open `git cat-file --batch` process, the memory-tree kit's `BatchReader`, with the five
output files byte-identical. A pinned-revision extraction of about 20k files, 20178 at e0f261ed
(PINNED 2026-12-23), then costs one blob process, which is what `TOOL-dPinnedCorpus-2` needs to pin the floor arms' corpus inside their leg's ceiling.

## 2. Scope (IN)

- **S1** — `tools/memory-recall/extract.py#read` gains a fourth parameter, `reader`. Under a rev it
  asks `reader.read(f"{rev}:{path}")` in place of `git show`. A `None` reply reads as `""`, as a
  failed `git show` reads today. The bytes are decoded as `id_grammar.git` decodes them: strict
  UTF-8, then `\r\n` to `\n`, then a lone `\r` to `\n`, in that order. The worktree branch is
  unchanged. Observed by AC1 and AC3.
- **S2** — `tools/memory-recall/extract.py#main`, under `--rev` alone, imports `BatchReader` from the
  memory-tree kit's `history_store` inside the function, builds one reader on `repo`, and passes it to
  both `read` call sites, the corpus loop and the declared-source loop. A `try`/`finally` around the
  two loops ends the reader's process once both are done. Without `--rev` nothing is imported and no
  reader is built.
  Observed by AC1, AC2 and AC4.
- **S3** — When that import raises `ImportError`, `main` prints one stderr line naming the memory-tree
  kit's `history_store` and the update that brings it, and returns 1, before the alias load and the
  corpus scan. Observed by AC5.
- **S4** — The module docstring counts the fork EIGHT constructs wide, the eighth being the batched
  blob read under `--rev`, and its sentence on reading at a git rev says the blobs come through one
  process. Observed by AC6.

## 3. Non-goals (OUT)

- `load_aliases` keeps its one `git show` at the rev. It reads one file, before the corpus scan on
  purpose, and its other callers, three in `query.py` and one in `selftest.py`, pass no rev.
- No change to the memory-tree kit: `corpus_files` keeps its one `git ls-tree`, and
  `resolve_declared_sources` keeps one `git cat-file -e` per declared source, three in this repo
  (DERIVED from `RECALL_EXTRA_SOURCES` in `.memory-tree.conf`). `BatchReader` and every copy of
  `history_store.py` stay as they are.
- No change to the worktree path, so `query.py`'s served path imports nothing new.
- No kit version edit. The lander mints it (`tools/push-main.sh`, TOOL-aMendedFleet-65).
- A blob that is not UTF-8 still ends the run with a traceback, as it does from `git show` today.
  None exists in the e0f261ed corpus (PINNED 2026-12-23 by a strict decode of every blob).
- No new suite arm, and no edit to `selftest.py`, whose order list and arm count are
  `TOOL-dPinnedCorpus-3`'s.
- No edit to `test_recall_floor.py`; passing `--rev` there is `TOOL-dPinnedCorpus-2`'s.
- No change to `check-recall.py`, `bench.py`, `query.py`, `recall-fixture.json`, `.memory-tree.conf`
  or `tools/gate-legs.json`.

### Edges

- **hands-off** `TOOL-dPinnedCorpus-2` — the extraction at the pinned sha that this read makes cheap;
  that unit passes `--rev` and lands after this one.

## 4. Design

### What runs today

`read` under a rev returns `git(repo, "show", f"{rev}:{path}")` and maps `CalledProcessError` to `""`
(`tools/memory-recall/extract.py#read`). `main` calls it once per corpus file and once per declared
source (`tools/memory-recall/extract.py#main`). The `git` it calls is the memory-tree kit's, re-exported:
`subprocess.run([...], capture_output=True, text=True, encoding="utf-8", check=True).stdout`
(`tools/memory-tree/id_grammar.py#git`).

Text mode is what the batched read must reproduce. CPython decodes with the strict handler and then
translates newlines: on POSIX its `_translate_newlines` replaces `\r\n` and then `\r` with `\n`, and on
Windows the `io.TextIOWrapper` it wraps the pipe in does the same universal-newline translation (read
in the `subprocess` module of CPython 3.15.2 on node d). `git show` of a blob writes its bytes with no
textconv and no filter, which is what `cat-file --batch` writes.

A GIT_TRACE run of this code at e0f261ed spawned 20182 `git show` processes: 20178 corpus files, three
declared sources and the alias file (PINNED 2026-12-23, `corpus 20178 files` on its stdout). Beside
them it ran one `ls-tree`, one `ls-files` and three `cat-file -e`.

### The reader

`tools/memory-tree/history_store.py#BatchReader` holds one `git -C <repo> cat-file --batch` process,
started on the first question. `read(name)` returns the object's bytes, or `None` where git answers
`missing` or `ambiguous`. A dead process is restarted once, and after a second death each name is
answered by one-shot `git cat-file -t` and `git cat-file <type>` spawns. A name holding `\n` or `\r`
is answered one-shot too, because the protocol is line-framed. It runs git without the location
variables a hook exports, `GIT_ENV_LEAKS`, and it keeps `GIT_TRACE`.

The module sits in the memory-tree kit's directory, which `extract.py` already appends to `sys.path`
as `_GRAMMAR_KIT` for `id_grammar`. It is the canonical block of `tools/lib/history_store.py`, held
byte-identical by its parity row, and `tools/chain-packet.py` already answers git reads from it
(TOOL-dLightToll-4).

### The read

```python
def read(repo: pathlib.Path, path: str, rev: str | None, reader) -> str:
    if rev:
        raw = reader.read(f"{rev}:{path}")
        if raw is None:
            return ""
        return raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    # the worktree branch, unchanged
```

The two replacements run in the stdlib's order, so a CRLF becomes one LF and never two. Each failure
maps as it does today. A `missing` reply is the case where `git show` exits non-zero, a gitlink named
`*.md` included, and both read `""`. A decode error raises from both paths.

### The lifecycle and the refusal

`main` resolves the reader right after it parses `--rev`, ahead of `load_aliases`:

```python
reader = None
if rev:
    try:
        from history_store import BatchReader  # the memory-tree kit's, on sys.path as _GRAMMAR_KIT
    except ImportError:
        print("extract.py: --rev reads blobs through history_store.BatchReader of the memory-tree "
              "kit, absent from " + _GRAMMAR_KIT + "; update that kit", file=sys.stderr)
        return 1
    reader = BatchReader(repo)
```

Both loops sit inside `try:` with `finally: if reader is not None: reader.remove()`. The import is
inside the function so that `query.py`, which imports `extract` and never calls `main`, gains no import.
An adopter whose memory-tree kit predates `BatchReader` then keeps a working served path and is refused
only on `--rev`. That window is real: `id_grammar`'s names that `extract.py` imports reached the kit
at 2d03321a (2026-11-02), and `BatchReader` at 10c54981 (2026-11-22), both PINNED by `git log -S`.
Exit 1 follows the refusal that already sits before the corpus scan, the `AliasError` branch of `main`.

### The docstring

The module docstring counts the port's forked constructs so a re-pull is a three-way merge
(`tools/memory-recall/extract.py@2a2e6b99:4`). Upstream's `read` asked `git show`, so this unit adds
an eighth construct: "SEVEN constructs wide" becomes "EIGHT constructs wide", and an item (8) names
the batched blob read under `--rev` through `BatchReader`. The sentence at
`tools/memory-recall/extract.py@2a2e6b99:40` gains that the blobs come through one
`git cat-file --batch` process.

### Measured on the design

A scratch probe ran `extract.main` at e0f261ed with `read` answered as above. It wrote all five files
byte-identical to the per-file run.
It took 17 seconds against 418 on node d (PINNED 2026-12-23).
Its trace held one `cat-file --batch` and one `git show`, the alias file's (PINNED 2026-12-23).

The same probe with the newline translation dropped also wrote five identical files (PINNED
2026-12-23). The corpus holds one blob carrying a carriage return (PINNED 2026-12-23 by
`git grep -lI` for a CR at e0f261ed). The chunker's `splitlines` treats a lone `\r` as a break, so
AC1 cannot see the translation. AC3 observes it on a fixture.

### What this does not check

- No standing arm re-proves byte-identity. After `TOOL-dPinnedCorpus-2`, the `recall floor arms` leg
  runs this path at the pin on every bar, and it grades the arms' literals, never the per-file path.
- Under an inherited `GIT_DIR` naming another repository, `corpus_files` lists through it and the
  reader does not, so names it lists can read `""`. The reader's scrub is the safer half, and this
  unit does not align the listing.
- A non-UTF-8 blob, as §3 says.

### Inventory

The unit mints no identifier. `reader` is a parameter and a local, and `BatchReader` is imported, so no
lexicon cell grades a new name.

### Alternatives rejected

- `read_blob_batch` of the memory-tree kit's `extract_code.py`. It holds the whole batch output and a
  sliced copy at once, about twice 244 MB at e0f261ed (DERIVED from the 244664717 bytes one batch
  wrote there, measured 2026-12-23). It encodes names as ASCII, and one `missing` header returns
  `None` for the whole batch.
- An inline `cat-file` reader in `extract.py`, the baseline probe's shape. It is a copy of a kind
  that already has a shared reader.
- Keeping `git show` as a fallback. `BatchReader` already falls back to one-shot spawns after two
  deaths, so a second fallback is a branch nothing reaches.
- Routing `load_aliases` and the `cat-file -e` probes through the reader. §3 says why each stays.

### Files touched (estimate)

- `tools/memory-recall/extract.py`

## 5. Production-readiness checklist

- security — N/A: reads objects of the repository already read, with the leak variables scrubbed;
  no write path and no new input.
- perf / scale — one process for the blobs; 17 s against 418 s at e0f261ed on node d (PINNED
  2026-12-23). Memory rises by one blob at a time, since the reader streams.
- error / empty / loading states — a `missing` reply reads `""`; a dead process restarts once, then
  reads one-shot; an absent `BatchReader` refuses with exit 1 (S3).
- observability — the refusal names the kit and its directory; the `corpus` line and the five files
  are unchanged.
- risks — the `python reads` leg's guard arm now walks `history_store.py` from any leg whose import
  closure reaches `extract.py`. The three memory-recall legs guard `tools/memory-tree/` already.
- testing — AC1 to AC6 are direct probes; no suite arm is added (§4 "What this does not check").
- migration — N/A: no stored shape moves; `query.py` re-extracts once because `extract.py` is in its
  `EXTRACTION_MODULES` digest.
- user docs — N/A: no help page covers `extract.py`, and its flags and outputs do not change.

## 6. Acceptance criteria

- **AC1** — When `extract.py` runs from the unit's head tree as `extract.py . <dir> --rev <sha>`, and
  the BASE blob of `extract.py` runs from a detached BASE worktree with the head tree as its repo
  argument, `cmp` finds `spine.jsonl`, `records.jsonl`, `chunks.jsonl`, `anchors.json` and
  `orphan-ids.txt` identical in the two dirs. `<sha>` is the full
  `e0f261ed0881e844cc78e86d48ed93c4bbf94519` in both runs. Remove the worktree after. The two
  stdouts may differ on the `aliases` line's source path, which is no output file.
  Red when: `read` asks for the path without its `<rev>:` prefix, or reads `""` for a blob it holds.
  cost: the BASE run took 418 s on node d, the batched run 17 s (PINNED 2026-12-23).
  fixture: `git worktree add --detach` of e0f261ed in the session scratchpad; the tree holds none.
  Both trees derive one slug grammar: the five build READMEs at e0f261ed that record one all record
  the grammar this build's README records (PINNED 2026-12-23 by `git grep` of `slug-grammar:`).
- **AC2** — When the batched run of AC1 runs under `GIT_TRACE=<absolute file>`, the file holds one
  line ending `built-in: git cat-file --batch` and one `built-in: git show` line, which names the
  absent alias file, `aliases.json` beside `extract.py`.
  Red when: a reader is built per file, or a corpus blob still reads through `git show`.
  figure: the counts are PINNED by this spec's probe; the BASE run's 20182 `git show` lines are its
  red reading.
- **AC3** — When a probe imports `extract` from `tools/memory-recall`, and `BatchReader` from the
  `history_store` that import puts on `sys.path`, commits `a.md` holding the
  bytes `x\r\ny\rz\n` with `-c core.autocrlf=false` in a fresh repository under the scratchpad, and
  calls `extract.read(repo, "a.md", "HEAD", BatchReader(repo))`, it returns `"x\ny\nz\n"`, equal to
  `extract.git(repo, "show", "HEAD:a.md")`. The same call for `nope.md` returns `""`.
  Red when: either replacement is dropped, or the lone `\r` is replaced before the CRLF.
- **AC4** — When `python -c "import sys; sys.dont_write_bytecode = True; sys.path.insert(0, 'tools/memory-recall'); import query; print('history_store' in sys.modules)"`
  runs, it prints `False`.
  Red when: the `BatchReader` import moves to module level.
- **AC5** — When a probe sets `sys.modules["history_store"] = None`, imports `extract` and runs
  `extract.main()` with argv `extract.py . <dir> --rev HEAD`, it returns 1. Its stderr holds one line
  naming `history_store` and the memory-tree kit, and `<dir>` holds no `records.jsonl`.
  Red when: the `ImportError` is not caught, so the run ends in a traceback.
- **AC6** — When `grep -c "EIGHT constructs wide" tools/memory-recall/extract.py` runs it prints `1`,
  and `grep -c "SEVEN constructs wide" tools/memory-recall/extract.py` prints `0`. The item (8) it
  adds names `BatchReader`.
  Red when: the docstring still counts seven forked constructs.

## 7. Gates

`recall floor arms` · `recall floor` · `memory-recall kit selftest` · `policy fixtures` · `python reads (a name never bound, an import outside its guard)`

`policy fixtures` guards `tools/memory-recall/extract.py` by name; `check-spec-tokens.py --legs-for`
found no other unbroad leg for it (PINNED 2026-12-23). `memory-recall kit selftest` is held, and its
run is owed to the owner's `slow suites:` opt-in. The unit adds no suite arm, and no gate here compares
the batched read with the per-file one; AC1 is that observation.

## 8. Open questions

none. The brief fixes the mechanism and its byte-identity, and the code fixes the reader, the
decode, the lazy import and the exit code (§4).

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from brief item 1 of
  2026-12-23-prompt-TOOL-dPinnedCorpus-1-brief.

## 10. Reuse audit

No reuse scout record of dPinnedCorpus names this unit, so the probe is this spec's own. The seam is
`tools/memory-tree/history_store.py#BatchReader`, used as it stands, called from
`tools/memory-recall/extract.py#read`, which is extended in place; beyond those two, no existing seam
fits, since nothing else in the memory-recall kit reads a blob at a revision. The house index lists
`tools/lib/history_store.py` as the one `cat-file --batch` reader, and `tools/chain-packet.py`
reuses it the same way. The index's other batched reader, `read_blob_batch` in `extract_code.py`,
is rejected in §4.

Recall terms used: `python tools/memory-recall/query.py "how should extract.py read every blob at a revision through one git process instead of one git show per file" --terms "cat-file batch blob reader one spawn per file git show rev extract spawn-bound Windows held-open BatchReader read_blob_batch"`,
`python tools/codebase-map/house_index.py`,
`python tools/memory-tree/gotchas.py --for-paths tools/memory-recall/extract.py tools/memory-recall/recall_conf.py`

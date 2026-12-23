# TOOL-dPinnedCorpus-2 — the floor arms extract their base corpus at one pinned revision, not from the moving tree

**Status:** CLOSED · rev-3 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · closes TOOL-dEasedEffort-3 · advances TOOL-dGroundRules-100

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dPinnedCorpus-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-1-agent-ledger.md) | log | TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-3 TOOL-dPinnedCorpus-4 |
| [2026-12-23-build-TOOL-dPinnedCorpus-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-2-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe.md) | research | TOOL-dPinnedCorpus-1 |
| [2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-1.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-2.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-4.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-4.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-1-brief.md) | research | TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-3 |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-2-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-2-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-2-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-2-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-2-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-2-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-2-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-2-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-2-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-2-6-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-2-7-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-2-7-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-2-8-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-2-8-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-dPinnedCorpus-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dPinnedCorpus-1-diff-review-round1.md) | diff-review | TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-3 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/memory-recall/test_recall_floor.py#build_base_dir` extracts the records corpus from the
worktree, so every new record can move the single-pair arms while `check-recall.py` stays unchanged.
This unit makes it extract at one full sha held in a named constant, `CORPUS_REV`, whose reason sits
beside it. At that sha the arms' literals and their 0.81 pin hold, so a new record can no longer red
them.

## 2. Scope (IN)

- **S1** — `tools/memory-recall/test_recall_floor.py` gains the module constant
  `CORPUS_REV = "57c61cf9a227bb4d1a4ada2b4a806e5490305c8b"`, the full sha and never an abbreviation.
  A comment block directly above it states its reason, in the terms §4 "The constant's comment" sets
  out. Observed by AC1.
- **S2** — `build_base_dir` passes `--rev` and `CORPUS_REV` to `extract.py`, beside the
  `--chunk-max` it passes today. Its docstring says the base is the corpus at `CORPUS_REV`, and states
  no extraction time, since the one it states today was measured over the worktree. Observed by AC2 and AC3.
- **S3** — Nothing else moves. No literal, no pin, no fixture and no other file changes.
  Observed by AC4.

## 3. Non-goals (OUT)

- No change to `RECALL_FLOOR` in `.memory-tree.conf`, to `SINGLE` and its 0.81 pin, or to any literal
  an arm asserts.
- No change to `check-recall.py`, `bench.py`, `query.py`, the served path or `recall-fixture.json`.
- No batching of `extract.py --rev`. That is `TOOL-dPinnedCorpus-1`'s unit.
- No edit to the memory-recall selftest's `order` list or its arm count. That is
  `TOOL-dPinnedCorpus-3`'s unit.
- No change to the three arms that grade the served pin over the live tree without a `--data-dir`:
  `test_audit_green`, `test_hits_disagreement_reds` and `test_served_term_lists_refuse`. They read
  the repo's own pin through `check-recall.py`, which builds its own sets, so this pin does not reach
  them, and they still move with the corpus.
- No fallback to the worktree when `CORPUS_REV` is absent from the object database, and no pre-check
  of it. §4 "When the sha is absent" says why.
- No leg guard edit in `tools/gate-legs.json`.

### Edges

- **consumes-from** `TOOL-dPinnedCorpus-1` — the batched blob read that keeps one extraction at the
  pin inside the arms leg's ceiling. Without it the arms are correct and slower than that ceiling
  (§4 "Cost").

## 4. Design

### The change

`build_base_dir` (`tools/memory-recall/test_recall_floor.py@df3b7893:243`) runs
`extract.py <ROOT> <out> --chunk-max <query.CHUNK_MAX>` with `cwd=ROOT`. The unit appends
`"--rev", CORPUS_REV` to that argv. Nothing else in the harness changes. `build_filtered` copies the
base as before, so every arm that grades a `--data-dir` now grades the corpus at the pin.

`extract.py`'s `--rev` path already exists (`tools/memory-recall/extract.py#main`). Under it the
corpus walk is `git ls-tree -r --name-only <rev> <memory root>/`
(`tools/memory-tree/id_grammar.py#corpus_files`), each file is read as `git show <rev>:<path>`
(`tools/memory-recall/extract.py#read`), and the alias source is read at that rev too
(`tools/memory-recall/extract.py#load_aliases`). The id grammar, `RECALL_EXCLUDE` and the declared
extra sources still come from the live `.memory-tree.conf`, because `extract.py` reads the conf
beside its own kit. The probe that measured the pin ran this same path with only the blob read
batched, so the conf half is the one the measurement used.

`CORPUS_REV` sits with the other module constants, after `FIXTURE`. The sha is a commit on main:
`git log -1 57c61cf9a227bb4d1a4ada2b4a806e5490305c8b` reads `merge: aNamedWedge — land onto
origin/main at 50ff2d12`, dated 2026-12-16, and it is an ancestor of `782171f8` (PINNED 2026-12-23).

### The constant's comment

The comment block above `CORPUS_REV` says four things, one sentence each:

1. The arms' literals and the 0.81 pin of `SINGLE` are derived from `h=10 R=12` under that pin.
2. At this sha the single-pair audit reads `h=10 R=12` and all 26 arms are green, as the build's
   baseline-probe record `2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe` measured
   (PINNED 2026-12-23).
3. The worktree is not the input, because a new record moved question 8 from rank 5 to rank 6 and
   read `h=9` with `check-recall.py` unchanged.
4. Moving the pin is a deliberate unit: re-derive `h` and `R` at the new sha and every literal they
   feed, or the arms red for the wrong reason.

### What pinning costs

A fixture edit whose expected record is newer than the pin, or a new arm filtering a record newer than
it, now reds until the pin moves. That is the intended coupling: the fixture and the corpus are graded
together at one revision, and a change to either is a re-derivation.

### When the sha is absent

In a clone that lacks the object, `corpus_files` raises from `git ls-tree`, `extract.py` exits
non-zero, and every arm that reads the base fails on the `extract failed:` assertion, whose stderr
tail names the `ls-tree` command and the sha. That is red, never silent. A fallback to the worktree
would bring back the drift this unit removes, so the unit adds none. Remote CI checks out full
history: it sets `fetch-depth: 0` at `.github/workflows/remote-ci.yml@66d4b6a0:68`
(PINNED 2026-12-23).

### Cost

The pin holds 17280 markdown files under `memory/` (PINNED 2026-12-23 by
`git ls-tree -r --name-only 57c61cf9a227bb4d1a4ada2b4a806e5490305c8b memory/ | grep -c '\.md$'`).
One `git show` took about 23 ms on node d over the first 200 of them, so an unbatched extraction
costs about 400 seconds (DERIVED from those two figures, measured 2026-12-23). The arms leg's ceiling
is 300 seconds (`tools/gate-legs.json`, leg `recall floor arms`, PINNED 2026-12-23). The batched read
of `TOOL-dPinnedCorpus-1` extracted the larger e0f261ed corpus in 19.7 seconds on node d
(PINNED 2026-12-23 by the baseline-probe record). This unit therefore lands after
`TOOL-dPinnedCorpus-1`, or its leg runs past its ceiling.

### What this does not check

- It does not assert that `CORPUS_REV` is an ancestor of the head.
- It does not stabilise the three served-pin arms §3 names.
- It does not re-derive the arms' literals. It holds them by holding their input.

### Inventory

The unit mints the module constant `CORPUS_REV`. No lexicon cell grades it:
`python tools/lexicon/lexicon.py --suggest CORPUS_REV --as py.constant` answered that `py.constant`
is undeclared, and the declared cells are `js.function`, `js.type`, `py.function`, `py.type` and
`sh.function` (PINNED 2026-12-23). `git grep CORPUS_REV -- tools` printed nothing at `782171f8`
(PINNED 2026-12-23). The codebase map's symbol tier lists only functions for this file, so the map
does not move.

### Alternatives rejected

- Lowering `RECALL_FLOOR` or the 0.81 pin. The brief forbids it without a recorded owner decision.
- Re-deriving the literals at `h=9`. The next record that moves a rank reds them again.
- Editing question 8 of `recall-fixture.json`. It is a non-goal, and it would mend one question and
  leave the class open.
- A relative revision such as `HEAD~N`. It moves with every commit, which is the drift itself.
- A `.memory-tree.conf` key for the pin. The pin belongs to this gov-only file alone, and a conf key
  would put it in a file adopters receive.

### Files touched (estimate)

- `tools/memory-recall/test_recall_floor.py`

## 5. Acceptance criteria

- **AC1** — When `git grep -n '^CORPUS_REV = "57c61cf9a227bb4d1a4ada2b4a806e5490305c8b"' -- tools/memory-recall/test_recall_floor.py`
  runs, it prints one line. When `git cat-file -t 57c61cf9a227bb4d1a4ada2b4a806e5490305c8b` runs, it
  prints `commit`. When `grep -n "2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe" tools/memory-recall/test_recall_floor.py`
  runs, it prints a line of the comment block above the constant, and that block names `h=10 R=12`
  and the 0.81 pin.
  Red when: the constant holds an abbreviated sha, or its reason is absent.
- **AC2** — When `grep -n '"--rev", CORPUS_REV' tools/memory-recall/test_recall_floor.py` runs, it
  prints one line, inside `build_base_dir`. When `grep -c "Extraction is ~0.4 s" tools/memory-recall/test_recall_floor.py`
  runs, it prints `0`.
  Red when: the base extraction still reads the worktree, or the docstring keeps its stale cost.
- **AC3** — When `FOREIGN_PREFIX_PROBE=1 python tools/memory-recall/test_recall_floor.py` runs, it
  prints `foreign-prefix-probe: stopped after 1 arm` and `PASS (1 assertions)`, and exits 0. That
  one arm is `test_baseline_green` over `build_base_dir`'s extraction at the pin, so it reads
  `per-id ok` and `RECALL_FLOOR ok`.
  Red when: the extraction reads the worktree as at base e0f261ed, where the single-pair audit reads
  `h=9 R=12` and the floor reds below 0.81.
  cost: one extraction at the pin,
  about 20 seconds batched and about 400 seconds unbatched, DERIVED 2026-12-23 in §4 "Cost".
  figure: `h=9 R=12` at e0f261ed is PINNED 2026-12-23 by the baseline-probe record. The base's red
  for this one arm is derived from that audit and was not run at spec time.
- **AC4** — When `git diff -U0 e0f261ed efaddee754 -- tools/memory-recall/test_recall_floor.py | grep -E '^[-+]' | grep -cE '0\.81|0\.7500|0\.9091|0\.8182'`
  runs, it prints `1`: the added comment line above `CORPUS_REV` that names the 0.81 pin of
  `SINGLE`, as AC1 and §4 "The constant's comment" sentence 1 require. With comment lines dropped,
  `git diff -U0 e0f261ed efaddee754 -- tools/memory-recall/test_recall_floor.py | grep -E '^[-+]' | grep -vE '^[-+][[:space:]]*#' | grep -cE '0\.81|0\.7500|0\.9091|0\.8182'`
  prints `0`, so no asserted literal and no `SINGLE` pin moves, and the `SINGLE` line is unchanged.
  When `git show --name-only --format= efaddee754` runs, it prints
  `tools/memory-recall/test_recall_floor.py`, this build's two deviation records of this unit
  (`memory/builds/dPinnedCorpus/build/2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-1.md` and
  `memory/builds/dPinnedCorpus/build/2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-2.md`), and the
  build-index render that the pre-commit hook requires once those records are added:
  `memory/LIVE.md`, `memory/builds/dPinnedCorpus/README.md` and the records block of
  `memory/builds/dPinnedCorpus/spec/2026-12-23-spec-TOOL-dPinnedCorpus-2.md`.
  `tools/memory-recall/test_recall_floor.py` is the only product path that moves, and
  `check-recall.py`, `recall-fixture.json`, `.memory-tree.conf` and `tools/gate-legs.json` are
  absent from the listing.
  figure: the counts `1` and `0` and the six-path listing are PINNED 2026-12-23 by the deviation
  records `2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-1` and
  `2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-2`, and were re-read at efaddee754 at this fold.
  Red when: a literal, the `SINGLE` pin, `check-recall.py`, `recall-fixture.json` or
  `.memory-tree.conf` moves with the unit.

## 6. Gates

`recall floor arms` · `recall floor`

`recall floor arms` runs this file. `recall floor` grades the served pin over the live tree and is
not moved by this unit; it is named because the brief's gates name it. `check-spec-tokens.py
--legs-for tools/memory-recall/test_recall_floor.py` printed no unbroad leg beyond them at
`782171f8` (PINNED 2026-12-23). Neither leg checks that the pin is an ancestor of the head.

New arm: tools/memory-recall/test_recall_floor.py · covers AC3 · the base e0f261ed, whose worktree extraction reads 22/26 arms green · none

The main loop observes that arm RED at e0f261ed, where it exits 1 at 22/26 (PINNED 2026-12-23 by the
baseline-probe record), and GREEN at the close, where it exits 0 at 26/26.

## 7. Open questions

none. The brief decides the sha, the constant and the input, and the code decides the rest (§4).

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft, from brief item 2 of
  2026-12-23-prompt-TOOL-dPinnedCorpus-1-brief.
- rev-2 · 2026-12-23 · AC4 · folded deviation records 2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-1
  (the literal count reads the AC1 comment line, so it prints 1 and 0 with comments dropped) and
  2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-2 (the unit commit's listing carries the two
  records and the build-index render beside the one product path).
- rev-3 · 2026-12-23 · status header (§1 header line) · folded deviation record 2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-4
  (the tail advances TOOL-dGroundRules-100 rather than closing it, by the owner's ruling, so the ask
  stays open until its accept line is observed).

## 9. Reuse audit

The seam is `extract.py --rev`, the measurement path already pinned to a sha
(`tools/memory-recall/extract.py#main`, reading through `tools/memory-tree/id_grammar.py#corpus_files`),
and the harness seam is `tools/memory-recall/test_recall_floor.py#build_base_dir`, extended in place.
No helper and no second extraction path is added. No reuse scout record of dPinnedCorpus names this
unit, so the probe is this spec's own.

Recall terms used: `python tools/memory-recall/query.py "how should a recall test pin its corpus to one git revision instead of the moving tree" --terms "extract rev pinned sha corpus revision reproducible measurement recall floor arms base dir drift"`,
`python tools/memory-tree/gotchas.py --for-paths tools/memory-recall/test_recall_floor.py`

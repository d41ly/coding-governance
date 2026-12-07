# TOOL-dLinkedLibrary-107 — the `budget` arm's touched block redefined, so a version mint and a code edit beside a header do not count, and the arm turned on in the `annotations` leg

**Status:** INPROGRESS · rev-2 · 2026-12-07 · node d · Tier-2 · base 5fede642 · streams tooling · order 16 · advances TOOL-dLinkedLibrary-26

**Carries:** node:system.annotations

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-3-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-3-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-4-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-4-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-build-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-build-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-edge-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-edge-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-spec-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dLinkedLibrary-7 lands the `annotations` leg over every arm but `budget` (its S1 and section 8
F6). The arm counts a comment block as touched where any hunk of the cumulative diff since the merge
bar's base lands on or beside it, so a lander's kit-version mint in a header and a code edit next to a
header both count. Its rev-5 pass measured 42 findings on the run branch (DERIVED, the divergence brief
2026-12-07-prompt-TOOL-dLinkedLibrary-7-divergence-brief).

This unit redefines a touched block as one whose own comment text a hunk changes, with every kit
version stamp line left out. It keeps a mint from re-keying a long block's ledger row. It measures the
old and the new predicate over the real tree before it lands. Then it turns `budget` on, by
re-declaring the leg's argv as `check` with no `--only`.

## 2. Scope (IN)

Preconditions this unit calls and does not build, each read at the run branch's head `b1301b392`:

| Precondition | Where | Built by | The shape this unit relies on |
|---|---|---|---|
| the touched set | `tools/memory-tree/annotations.py#derive_touched_blocks` | TOOL-dLinkedLibrary-11 | `(root, base)` to `{path, line, block_end, headed}` per comment block whose line range a hunk of `git diff -U0 <base>` meets; a hunk that only cuts lines meets the two lines beside its cut |
| the arm | `tools/memory-tree/annotations.py#check_block_budget` | TOOL-dLinkedLibrary-11 | a touched block over `tools/memory-tree/annotations.py#BLOCK_MAX_LINES` is red, worded `a comment block a hunk touches since <base> is <n> lines`; a note head over `tools/memory-tree/annotations.py#HEAD_MAX_BYTES` is red touched or not; every long block is compared with `untouched-long-blocks` through `tools/memory-tree/annotations.py#check_ledger_rows`; no base refuses, exit 2 |
| the base | `tools/memory-tree/annotations.py#resolve_arm_base` over `tools/memory-tree/coverage_join.py#resolve_compare_base` | TOOL-dLinkedLibrary-11 | the conf's `ANNOTATIONS_BASE`, which `--base` sets, else the merge-base of HEAD and the remote's branch where that is a proper ancestor, else the remote tip |
| the grammar arm's `required` reading | `tools/memory-tree/annotations.py#check_grammar` | TOOL-dLinkedLibrary-4 | under `required`, each block `derive_touched_blocks` returns that opens with no note head is red |
| the blocks and their keys | `tools/memory-tree/annotations.py#derive_comment_blocks`, `tools/memory-tree/annotations.py#derive_block_anchor`, `tools/memory-tree/annotations.py#derive_long_blocks` | TOOL-dLinkedLibrary-11 | a block is a run of consecutive comment lines; its key is `derive_pin_hash` of its first comment line, `#<n>` on a repeat; `derive_block_anchor` is called by `derive_long_blocks` alone |
| the plants | `tools/memory-tree/annotations.py#derive_plants`, `tools/memory-tree/annotations.py#run_plant` | TOOL-dLinkedLibrary-11 | `budget-touched` holds `over` and `at-cap`; a variant's `then` files are a second commit, the first commit its base |
| the population | the `untouched-long-blocks` `[[ledger]]` table of `tools/memory-tree/kit.toml` | TOOL-dLinkedLibrary-11 | key `path`, `anchor`; `drain = "hunk"`; `direction = "shrink-only"`; `leg = "annotations"`; home `memory/project/untouched-long-blocks.txt` |
| the widen door | `tools/memory-tree/ratchet.py#run_widen` | TOOL-dWitnessedBar-14 | `widen <population> --key <k>... --reason <text> --unit <id>` writes one widen record and one `widened:<record stem>` row per key; a new key's row counts 1 |
| the stamp shapes | the first two members of `tools/drift-audit/drift_report.py#ESCAPE_STAMP_PATTERNS` | TOOL-aMendedFleet-50 | a `gov:kit <id>@` marker and a `KIT_<NAME>_VERSION =` assignment, each matched with `search` |
| the minter | `tools/govkit/govkit.py#write_version_carriers`, run by `tools/push-main.sh#run_minter` | TOOL-aMendedFleet-64, TOOL-aMendedFleet-65 | a mint rewrites each `gov:kit <entry>@<n>` marker and the `version_from` line, inside the prepared landing the bar grades |
| the leg | the `annotations` `[[gate_leg]]` row of `tools/memory-tree/kit.toml` | TOOL-dLinkedLibrary-7 S1, INPROGRESS at `b1301b392` | argv `python3 {kit}/annotations.py check --only markers,grammar,resolve,feature,span`, no `--guard`, its `ceiling` measured at its first clean run |
| the leg factory | `tools/run-gates/leg_factory.py#run_write`, `tools/run-gates/leg_factory.py#run_check` | TOOL-dWitnessedBar-11 | `--write` renders `tools/gate-legs.json` from the declarations; `new` refuses a name already declared |
| the inline-block pattern | `tools/lib/tag_re.py` and its row in the `PARITY_ROWS` of `tools/lib/resolve-python.test.sh` | TOOL-dLinkedLibrary-4 S2 | a canonical block between `>>>` and `<<<` markers in the gov lib dir, carried byte-identical by each kit that reads it, one parity row per block |

- **S1** — The touched predicate. `derive_touched_blocks(root, base)` keeps its signature, its
  return shape and its diff, and changes which block a hunk touches. A block counts as touched where a
  hunk of `git diff -U0 <base>` does one of two things.
  - It adds or rewrites a line that is one of the block's comment lines in the working tree, and that
    line's text, as the diff's `+` line spells it, holds no kit version stamp (S2).
  - It only cuts lines, at a point whose lines on both sides lie in the block.

  So a mint that rewrites a `gov:kit` marker or a `KIT_<NAME>_VERSION` line touches nothing. A code
  line added, rewritten or cut beside a header touches nothing. A comment line edited in the same
  block as a mint still touches it. `check_block_budget` and `check_grammar`'s `required` reading both
  call this one function, so both read the new predicate (section 4, The touched predicate). The base
  does not move (section 8 F1). Observed by AC1, AC2 and AC5.
- **S2** — The stamp shapes, as one inline block. `tools/lib/kit_stamp_re.py` (new) holds the canonical
  `kit_stamp_re` block between its `>>>` and `<<<` markers, as `tools/lib/tag_re.py` holds `tag_re`:
  `KIT_STAMP_RES`, a tuple of the two compiled patterns the drift report's first two members spell. The
  block is carried byte-identical by `tools/memory-tree/annotations.py`, which reads it for S1 and S3,
  and by `tools/drift-audit/drift_report.py`, whose `ESCAPE_STAMP_PATTERNS` becomes `KIT_STAMP_RES`
  followed by its own two members, in today's order. A `kit_stamp_re` row joins the `PARITY_ROWS` of
  `tools/lib/resolve-python.test.sh`, as `tag_re`'s did. Observed by AC3.
- **S3** — The anchor and the population. `derive_long_blocks` keys a block by its first comment line
  whose text holds no kit stamp, or by its first comment line where every line holds one; the hash, the
  `#<n>` ordinal and `derive_block_anchor` are unchanged. A mint therefore re-keys no row. The long
  blocks whose first comment line holds a stamp are re-keyed once, in this pass: 4 at `b1301b392`
  (DERIVED, this spec's read of `derive_long_blocks` there), `tools/runlog/prose.py`'s header and
  `tools/run-gates/run-gates.sh`'s version block among them. Each old row is taken out of the home.
  Each new key is written by one `python tools/memory-tree/ratchet.py widen untouched-long-blocks --key
  <path><TAB><anchor> ... --reason <why> --unit TOOL-dLinkedLibrary-107` call, and each widened row's
  count is set to its block's lines. No other row of `memory/project/untouched-long-blocks.txt` changes: the population
  counts every long block, touched or not, so S1 moves none of it (section 4, The populations).
  Observed by AC4.
- **S4** — The plants. `budget-touched` in `derive_plants` gains three variants over `src/k.py`, a
  header block of `BLOCK_MAX_LINES + 1` comment lines at the top of the file, each tree's
  `untouched-long-blocks` home holding that block's row:
  - `header-mint`: the header's first line is `KIT_ALPHA_VERSION = "1.0"  # gov:kit alpha@1.0`, and the
    second commit bumps both values to `1.1`. Exit 0, `· 0 findings`, and the block's `legacy` line keyed
    by its second line.
  - `header-code`: a code line follows the header, and the second commit cuts it. Exit 0 and
    `· 0 findings`.
  - `header-edit`: the `header-mint` bump, plus one word of the header's third line edited. Exit 1,
    naming the fixture's header block at line 1 and `a comment block a hunk touches`.

  `header-mint` and `header-code` are observed red before S1 and S3 are written and green after;
  `header-edit` is red both times. The variants `over` and `at-cap` keep their verdicts. Observed by AC1.
- **S5** — The probe, run before the leg is re-declared, which reads the tree and builds nothing.
  In a detached worktree of `b1301b392` under the pass's scratch dir, the pass runs the budget arm with
  this run's BASE, `1f80ac2362ca` (the divergence brief), twice: once with that worktree's own
  `annotations.py`, the hunk predicate, and once with the pass's `annotations.py` by its path:

  ```bash
  python tools/memory-tree/annotations.py check --only budget --base 1f80ac2362ca
  python <pass tree>/tools/memory-tree/annotations.py check --only budget --base 1f80ac2362ca
  ```

  Each run's summary line, its count of `a comment block a hunk touches` lines and its count of
  `untouched-long-blocks ·` lines are written to the unit's acceptance ledger before the pass lands,
  with the new run's findings listed by path and line. The probe's run of the new predicate at the
  pass's own head is S6's precondition. Observed by AC5.
- **S6** — The leg turned on. The `annotations` `[[gate_leg]]` row of `tools/memory-tree/kit.toml`
  that TOOL-dLinkedLibrary-7's S1 declares has its `argv` re-declared as `["python3",
  "{kit}/annotations.py", "check"]`, and `python tools/run-gates/leg_factory.py --write` renders
  `tools/gate-legs.json`. Every other flag of that declaration stands as unit 7's S1 states it; `new`
  is not run, since it refuses a declared name. With no `--only`, `check` runs every entry of
  `tools/memory-tree/annotations.py#ARMS` in one process and exits the highest arm exit.
  - What the bar grades that it did not: each comment block S1 counts touched since the compare base
    and longer than `BLOCK_MAX_LINES`; every note head line longer than `HEAD_MAX_BYTES`, touched or
    not; and every long block against its `untouched-long-blocks` row, both ways, as `undeclared
    site`, `count rose`, `count fell` and `unmeasured row`. In a tree where no compare base resolves
    the leg now exits 2, until TOOL-dLinkedLibrary-52's S23 reads that case as `unarmed`.
  - The precondition, at the pass's head after S1 to S4: `python tools/memory-tree/annotations.py
    check` exits 0. A finding in a path this unit writes is fixed in the pass, its block cut to the cap
    and its dates and measurements moved to the record its note names. A finding anywhere else stops
    the pass before S6 and S7: it re-declares no leg, restates no page and returns a divergence naming
    each finding by path and line. A leg landed red holds every bar, and no row widens to excuse it,
    since the cap grades a touched block whether or not a row holds it.
  - The ceiling unit 7's S1 wrote in the leg's `[gate_leg.gov]` sub-table is compared with this pass's
    first clean run of `check`. A reading above it stops the pass the same way, naming both figures,
    since a declared ceiling is the owner's to move
    (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`).

  `memory/guides/SESSION-KICKOFF.md` gets its `last-audit:` re-stamp alone, since its `watch:` line
  lists `tools/gate-legs.json`. Observed by AC6.
- **S7** — The page. `help/annotations.md`, as unit 7's S9 leaves it, is restated:
  - `## What the checks refuse` says the bar runs every arm, `budget` included, as the `annotations`
    leg, and no longer says that `budget` runs by hand until this unit.
  - `## The comment budget` says which block a change touches: one whose own comment lines a hunk adds
    or rewrites, or a deletion inside it, with a line holding a `gov:kit` marker or a `KIT_<NAME>_VERSION`
    assignment never counted, so a version mint and a code edit beside a block touch nothing.
  - Its population table says a block's anchor is its first comment line holding no kit stamp.

  Observed by AC7.

## 3. Non-goals (OUT)

- The no-base reading. With no compare base the arm still refuses with exit 2; reading that as
  `unarmed` is TOOL-dLinkedLibrary-52's S23.
- Skipping a banner line when a block is keyed: TOOL-dLinkedLibrary-52's S24. S3 skips a stamp line
  alone.
- The other copies of the stamp shapes: the awk test in `tools/unattended/unattended.sh` and the two
  capturing patterns of `tools/govkit/govkit.py`. The first is another language, and the second reads a
  kit id and a version out of the marker, which is another predicate (section 10).
- Shrinking a long block outside this unit's write set. A finding there is a divergence (S6).
- Moving the arm's base, the cap or the head cap.
- Any arm but `budget`, and `check_grammar`'s rule beyond the predicate it shares (S1).
- Moving a `KIT_*_VERSION` constant or a `gov:kit` marker: the lander mints them at landing.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-7` — the `annotations` leg's `[[gate_leg]]` row and its `--only` arm set, which S6 re-declares as plain `check`; without the leg there is nothing to turn on
- **consumes-from** `TOOL-dLinkedLibrary-11` — `check_block_budget` and `derive_touched_blocks`, with `derive_long_blocks` and the `untouched-long-blocks` rows, which S1 redefines, S3 re-keys and S6 puts on the bar
- **hands-off** `TOOL-dLinkedLibrary-52` — its S23, the no-base case of the `budget` arm, which exits 2 on the bar from this unit until S23 reads it as `unarmed`; and its S24, whose banner skip composes with S3's stamp skip in the one anchor rule

## 4. Design

### The touched predicate

`derive_touched_blocks` reads the same `git diff -U0 --no-color --no-ext-diff <base>` it reads today,
and now also reads each hunk's `+` lines. For each file it keeps two sets of new-side line numbers:
the `+` lines, each kept where its text holds no `KIT_STAMP_RES` match, and the cuts, one per hunk
whose new-side count is 0, as the pair of lines on either side. It then reads the file's comment lines
through `extract_comment_spans`, as today, and builds its blocks with `derive_comment_blocks`. A block
is touched where a kept `+` line is one of its comment lines, or where both lines of a cut lie in it.

Both arms that read touched read this one function. `check_block_budget` grades a touched block's
length, and `check_grammar` under `required` grades a touched block's head. A version mint is the same
non-event for both, so the predicate stays one fact rather than two. The `required` variant of the
`grammar-values` plant edits a comment line, so it stays red (AC2).

The stamp test reads the `+` line's whole text, code and comment together, because the minter writes
the number on the code side of `KIT_ALPHA_VERSION = "1.0"  # gov:kit alpha@1.0`. The lexer reads that
line as a comment line holding `gov:kit alpha@1.0`, which this spec's read of
`tools/memory-tree/extract_code.py#extract_comment_spans` at `b1301b392` showed.

### The stamp shapes

Both shapes are needed. At `b1301b392`, 17 `KIT_<NAME>_VERSION` definition lines and 64 `gov:kit`
marker lines read as comment lines to the lexer (DERIVED, this spec's scratch read over the tracked
tree outside `memory/`). The two patterns are the ones `tools/drift-audit/drift_report.py` already
spells for a version stamp, so the second reader extracts the block rather than copying it, as the
charter's reuse practice asks. The block holds compiled patterns only, and each carrier imports `re`.

```python
# >>> kit_stamp_re -- canonical copy: kit_stamp_re.py in the gov lib dir (byte-identical; gated)
KIT_STAMP_RES = (re.compile(r"gov:kit [A-Za-z0-9_.-]+@"), re.compile(r"\bKIT_[A-Z0-9_]+_VERSION\s*="))
# <<< kit_stamp_re
```

### The populations

`untouched-long-blocks` counts every comment block over the cap, touched or not
(`tools/memory-tree/annotations.py#derive_long_blocks`), so S1 changes none of its rows. S3 changes the
rows whose key a mint would move. A row is added only through `ratchet.py widen`, the one door for a key
a shrink-only population gains, and is dropped when its block is cut to the cap, in the commit that
cuts it, as the `hunk` drain says. A block that shrinks and stays over the cap has its count lowered.
`ratchet (never gains)` admits S3's new keys by their widen record. `ratchet (seed laundering)` reads
the deleted rows as removed while the seed no longer measures them, which it admits.

### The whole-file comment region

A file whose comment lines form one long run is one block, and S1 grades it as any block (section 8
F2). Two such blocks, each DERIVED from its row in `memory/project/untouched-long-blocks.txt`:
`.lexicon.conf`'s, keyed `c979bb4a`, of 455 lines (DERIVED, that row), and
`tools/lib/resolve-python.test.sh`'s, keyed `134118fa`, of 131 lines (DERIVED, that row). The run's own commits added re-measure notes, with dates and
counts, inside the first and edited prose inside the second, so S1 still counts both as touched. That
is the cap doing what the systems record's Budget bullet asks: dates and measurements move to the
record the note names. Where S5 finds them at the pass's head, they are S6's divergence.

### What it does not check

- A stamp line's other text. A comment edit on a line that also carries a stamp is not counted.
- A deletion at a block's edge, which shrinks it, or a deleted stamp line inside a block, which is
  counted as any cut inside a block is.
- A code line carrying a trailing comment is a comment line to the lexer, so a code edit on it counts.
- The base. The bar grades the landing's whole diff against the merge-base, so a block any commit of
  the landing touched counts; on the default branch after landing the base is HEAD and nothing is
  touched.
- Whether a block's prose is current, only its length.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `tools/lib/kit_stamp_re.py`, its `kit_stamp_re` block | inline block, canonical in the gov lib dir | none: `py.file` is undeclared |
| `KIT_STAMP_RES` | constant, in the block | none: `py.constant` is undeclared |
| `header-mint`, `header-code`, `header-edit` | variants of the `budget-touched` plant | none |

No function is minted: S1 and S3 change `derive_touched_blocks` and `derive_long_blocks` in place.

### Rollout

The predicate and the anchor are live at landing in every reader of `annotations.py`. The leg runs
`budget` from the landing on, and an adopter receives the re-declared leg with the memory-tree kit.
`memory/map/generated/symbols.json` and `memory/map/generated/annotations.json` stay out of Files
touched: the pass runs `python tools/codebase-map/gen_map.py --write` and stages what it rewrites.

### Migration

The re-keyed rows of S3, written through one widen record and reversible by restoring the old rows and
deleting the record. No other row and no policy value moves.

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1, S3, S4, and the block S2 carries
- `tools/lib/kit_stamp_re.py` (new): S2
- `tools/drift-audit/drift_report.py`: S2's second carrier
- `tools/lib/resolve-python.test.sh`: S2's `PARITY_ROWS` row, a data line and no comment line
- `memory/project/untouched-long-blocks.txt`: S3's re-keyed rows; the widen record `ratchet.py widen`
  writes under this build's `build/` folder
- `tools/memory-tree/kit.toml`: S6's re-declared `argv`
- `tools/gate-legs.json`: rendered by `leg_factory.py --write`
- `memory/guides/SESSION-KICKOFF.md`: its `last-audit:` re-stamp and nothing else, since its `watch:` line
  lists `tools/gate-legs.json`; no other path here is on that list
- `help/annotations.md`: S7

### Alternatives rejected

- **A second leg running `budget` alone.** The brief and unit 7's section 8 F6 settle one leg; two legs
  over one module trip the meta-gates the bug class `a-new-leg-trips-a-growing-set-of-meta-gates`
  records.
- **A stamp test reading the lexer's comment text alone.** The minter writes the number on the code side
  of a version line, so the comment text of `KIT_RUN_GATES_VERSION=1.72   # gov:kit run-gates@1.72` would
  hide half the shape.
- **A copy of the two patterns in `annotations.py`.** The drift report already spells them; a copy is the
  second instance the charter's reuse practice refuses.

## 5. Production-readiness checklist

- security — N/A: no new write path, input or surface; the arm reads git and the working tree as
  today, and the one write is the ledger home through the existing widen door.
- perf / scale — the leg now runs `budget`, which reads every comment line of the tracked tree once
  through `derive_long_blocks`, as `resolve` under `every-comment-ref` already does; S6 compares the
  first clean run with the leg's declared ceiling.
- error / empty / loading states — no compare base exits 2 naming `--base`, as today; an empty diff
  touches nothing and prints `0 touched blocks`.
- observability — the arm's summary line, unchanged, and S5's two runs in the acceptance ledger.
- risks — an adopter tree with no fetched remote reds the leg with exit 2 until unit 52's S23. A block
  this run touched with real comment text, outside this unit's write set, stops S6 as a divergence.
- testing — the three plant variants of S4, the `grammar-values` plant, and the `kit_stamp_re` parity row.
- migration — S3's re-keyed rows, through one widen record.
- user docs — `help/annotations.md`, S7.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/annotations.py --fixture --plant budget-touched` runs after
  the pass, `over` exits 1 naming `a comment block a hunk touches`, `at-cap` exits 0, `header-mint` and
  `header-code` each exit 0 printing `· 0 findings`, `header-mint` prints the header's `legacy` line, and
  `header-edit` exits 1 naming the fixture's header block at line 1.
  Red when: a stamp-only or code-only hunk counts the header, or a comment edit beside a stamp is not
  counted.
- **AC2** — When `python tools/memory-tree/annotations.py --fixture --plant grammar-values` runs, its
  `required` variant exits 1 naming `a comment block a hunk touches`, and `voluntary` and
  `pushed-at-read` exit 0.
  Red when: the shared predicate stops counting a comment-text edit under `required`.
- **AC3** — When `git grep -h -A2 -e ">>> kit_stamp_re" -- tools` runs at the pass tip, it prints three
  copies of the block, the gov lib dir's canonical and the copies in `tools/memory-tree/annotations.py`
  and `tools/drift-audit/drift_report.py`, each byte-identical, and `git grep -n "gov:kit \[A-Za-z0-9_.-\]+@"
  -- tools/memory-tree tools/drift-audit` names no line outside those blocks.
  Red when: a carrier's copy drifts, or a carrier keeps a stamp pattern of its own.
- **AC4** — When `python tools/memory-tree/annotations.py check --only budget` runs at the pass tip, it
  prints no `undeclared site` and no `unmeasured row`, and `tools/runlog/prose.py`'s header row in
  `memory/project/untouched-long-blocks.txt` carries a `widened:` disposition naming the pass's widen
  record.
  Red when: a long block opening with a stamp is still keyed by that line, or a re-keyed row was written
  outside the widen door.
  figure: DERIVED at observation, the re-keyed rows being the keys `--measure` moves between the base
  and the tip.
- **AC5** — When the pass's acceptance ledger is read, it holds S5's two runs at `b1301b392`, each
  summary line and both counts, and the new run lists no block whose only changed lines since
  `1f80ac2362ca` are stamp lines or code lines.
  Red when: the probe was not run before the leg was re-declared, or the new predicate counts a
  mint-only or code-only header.
  figure: DERIVED, each count read from that run's output.
- **AC6** — When a probe reads `tools/gate-legs.json` at the pass tip, the `annotations` row's `argv`
  ends in `check` with no `--only`, `python tools/run-gates/leg_factory.py --check` exits 0, and `python
  tools/memory-tree/annotations.py check` prints an `annotations: budget:` summary line beside the other
  arms' and exits 0.
  Red when: the leg still carries `--only`, the manifest disagrees with its declaration, or an arm finds
  at the tip.
- **AC7** — When `grep -n "by hand\|KIT_<NAME>_VERSION\|first comment line holding no kit stamp"
  help/annotations.md` runs, it finds the stamp rule and the anchor rule and no sentence saying `budget`
  runs by hand.
  Red when: the page still describes the hunk predicate, or still says the bar skips `budget`.

## 7. Gates

`run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `annotations-read self-test` · `policy fixtures` · `drift-audit selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `ratchet (never gains)` · `ratchet (seed laundering)` · `recall floor` · `recall floor arms` · `writing practice (records and units)` · `docs` · `help page commands` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

Unit 7's `annotations selftest` leg runs the plants of AC1 and AC2 once that unit lands; it is not in
the manifest at `b1301b392`, so the line above cannot name it.

New arm: tools/memory-tree/annotations.py · covers AC1 · the `budget-touched` plant's `header-mint` and `header-code` variants, staged by the hunk predicate and the first-line anchor of `b1301b392` restored · none
New arm: tools/lib/resolve-python.test.sh · covers AC3 · the `kit_stamp_re` parity row, staged by one byte changed in the drift report's copy · none

## 8. Open questions

- **F1 — Which block does a hunk touch?** The arm's touched set is every block whose line range a hunk
  of the cumulative diff meets, so a mint in a header and a deletion beside one both count (S1's
  precondition row). Options: (a) a block whose own comment lines a hunk adds or rewrites, stamp lines
  left out, or a cut inside it, the base kept; (b) the hunk predicate with a hunk whose every changed
  line is a stamp dropped; (c) a per-commit touch over the base's range, the lander's commits skipped by
  subject; (d) the base moved to the unit's own pass base. (b) still counts a code deletion beside a
  header, which AC1's `header-code` reds (veto 1). (c) cannot find the mint, since the lander writes it
  into the prepared merge rather than a commit of its own (`tools/push-main.sh`, its header on kit
  versions). (d) leaves the bar's own run, the lander and remote CI, with no unit base to read.
  RESOLVED (agent, 2026-12-07, delegated): (a), the one survivor, measured over the real tree by S5
  before it lands.
  options: (a) comment lines a hunk changes, stamps left out · pick: (a) comment lines a hunk changes, stamps left out · admitted-by: principle.p18
  widens: none · relaxes: none
- **F2 — How is a whole-file comment region graded?** `.lexicon.conf`'s 455-line block is one run of
  comment lines (DERIVED, the divergence brief). Options: (a) as any block: a comment edit inside it
  is a touch, and the cap grades the whole run; (b) the cap grades only the paragraph the edit sits in,
  a run between empty comment lines; (c) such files exempted. (b) defines a block twice, once for the
  cap and once for the population, and passes a region of short paragraphs that the systems record's
  Budget bullet caps at 12 lines (PINNED there, `tools/memory-tree/annotations.py#BLOCK_MAX_LINES`). (c) is
  an exemption read as coverage, which the charter's gate practice refuses. (a) grades the most blocks
  and keeps one definition.
  RESOLVED (agent, 2026-12-07, delegated): (a), rung 3, the most feature-rich survivor; a region the
  run touched with real comment text is S6's divergence, never an exemption.
  options: (a) one block like any other > (b) the touched paragraph · pick: (a) one block like any other · admitted-by: principle.p18
  widens: none · relaxes: none
- **F3 — Does a mint on a long block's first line re-key its row?** A row's key is the hash of its
  block's first comment line, and 4 long blocks open with a stamp at `b1301b392` (DERIVED, S3), so each
  mint of their kit reads as one row gone and one gained. Options: (a) the key read from the first
  comment line holding no stamp, those rows (DERIVED, S3) re-keyed once through one widen record; (b) left as it is,
  stated as not checked, and named to unit 52's banner rule; (c) those blocks edited so a stamp does
  not open them. (b) leaves a red at every mint of those kits once `budget` is on, and a follow-up
  unit 52's scope does not hold. (c) writes four files in three kits outside this unit's write set
  (veto 3) and touches each block, which the cap then grades.
  RESOLVED (agent, 2026-12-07, delegated): (a), rung 3, the most feature-rich survivor, closing the
  class rather than its instances.
  options: (a) a stamp-free anchor line > (b) a stated gap · pick: (a) a stamp-free anchor line · admitted-by: principle.p18
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-07 · initial draft, from the spec brief 2026-12-07-prompt-TOOL-dLinkedLibrary-107-spec-brief,
  items R1 to R6, the repair unit section 8 F6 of TOOL-dLinkedLibrary-7 rev-6 recommends and the
  rescope row of `memory/builds/dLinkedLibrary/RUN.md` dated 2026-12-07T09:37:13Z adds, read with the
  divergence brief 2026-12-07-prompt-TOOL-dLinkedLibrary-7-divergence-brief at the head `b1301b392`.
- rev-2 · 2026-12-07 · section 2 S4, its `header-edit` variant · section 6 its criterion · the fixture's
  output position re-spelled as the fixture's header block at line 1, so the citation check reads no bare
  path-and-line cite · section 7 · the leg line gains `annotations-read self-test`, the leg unit 7 landed, whose
  guard names `tools/memory-tree/annotations.py`; nothing else moved, by the main loop after unit 7's pass legs.

## 10. Reuse audit

The seams extended are `tools/memory-tree/annotations.py#derive_touched_blocks`, the one touched set
both arms read, changed in place; `tools/memory-tree/annotations.py#derive_long_blocks`, the one keyer;
the inline-block pattern of `tools/lib/tag_re.py` and its `PARITY_ROWS` row, for the stamp shapes
`tools/drift-audit/drift_report.py#ESCAPE_STAMP_PATTERNS` already spells; the widen door
`tools/memory-tree/ratchet.py#run_widen`; the plant table `tools/memory-tree/annotations.py#derive_plants`;
and the leg factory's render, `tools/run-gates/leg_factory.py#run_write`. `python
tools/codebase-map/reuse_lookup.py "kit version stamp line predicate gov:kit marker KIT_VERSION mint
excluded from a diff"`, run at `b1301b392`, ranked name stems (`resolve_kit_dir`, `kit_rel`, `stamp`,
`check_marker_line`); none tests a line for a version stamp. A `git grep` for the two shapes found the
drift report's pair, the awk test in `tools/unattended/unattended.sh` and the two capturing patterns of
`tools/govkit/govkit.py#write_version_carriers`, the last two out of reach for the reasons section 3
gives. The recall query raised an `AttributeError` inside `tools/playbook/tag_index.py#load_extractors`
at `b1301b392`, so the records were read by hand: the divergence brief, unit 7's section 8 F6, unit
11's S1 to S4, and unit 52's S23 and S24.

Recall terms used: `python tools/memory-recall/query.py "which comment block does the budget arm count as touched, and does a kit version mint touch a header" --terms "budget arm touched comment block header mint gov:kit KIT_VERSION untouched-long-blocks whole-file region anchor merge-base"`

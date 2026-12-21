# TOOL-dLinkedLibrary-107 — the `budget` arm's touched block redefined, so a version mint and a code edit beside a header do not count, and a long block keyed by a line holding text

**Status:** CLOSED · rev-3 · 2026-12-07 · node d · Tier-2 · base 5fede642 · streams tooling · order 16 · advances TOOL-dLinkedLibrary-26

**Carries:** node:system.annotations

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-07-build-TOOL-dLinkedLibrary-107-acceptance-ledger.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-107-acceptance-ledger.md) | journal | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-107-widen-20.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-107-widen-20.md) | widen | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-3-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-3-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-4-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-4-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-5-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-5-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-6-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-6-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-build-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-build-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-divergence-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-divergence-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-edge-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-edge-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-107-spec-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-spec-brief.md) | journal | — |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dLinkedLibrary-7 lands the `annotations` leg over every arm but `budget` (its S1 and section 8
F6). The arm counts a comment block as touched where any hunk of the cumulative diff since the merge
bar's base lands on or beside it, so a lander's kit-version mint in a header and a code edit next to a
header both count. Its rev-5 pass measured 42 findings on the run branch (DERIVED, the divergence brief
2026-12-07-prompt-TOOL-dLinkedLibrary-7-divergence-brief).

This unit redefines a touched block as one whose own comment text a hunk changes, with every kit
version stamp line left out. It keys a long block's ledger row by a line holding text and no stamp,
so a mint re-keys no row and no row keys to an empty line. It measures the old and the new predicate
over the real tree before it lands. The leg keeps its `--only` set: turning `budget` on is a
follow-up after this build lands (section 3, section 8 F4).

## 2. Scope (IN)

Preconditions this unit calls and does not build, each read at the run branch's head `041f21311`:

| Precondition | Where | Built by | The shape this unit relies on |
|---|---|---|---|
| the touched set | `tools/memory-tree/annotations.py#derive_touched_blocks` | TOOL-dLinkedLibrary-11 | `(root, base)` to `{path, line, block_end, headed}` per comment block whose line range a hunk of `git diff -U0 <base>` meets; a hunk that only cuts lines meets the two lines beside its cut |
| the arm | `tools/memory-tree/annotations.py#check_block_budget` | TOOL-dLinkedLibrary-11 | a touched block over `tools/memory-tree/annotations.py#BLOCK_MAX_LINES` is red, worded `a comment block a hunk touches since <base> is <n> lines`; a note head over `tools/memory-tree/annotations.py#HEAD_MAX_BYTES` is red touched or not; every long block is compared with `untouched-long-blocks` through `tools/memory-tree/annotations.py#check_ledger_rows`; no base refuses, exit 2 |
| the base | `tools/memory-tree/annotations.py#resolve_arm_base` over `tools/memory-tree/coverage_join.py#resolve_compare_base` | TOOL-dLinkedLibrary-11 | the conf's `ANNOTATIONS_BASE`, which `--base` sets, else the merge-base of HEAD and the remote's branch where that is a proper ancestor, else the remote tip |
| the grammar arm's `required` reading | `tools/memory-tree/annotations.py#check_grammar` | TOOL-dLinkedLibrary-4 | under `required`, each block `derive_touched_blocks` returns that opens with no note head is red |
| the blocks and their keys | `tools/memory-tree/annotations.py#derive_comment_blocks`, `tools/memory-tree/annotations.py#derive_block_anchor`, `tools/memory-tree/annotations.py#derive_long_blocks` | TOOL-dLinkedLibrary-11 | a block is a run of consecutive comment lines; its key is `derive_pin_hash` of its first comment line, `#<n>` on a repeat; `derive_block_anchor` is called by `derive_long_blocks` alone; an empty comment line, a JavaScript file's `/**` opener among them, hashes to `e3b0c442`, the hash of empty text (`tools/memory-tree/design_lib.py#derive_pin_hash`) |
| the plants | `tools/memory-tree/annotations.py#derive_plants`, `tools/memory-tree/annotations.py#run_plant` | TOOL-dLinkedLibrary-11 | `budget-touched` holds `over` and `at-cap`; a variant's `then` files are a second commit, the first commit its base |
| the population | the `untouched-long-blocks` `[[ledger]]` table of `tools/memory-tree/kit.toml` | TOOL-dLinkedLibrary-11 | key `path`, `anchor`; `drain = "hunk"`; `direction = "shrink-only"`; `leg = "annotations"`; home `memory/project/untouched-long-blocks.txt` |
| the widen door | `tools/memory-tree/ratchet.py#run_widen` | TOOL-dWitnessedBar-14 | `widen <population> --key <k>... --reason <text> --unit <id>` writes one widen record under the unit's build's `build/` folder and one `widened:<record stem>` row per key; a new key's row counts 1, and an existing key's count is raised by one (`tools/memory-tree/ratchet.py#run_plant_ceiling_widened`) |
| the widened row's grade | `tools/lib/legacy_ledger.py#compare_to_base`, read by `tools/memory-tree/ratchet.py#run_never_gains` | TOOL-dWitnessedBar-14 | under `shrink-only`, a row whose disposition is `widened:` is neither `gained` nor `raised`, whatever its count, where its record holds its key |
| the stamp shapes | the first two members of `tools/drift-audit/drift_report.py#ESCAPE_STAMP_PATTERNS` | TOOL-aMendedFleet-50 | a `gov:kit <id>@` marker and a `KIT_<NAME>_VERSION =` assignment, each matched with `search` |
| the minter | `tools/govkit/govkit.py#write_version_carriers`, run by `tools/push-main.sh#run_minter` | TOOL-aMendedFleet-64, TOOL-aMendedFleet-65 | a mint rewrites each `gov:kit <entry>@<n>` marker and the `version_from` line, inside the prepared landing the bar grades |
| the leg | the `annotations` row of `tools/gate-legs.json`, declared by the `annotations` `[[gate_leg]]` row of `tools/memory-tree/kit.toml` | TOOL-dLinkedLibrary-7 S1, CLOSED | argv `python3 {prefix}/memory-tree/annotations.py check --only markers,grammar,resolve,feature,span`, no guard; this unit leaves it as it stands |
| the plants' leg | the `annotations selftest` row of `tools/gate-legs.json` | TOOL-dLinkedLibrary-7, CLOSED | argv `python3 {prefix}/memory-tree/annotations.py --selftest`, which runs every plant of `derive_plants` |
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
- **S3** — The anchor and the population, reconciled through one widen record.
  - The anchor. `derive_long_blocks` keys a block by its first comment line whose text is non-empty
    once stripped and holds no kit stamp (S2), or by its first comment line where no line does. The
    hash, the `#<n>` ordinal and `derive_block_anchor` are unchanged. A mint therefore re-keys no row,
    and no row keys to `e3b0c442`, the empty line's hash.
  - The re-keyed blocks. 45 long blocks change key under this rule at `041f21311` (DERIVED, this
    spec's scratch read of `derive_long_blocks` there, old anchor against new). 4 of them open with a
    stamp, `tools/runlog/prose.py`'s header and `tools/run-gates/run-gates.sh`'s version block among
    them, and 41 open with an empty comment line, most of them a JavaScript `/**` opener in
    `tools/hooks/scratch-guard.js` and `tools/unattended/gate-guard.js`. 44 of the 45 hold a row today;
    the 45th, `tools/hooks/annotations-read.js`'s header, is one of the undeclared sites below.
  - The drift at the head. Unit 7's landing left 7 `untouched-long-blocks ·` findings that owe
    nothing to S1 or S3 (DERIVED, the divergence brief, and re-read by this spec's scratch compare of
    `derive_long_blocks` with the home at `041f21311`). 4 are undeclared sites, in
    `tools/hooks/annotations-read.js` (two), `tools/runlog/follow_through.py` and
    `tools/memory-tree/annotations.py`. 3 are counts that rose, in `.lexicon.conf`,
    `tools/playbook/code_record.py` and `tools/runlog/selftest.py`.
  - The reconciliation. The pass derives the key set at its tip, after S1 to S4, as every key
    `python tools/memory-tree/annotations.py check --only budget --measure` prints that the home
    lacks or holds at a lower count. It passes that whole set to one `python
    tools/memory-tree/ratchet.py widen untouched-long-blocks --key <path><TAB><anchor> ... --reason
    <why> --unit TOOL-dLinkedLibrary-107` call. Each widened row's count is then set to its block's
    measured lines, and the home keeps no row under a re-keyed block's old key.
    No other row of `memory/project/untouched-long-blocks.txt` changes: S1 moves none of it, since
    the population counts every long block, touched or not (section 4, The populations).

  Observed by AC4.
- **S4** — The plants. `budget-touched` in `derive_plants` gains three variants over `src/k.py`, a
  header block of `BLOCK_MAX_LINES + 1` comment lines at the top of the file, each tree's
  `untouched-long-blocks` home holding that block's row:
  - `header-mint`: the header's first line is `KIT_ALPHA_VERSION = "1.0"  # gov:kit alpha@1.0`, its
    second an empty comment line, `#`, and its third a line of text; the second commit bumps both
    values to `1.1`. Exit 0, `· 0 findings`, and the block's `legacy` line keyed by its third line.
  - `header-code`: a code line follows the header, and the second commit cuts it. Exit 0 and
    `· 0 findings`.
  - `header-edit`: the `header-mint` bump, plus one word of the header's fourth line edited. Exit 1,
    naming the fixture's header block at line 1 and `a comment block a hunk touches`.

  `header-mint` and `header-code` are observed red before S1 and S3 are written and green after;
  `header-edit` is red both times. The variants `over` and `at-cap` keep their verdicts. Observed by AC1.
- **S5** — The probe, which reads the tree and builds nothing. In the pass's own tree at its head,
  after S1 to S4, the pass runs the budget arm twice with this run's BASE, `1f80ac2362ca` (the
  divergence brief), which is also the base `resolve_arm_base` resolved at `041f21311` (DERIVED, the
  divergence brief). The old predicate runs as the pass base's `annotations.py`, read into the pass's
  scratch dir with `git show`; `PYTHONPATH` names the pass tree's memory-tree kit, so its sibling
  imports resolve, since the scratch dir holds that one file. The new predicate runs as the pass's own
  copy:

  ```bash
  git show <pass base>:tools/memory-tree/annotations.py > <scratch dir>/annotations.py
  PYTHONPATH=tools/memory-tree python <scratch dir>/annotations.py check --only budget --base 1f80ac2362ca
  python tools/memory-tree/annotations.py check --only budget --base 1f80ac2362ca
  ```

  Each run's summary line, its count of `a comment block a hunk touches` lines and its count of
  `untouched-long-blocks ·` lines are written to the unit's acceptance ledger before the pass lands,
  with the new run's touched findings listed by path and line. No detached worktree is made: the
  worktree-isolation hook refuses one. Observed by AC5.
- **S6** — The leg stays as it stands, and turning `budget` on moves out of this build, to the
  follow-up section 3 names (section 8 F4). The pass writes nothing for it: the leg's argv, its
  declaration and the kickoff manifest are not written. Observed by AC6.
- **S7** — The page. `help/annotations.md`, as unit 7's S9 leaves it, is restated:
  - `## What the checks refuse` keeps its sentence that `budget` runs by hand, and names why and the
    follow-up: the bar grades a landing against its merge-base, so the comment blocks this run's own
    commits touched stay touched until that base moves past them, and a follow-up then turns the arm
    on in the leg.
  - `## The comment budget` says which block a change touches: one whose own comment lines a hunk adds
    or rewrites, or a deletion inside it, with a line holding a `gov:kit` marker or a `KIT_<NAME>_VERSION`
    assignment never counted, so a version mint and a code edit beside a block touch nothing.
  - Its population table says a block's anchor is its first comment line holding text and no kit
    stamp.

  Observed by AC7.

## 3. Non-goals (OUT)

- Turning `budget` on in the `annotations` leg. A follow-up does it after this build lands, by
  re-declaring the leg's argv as plain `check` with no `--only`, rendering `tools/gate-legs.json` and
  re-stamping the kickoff manifest. The main loop files that follow-up as an ask in this build's
  backlog at the close. Why: the bar grades a landing against its merge-base, so the 48 blocks this
  run's commits touched with real comment text (DERIVED, the divergence brief) stay touched for this
  build's own landing whichever predicate runs, and the arm on the bar inside this build reds that
  landing by construction. Once the merge-base moves past those commits they touch nothing (section 8
  F4).
- The no-base reading. With no compare base the arm still refuses with exit 2; reading that as
  `unarmed` is TOOL-dLinkedLibrary-52's S23, and with the arm off the bar it is read by hand alone.
- Skipping a banner line when a block is keyed: TOOL-dLinkedLibrary-52's S24. S3 skips a stamp line
  and an empty line alone.
- The other copies of the stamp shapes: the awk test in `tools/unattended/unattended.sh` and the two
  capturing patterns of `tools/govkit/govkit.py`. The first is another language, and the second reads a
  kit id and a version out of the marker, which is another predicate (section 10).
- Cutting the blocks this run touched, in this unit's write set or outside it (section 8 F4).
- Moving the arm's base, the cap or the head cap.
- Any arm but `budget`, and `check_grammar`'s rule beyond the predicate it shares (S1).
- Moving a `KIT_*_VERSION` constant or a `gov:kit` marker: the lander mints them at landing.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-7` — the `annotations` leg and its `--only` arm set, which AC6 reads as unchanged, and the `annotations selftest` leg, which runs S4's plants
- **consumes-from** `TOOL-dLinkedLibrary-11` — `check_block_budget` and `derive_touched_blocks`, with `derive_long_blocks` and the `untouched-long-blocks` rows, which S1 redefines and S3 re-keys
- **hands-off** `TOOL-dLinkedLibrary-52` — its S24, whose banner skip composes with S3's stamp and empty-line skip in the one anchor rule
- **hands-off** external — the follow-up that turns `budget` on in the `annotations` leg once the merge-base has moved past this run's commits, filed as an ask at this build's close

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
`tools/memory-tree/extract_code.py#extract_comment_spans` at `041f21311` showed.

### The stamp shapes

Both shapes are needed. At `041f21311`, 18 `KIT_<NAME>_VERSION` definition lines and 81 `gov:kit`
marker lines read as comment lines to the lexer (DERIVED, this spec's scratch read of
`tools/memory-tree/annotations.py#scan_comment_lines` there). The two patterns are the ones `tools/drift-audit/drift_report.py` already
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
rows whose key the new anchor moves, and takes in the drift unit 7's landing left. A row is added or
raised only through `ratchet.py widen`, the one door for a key a shrink-only population gains, and is
dropped when its block is cut to the cap, in the commit that cuts it, as the `hunk` drain says. A block
that shrinks and stays over the cap has its count lowered. `ratchet (never gains)` admits every
widened row by its one widen record, whatever count the row then holds
(`tools/lib/legacy_ledger.py#compare_to_base`). `ratchet (seed laundering)` reads the deleted rows as
removed while the seed no longer measures them, which it admits.

The key set is derived at the pass tip rather than pinned here, because the pass's own edits to
`tools/memory-tree/annotations.py` can move that file's undeclared block. One widen call carries it
all, so one record explains every row this unit adds or raises.

### The whole-file comment region

A file whose comment lines form one long run is one block, and S1 grades it as any block (section 8
F2). Two such blocks: `.lexicon.conf`'s, keyed `c979bb4a`, of 462 lines (DERIVED) at `041f21311` against its
row's 455 (DERIVED, this spec's scratch read of `derive_long_blocks` there, and that row), and
`tools/lib/resolve-python.test.sh`'s, keyed `134118fa`, of 131 lines (DERIVED, its row). The run's
own commits added re-measure notes, with dates and counts, inside the first and edited prose inside
the second, so S1 still counts both as touched. That is the cap doing what the systems record's Budget
bullet asks: dates and measurements move to the record the note names. They are among the blocks
section 8 F4 leaves to the follow-up, and the first one's risen count is among S3's widened rows.

### What it does not check

- A stamp line's other text. A comment edit on a line that also carries a stamp is not counted.
- A deletion at a block's edge, which shrinks it, or a deleted stamp line inside a block, which is
  counted as any cut inside a block is.
- A code line carrying a trailing comment is a comment line to the lexer, so a code edit on it counts.
- The base. The bar grades the landing's whole diff against the merge-base, so a block any commit of
  the landing touched counts; on the default branch after landing the base is HEAD and nothing is
  touched.
- Whether a block's prose is current, only its length.
- A block whose every comment line is empty or carries a stamp keys by its first line, as today, so
  a mint on such a block still re-keys its row.
- A landing's touched blocks on the bar. The arm stays off the `annotations` leg until the follow-up
  section 3 names, so the bar grades no touched block's length and no head line's bytes; a run by
  hand and the `annotations selftest` plants are the only readers until then.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `tools/lib/kit_stamp_re.py`, its `kit_stamp_re` block | inline block, canonical in the gov lib dir | none: `py.file` is undeclared |
| `KIT_STAMP_RES` | constant, in the block | none: `py.constant` is undeclared |
| `header-mint`, `header-code`, `header-edit` | variants of the `budget-touched` plant | none |

No function is minted: S1 and S3 change `derive_touched_blocks` and `derive_long_blocks` in place.

### Rollout

The predicate and the anchor are live at landing in every reader of `annotations.py`: a run of
`check --only budget` by hand, `--measure`, the `annotations` leg's `grammar` arm under `required`, and
the `annotations selftest` plants. The leg's arm set does not move, so no bar reads `budget` until the
follow-up. `memory/map/generated/symbols.json` and `memory/map/generated/annotations.json` stay out of
Files touched: the pass runs `python tools/codebase-map/gen_map.py --write` and stages what it rewrites.

### Migration

The re-keyed, added and raised rows of S3, written through one widen record and reversible by
restoring the old rows and deleting the record. No other row and no policy value moves.

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1, S3, S4, and the block S2 carries
- `tools/lib/kit_stamp_re.py` (new): S2
- `tools/drift-audit/drift_report.py`: S2's second carrier
- `tools/lib/resolve-python.test.sh`: S2's `PARITY_ROWS` row, a data line and no comment line
- `memory/project/untouched-long-blocks.txt`: S3's re-keyed, added and raised rows
- `memory/builds/dLinkedLibrary/build/<date>-build-TOOL-dLinkedLibrary-107-widen-<n>.md` (new): S3's
  one widen record, its date and `<n>` the ones `ratchet.py widen` writes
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
- perf / scale — no leg's cost moves: the `annotations` leg keeps its arm set. The touched predicate
  reads the `+` lines of the diff it already reads, and the anchor scans a block's lines until one
  holds text and no stamp.
- error / empty / loading states — no compare base exits 2 naming `--base`, as today; an empty diff
  touches nothing and prints `0 touched blocks`.
- observability — the arm's summary line, unchanged, and S5's two runs in the acceptance ledger.
- risks — with `budget` off the bar until the follow-up, a landing may lengthen a touched block past
  the cap unseen by the bar. The widen record admits every row S3 adds or raises, so a wrong key in it
  is admitted too; AC4 reads the home against `--measure` at the tip.
- testing — the three plant variants of S4, the `grammar-values` plant, and the `kit_stamp_re` parity row.
- migration — S3's re-keyed, added and raised rows, through one widen record.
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
  prints no `undeclared site`, no `count rose` and no `unmeasured row`; `tools/runlog/prose.py`'s header
  row in `memory/project/untouched-long-blocks.txt` carries a `widened:` disposition naming the pass's
  widen record; and `grep -cP "\te3b0c442" memory/project/untouched-long-blocks.txt` prints 0.
  Red when: a long block opening with a stamp or an empty comment line is still keyed by that line, a
  drift row is left unreconciled, or a re-keyed row was written outside the widen door.
  figure: DERIVED at observation, the widened rows being the keys `--measure` prints that the base's
  home lacks or holds lower.
- **AC5** — When the pass's acceptance ledger is read, it holds S5's two runs in the pass tree at its
  head, each summary line and both counts, and the new run lists no block whose only changed lines
  since `1f80ac2362ca` are stamp lines or code lines.
  Red when: either run is missing, the old run did not read the pass base's copy, or the new predicate
  counts a mint-only or code-only header.
  figure: DERIVED, each count read from that run's output.
- **AC6** — When `python tools/memory-tree/annotations.py check --only budget` runs at the pass tip, it
  prints its `annotations: budget:` summary line, and `git diff --exit-code <pass base> --
  tools/gate-legs.json tools/memory-tree/kit.toml` exits 0, so the `annotations` row's argv still
  carries its `--only` set.
  Red when: the arm refuses with exit 2 at the tip, or the pass re-declared or re-rendered the leg.
- **AC7** — When `grep -n "by hand\|KIT_<NAME>_VERSION\|first comment line holding text and no kit
  stamp" help/annotations.md` runs, it finds the stamp rule, the anchor rule and the sentence saying
  `budget` runs by hand, and that sentence names the follow-up that turns it on.
  Red when: the page still describes the hunk predicate or the first-line anchor, or says the bar runs
  `budget`.

## 7. Gates

`annotations` · `annotations selftest` · `annotations-read self-test` · `policy fixtures` · `drift-audit selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `ratchet (never gains)` · `ratchet (seed laundering)` · `ratchet (both ways)` · `recall floor` · `recall floor arms` · `writing practice (records and units)` · `docs` · `help page commands` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

`annotations selftest` runs the plants of AC1 and AC2. The `annotations` leg runs `grammar`, whose
`required` reading calls S1's predicate; its argv is the one AC6 reads as unchanged.

New arm: tools/memory-tree/annotations.py · covers AC1 · the `budget-touched` plant's `header-mint` and `header-code` variants, staged by the hunk predicate and the first-line anchor of the pass base restored · none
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
  run touched with real comment text waits for the follow-up F4 settles, never an exemption.
  options: (a) one block like any other > (b) the touched paragraph · pick: (a) one block like any other · admitted-by: principle.p18
  widens: none · relaxes: none
- **F3 — Does a mint on a long block's first line re-key its row?** A row's key is the hash of its
  block's first comment line, and 4 long blocks open with a stamp at `041f21311` (DERIVED, S3), so each
  mint of their kit reads as one row gone and one gained. Options: (a) the key read from the first
  comment line holding no stamp, those rows (DERIVED, S3) re-keyed once through one widen record; (b) left as it is,
  stated as not checked, and named to unit 52's banner rule; (c) those blocks edited so a stamp does
  not open them. (b) leaves a red at every mint of those kits once `budget` is on, and a follow-up
  unit 52's scope does not hold. (c) writes four files in three kits outside this unit's write set
  (veto 3) and touches each block, which the cap then grades.
  RESOLVED (agent, 2026-12-07, delegated): (a), rung 3, the most feature-rich survivor, closing the
  class rather than its instances. At rev-3 the anchor line must also hold text, so no row keys to the
  empty line's hash, and the re-keyed rows are those S3 derives.
  options: (a) a stamp-free anchor line > (b) a stated gap · pick: (a) a stamp-free anchor line · admitted-by: principle.p18
  widens: none · relaxes: none
- **F4 — Does this build turn `budget` on in the leg, given the blocks this run touched?** The bar
  grades a landing against its merge-base, so the 48 blocks this run's commits touched with real
  comment text (DERIVED, the divergence brief) stay touched for this build's own landing whichever
  predicate runs, and turning `budget` on inside this build reds that landing by construction. 3 of
  them lie in this unit's write set and 45 do not, across files in six kits (DERIVED, the
  divergence brief). Options: (a) S6 leaves this build, the leg keeps its `--only` set and `budget`
  keeps running by hand; a follow-up turns the leg on after this build lands, when the merge-base
  moves past these commits, and the main loop files it as an ask at the close; (b) the pass cuts all
  48 blocks, writing files in six kits, several on the write sets of units 14, 46 and 52
  still to come (veto 3); (c) module docstrings carved out of the block definition, an exemption read
  as coverage, which the charter's gate practice refuses; (d) a later base, which F1 (d) already
  rejects.
  RESOLVED (agent, 2026-12-07, delegated): (a), the one survivor.
  options: (a) the leg turned on after landing > (b) every touched block cut · pick: (a) the leg turned on after landing · admitted-by: principle.p18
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
- rev-3 · 2026-12-07 · section 1 · section 2 S3 S4 S5 S6 S7 and the precondition table · section 3 and
  its Edges · section 4 · section 5 · AC4 AC5 AC6 AC7 · section 7 · section 8 F2 F3 F4 · section 10 ·
  by the divergence brief 2026-12-07-prompt-TOOL-dLinkedLibrary-107-divergence-brief, items R1 to R4
  and its closing item, after the pass of `wf_893e9875-852` returned a divergence at `041f21311`. R1:
  F4 settled as (a), S6 moved out of this build to a follow-up filed at the close, and
  `tools/memory-tree/kit.toml`, `tools/gate-legs.json` and `memory/guides/SESSION-KICKOFF.md` left
  Files touched; AC6 reads the arm's summary line and the leg's argv unchanged; S7 and AC7 keep the
  page's by-hand sentence, naming the follow-up. R2: the 7 drift findings of unit 7's landing and the
  re-keyed rows reconciled through one widen record, its path in Files touched. R3: the anchor skips
  an empty comment line, and S3's count re-derived at `041f21311` as 45, from 4. R4: S5 runs twice in
  the pass tree at its head, the old predicate as the pass base's copy read with `git show`, with no
  detached worktree. Closing item: every precondition re-read at `041f21311`, the leg row restated to
  unit 7 CLOSED and the leg factory row cut with S6, and the section 7 leg line re-derived from the
  Files touched left. Edges: the edge from unit 7 now names the leg AC6 reads unchanged and the
  `annotations selftest` leg; the edge from unit 11 no longer says this unit puts the arm on the bar;
  the edge to unit 52 names S24 alone, since its S23 no longer reads the bar's case from this unit;
  and a `hands-off` external edge names the follow-up.

## 10. Reuse audit

The seams extended are `tools/memory-tree/annotations.py#derive_touched_blocks`, the one touched set
both arms read, changed in place; `tools/memory-tree/annotations.py#derive_long_blocks`, the one keyer;
the inline-block pattern of `tools/lib/tag_re.py` and its `PARITY_ROWS` row, for the stamp shapes
`tools/drift-audit/drift_report.py#ESCAPE_STAMP_PATTERNS` already spells; the widen door
`tools/memory-tree/ratchet.py#run_widen`; the plant table `tools/memory-tree/annotations.py#derive_plants`;
and, for the rev-3 reconciliation, the same widen door read with
`tools/lib/legacy_ledger.py#compare_to_base`. `python
tools/codebase-map/reuse_lookup.py "kit version stamp line predicate gov:kit marker KIT_VERSION mint
excluded from a diff"`, run at `b1301b392`, ranked name stems (`resolve_kit_dir`, `kit_rel`, `stamp`,
`check_marker_line`); none tests a line for a version stamp. A `git grep` for the two shapes found the
drift report's pair, the awk test in `tools/unattended/unattended.sh` and the two capturing patterns of
`tools/govkit/govkit.py#write_version_carriers`, the last two out of reach for the reasons section 3
gives. The recall query raised an `AttributeError` inside `tools/playbook/tag_index.py#load_extractors`
at `b1301b392`, so the records were read by hand: the divergence brief, unit 7's section 8 F6, unit
11's S1 to S4, and unit 52's S23 and S24. At rev-3, at `041f21311`, `python
tools/codebase-map/reuse_lookup.py "comment block anchor first non-empty line skip empty comment line
kit stamp"` ranked name stems again (`resolve_kit_dir`, `kit_rel`, `stamp`, `skip`, `anchors`); none
keys a block by a line holding text, so the anchor rule stays inside `derive_long_blocks`. The recall
query raised the same error inside `tools/playbook/tag_index.py#load_extractors` there, so the
divergence brief and the code were read by hand.

Recall terms used: `python tools/memory-recall/query.py "which comment block does the budget arm count as touched, and does a kit version mint touch a header" --terms "budget arm touched comment block header mint gov:kit KIT_VERSION untouched-long-blocks whole-file region anchor merge-base"`, and at rev-3 `python tools/memory-recall/query.py "which comment line keys a long comment block, and does an empty comment line or a kit stamp open it" --terms "derive_block_anchor anchor empty comment line e3b0c442 kit stamp untouched-long-blocks widen re-key budget leg merge-base"`

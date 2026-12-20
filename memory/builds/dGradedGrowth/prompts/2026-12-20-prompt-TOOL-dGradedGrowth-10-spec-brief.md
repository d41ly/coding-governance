# Spec brief — dGradedGrowth units 10 to 12: the closing review's round 1, fixed by write set

**Serves:** research TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12
**Caused-by:** TOOL-dGradedGrowth-10

Read first: the build README, whose build-level rules bound every unit's write set; the prompt record
`2026-12-20-prompt-TOOL-dGradedGrowth-1-brief.md`, whose Non-goals are the cut-line; and the review
report under `reviews/`, `2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1.md`, the
items your unit names there WHOLE with their rows in the appendix. Each item states its site, the
skeptic's fix verdict, the fix and its left-shift gate. Units 1 to 5 are built and CLOSED; their specs
stay as they are, and you change their code. Round 2 of the review reads what these units build. Write
ONLY the unit your handoff names. Verify every fact below against the code before building on it.

## The units

| Unit | Closes | Writes (estimate; the spec owns the final list) |
|---|---|---|
| TOOL-dGradedGrowth-10 | H1 (ids 1, 5, 10), M2 (ids 8, 12), L1 (id 2) | `tools/gate-lint/sh_hygiene.py`, `tools/gate-lint/README.md`, `memory/project/spawn-idiom-sites.txt` only where a count moves |
| TOOL-dGradedGrowth-11 | M1 (id 4), and the reuse scout's leaked git environment | `tools/roles/check_roles.py`, `tools/roles/adopt-roles.test.sh` arm 55, `tools/roles/README.md`, `help/size-caps.md`, the suite's `memory/project/shell-role.txt` row with its widen record |
| TOOL-dGradedGrowth-12 | M3 (id 6), M4 (id 7), M5 (ids 9, 11) | `tools/playbook/gov_tag.py`, `tools/playbook/positional.py`, `help/tags.md` or `tools/playbook/README.md` only where a plant list is stated, one seen-red record under this build's `build/` |

The three write sets are disjoint in their authored files. They share generated ones, so they build one
after another: all three carry a distinct order.

## Unit 10 — what the quote reader does not model, it counts whole

- **H1 is a class, and the direction is fewer rules, not more.** `derive_literal_map` returned
  `closed=True` after reading a source wrongly, because it guesses at shapes it does not model. Make the
  fallback the rule: where the walk meets a shape it cannot read with certainty, it answers
  `closed=False`, the caller counts every site, and the run prints its `quoting not read` note.
- **Measured over the tracked shell sources at `63f84844`:** every source closes; two hold a backtick
  substitution, `tools/memory-tree/merge-rows.test.sh` and `tools/unattended/check-playbook.test.sh`, and
  neither holds a quote, an escape or a `#` inside one; none holds a `#` straight after a `)`; one,
  `tools/memory-tree/check-memory-hygiene.sh`, opens `((` where the two closing parentheses are not
  adjacent. So refusing those shapes costs at most that one file. Re-measure it, and say what each
  refusal does to the registry's counts.
- **The shapes, from the report:** a quote, an escape or a `#` met while any frame of the stack is a
  backtick; a `((` or `$((` whose close is not an adjacent `))`; a `#` straight after a `)`. The report's
  two sources that guard against the rejected fix, `x=$(true)#$(pure a)` and `x=$((1))#$(pure a)`, must
  stay sites.
- **M2.** A rule no tracked source needs is replaced by the refusal rather than given a test: ask that of
  `PATTERN_PARAM`, of the backtick context and of the `((…))` command context, and give each rule you
  keep a `quoting_cases` row that reds with that rule cut. The report gives the rows.
- **Look for a fifth shape yourself.** Before you settle the rule, write a short list of sources bash
  runs a `$(` in, compare the reader with bash on each, and name in the spec what the reader still reads
  with certainty. The list belongs in the spec, so a reviewer can extend it.
- **L1.** The first quoted argument of a command-position `trap` is code for both tests, the `$(` classes
  and `var-pipe`. Take the cheapest form that is right for both.
- Each new row is red on the code as it stands, or red with its own rule cut, and `FLOOR_ASSERTIONS`
  moves by the rows added.

## Unit 11 — whose file is it

- **M1.** The skeptic's corrected fix, not the finder's: before the hash comparison,
  `check_source_owned` answers "" (owned) where a matched receipt row's role is `adopter-owned` or its
  evidence is `unattributed`. Never infer ownership from `gov_oid` against `oid`. Name the one case that
  stays ungraded beside the merged update, in the README, the help page and the code comment.
- Three arm 55 cases, as the report's left-shift gate lists them: an `adopter-owned` row, an
  `unattributed` row, and a `pinned` row re-stamped by an update.
- **The scout's difference.** `read_base_source` runs git with the inherited environment, while the
  roles kit's other git calls drop every `GIT_` variable. An inherited `GIT_DIR` points the base read at
  another repository. Drop them in that call too, and check what `resolve_compare_base` beside it does in
  the same environment: if the base itself then comes from another repository, say so and close it in
  the roles kit's own call, or name it in "What this does not check". One arm 55 case sets `GIT_DIR` to
  another repository and reads the same verdict.
- The suite is a shell file at its ratchet row: the pass raises the row with its own widen record, as
  units 1 and 2 did.

## Unit 12 — the reader nobody's plant reaches

- **M3.** A plant, or an extension of `positional-forked-before`, whose pre-fork record holds a lone
  carriage return above its file:line citation, asserting the grandfathered line at git's own number.
- **M4.** A `positional-grep-fails` plant asserting exit 2 and `git grep failed:`.
- **M5.** Unit 3's three plants, `positional-line-break`, `positional-handed-listed` and
  `positional-no-roles`, seen red on their breaks and green restored, one seen-red line each naming the
  plant, under an `**Evidences:** TOOL-dGradedGrowth-3` block of a new seen-red record. Run each plant
  through `gov_tag.py --fixture --plant`, as deviation 5 of TOOL-dGradedGrowth-5 did. This unit's own two
  plants get their lines too. The join by arm itself is asked for in TOOL-dGradedGrowth-13, so write no
  code for it.

## Shared rules

- No unit edits `.githooks/`, `tools/memory-tree/`, `tools/workflows/`, `tools/unattended/`,
  `tools/govkit/` or `tools/gate-legs.json`.
- Each spec's section 7 names its `New arm:` lines. No suite, bar or gate leg runs in a pass; a direct
  probe of the code shows each arm red and then green.
- Each spec's Files touched names its own spec, its acceptance ledger, the build README, and every
  generated file the change re-renders: the four map files where a symbol or a class moves,
  `memory/project/code-purpose-pending.txt` where a function is added or renamed.
- A kit file names no `tools/<kit>/` path and no quoted kit directory, since adopters install under
  another prefix.
- Figures in a spec are pinned as the writing practice asks.

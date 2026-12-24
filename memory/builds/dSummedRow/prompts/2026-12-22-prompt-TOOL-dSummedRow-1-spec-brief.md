# Spec brief — dSummedRow: the shared design every unit's spec is written against

**Serves:** research TOOL-dSummedRow-1 TOOL-dSummedRow-2
**Caused-by:** TOOL-dSummedRow-1

Read first: the build README and the prompt record `2026-12-22-prompt-TOOL-dSummedRow-1-brief.md`. Its A1 to
A4 are the definition of done and its Non-goals the cut-line; every spec carries the criteria it owns, verbatim in
meaning, and no criterion twice. Write ONLY the unit your handoff names.

## The defect, measured at BASE `83efb38c74`

- `tools/memory-tree/merge-rows.py` `resolve_rows` (about lines 939-1013) settles a ledger key both sides changed
  through `_resolve_lower_count` (about lines 924-936): the side with the lower count wins with its sha and
  disposition. A key both sides ADDED takes the lower count too (TOOL-dWitnessedBar-51 S31).
- The rule ignores the ledger's declared direction. `check_ledger` reads the header but `merge` hands
  `resolve_rows` only the key arity.
- Reproduced by the placement probe `6677f4ffb12d.probe-2` (verdict confirmed, pinned at `70e4d30ffa`): a
  shell-role ledger with `%O` 17889, `%A` 18422 and `%B` 17914 merges to 17914 at exit 0, and the audit line reads
  `0 row conflicts ... census ledger-keyed, clean`. The true count after dLightToll's landing was 18447
  (`memory/builds/dLightToll/build/2026-12-21-build-TOOL-dLightToll-5-widen-11.md`).
- What the counts mean, per `tools/lib/legacy_ledger.py`: `compare_counts` reds both `count rose` and
  `count fell` for every direction but `ceiling`, so a `shrink-only`, `declared-set` or `append-only` row is an
  EXACT pin of a measured population (offences, or with `count = "measured"` a file's code lines, shell-role's
  case). A `ceiling` row is a cap: a lower measured value is no finding, and `compare_to_base` reds any raise of
  it (`above ceiling`). Ceiling rows carry dates and timings (date-cutoffs, fork-ceilings, drift-pins), never a
  population size.
- Every ledger home in the tree routes `merge=rows`. At BASE, tracked paths reading `merge: rows` number 239
  (PINNED 2026-12-22, `git ls-files | git check-attr --stdin merge`): 47 ledgers, 188 backlog files, three
  `instructions.toml` and `memory/DECISIONS.md`. Directions in use:
  `shrink-only`, `ceiling`, `declared-set`, `append-only` — the factory's full `DIRECTIONS` tuple.

## The units, in order

1. `TOOL-dSummedRow-1` — the ledger reconcile rule in the driver, with its fixtures.
2. `TOOL-dSummedRow-2` — the `--check` leg grading every `merge=rows` path's reconcile rule, and the rule table
   against the factory's `DIRECTIONS` both ways. It reads unit 1's table, so it is ordered after it.

## Unit 1 — what its spec must settle

- ONE table in `merge-rows.py`, keyed by direction, naming each direction's rule; no second spelling anywhere.
  Name the table and the rule words through `/lexicon` (`python tools/lexicon/lexicon.py --suggest`).
- The rules, which this build has decided (M3: the most feature-rich survivor; a rule picking one side was tested
  and rejected by the probe above, and "max" loses the same way, 18422 against the true 18447):
  - `shrink-only` and `declared-set` — SUM: the merged count is `%O + (%A − %O) + (%B − %O)`. Exact for a measured
    line count over a clean text merge, and for distinct offences; where the two sides' edits overlap the sum is
    wrong, and the bar's exact compare reds it loudly. Fields (sha, disposition, any non-key field): from the side
    whose count moved the same way as the net change — the higher count when the sum is above `%O`, the lower when
    below; on equal counts take `%A`'s. A net change of zero with differing rows, a negative sum, a side that is not
    exactly one row with an all-digit count, or a key absent from `%O` (both added it, differently) is a ROW
    CONFLICT.
  - `ceiling` — LOWER: both sides at or below `%O` keep the lower count with its fields, equal counts with
    different fields a conflict (today's rule); either side above `%O` is a ROW CONFLICT, since a ceiling never
    rises. A key both added keeps the lower count (today's rule, a fresh cap).
  - `append-only` — CONFLICT: any key both sides changed, or both added differently, is a row conflict.
- One-sided changes, deletes ("drained beats carried") and identical changes are unchanged.
- The audit line names how many rows a rule reconciled, beside the row-conflict count, so a reconciled row is
  never silent; keep the line's trailing `census <c>, <verdict>` shape the suite greps.
- The driver reads the direction from the header `check_ledger` already parses; a ledger whose header names a
  direction the table lacks fails the merge closed (whole-file conflict), never a default rule.
- Arms in `merge-rows.test.sh`: the A1 both-raised fixture (17889 / 18422 / 17914 → 18447, `%A`'s fields, audit
  line counting one reconciled row), seen RED at BASE first; both lowered under shrink-only (5 → 2 and 3 → 0);
  net-zero conflict; add/add conflict; ceiling lower and ceiling-raise conflict; append-only conflict;
  declared-set sum. Rewrite arm 1l's "concurrent drain" (it pins today's lower count 2) and arm 1m's add/add
  (lower count) to the new rules, saying why in the arm comments.
- The module docstring's ledger paragraph and `tools/memory-tree/README.md` line 171's sentence are current; the
  kit's version (`KIT_MEMORY_TREE_VERSION` in `check-memory-hygiene.sh`) is bumped.

## Unit 2 — what its spec must settle

- `merge-rows.py --check` (`cmd_check`) gains two grades, each a red naming what it found:
  - the rule table's keys equal the ledger factory's `DIRECTIONS`, both ways (a direction with no rule; a rule for
    no direction);
  - every TRACKED path whose `git check-attr merge` reads `rows` is classed as the driver classes it — an
    instruction manifest (the table envelope), a ledger (its header parses and its direction has a rule), or the
    generic bullet plane (a both-changed keyed row is a conflict by construction) — and a path whose first line
    opens `# ledger` but does not parse reds rather than falling to the generic plane.
- A green run prints one line counting the registries graded per class and per rule, so an empty population
  cannot read as coverage.
- Arms: a planted table missing a direction, a planted extra direction, a planted ledger home whose header names
  an unknown direction, a malformed ledger header under `merge=rows`, each RED, and the real tree GREEN. State
  what the leg does not check (a registry routed by another driver; whether a rule is RIGHT for a population,
  which this build decided per direction).
- This is the [class] gate and the [left-shift] of the defect: the next direction or registry added without a
  rule reds here, not at a landing.

## Rules every spec keeps

- Tier-2; Files touched names every path; §10 cites the seams named in the prompt record's Reuse and the recall
  terms recorded there.
- Every figure carries PINNED, DERIVED or an id on its own line; run
  `python tools/playbook/writing_practice.py check pinned-facts` and `python tools/playbook/positional.py check`
  over the spec, and `python tools/check-spec-tokens.py --list` for its leg line, before returning.
- No acceptance criterion names the merge bar, a `GATE_*=` prefix or a suite run; an arm's RED is a `New arm:`
  line in §7, observed by a direct check.
- Out of scope: `memory/project/code-purpose-pending.txt`, `merge=ours` and `tools/push-main.sh` (a sibling
  build's), the ledger header grammar and the `[[ledger]]` registration fields.

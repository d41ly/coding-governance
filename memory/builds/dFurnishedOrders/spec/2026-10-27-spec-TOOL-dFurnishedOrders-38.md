# TOOL-dFurnishedOrders-38 — the per-pass line's absence arms graded on their content: a named `miss` helper, and a probe whose red pattern reads each arm's text, never git grep's prefixed line

**Status:** CLOSED · rev-3 · 2026-12-23 · node d · Tier-2 · base 08e30fef · streams tooling · order 24 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-38-deviation-381.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-38-deviation-381.md) | deviation | — |
| [2026-10-27-build-TOOL-dFurnishedOrders-38-round3-fix-return.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-38-round3-fix-return.md) | research | TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-38-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-38-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-38-widen-55.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-38-widen-55.md) | widen | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-38-widen-58.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-38-widen-58.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-38-deviation-919.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-38-deviation-919.md) | deviation | — |
| [2026-10-27-prompt-TOOL-dFurnishedOrders-38-round3-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dFurnishedOrders-38-round3-fix-brief.md) | research | TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-38-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-38-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-38-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-38-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-38-landed-runner.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-38-landed-runner.md) | research | TOOL-dFurnishedOrders-39 |
| [2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-2 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md`)
confirmed finding **id 29 at HIGH**, report item **H1**. Id 1 reports the same defect at MEDIUM as
item M1 and takes `TOOL-dFurnishedOrders-42`, which counts the converted arms this unit names.

The finding: `TOOL-dFurnishedOrders-37` AC3 graded the opening of the lines `git grep -n` prints, and
that command opens every line with its path and number, so the clause could not fail. Both parents have
moved since. Unit 30 landed the conversion: at `507b3cf9a6` three arms of
`tools/unattended/adopt-unattended.test.sh`, over the Skill its first adoption, arm 7 and arm 9 each
render, are `same` calls that compare `grep -c 'for-diff HEAD~1'` with `0`. Unit 37 rev-8 rewrote its
AC3, which now asks that each printed line is an absence assertion.

What is left is a grade a command can give. An absence spelled as an equality over a count is told from a
presence only by reading its label and its expected value, so no pattern over a line's opening decides
unit 37's clause, and unit 42's floor has nothing to count. The unattended kit's suites are WAIVED for
this landing by the build README's rule, so a probe over the arms' text is the only guard on them. This
unit gives the absence assertion a name in the suite, writes the three arms with it, and grades them by
that name. It builds at order 24, one step after unit 37.

## 2. Scope (IN)

Each item is read against `507b3cf9a6`. "Held" means that commit carries it, so the pass owes its
observation alone; "Left" names what is still to build.

- **S1** — The absence helper. Left, whole: `tools/unattended/adopt-unattended.test.sh` gains `miss()`
  beside `hit()`, the line that defines it in `tools/unattended/unattended.test.sh`, byte for byte (§8
  F4). It counts one assertion and fails, printing `FAIL unexpected: <needle>`, when the needle IS found
  in the haystack, as `hit` fails when it is not. Observed by AC2.
- **S2** — The three arms on the per-pass line open with `miss `. Held: each asserts the absence. Left:
  the spelling. Each `same` call over `grep -c 'for-diff HEAD~1'` becomes one `miss` call whose haystack
  is the text of the same rendered Skill and whose needle is `for-diff HEAD~1`, and no other line of the
  suite holds that text. One assertion replaces one, so `FLOOR_ASSERTIONS` stays. Observed by AC1.
- **S3** — The criterion graded on content. Held: unit 30 AC3 and unit 37 AC3 each ask that every
  printed line is an absence assertion, and the landed arms answer both as written, so no ledger is
  amended. Left: the command that decides it. `git grep -h` prints the matching lines with no path or
  line prefix, and `grep -vc` over that stream counts the lines that do not open with `miss `. A count is
  taken on git grep's own stdout, never by `printf '%s\n' "$x" | wc -l` over a captured variable, which
  counts one line for an empty capture. Observed by AC1.

## 3. Non-goals (OUT)

- The floor on the converted arms, that at least three `miss` lines carry the per-pass line: the
  minors batch `TOOL-dFurnishedOrders-42`, for id 1. AC1 alone passes on a suite with no such arm.
- Unit 37 AC3's second arm, over `tools/workflows/unattended-build.test.sh`: it reads the `hasnt_`
  line whose label is `hands out no bug-class command`, and that opening grades it already.
- Running the adopter suite: it stays WAIVED at landing by the build README's rule, and its clean
  reading is owed with PLAY-dClosedLoop-18.
- The other `same` calls of the suite that compare a `grep -c` with `0`: none reads the per-pass line.
- The report's left-shift gate, a spec-lint over criteria that grep with `-n` and grade a line's
  opening: no clause of this build names it.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-30` — S4's three absence arms on the per-pass line, landed as `same` calls, which S2 writes through `miss` (id 29)
- **consumes-from** `TOOL-dFurnishedOrders-37` — AC3's adopt-unattended arm, which asks that each printed line is an absence assertion and which S3 grades on content (id 29)
- **hands-off** `TOOL-dFurnishedOrders-42` — the `miss` helper and the three arms written with it, whose floor unit 42 counts (id 1)
- **hands-off** `TOOL-dFurnishedOrders-46` — the `miss` helper, its failure text, its three arms and the offender key it mints, which unit 46 S7, S14 and S16 settle (ids 20, 19, 28 of the fourth audit)

## 4. Design

### The helper

```bash
hit()  { n=$((n+1)); grep -qF -- "$2" <<<"$1" || { echo "FAIL missing: $2"; st=1; }; }            # landed, unchanged
miss() { n=$((n+1)); if grep -qF -- "$2" <<<"$1"; then echo "FAIL unexpected: $2"; st=1; fi; }    # unattended.test.sh's own line
```

### An arm, before and after

```bash
same "arm 1 the Skill orders no per-pass bug-class command" "$(grep -c 'for-diff HEAD~1' "$A/.claude/skills/unattended/SKILL.md" || true)" "0"
miss "$(cat "$A/.claude/skills/unattended/SKILL.md")" "for-diff HEAD~1"
```

Two things the `same` form gave go. A `same` over `grep -c` failed on a Skill that was never written,
and a `miss` over an empty text passes; each of the three arms keeps a `hit` over the same Skill, which
fails there. The label naming the arm goes too, and the comment above arm 1's row names the three.

### The probe, before and after

```
git grep -h -e "for-diff HEAD~1" -- tools/unattended/adopt-unattended.test.sh | grep -vc "^[[:space:]]*miss "
  at 507b3cf9a6      -> every arm counted, each opening `same ` (red)
  after this unit    -> 0 (green)
```

The `-h` flag is what makes the line's own text the subject. Without it the first field is the path,
and any pattern anchored at the line start grades the path.

### Inventory

Minted: the shell function `miss` in `tools/unattended/adopt-unattended.test.sh`, a name and a failure
text the kit's driver suite already carries. No flag, key or file.

### Migration

None: a suite's assertion helper stores nothing.

### Rollout

Live at landing, at order 24. The pass leaves the unattended kit's version line as it found it, and the
lander mints the move.

### Files touched (estimate)

- `tools/unattended/adopt-unattended.test.sh`

### Alternatives rejected

- **Leave the arms as `same` calls and grade the trailing `"0"`.** A pattern would then read a label, a
  command substitution and an expected value on one line, and an arm expecting another count differs
  from an absence by one character.
- **Keep `git grep -n` and strip `^[^:]*:[0-9]+:` before grading.** It grades the same text through a
  pattern a Windows drive-letter path breaks; `-h` never prints the prefix.
- **Grade "none opening `hit `", as rev-2 did.** No arm opens so since unit 30 landed, so it passes
  before this unit is built.

## 5. Production-readiness checklist

- security — N/A: a suite helper and a read-only probe, no write path.
- perf / scale — one `grep` per arm, as the `same` form costs.
- error / empty / loading states — an empty probe stream counts 0 under `grep -vc`, which is why the
  floor of unit 42 stands beside AC1.
- observability — `miss` prints `FAIL unexpected: <needle>` naming what survived, and no arm.
- risks — the suite is WAIVED at landing, so the probe of AC1 is the observation until
  PLAY-dClosedLoop-18's clean reading.
- testing — AC1 and AC2 by a probe and a helper fixture; the arm of §7 at the close.
- migration — none.
- user docs — none: a suite helper.

## 6. Acceptance criteria

- **AC1** — When `git grep -h -e "for-diff HEAD~1" -- tools/unattended/adopt-unattended.test.sh`
  runs piped to `grep -vc "^[[:space:]]*miss "`, it prints 0.
  Red when: an arm on the per-pass line is spelled any way but `miss`, as each `same` call at
  `507b3cf9a6` is, so the criterion is red before the unit is built.
- **AC2** — When `bash -c` evaluates the `hit()` and `miss()` lines that
  `grep -E "^(hit|miss)\(\)" tools/unattended/adopt-unattended.test.sh` prints, with `n=0 st=0`, then
  calls `miss "abc" "b"`, it prints `FAIL unexpected: b` and leaves `st` at 1; calling `miss "abc" "z"`
  instead prints nothing and leaves `st` at 0.
  Red when: `miss` passes on a present needle, so a converted arm certifies nothing, or the suite
  defines no `miss`, as at `507b3cf9a6`.
  fixture: none beyond the suite file; the helper lines are evaluated alone.

## 7. Gates

`unattended kit gate` · `kit epoch (shipped bytes move, the version moves)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/unattended/adopt-unattended.test.sh · covers AC1 · the three arms on the per-pass line written with `miss`, staged by a Skill template line carrying the per-pass command; the suite stays WAIVED at landing by the build README's rule, its arm owed with PLAY-dClosedLoop-18 · none

## 8. Open questions

- **F1 — How is an absence assertion spelled in the suite?** Options: (a) a named `miss` helper
  beside `hit`; (b) an inline `! grep -qF` per arm; (c) whatever unit 30's pass writes. (b) and (c)
  leave the converted arms without a spelling a probe can count, so id 1's floor has nothing to
  count. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the skeptic-judged fix of id 1
  ("name the absence-assertion helper"), which this unit's grading needs too. widens: none ·
  relaxes: none
- **F2 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F3 — How does this unit meet the units it repairs?** Both were unbuilt at `08e30fef`. RESOLVED
  (agent, 2026-10-27, delegated): the build run re-grounds on each at the pass, rung 1, the brief's rule
  for unbuilt parents. Re-grounded at `507b3cf9a6`: unit 30 S4 is landed, and unit 37, still building,
  names no line of this suite in its write set. widens: none · relaxes: none
- **F4 — Which failure text does `miss` print (S1)?** Options: (a) the kit's own, `FAIL unexpected:`,
  the line of `tools/unattended/unattended.test.sh` carried whole; (b) a new one, `FAIL present:`, as
  rev-2 minted. (b) gives one helper name two spellings in one kit, which unit 46 S14 would then undo.
  RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the fewest follow-ups left open. options: (a) >
  (b) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-2 promotions, id 29
  (HIGH, item H1, related to id 1 at MEDIUM).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-46, promoted from the spec audit of the round-3 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-12-23 · §1 to §8, §10 · re-grounded on the parents at `507b3cf9a6`: unit 30 landed the three arms as `same` calls and unit 37 rev-8 rewrote its AC3, so S2 names the spelling as what is left, S3 amends no ledger and AC1 counts the arms not opening `miss `; the helper is the kit's own line by F4, which is new; a pass moves no version line; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-38-landed-runner.

## 10. Reuse audit

The seam extended: the kit's own `miss`, defined in `tools/unattended/unattended.test.sh` beside its
`hit`, carried into `tools/unattended/adopt-unattended.test.sh` beside that suite's `hit`, `same`,
`absent` and `present`, of which `absent` names a negative for a path and none for a string. A suite is
run whole and sources no sibling suite, so the line is carried and not shared; `git grep -n "^miss()" --
'*.test.sh'` prints the same helper in other kits' suites, each its own copy, and
no existing seam fits beyond that line. The behaviour-to-seam
lookup this section quoted before rev-3 was retired by `TOOL-dLinkedLibrary-3`. The recall probe
returned the audit's M1 text and unit 4's reuse scout on the per-pass line's readers, neither
disagreeing with source.

Recall terms used: `python tools/memory-recall/query.py "how does a suite assert the per-pass line is
absent from the rendered unattended Skill" --terms "per-pass line for-diff absence assertion hit miss
adopt-unattended suite git grep prefix content"`

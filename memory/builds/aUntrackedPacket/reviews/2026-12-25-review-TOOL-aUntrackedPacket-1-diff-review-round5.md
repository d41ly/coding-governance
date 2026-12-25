**Serves:** diff-review TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# Diff review, round 5: TOOL-aUntrackedPacket-1, the repair of round 4's three findings

Tier-2 · 2026-12-25 · on `branch/fix-packet-bd1303` · a light adversarial fan through `tier2-review.js`: 3 finder lenses (`gov-reviewer`), 1 skeptic batch (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range is one commit, `5310d7cffd`, the fourth fix pass. Round 4's report is `memory/builds/aUntrackedPacket/reviews/2026-12-25-review-TOOL-aUntrackedPacket-1-diff-review-round4.md`.

Line refs are pinned to blobs at the reviewed sha `5310d7cf`. `packet.py`, `open.py` and `deviations.py` are dClosedLoop instruments under `memory/builds/dClosedLoop/build/`. A **re-pin** (`packet.py --repin <instrument>`) inside a live chain run runs the graded commands on the new and the pinned version of an instrument. If it reads `same`, the pin moves with no reason given. **CP13** is the arm of `tools/chain-packet.test.sh` that guards this compare. A **driver** is a short inline script in `packet.py`, run with `python -c`, that loads an instrument and prints outputs none of its own modes prints whole.

**Reviewed range:** `1b9a16352a3896c808cafd5485a6b2e96b31f8b5...5310d7cffd4c1769a1e612d2a4f7cde3261053a1`. **ROUND 5.**

## Verdict: CLEAN WITH FIXES

Round 4's three items are closed. The repair of one of them, R4-L1, opened one new defect.

- **R5-H1 (HIGH, fix before the push):** a re-pin can read `same` over an `open.py` edit that makes `open.py --write` delete later rows from dClosedLoop's owed backlog. CP13 stays green over that edit.

### Are the round 4 items closed?

| Round 4 item | State | Why |
|---|---|---|
| R4-H1, CP13's stub loop runs stale bytecode | closed | The loop now gives each child `PYTHONDONTWRITEBYTECODE=1` over `packet.SCRATCH_ENV` (`tools/chain-packet.test.sh@538912f5:937`), which is the first form round 4 judged sound. |
| R4-L1, an edited opening row makes every live re-pin refuse | closed, and its repair opened R5-H1 | The `open.py` driver no longer reads the committed backlog, so an edit there cannot make `add_owed_rows` refuse. CP13 now edits an older opening row before the graded commands run. |
| R4-L2, a fetch during the compare can make equal versions read `different` | closed | The driver of the plain `deviations.py` run reads the decision rows at `HEAD` where the instrument asks for `origin/main`. The compare's detached tree fixes `HEAD` for both sides. CP13's stub shows the ref it is given, and that another ref passes through unchanged. |

"Closed" rests on reading the code, and no confirmed finding contradicts it. The commit message says each arm was seen red on `1b9a16352a` and then green by a direct probe with the variable unset. It also says that the suite itself has not run.

### Did the repair open something new?

- **A false `same`:** yes, one, R5-H1.
- **A needless refusal:** no confirmed finding shows one.
- **An arm that passes on wrong code:** yes, CP13, over the same edit as R5-H1.

## Review shape

Intensity **light** · raw **1** · confirmed **1** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |

The 1 confirmed finding forms **1 item**.

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 0 MEDIUM · 0 LOW** (1 item).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH (id 1) · 0 MEDIUM · 0 LOW** (1 finding).

The finding keeps its binding grade.

### Run integrity

- **This was not a full review.** The security and intent lenses were not run, so their classes were swept only through the checklist shares.
- Lenses: 3/3 returned, 0 DIED.
- Skeptic batches: 1/1 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 1 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 2 spec documents supplied as `specs`.
- Checklist: 30 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 3 lenses: correctness 10, seams 10, verification 10.
- By design: the caller's byDesign.
- Shown to synthesis: 0 refuted findings and 0 same-address pairs, so there are no twins to flag.
- Dispositions: unclassed is `refuse`. 30 class slugs were handed for the diff, and 259 leg names were read from `tools/gate-legs.json`.

The brief forbade a real `--repin`, any self-test suite, the full bar and a full plain run of `deviations.py`, so this review reports no result from them.

## HIGH

### R5-H1. A re-pin reads `same` over an `open.py` edit that deletes later rows of the owed backlog (id 1) — fix before the push

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@babd7d9a:145`, in `OPENING_DRIVER`. The arm that should catch it is `tools/chain-packet.test.sh@538912f5:900`.
- **What is wrong:** `add_owed_rows` in `open.py` adds the opening rows that a backlog lacks and promises to keep every other line. The driver no longer tests that promise.
  - Before this commit, the driver fed it the committed `memory/builds/dClosedLoop/BACKLOG.md` with two rows cut. That file has 67 lines (PINNED 2026-12-25), about 41 of them later than the opening.
  - Now the driver feeds it the text of `render_owed_backlog` with two rows cut. That text has 26 lines (PINNED 2026-12-25) and holds only the opening's own rows, so there is no later line to lose or misplace.
  - No other graded command calls `add_owed_rows`. Its only caller in `open.py` is `cmd_write` (`2026-10-20-build-PLAY-dClosedLoop-1-open.py@2ff8826e:380`), and no graded command runs that mode.
  - The docstring of `packet.py` still says the owed rows are graded (line 84).
- **Why CP13 misses it:** the arm builds its expected text from the same reduced input, with the instrument's own function. Its one altered `add_owed_rows` only appends a line, `planted`.
- **Evidence:** the finder and the skeptic each compared the real function in memory with two altered versions. One returns `render_owed_backlog(chain, date)` and so drops every other line. The other puts the added rows at the end of their section. Over the new input both print the same bytes as the real function. Over the old input both differ.
- **Consequence:** suppose someone edits that function during a live run so that it drops other lines. The re-pin reads `same` and asks for no reason. The next `open.py --write` that adds a row then deletes every ask, SEV and CLOSED row filed after the opening. The path is narrow, because it needs that edit inside a live run and then such a `--write`, which is why this is HIGH and not a blocker.
- **Where it came from:** the new input is the first of the two forms round 4 offered for R4-L1 and judged sound. The builder followed that report.
- **Fix (judged SOUND by the skeptic):** keep the rendered text as the input, so R4-L1 stays closed, and plant fixed foreign lines in it.
  1. In `OPENING_DRIVER`, put one literal line, such as `- a later ask`, where the last ask row was cut. Put another, such as `- SEV · a later ask`, where the last SEV row was cut. In the skeptic's probe the real function kept both lines without refusing, and both altered versions read different.
  2. Build CP13's `want` from the same input.
  3. Add a variant of `open.py` to CP13's `LATER` table whose `add_owed_rows` returns `render_owed_backlog(chain, date)`, and require `different` on `open.py derive_opening`. The table already has an entry under that name, so the new one needs a key of its own.
  4. See the new variant red on the current driver first.
  5. Move the `packet` blob in `tools/chain-packet.py` in the same commit (`tools/chain-packet.py@82c00b2a:116`).
- **Left-shift gate:** the `chain-packet self-test` leg, through the variant in step 3. It holds the promise itself, that lines the opening did not write survive, so a later change of the driver's input cannot lose it unseen.

## Order of repair

**R5-H1 before the push.** It changes `packet.py`, `tools/chain-packet.py` and CP13. The commit message leaves the re-pin of `packet.py` to the landing, so a fix taken before then costs no second re-pin.

review-shape kind=diff-review round=5 intensity=light at=synth raw=1 confirmed=1 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=0 low=0 agents=5 out-tokens=31244 trigger=- shape=- efforts=- role-sha=-
review-round round=5 limit=- prior=- count=1 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@babd7d9a:145 | high | high | confirmed | Reproduced, and introduced by this diff. At 1b9a16352a the driver cut the two last rows from module.read_file(module.OWED_BACKLOG); at 5310d7cffd it cuts them from render_owed_backlog(chain, date), which holds only the heading lines and the 9 ask and 9 SEV opening rows. I ran an in-memory probe over open.py. The rendered text has 26 lines and the committed one 67. Over the rendered input, an add_owed_rows that just returns render_owed_backlog(chain, date) gives output identical to the real function, and so does one that inserts the lacked rows at the section's end. Over the committed input both differ from the real one. In open.py the only caller of add_owed_rows is cmd_write (line 380), a mode no graded command runs, so no other row catches the edit. The docstring still says the owed rows are graded here. CP13 builds `want` from the same reduced input with the instrument's own function, and its one altered add_owed_rows only appends 'planted', so it cannot see the loss. The consequence holds: cmd_write writes the function's result over the committed backlog, so such an edit would drop later asks after a re-pin that read `same`. The path is narrow, since it needs an edit of that function during a live run and then a --write that adds a row, so high. Neither deviation 8 nor the by-design list accepts this loss. The fix: with a foreign line planted where each last row was cut, the real function did not refuse, kept both lines, and both altered versions read different. The base stays independent of the committed file, so R4-L1 stays closed, and the proposed LATER variant holds the property in CP13. | sound | - | gate:chain-packet self-test |

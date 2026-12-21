# What one landing's bars cost, and a design that cuts it to a third

**Serves:** research TOOL-aDietedBar-2
**Made-by:** agent
**Caused-by:** TOOL-aDietedBar-4

A design for the owner to rule on. Nothing in it is built or adopted. It updates the plan of 2 December beside it, from the bars that ran since.

## 1 The answer first

A clean landing on node `d` costs about 83 minutes today, 56 for the close and 27 for the push. The same checks can give the same verdict in about 26.

Most of that time is in none of the three levers this design was asked about. It is in two reporting steps that run one process per row, and in running every leg one at a time for the sake of a single leg.

| Change | Minutes saved per clean landing | Check moved or dropped |
|---|---|---|
| U1: file the held-suite asks from one read | 13 | none |
| U2: name the warned files from one history walk | 12 | none |
| U3: run `leak shapes` alone, and every other leg 8 wide | 32 | none |
| U4: judge the close's other items before the bar | 0, or about 56 when it fires | none; one item is judged earlier |
| U5 (lever 1): stop a bar that a cheap leg has already failed | 0, or 8 per red bar | later reds are seen one bar later |
| U6 (lever 2): reuse the close's greens at the push | under 1 | a stale green becomes possible |
| U7 (lever 3): speed up the two longest legs | 4 | none |

**Recommendation:** build U1 to U4 as one build, measure again, and only then decide U5 and U7. Do not build U6.

## 2 How to read the figures

- The window is the 24 full bars that ended between 14 and 20 December 2026 on node `d`. 15 were red.
- Every figure comes from the runner's own records, read by `2026-12-20-build-TOOL-aDietedBar-2-landing-cost.py` beside this file. Its `bars`, `legs` and `model` modes print sections 3, 4 and 6. A line marked DERIVED takes its figures from the two scripts beside it, or from the close times in the driver's log.
- One of the 24 run records is gone. Its reds are read from the leg tails `dBlankedReceipt` committed.
- The wall at width 8 is a model: the legs' median seconds in this window's 8-wide bars, longest first over 8 slots. The measured 8-wide walls were 479 to 830 seconds on a quiet node and up to 1476 on a loaded one (DERIVED).
- No bar and no held suite ran for this record.

## 3 Where a landing's time goes today

| Part | Close | Push |
|---|---|---|
| before the first leg | 1 min | under 1 min |
| the legs, one at a time | 31 to 34 min | 20 min |
| after the last leg, inside the bar (U2) | 6.5 min | 6.4 min |
| after the bar, inside the close (U1) | 13 to 15 min | none |
| **total** | **about 56 min** | **about 27 min** |

The parts after the last leg grow with load. Two closes of 14 December spent 1177 and 1637 seconds there. This record did not separate the warning walk from the red attribution in those two (DERIVED).

A second close costs the whole first column again. The three landings that reached a green close in this window needed nine full closes between them.

## 4 The 15 red bars, classified

"Cheap" counts the bar's own reds, `leak shapes` left out, whose leg takes at most 60 or at most 100 seconds run alone (DERIVED).

| # | Head | Build, and how it ran | Reds beside `leak shapes` | `leak shapes` | Cheap at 60 s | At 100 s (DERIVED) |
|---|---|---|---|---|---|---|
| 1 | `0d317d4e` | dFreeFlow, by hand | drift-audit, fork hygiene, portability, routed commits, policy check, spec tokens, ratchet, record causes | red | 5 of 8 | 8 |
| 2 | `0d317d4e` | dFreeFlow, by hand, the same commit again | the same eight, and the kickoff ratchet | red | 6 of 9 | 9 |
| 3 | `e42921a2` | dFreeFlow, push | kickoff ratchet, routed commits, spec tokens, positional, tags | red | 2 of 5 | 5 |
| 4 | `299d69ee` | dQuickFold, close | portability, kickoff ratchet, routed commits, spec tokens, record causes | red | 3 of 5 | 5 |
| 5 | `69efc198` | dQuickFold, close | positional, tags | red | 1 of 2 | 2 |
| 6 | `68f9380f` | dReboundCard, close | fork hygiene, portability, kickoff ratchet, memory hygiene, routed commits, brief-recorded, spec tokens | red | 4 of 7 | 6 |
| 7 | `6ff43565` | dBlankedReceipt, close | kickoff ratchet, routed commits, spec tokens | red | 1 of 3 | 3 |
| 8 | `4fd49463` | dQuickFold, push | none | red | none | none |
| 9 | `3729ab15` | dQuickFold, by hand | routed commits, spec tokens, writing practice, record-kinds | red | 2 of 4 | 4 |
| 10 | `db1e6f56` | dBlankedReceipt, close | fork hygiene, portability, kickoff ratchet, routed commits, record-kinds | green | 4 of 5 | 5 |
| 11 | `063b7260` | dBlankedReceipt, by hand | routed commits, roles catalogue, ratchet (seed laundering) | red | 2 of 3 | 3 |
| 12 | `17c2fb64` | dFreeFlow, push | roles catalogue, writing practice | red | 2 of 2 | 2 |
| 13 | `3f56e650` | dEarlyRed, close | two shell hygiene legs, routed commits, brief-recorded, cleanup posture | red | 4 of 5 | 5 |
| 14 | `3d7ee27d` | dEarlyRed, close | memory hygiene and its pass checks | green | 0 of 2 | 0 |
| 15 | `9616e17e` | dEarlyVerdict, push | pass-order history, layer dependencies | green | 2 of 2 | 2 |

What the table says:

- **The build's own files and records caused 14 of the 15.** Number 8 is the exception.
- **`leak shapes` was red in 12, and alone in number 8.** It failed in 11 of the 12 bars that ran 8 wide, where its git-bash probes did not answer within 20 seconds. It failed in 1 of the 9 bars that ran it one leg at a time, and passed on the retry. It measures the crowd around it, not the change (DERIVED).
- **A 60 second cut misses the repeat offenders.** `routed commits` (73 s) was red in 10 bars and `spec tokens` (72 s) in 7. A 100 second cut shows every red beside `leak shapes` except the two memory hygiene legs (DERIVED).
- **Number 5 was caused by the close itself.** The earlier close wrote a leg-tail record that then failed `tags` 53 times.
- **`spec tokens` was partly inherited.** Another build's stale packet on `main` failed it for every build until it was re-rendered.
- **The acceptance matrix was never red here**, and it is the longest leg.
- **Some of this is already fixed.** `dEarlyRed` and `dEarlyVerdict` landed on 20 December. They run several of these shell and record checks at the pass and at the commit. No full bar has measured their effect yet.

## 5 The design, unit by unit

### U1: file the held-suite asks from one read

- **Today:** after the bar, the close files an ask for each red held suite. 65 are red and already filed. `tools/unattended/unattended.sh#write_leg_ask` starts the index generator again for each one, 10 to 13 seconds a time, and scans the backlogs with one `awk` per file (DERIVED).
- **Change:** read the backlog listing once for the close, and look each suite up in it.
- **Saves:** about 13 minutes per close, red or green.
- **Could let through:** nothing. These rows never reach the verdict.
- **Proof:** the filed and reused rows are byte-identical to today's on a fixture of red suites, and the generator starts once.

### U2: name the warned files from one history walk

- **Today:** `tools/run-gates/run-gates.sh#scan_leg_warnings` starts one Python process for each of about 125 warned files, to name the unit that last grew it. A green bar pays it too.
- **Change:** ask `tools/memory-tree/routed_commits.py` for all the files in one call.
- **Saves:** about 6 minutes per bar. `2026-12-20-build-TOOL-aDietedBar-2-warn-walk.py` answered one bar's files in 4.5 seconds, with the bar's own answer on all 126 files (DERIVED).
- **Could let through:** nothing. The names appear in `GATE warn` lines only.
- **Proof:** the warn rows are byte-identical on a fixture, and one process starts.

### U3: run `leak shapes` alone, and every other leg 8 wide

- **Today:** since 19 December every bar has been run with `GATE_JOBS=1`, because `leak shapes` fails in a crowd. That makes 129 legs wait for the one that needs quiet (DERIVED).
- **Change:** a manifest key `exclusive` on a leg's row. The pool runs every other leg, drains, and then runs the exclusive ones one at a time. `GATE_JOBS=1` stays as the rollback.
- **Saves:** about 19 minutes per close (1963 to 847 seconds) and 13 per push (1240 to 430), both modelled (DERIVED).
- **Could let through:** nothing is skipped. The risk runs the other way: legs slow down 2 to 3 times in a crowd, and a leg near its ceiling can time out. The runner already retries such a leg alone. One timeout in this window stayed red, `tags` in bar 3.
- **Proof:** a fixture where an exclusive leg overlaps no other, and one real bar at width 8.
- **Available now, with no code:** the push after a close skips `leak shapes` by its guard, so a scoped push can already run 8 wide. All three scoped pushes of 19 and 20 December ran one leg at a time for nothing.

### U4: judge the close's other items before the bar

- **Today:** `DOD_CORE` in `tools/unattended/unattended.sh` starts with `gates-green`. Every other item is judged after an hour of bar. On 19 December a dReboundCard close passed all 130 legs, failed on a missing reuse scout record, and had to run the whole bar again (DERIVED).
- **Change:** judge every item that does not read the bar's result first, and refuse before the bar if one is unmet. Judge them all again after it, as today.
- **Saves:** nothing on a clean close, and a whole close, about 56 minutes, when it fires. It fired once in 12 closes. After U1 to U3 the same save is about 16 minutes.
- **Could let through:** nothing, because the later judgment stays.
- **Cost:** an unmet item hides the bar's reds until it is fixed. The refusal lists every unmet item at once, so that is one round.

### U5, lever 1: stop a bar that a cheap leg has already failed

- **Change:** start the acceptance matrix in one slot and the legs of up to 100 seconds in the other seven. When the cheap ones are done and one is red, stop the bar, print every red found, and name the legs that did not run. A policy key `bar.early-stop` turns it on for closes and plain bars (DERIVED).
- **Why not a separate first stage:** waiting for the cheap legs before starting the long ones would add about 5 minutes to every green bar. Starting the matrix first costs a green bar nothing.
- **Saves:** about 8 minutes per red bar after U3 (847 to 366 seconds). With legs run one at a time it would be about 15. 13 of the 15 red bars would have stopped early (DERIVED).
- **Could let through:** nothing reaches `main`, since a stopped bar is red. It does delay a long leg's red to the next bar. In this window that was bar 6, whose memory hygiene red would have shown one bar later.
- **Recommendation:** decide after U1 to U3. A red bar will then cost about 15 minutes instead of 41 to 60.

### U6, lever 2: reuse the close's greens at the push

- **Why nothing is reused today:**
  1. The close commits its own records after the bar, so the tree that is pushed is not the tree that passed. The whole-tree cover can therefore never match.
  2. A scoped push reuses only legs that declare `history` or `remote`, and only at the exact pushed commit, which has just moved.
  3. 102 of the 130 legs declare no reads, so their key is the whole tree. A changed record changes it (DERIVED).
- **What did change:** 10 to 16 files, all under `memory/`. They are exactly what the push's long legs read. Those legs must run again, and bar 5 shows why (DERIVED).
- **What is left to save:** legs that do not read records are about 400 of the push's 1240 seconds run one at a time. At width 8 the push waits for memory hygiene whatever else is reused, so the saving is under a minute (DERIVED).
- **Could let through:** a leg whose declared reads are too narrow returns yesterday's green. `tools/run-gates/paths-proof.txt` proves read sets, and holds no rows.
- **Recommendation:** do not build it. U3 takes the same minutes without the risk.

### U7, lever 3: the long legs

| Leg | Alone | In a crowd | What to do | Saves after U3 |
|---|---|---|---|---|
| acceptance matrix | 471 s | 694 s | run its install shapes side by side, already asked as `TOOL-aHonedLegs-8` | 4 min per close if halved (DERIVED) |
| memory hygiene | 198 s | 430 s | profile it; it decides the push's length | under 2 min per push if halved (DERIVED) |
| routed commits | 73 s | 145 s | one history walk, already asked as `TOOL-aHonedLegs-7` | 0; it decides nothing (DERIVED) |
| the two legs a parent leg repeats | 129 s | 258 s | prove their scope again: the recorded proofs are stale, so both run | 0 at width 8, 2 min one at a time (DERIVED) |

None of these drops a check. A faster leg must print the same output as today's, which is each ask's own acceptance line. Both legs keep their tier, as the owner ruled in `aHonedLegs`.

## 6 What a landing costs after each step

| State | Close | Push | Clean landing |
|---|---|---|---|
| today | 56 min | 27 min | 83 min |
| U1 and U2 | 37 min | 21 min | 58 min |
| and U3 | 18 min | 8 min | about 26 min |
| and the matrix halved | 14 min | 8 min | about 22 min |

A push that finds `main` moved since the close runs the full set instead, about 17 minutes after U3. `dEarlyVerdict`'s push on 20 December was one.

## 7 What the owner decides

1. **U1 and U2:** build them? They change no check. Recommended: yes.
2. **U3:** may the bar go back to 8 wide, with `leak shapes` run alone at the end? Recommended: yes. This is what changes when a check runs.
3. **Until U3 lands:** may a scoped push run 8 wide now? Recommended: yes.
4. **U4:** may the close refuse before the bar when another item is unmet? Recommended: yes.
5. **U5:** a stopped bar hides later reds for one round. Recommended: decide after measuring U1 to U4. If yes, the cut is 100 seconds (DERIVED).
6. **U6:** drop push reuse? Recommended: yes, drop it.
7. **U7:** take `TOOL-aHonedLegs-8` next, and memory hygiene after it? Recommended: yes, as a second build. It should also prove the two stale scope rows again.
8. **How it is built:** one new build holding U1 to U4, run unattended? Recommended: yes, started once `dGradedGrowth` has landed, because both need the node's one bar slot.
9. **`TOOL-aDietedBar-4`:** close it on the plan of 2 December and this record? Six asks of `aHonedLegs` wait on it. Recommended: yes.

## 8 What this record does not settle

- The width-8 figures are a model over 12 bars of this window. One real bar must confirm them before section 6 is quoted as fact.
- Why `leak shapes` needs quiet is not answered. `TOOL-aTetheredBrood-19` and `-44` hold it. U3 routes around it.
- The host's width was never calibrated. `run-gates.sh --calibrate-width` needs an idle node.
- Another session is making the index render incremental. If it lands first, U1's saving shrinks with the generator's cost, and the one read is still right.

# Brief — dMendedMail: the loop kit's held reds and three mail-path defects

**Serves:** research TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17
**Caused-by:** TOOL-dMendedMail-1

## The prompt

> Open and carry one gov build for these HIGH asks on `tools/loop/` and the mail path.

The words are the 2026-12-23 status review session's, which split the owner's open BLOCKER and HIGH
asks into six builds on the owner's request for fully oriented hand-off sessions. That session relayed
them; the owner's own go is the answer quoted under Owner confirmation below.

## The brief

### Goal
Turn the ten loop held suites red on daily held run 51049694464 at `dcfa9270` green at their cause,
and fix three mail-path defects, each re-observed at `e0f261ed`.

### Items
1. TOOL-dMendedMail-1 — the mail fixtures' sender build `fy` is no slug under the derived slug
   grammar, so `read_mailbox` drops its refs: give `tools/loop/position.py`, `loop_transition.py` and
   `claim.py` a grammar slug. Closes TOOL-dWellOiledMachine-1018, TOOL-aTetheredBrood-30,
   TOOL-dBoundRoles-102; advances TOOL-aTetheredBrood-27, TOOL-dBoundRoles-98, TOOL-aTetheredBrood-31.
2. TOOL-dMendedMail-2 — the transition `deps-notices` and `notices-*` plants pass
   `gen_build_index.render_edges` a build with no `relations` (KeyError). Advances TOOL-aTetheredBrood-27,
   TOOL-dBoundRoles-98.
3. TOOL-dMendedMail-3 — the claim fixtures' lease and request writes are refused by the record door
   `no-binding`. Closes TOOL-aTetheredBrood-31, TOOL-dBoundRoles-99.
4. TOOL-dMendedMail-4 — the budget plant `driver-exhausted-by` writes `flow.on-exhausted = "lap"`, no
   longer a catalogue value, and its spend-cap row check misses. Closes TOOL-dQuietDisk-46.
5. TOOL-dMendedMail-5 — the item-kind plant `repo-input-produced` owes `1 joined` over the whole
   composition; gov's own rows now join 3 more. Closes TOOL-dQuietDisk-45.
6. TOOL-dMendedMail-6 — seven rows of `tools/loop/termination-pending.txt` name landed builds, so
   `termination.py check` exits 1 after a green self-test. Each wait or cycle they name still holds, so
   each row is deleted only once units 12 to 15 declare its bound. Closes TOOL-dPlacedRequest-110.
7. TOOL-dMendedMail-7 — the guard fixtures' merges need a git identity the CI runner lacks (exit 128);
   the fixture pins its own. Closes TOOL-dTrackedAtlas-14.
8. TOOL-dMendedMail-8 — the placement suite is killed at its 284s bound (run 51049694464) with no output:
   its kill made attributable, its ceiling repriced from a reading. Closes TOOL-aTetheredBrood-28,
   TOOL-dBoundRoles-101.
9. TOOL-dMendedMail-9 — `write_mail_post` refuses a post with no `CLAUDE_CODE_SESSION_ID`, so the node
   tick cannot post: a declared non-session sender for the tick. Closes KICK-dKeptSession-92.
10. TOOL-dMendedMail-10 — the act joins `derive_message_id` as its ninth field. Closes
    TOOL-dWellOiledMachine-131.
11. TOOL-dMendedMail-11 — retired WONTDO before its build: the transition `notify-shape` plant is a
    negative control that owes exit 1 and prints it. The kickoff triage read its exit as a failure.
12. TOOL-dMendedMail-12 — `item.build.ratify` in `tools/loop/loop.toml` waits on the owner with no
    `deadline`: it declares `policy.run.owner-deadline` and an `on-deadline` outcome, as its siblings do.
    Advances TOOL-dPlacedRequest-110.
13. TOOL-dMendedMail-13 — build row B19 re-enters `paused` from `paused`: its `from` names every open
    state but `paused`, once its readers are checked. Advances TOOL-dPlacedRequest-110.
14. TOOL-dMendedMail-14 — the review cycle `item.review.dispose` to `item.review.fold` and back has no
    counted bound: gov's definition declares one. Advances TOOL-dPlacedRequest-110, TOOL-dLandedOwners-5.
15. TOOL-dMendedMail-15 — the four test cycles through `item.test.verdict` and `item.test.route` repeat
    on contention, which draws no budget: one declared rule bounds them. Advances TOOL-dPlacedRequest-110.
16. TOOL-dMendedMail-16 — the closing review's seven MEDIUM items, M1 to M7 of
    `2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1`, promoted into one unit as the build
    method's M4 disposes them: all seven are about the lap limit and the limit rule of unit 15.
17. TOOL-dMendedMail-17 — the `loop placement fixtures` leg's `ceiling` in `tools/gate-legs.json` rises
    from 200 to 524, the owner's answer on 2026-12-24 to the hand-off TOOL-dMendedMail-8 left, and the
    leg's `tools/run-gates/ceiling-evidence.txt` row takes the newer reading.

### Acceptance
Each plant named above, re-run alone, exits and prints as its suite owes: `python
tools/loop/position.py --fixture --plant mail-open|mail-amendments|mail-refused|mail-forged` exit 0 and
`held`; the transition, claim, budget, item-kind and guard plants likewise; `python
tools/loop/termination.py check` exit 0. Unit 9: a post from the node tick is written under a declared
non-session sender, and a post from neither a session nor the tick still exits 2. Unit 10: the spec
states the ninth position and the driver derives it. Every asked suite green on the next daily held job
at main's tip.

### Gates
`bash tools/run-gates/run-gates.sh` at the push boundary; `pass-legs.sh` after each pass. The held loop
suites run only on the owner's typed `slow suites:` line, else they are named OWED.

### Non-goals
The other held reds of run 51049694464 (loop factories, loop review bounds, the unattended and runtime
suites that also plant `fy`); the `{prefix}` locator defect that left every held-red ask unlocated at
R4; any change to the slug grammar itself.

### Limitations
No unattended self-test suite runs (owner, 2026-08-23). The unattended-held session also edits
`tools/unattended/unattended.sh`: units 9 and 10 reconcile with it at landing. Asks builds run attended
here: `ANCHOR_SCOPE=local` refuses an `asks:` mandate unattended (check 71).

### Reuse
`loop_lib`'s fixture helpers (`write_fixture_gov_ref`, `run_fixture_git`, `render_fixture_mail`); the
record door's node writer (`resolve_gov_door --node`, TOOL-dWellOiledMachine-63 S1); the runtime's act
id (`tools/runtime/act.py`, `GOV_ACT`). Recall terms: mail ref slug shape session id node tick sender
message id act ninth field.

## Drawn from the session

> B's fixture cases are fast; run them as your acceptance checks.
— agent (the status review session's task), 2026-12-23

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: Go

Asked: Should I go on with the unit 9 and 10 spawns and decide unit 6 myself?
Answer: Go on, decide unit 6
Decided (agent, 2026-12-23, on that answer): unit 6's forks F1 to F4 each take option (a), the bound
declared at its cause, by units 12 to 15. Teaching the check to skip a landed row was refused: it turns
the leg green over a live unbounded cycle, against the owner's 2026-11-19 ruling in TOOL-dLandedOwners-5.

Decided (agent, 2026-12-23): the closing review left item M2 two conflicting fixes. TOOL-dMendedMail-16
takes the second: past the limit, the count restarts only when every spent leg's own grader changed on the
default branch. One bar per product change there would tie the limit to that branch's rate, which is the
unbounded repeat the limit exists to stop. A fix outside the grader files still needs a commit on the
run's branch or a raised limit, and the refusal says so.

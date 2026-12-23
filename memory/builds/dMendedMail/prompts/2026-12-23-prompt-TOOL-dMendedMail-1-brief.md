# Brief — dMendedMail: the loop kit's held reds and three mail-path defects

**Serves:** research TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11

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
   `termination.py check` exits 1 after a green self-test. Closes TOOL-dPlacedRequest-110.
7. TOOL-dMendedMail-7 — the guard fixtures' merges need a git identity the CI runner lacks (exit 128);
   the fixture pins its own. Closes TOOL-dTrackedAtlas-14.
8. TOOL-dMendedMail-8 — the placement suite is killed at its 284s bound on the runner with no output:
   its kill made attributable, its ceiling repriced from a reading. Closes TOOL-aTetheredBrood-28,
   TOOL-dBoundRoles-101.
9. TOOL-dMendedMail-9 — `write_mail_post` refuses a post with no `CLAUDE_CODE_SESSION_ID`, so the node
   tick cannot post: a declared non-session sender for the tick. Closes KICK-dKeptSession-92.
10. TOOL-dMendedMail-10 — the act joins `derive_message_id` as its ninth field. Closes
    TOOL-dWellOiledMachine-131.
11. TOOL-dMendedMail-11 — the transition `notify-shape` plant reds on the `progress —` shape the
    fixture's charter spells against the renderer's. Advances TOOL-aTetheredBrood-27, TOOL-dBoundRoles-98.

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

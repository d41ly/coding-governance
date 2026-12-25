# TOOL-aQueuedLanding-1 — acceptance ledger

**Serves:** log TOOL-aQueuedLanding-1
**Made-by:** owner
**Caused-by:** TOOL-aQueuedLanding-1

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is the
builder's pass-time probe on 2026-12-23, node a, against scratch clones and a scratch bare remote outside this tree. A
scratch script cut the fixture functions and arms 64 to 75 out of `tools/push-main.test.sh` and ran them on a copy of the
built lander: all 12 passed, over two runs. Five deviations are recorded beside this file.

**Evidences:** TOOL-aQueuedLanding-1
- AC1 — `push-main.sh --prepare --slug tTwo` — it printed that `build:tOne` holds the ticket, and prepared only after
  `--land --slug tOne` had landed. Its own `--land` landed at attempt 1. Both prepared merges are on main's first-parent
  line and the ref was gone.
- AC2 — `GOV_LANDING_TICKET_LIFE=40` — a real life, its ticket never landed. B's `--prepare` with a wait of 0 started
  36 s before the end (PINNED, 2026-12-23) and exited 6, naming `build:tOne`. Started after the
  end, it exited 0 and took the ticket.
- AC3 — `push-main.sh --prepare` — a planted `until` one hour past the life was taken over with exit 0.
  One 60 s past it (PINNED, 2026-12-23) held, with exit 6.
- AC4 — `push-main.sh` — the stub hook's `git ls-remote` saw a ticket whose holder ends in clone A's git dir, and the ref
  was gone after the landing. With a hook that exits 1 the lander exited 1, main had not moved and the ref was gone.
- AC5 — `push-main.sh --prepare` — a conflict with no ticket before it exited 1 and left no ref. With a planted live
  ticket of the same build it exited 1 and the ref still named `build:tOne`.
- AC6 — `push-main.sh --land` — with a hook that exits 1 it exited 1 and the ref still named `build:tOne`.
- AC7 — `push-main.sh --prepared`, `--carry` — neither printed a `landing ticket` line or exited 6, and the ref's sha was
  the same before and after.
- AC8 — `RUN_CLAIMS="off"` — `--prepare` and `--land` exited 0 with no `landing ticket` line and no ref. With the switch
  on and the remote refusing the ref, each printed one `not taken` line, both exited 0 and main moved.
- AC9 — `push-main.sh --land` — it exited 1 and printed the short sha and subject of the commit that `--no-verify` had
  pushed. On a branch whose nearest merge is main's own it exited 1 and named no commit.
- AC10 — `push-main.sh --release` — with `--slug tTwo` it exited 1, named `build:tOne` and left the sha. With
  `--slug tOne` it exited 0 and the ref was gone. Run again it exited 1 and the ref was still absent.
  With the switch off, and with a remote that refuses the deletion, it exited 1 with its own line and the sha was the same.
- AC11 — `kill -TERM` — the waiting lander ended within the arm's bound,
  35 s, one poll of 30 s and its margin (PINNED, 2026-12-23), and the ref's sha was the same.
- AC12 — `check_feed refs/gov/remote/` — it printed nothing and returned 0 after a take, a renewal, a drop and a second
  take. `scan_feed_writers` printed only the candidate-ref line for the lander, now line 2345 and 2136 at the base. `diff`
  of the text from `gov_feed_sh` to `health_log_sh` against the base printed nothing.
- AC13 — `grep -n -e '--release' -e 'GOV_LANDING_TICKET' help/landing.md` — it found the verb and both variables, and
  `help/README.md` links the page.

**The new arms, owed RED-first at the close.** The pass ran each arm on a lander copy with one break staged, in place of
the suite, and each break redded its arm:

- 64: the take placed after `resolve_tip`.
- 65: the live rule always false, then always true.
- 66: the upper bound dropped, then its 300 s allowance (PINNED, 2026-12-23).
- 67: `TICKET_DROP` never set in the attended landing.
- 68: `TICKET_DROP` never set in `--prepare`, then always set.
- 69: `TICKET_DROP` set before the push.
- 70: the ticket taken for the two read-only flags.
- 71: a refused ref returning 1, then the switch ignored.
- 72: the ancestor test removed, then the naming itself.
- 73: the holder test of `--release` removed, then its switch test, then a refused deletion exiting 0.
- 74: the wait left under the trap that resumes.
- 75: the commit authored `gov-claim`. The census reds with `write_feed_success` removed.

The M6 checklist over the commit found one gap: a `GOV_LANDING_TICKET_LIFE` inherited from the machine reached the arms.
With 100 s exported (PINNED, 2026-12-23), arm 66 went red on the built lander, so the suite now unsets it
beside the wait it sets.

**The fix pass, 2026-12-23.** The pass legs found seven reds in the unit's two commits. The ticket's lines now spell their
times without a fork, the read of the ref runs no loop, arm 73 asserts each refusal of `--release` by its own text, and the
suite derives the kit path it probes. The arms 64 to 75 ran once more from a scratch script on the lander as committed,
and all 12 passed. Arm 73 went red on each of its three staged breaks.

Owed to the main loop, `push-main self-test` on the owner's typed opt-in and four pass legs:
`python resolver (behaviour + inline parity + idiom ban)`, `record door fixtures`, `docs` and `help page commands`.

What this does not check: the suite's older cases, which now take a ticket wherever their conf reads `RUN_CLAIMS="on"`,
this repository's own pre-push hook under a landing that holds a ticket, and two machines with different clocks. The two
runs of the arms took 578 s and 1058 s under load (PINNED 2026-12-23), and the suite's leg ceiling is unchanged.

**The closing review's fixes, round 1, 2026-12-23.** The items are of
`2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md`. A scratch script cut the fixture and the arms out of
`tools/push-main.test.sh` and ran them against scratch clones and a scratch bare remote, on the fixed lander, on the
lander from before the fix and on copies with one break staged. On the fixed lander every row from 64 to 86 passed, over
two runs. No suite, gate leg or bar ran but the naming lexicon. Deviations 18 to 21 are recorded beside this file.

- M1 — `push-main.sh` — the ticket object that the stub hook saw held `holder: attended:` and twelve hexadecimal
  characters, and neither the machine's name nor the git dir. The lander's own stderr printed both. This replaces AC4's
  observation above, that the holder ends in the git dir. Arm 67.
- M2 — `push-main.sh --prepare --slug tTwo` — its second read of a live ticket failed. It went on waiting, and took the
  ticket at the third read, which found it dropped. Arm 76. In a probe with no arm, every read after the first
  failed: it exited 6 at the end of its wait, naming the holder and the failed read, and the ticket was as it was.
- M3 — `push-main.sh --land --slug tOne` — with every read of the ticket failing it landed, exited 0 and printed
  `not dropped`. Run again with only its first read failing, it printed `already held` and dropped the ticket. With a
  listing that answers and an object that could not be fetched, it landed and dropped the ticket. Arms 77 and 78.
- M4 — `push-main.sh --land --slug tOne` — after another build had landed in its own turn, two runs exited 1 and named
  no commit. After a push that ignored a ticket taken again over an older, still valid merge, it named that push.
  Arms 79 and 80.
- M6 — `push-main.sh --prepare --slug tTwo` — a ticket written between its read and its push made the lease lose. It
  read that ticket, exited 6 and left it as it was. Arm 81.
- M7 — `push-main.sh --land` and `push-main.sh` — a push to main from inside each one's hook was named by sha and
  subject. Each landed at attempt 2 and left no ticket. Arms 82 and 83.
- M8 — `push-main.sh --land --slug tOne` — with its commit already on the remote it dropped its own planted ticket, and
  left another build's. Arm 84.
- M9 — `GOV_LANDING_TICKET_LIFE=0`, then `3h`, then a wait of seven digits — each exited 2 with its own line and wrote
  nothing. `--release` over a missing remote exited 3. Arms 85 and 86.

Each new arm was seen red first, on the lander from before the fix or with its break staged:

- 67, 76, 77, 78 and 79: the lander from before the fix, and each again with that one fix taken out.
- 80: the take writing no `base:` line.
- 81: `--force` in place of the lease, then a lost write returning 1.
- 82 and 83: the breach call of that race branch taken out.
- 84: the read before `already held` taken out.
- 85: the digits test taken out, then the zero test.
- 86: exit 1 in place of exit 3.

What this does not check: a digest is no secret, so someone who can guess the machine and the path can check the guess.
The suite's leg now runs eleven more rows under the ceiling it had. On the shared machine rows 77 to 86 with 67 took
1156 s (PINNED, 2026-12-23), most of it load: rows 75, 84 and 85 took 116 s once the other runs had ended (PINNED, 2026-12-23).

**The closing review's fixes, round 2, 2026-12-24.** The items are M1, M2, L1 and L2 of
`2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2.md`. A scratch script cut the fixture and the arms out of
`tools/push-main.test.sh` and ran them against scratch clones and a scratch bare remote outside this tree: on the fixed
lander, on the lander at 4fe65d1594 and on copies with one break staged. No suite, gate leg or bar ran but the naming
lexicon. Deviations 25 to 27 are recorded beside this file.

- M1 — `push-main.sh --prepare --slug tTwo` — its first read saw a live ticket with 25 s left (PINNED, 2026-12-24), and
  every later read failed. After that expiry it printed `landing without one`, exited 0 and left the ticket. On the lander
  from before the fix it waited out its whole wait of 240 s (PINNED, 2026-12-24) and exited 6, naming an expiry that
  had passed. Arm 87.
- M2 — `push-main.sh --prepare --slug tTwo` — its write lost to another build's ticket and the read after that failed. It
  printed the holder once, polled again and took the ticket at the fourth read, which found it dropped. Arm 88. The same
  holds where it had waited for a holder and the read inside the lost write failed. Arm 89. On the lander from before the
  fix both printed `landing without one` after the failed read.
- L1 — `push-main.sh --prepare --slug tTwo` — with every read after the first failing and a ticket that outlives its wait of
  60 s (PINNED, 2026-12-24), it exited 6 after three reads or more. Its line said that the last read failed, and the ticket
  was as it was. This is the arm that round 1's note on M2 above says was missing. Arm 90.
- L2 — `push-main.sh --land --slug tOne` — it renewed a planted ticket with no `base:` line after main had moved, exited 1
  and named no commit. Arm 91.
- In a probe with no arm, every read from the one inside a lost write on failed, over a wait of
  20 s (PINNED, 2026-12-24). The lander read the ticket five times, printed the holder once and exited 6, so a remote that
  is down is not polled without a pause.

Each new arm was seen red first:

- 87, 88 and 89: the lander from before the fix, and each again on the fixed lander with that one part taken out: the
  test of the expiry, the use of the lost write's own read, and the arm for a failed read inside the write.
- 90: a second failed read ending the wait, then the hint taken out. The code was right before this pass.
- 91: the merge's first parent where the ticket holds no base. The code was right before this pass.

One run of the rows 64 to 91 on the fixed lander passed but for row 76, which was red on the lander from before the fix
too. Arm 71 lands all of branch two, so in the suite's own order arm 76 took the ticket and then had nothing to prepare.
Arm 76 now makes a commit first, and passed after arm 71.

Owed to the main loop: `push-main self-test` on the owner's typed opt-in, with its floor of 181 observed there, and the
pass legs over the commit.

What this does not check: arm 87 needs its first read of the ticket to end within the ticket's life of
25 s (PINNED, 2026-12-24), so a machine slower than that reds it falsely. A holder that dropped its ticket still counts
until its expiry where the write after the drop is lost and every read from there on fails.

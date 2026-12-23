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

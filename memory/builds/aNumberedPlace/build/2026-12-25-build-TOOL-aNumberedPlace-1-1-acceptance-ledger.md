# TOOL-aNumberedPlace-1 — acceptance ledger

**Serves:** log TOOL-aNumberedPlace-1
**Made-by:** owner
**Caused-by:** TOOL-aNumberedPlace-1

No self-test suite and no full bar ran. `push-main self-test` is owed: rows 64 to 73, 76 to 86, 88 and 89 have not run over the
changed `run_ticket_take`. Every observation is of 2026-12-25 on node a, against scratch repositories and scratch bare remotes
outside this tree, by a scratch script that cuts the fixture and the rows out of `tools/push-main.test.sh`.

- The builder ran rows 87 and 92 to 115 over the lander at 7efb7930c6, all ok. a2b21b6dad changes one hint of that lander, and
  over it the builder ran rows 93, 104, 105, 106 and 112 again, all ok.
- The main loop ran rows 92, 95 and 112 over a2b21b6dad, all ok, and row 92 over the lander at 465b13c464, where it failed.
- The staged break of each row was seen red by the builder alone.
- The pass legs over a2b21b6dad: 28 of 28 green.

**Evidences:** TOOL-aNumberedPlace-1
- AC1 — `push-main.sh --prepare --slug tTwo` — row 92: B, the earlier waiter, got the ticket and then A did, and no place was
  left. Over the lander at 465b13c464 A got it first.
- AC2 — `push-main.sh --prepare --slug tTwo` — row 93: exit 6 naming `build:tOne` at place 1, no ticket written, the same with
  B's own expired ticket, and exit 0 for B's own live one.
- AC3 — `push-main.sh --prepare --slug tTwo` — row 94: the ticket taken once the place had expired, a place `1300 s` ahead
  ignored, and one `1100 s` ahead honoured at exit 6.
- AC4 — `push-main.sh --prepare --slug tTwo` — row 95: exit 6 kept place 1 and said until when, and the same command then took
  the ticket before place 2.
- AC5 — `push-main.sh --prepare --slug tTwo` — row 96: the `update` hook log held no `refs/gov/landing-place/` name, and a wait
  of 0 left no place.
- AC6 — `RUN_CLAIMS="off"` — row 97: no `landing ticket` line with the switch off. With the places refused, one `no place kept`
  line after three tries, and the ticket taken.
- AC7 — `push-main.sh --prepare --slug tTwo` — row 98: place 3 renewed inside the wait, place 1 removed, place 2 still there.
- AC8 — `kill -TERM` — row 99: the wait ended within one poll, the ticket's sha was unchanged and place 1 was still B's.
- AC9 — `landing without one` — row 100: printed only after the expiry of the place ahead.
- AC10 — `push-main.sh --prepare --slug tTwo` — row 101: exit 6 naming place 1, which was replaced before its fetch.
- AC11 — `check_feed refs/gov/remote/` — row 102: it printed nothing over a place created, renewed and removed, and
  `scan_feed_writers` printed nothing.
- AC12 — `grep -q 'refs/gov/landing-place/' help/landing.md` — it and the other two succeed, each fails on the page at
  465b13c464, and the first command finds nothing.
- AC13 — `push-main.sh --prepare --slug tTwo` — row 109: one refused deletion, no `no place kept` line, place 2 kept, then one
  `place 2 not removed` line. Row 110: the landing dropped its ticket at its exit with every read failing.
- AC14 — `landing without one` — rows 87 and 103: no place was left, neither without a ticket nor after a take whose answer was
  lost.
- AC15 — `push-main.sh --prepare --slug tTwo` — rows 104, 113 and 114: the holder or the place ahead was still waited for after
  a failed read, and a holder seen to be gone was not.
- AC16 — `could not be read; going on without it` — rows 105, 106 and 115: exit 6 inside the three polls, no second place, one
  such line and the ticket after five reads, and `landing without one` where the reads failed too.
- AC17 — `push-main.sh --prepare --slug tTwo` — row 112: exit 0 with the ticket and no `could not be read` line.
- AC18 — `a wait of 30 s or more goes on without it` — row 105: the hint named place 1, with an own place 2 as well, and row 93
  held the hint of a waiter ahead. The page gives the same wait.
- seen-red — `push-main self-test` — red `465b13c464` — green `a2b21b6dad` — row 92 over the lander from before the unit

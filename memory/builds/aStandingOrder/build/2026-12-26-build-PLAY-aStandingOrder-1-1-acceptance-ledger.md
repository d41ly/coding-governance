# Acceptance ledger — aStandingOrder, why gov builds wait for the owner

**Serves:** log PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
**Caused-by:** PLAY-aStandingOrder-1

Node `a`, 2026-12-26. The main loop made each observation and wrote the instruments and the report itself: they are
records and no product code, so no builder was started for them.

**Evidences:** PLAY-aStandingOrder-1

- AC1 — `python B-12-owner-turns.py B-2-owner-turns.tsv` — 152 of 152 rows found (DERIVED, the script prints it), none off by more than a minute, none with no
  class, no stop with no evidence, exit 0. A wait altered by five minutes exits 1. The 14 turns left out are one disk-cleanup
  session's, and the report says so.
- AC2 — `schtasks` — each of the nine units has its own row, its status as `grep -m1` prints it from the spec header: five CLOSED,
  four DEFERRED. The node column names what was looked at.
- AC3 — `B-7-score-output.txt` — `B-3-score.py` prints what it holds, `git diff --exit-code 01c06ed7ca` over the designs prints
  nothing, and each of the six designs has a verdict against its losing condition.
- AC4 — `git cat-file -e` — each path the plan names resolves at HEAD. Each unit has its order, its files and its red case, and a
  heading says what the plan does not fix.
- AC5 — `git diff --stat 01c06ed7ca` — outside this folder it names `memory/LIVE.md` and `memory/backlog/PLAY.md`, both generated.
  That was read before main was merged. The landing's bar then asked for this build's rows in two registries under `memory/project/`.

**Evidences:** PLAY-aStandingOrder-5

- AC1 — `B-7-score-output.txt` — `B-3-score.py` prints what it holds, line ends aside, credits no design with an `after-landing` stop
  and prints both struck-out orders. That shows the score follows the classes. Whether a class is right was read by hand.
- AC2 — `B-6-report.md` — its designs table holds the figures of file 7's first block, and each of the eight units has its order,
  its files and its red case.
- AC3 — `BACKLOG.md` — each of round 2's 19 items and round 3's 10 stands repaired in the file its row names; the new bug classes are filed there.

## The rounds

The two rows `fix-pass · reds 29` in `RUN.md` are a slip of the main loop's: the verb asks for criteria still red after the pass,
which was 0 both times, and was given the count of findings.

The closing review ran more than one round. Round 1 confirmed 29 findings in 20 items and round 2 confirmed 29 in 19 and round 3
confirmed 18 in 10, none with a blocker. A fix pass of unit 1 repaired the first, unit 5 the second, and a fix pass of unit 5
the third, which no further round has read. The six new bug classes they named are filed as
`PLAY-aStandingOrder-4`, since this build writes nothing outside its folder.

## The landing's bar

The first whole bar over the prepared merge failed seven legs, each on the form of these records and none on what they say. The
repairs: a `**Serves:**` head on each script and output, each code line a review cites pinned to the text its reviewer read, the
other builds' ids moved out of the first column of the report's section 3, `records-only` on both specs, this build's row in
`readme-contract.txt`, and `widen-1` for the four log tails the close kept. Files 3 and 12 were run again after it: file 3 prints
file 7 exactly and file 12 finds every row. No reviewer has read these repairs.

# TOOL-aQueuedLanding-2 — acceptance ledger

**Serves:** log TOOL-aQueuedLanding-2
**Made-by:** owner
**Caused-by:** TOOL-aQueuedLanding-2

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is the
builder's pass-time run on 2026-12-23, node a. The plant builds its own scratch repositories, each with a bare scratch
remote, and nothing was pushed to this repository's origin. Two deviations are recorded beside this file.

**Evidences:** TOOL-aQueuedLanding-2
- AC1 — `build_records.py --fixture --plant override-reds` — the case `two red legs` filed one ask naming both red legs
  with their shas and not the green leg. It carries an `accept` clause, a `HIGH` row and a `KEEP` row, and a corpus that
  calls the build CLOSED names none of V10, V12 and V14.
- AC2 — `new override --rule practice.bar` — with no ledger, with a green bar at the parent alone and with only `pass-` and
  `pay-` rows at HEAD, each ask says `the whole bar is owed`. The red leg at the parent is named with the parent's sha.
  `--rule practice.land` with no ledger filed the same ask.
- AC3 — `new override --rule practice.verify` — it printed the `wrote` line alone and left no `BACKLOG.md`. Over a green bar
  at HEAD the line read `none` and counted the one short row planted beside it, and no `BACKLOG.md` exists.
- AC4 — `new override --rule practice.bar` — run again with the ledger's rows reversed, it read `exists` with the same id
  and key. The file holds one ask, and two override records exist.
- AC5 — `new override --rule practice.bar` — with the index locked, with the remote's directory gone and with
  `BACKLOG_MODE="shards"`, each exited 0 with its record on disk, no `BACKLOG.md` and one `NOT FILED` line naming both red
  legs. The reasons read were git's own refusal, `waiting offline` and the mode.
- AC6 — `build_records.py --fixture --plant override-reds` — the case `every leg red` planted every leg of `tools/gate-legs.json`,
  258 legs (PINNED, 2026-12-23), and the one ask parsed back names each of them.
- AC7 — `build_records.py --fixture` — `red-fix-rerun` and `red-fix-seen` printed their PASS lines, and `ask-door` printed
  PASS with 20 cases, the count the suite asserts today. `door-header`, `node-writer`, `red-fix-join` and `typed-kinds`,
  which the shared helper or the new constant touches, printed PASS too.
- AC8 — `grep -n "owed reds" help/charter.md` and `grep -n -e "--keep" tools/memory-tree/README.md` — each printed a line.

**The breaks, each staged on a scratch copy of the kit and each seen red by the case it names.**

- AC1: the list cut to its first red leg; the `KEEP` row left out.
- AC2: a partial run counted as a bar; a stale red dropped; `practice.land` taken out of the trigger.
- AC3: the green ledger not asked; the rule not asked.
- AC4: a count of the build's records put in the text; the legs left in the ledger's order.
- AC5: the exception let through to `main`; the mode not read; the filing run before the record.
- AC6: the list cut after its first twenty.
- The suite's new arm: the call of `write_owed_ask` cut from `main`.

**Owed to the main loop.** The memory-hygiene self-test on the owner's typed opt-in, with its new arm and its floor of 929
observed there, and the pass legs over the commit, the spec's gates among them.

On two more scratch copies, the memory-tree kit alone printed the plant's SKIP line and exited 0, and a tree with no leg
manifest planted 300 names of its own and parsed them back.

What this does not check: a real landing on an override, and the exit 3 of the ask door, which takes the same path as its
exit 4. The plant took about 5 minutes with other sessions on the machine (PINNED, 2026-12-23), inside a suite whose
leg ceiling is unchanged.

## The fix of the closing review's items H2, M5, L1 and L2, 2026-12-23

Deviations 12 to 17 record where the code now departs from the spec. No suite and no bar ran. The observations are the
builder's, on node a. A scratch script outside the tree made one copy of the kits for each break and ran the plant of
that copy. The plants build their own scratch repositories, each with a bare scratch remote. The code before the fix is
the one at 33fcb16d1e, run under the new cases.

**On the fixed code.** `override-reds` printed PASS with 19 cases and `ask-door` PASS with 23. `red-fix-rerun` and
`red-fix-seen`, which read the same ledger rows, printed PASS too.

**H2, a bar that judged HEAD.** Each new case holds one row at HEAD from a run that was no whole bar, and each ask must
say `the whole bar is owed`.

- On the code before the fix, all five were red: `a green row of a scoped bar`, `a red row of a scoped bar`, `a bar its
  wall cut`, `a bar with no run record` and `a bar that refused`. The four green ones filed nothing and read `none`.
- A direct probe of `check_bar_judged` ran ten run shapes on the fixed function and on six copies, each with one
  condition cut: field 7, the wall breach, the missing record, the verdict's value, the run id's prefix and the sha.
  The fixed one took only a complete GREEN, RED or HOST bar. Each cut took those and the shapes its condition refuses, and no other. The
  prefix and the sha are held in the plant by the older cases `partial runs alone` and `a green bar at the parent`,
  whose runs now have a complete record, so nothing else refuses them.
- The whole plant over two of those copies: with field 7 cut, the two scoped cases were red and nothing else, and with
  the wall breach cut, `a bar its wall cut` alone.
- With other sessions on the machine and four more plants beside it, the plant took up to 21 minutes (PINNED,
  2026-12-23). The suite's leg ceiling is unchanged, so the close reads the leg's time.

**M5, a replay whose rows are not held.** On the ask door before the fix the three new cases, an added `--keep`, another
`--sev` level and another `--sev` reason, each exited 0 with `exists`. On the fixed door each exits 2, names the ask id
and the row that was not written, and leaves the file as it was. An identical replay still reads `exists`: the case
`replay` of `ask-door`, and the case `a second record` of `override-reds`, which replays the filing of
`write_owed_ask` itself. `unattended.sh` renders its rows itself and does not call this door.

**L1, the NOT FILED line.** The case `the index locked` takes the command out of the line, removes the lock and runs the
command as printed. It files the ask, and a later override at that HEAD reads `exists`. On the code before the fix the
line held no command and all three NOT FILED cases were red. The shards case asserts that the line names the tree's
own backlog and offers no command. A probe made git fail before the argument list existed: the line then names the
flags that are owed. No arm of the plant reaches that form.

**L2, the count.** The suite asserts `PASS override-reds — 19 cases` and `PASS ask-door — 23 cases`. With one `check_case`
call removed the plant printed PASS with 18, which the assertion refuses. The floor stays at 929: the arms are cases
inside two assertions the suite already made, and the asserted counts hold them.

A read-only probe over the ledgers of this clone's 19 worktrees that hold one found a full row in 7 and a commit judged
by a whole bar in 6 (PINNED, 2026-12-23), so the rule still answers yes on real runs.

Owed to the main loop: the memory-hygiene self-test on the owner's typed opt-in, with both counts and its floor observed
there, and the pass legs over the commit.

What this does not check: a leg that a whole bar held back, and a full bar handed another manifest, both of which still
count as a bar that judged HEAD.

## The fix of the closing review, round 2's items H1 and M3, 2026-12-24

Deviations 22 to 24 record where the code departs from rev-2 of the spec. No suite and no bar ran. The observations are
the builder's, on node a, from a scratch script outside the tree. It made one copy of the kits for each break and ran
that copy's plant, each case in a scratch repository with a bare scratch remote. The code before the fix is the one at
a99b989882, run under the new cases.

**On the fixed code.** `override-reds` printed PASS with 24 cases and `ask-door` PASS with 25.

**H1, a whole bar that was not green.** `check_bar_judged` returns the verdict of each whole bar that still has a full
row at HEAD, and only a set that holds GREEN alone, with no red row, files nothing. A GREEN bar beside a HOST one was
probed on the function alone: the set held both, so the whole bar is owed.

- Five new cases, each red on the code before the fix: `a red row written over`, `a red row written over beside another
  red`, `a green and a red bar`, `a dead leg alone` and `a dead leg beside a failed one`. The three with no other red
  filed nothing and read `none`. The two with another red filed an ask that did not say the whole bar is owed.
- `two red legs` models a RED bar, so it now expects `the whole bar is owed`. It was red on the code before the fix.
- `every leg red` stands for a GREEN bar with later reds, and now also asserts that the ask does not say the whole bar
  is owed. It was green before the fix. On a copy that always says so it was red.
- On a copy that asks for one GREEN verdict and not for all of them, `a green and a red bar` was red and no other case.

**M3, a refused replay's remedy.** Each of the five refused replays of `ask-door` now applies the remedy as it was
printed, then parses the backlog: the row supplied is there, and no verdict is raised.

- On the door before the fix, `replay at another level`, `replay for another reason`, `replay rewording a KEEP` and
  `replay keeping a deferred ask` were red, and the remedy applied left two rows of one class, V4. The first two are
  older cases that asserted the wrong advice, and the last two are new.
- `replay adding a KEEP` is the one shape that is still told to write by hand. On the door before the fix the advice
  itself held, and the case was red on the message's new wording alone.
- On a copy that looks for a filed `SEV` row only, the two KEEP cases were red and no other.

**The counts.** The suite asserts 24 and 25. Its floor stays at 929: it counts the suite's own assertions, and the new
cases run inside two that were already there, so a raised floor would never be met.

Owed to the main loop: the memory-hygiene self-test on the owner's typed opt-in, with both counts and its floor observed
there, and the pass legs over the commit.

What this does not check: a leg that a whole bar held back, a full bar handed another manifest, and a red bar at HEAD
whose rows were all written over, or that its wall cut, beside another that was GREEN.

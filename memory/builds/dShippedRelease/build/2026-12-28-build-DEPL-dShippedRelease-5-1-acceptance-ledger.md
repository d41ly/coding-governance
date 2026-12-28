# DEPL-dShippedRelease-5 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-5
**Caused-by:** DEPL-dShippedRelease-5

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. Each
criterion was seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-5
- AC1 — `python deploy_fixture.py --case released-pass` — another name of `release-hold`. Each value of `build.closes` is landed in the
  policy file and read into the record by the loop kit's own `landing-body`. Under the first two `--deploy released` prints
  `pass` with the value and the remote holds no wait. Under the third the driver prints `wait — deploy.released`.
- AC2 — `--case released-no-expansion` — the same world with `release.environments` emptied. `refuse` exits 2 naming
  `policy-file.on-missing-expansion`, `fallback-reported` passes with one line, and `check_released` answers each alike.
- AC3 — `--case release-ceiling-twice` — the same world past its ceiling. The sweep is stopped before the item, after it, after the wait
  on the answer and then not at all. Every sweep meets one item, and the last leaves the wait on the answer open. A second pass
  prints `owner item — already open`, and `--mail read project --open` lists one `release-hold` row.
- AC4 — `python waits_fixture.py --case release-wait` — the declaration on `refs/gov/release-exit/` with `--outcome release-hold` exits
  0. `--outcome no-such` and `--on refs/gov/remote/` each exit 2, and the remote holds no wait of that build.
- AC5 — `--case release-clock` — another name of `release-hold`. A landing sighted two thirds of its one hour ago declares
  a wait for the third that is left, inside a minute. With no sighting the clock answers the whole hour. The answer's own hour is read in
  `release-answers`.
- AC6 — `--case keep-waiting-count` — another name of `release-answers`. `measure-keep-waiting` prints 2 after two answers, a third write
  of the first by a node that lost, a wait declared again and every mail ref gone.
- AC7 — `--case released-exit` — the same world. An end that reads `held` raises the item. The end of a commit that does not contain
  the landed one wakes the build and is waited past. The `verified` one of a later commit wakes it again, is written as
  `answer: verified` with its `exit-id`, and starts the walk, which `release-walk` drives to its end.
- AC8 — `--case release-hold-values` — another name of `release-walk`. Under `whole-close` the walk stops with exit 3, the lease as it
  was and no snapshot. Under `close-only` it reaches the tombstone, and the close prints `held · check_released`.
- AC9 — `--case killed-supervisor` — the same world. The first holder stops at the release and does nothing more, and its
  lease reads live until the second clone takes it over. That clone's walk ends
  on the tombstone, the sweep records and lands the close once a release verified, and the remote holds one landing record.
- AC10 — `python policy.py get build.release-ceiling` — prints 72 in this tree, whose policy file does not set it. A planted and landed
  value 1 is the hour AC5 counts. `grep -c` over `tools/policy/unsummarised-keys.txt` for the three keys prints 0. Which literal
  reader the coverage arm counts is the `policy check` leg's to say.
- AC11 — `python deploy_fixture.py --case release-hold-landed-park` — another name of `release-hold`. Under `wait` and then under
  `remind-then-park` the landed build's item is acked, the line reads `park refused: run terminal`, and its lease is as it was. A
  live run's item in the same pass is parked and its lease released, and the parked row is on the live run's record alone.

The transition of `release-walk` carries `release-outcome=verified`, read off the hold's chain. `close-unreleased` was driven to the
pass of the item and of `check_released`, and not through a walk of its own.

The driver's suite was not run. Its new rows, the refusal of `--park` over a finished run and the dark line of `--deploy released`,
were read by a scratch probe over a fixture repository, and each answered what its row asserts. The cases `silence-wait` and
`silence-remind-then-park` of `owner_fixture.py` hold over the changed park.

# DEPL-dShippedRelease-55 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-55
**Caused-by:** DEPL-dShippedRelease-55

The builder pass of 2026-12-27 and 2026-12-28, node d. It ran no merge bar, no self-test and no gate leg but the naming
lexicon. Each case was run alone by `--case`, over a bare remote, two clones, `RUN_CLAIMS` on, a stub engine and a stub verify.

**Evidences:** DEPL-dShippedRelease-55
- AC1 — `python release_fixture.py --case pick-floor` — with S1, S2 and S3 landed green, a tick promotes S3 to `verified`, and
  the second tick prints `nothing` and the engine has taken no second `promote`.
- AC2 — `python release_fixture.py --case pick-rolled-back` — another name of `pick-floor`. S4 lands and a `rolled-back` record
  is planted on it, above the `verified` S3. The tick prints `nothing`, and with S5 landed the next one picks S5 and ends
  `verified`.
- AC3 — `python release_fixture.py --case pick-new-environment` — another name of `pick-floor`. The environment is listed after
  the landings S1 to S3. The tick picks S3, and after its `verified` record the next tick prints `nothing`.

**The two rules, case by case.** The same world plants S2 `verified` and S5 with each outcome in an environment of its own, S3
and S4 landed green with no record between them. The walk that stands ends at S5 for every outcome and picks nothing, and
`derive_pick_floor` answers S5 for `verified` and S2 for the rest. The spec's rule, which stops at the floor alone, passes over
the same landings for `verified` and for an environment with no record, and picks S4 for `held`, `rolled-forward`,
`rolled-back`, `halted` and `unverified`. That was seen by running the case over a copy of the module with that rule in it.
After a `rolled-forward` the environment runs S5, so S4 is the downgrade of the goal.

**An unread record is not an absent one.** A record whose text is no record, and one that names another environment, each make
the tick exit 2 with the reason, no `promote`, and the lease `released`. With a remote that does not answer, both
`read_pick_candidate` and `derive_pick_floor` raise. A local read of the fetched refs that fails was read as no records
before this pass and raises now, seen by `python -c` with git's exit replaced.

**What each took**, one run of the world, with other cases beside it: `pick-floor` about as long as `pick` alone. `on-fail` and
`record` were run again, since the rollback reads the renamed floor and the walk's read changed, and both held.

**The arm.** `pick-floor` misses when the walk's stop is taken out of the module: the second tick promotes S2 over S3. The leg
`integrations release` is OWED its reading at the close.

**States not driven.** A release record whose commit is not on the default branch's line, which is DEPL-dShippedRelease-134's,
and a landing that turns green after a newer one was promoted, which stays passed over by the same stop.

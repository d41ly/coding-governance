# DEPL-dShippedRelease-91 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-91
**Caused-by:** DEPL-dShippedRelease-91

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case was
run alone by `--case`, over a bare remote, two clones, `RUN_CLAIMS` on, a stub engine and a stub verify.

**The walk was found built.** DEPL-dShippedRelease-15 and DEPL-dShippedRelease-55 ended it at the newest commit with a record of
any outcome, and DEPL-dShippedRelease-86 read each outcome. So scope S1 and S2 gain their cases and change no line of the walk.
S3 is the one change to the program: `run_release_pick` prints the commit and the outcome that ended the walk.

**Evidences:** DEPL-dShippedRelease-91
- AC1 — `python release_fixture.py --case pick-new-environment-held` — an environment listed over green landings is offered the
  newest, and the owner's `refuse` records it `held`, by the pass itself and not by a plant. The next tick prints
  `nothing · stopped at` with that commit's digits and `held`. The engine takes no `promote`, and the lease reads `released`.
  With one later green landing the tick prints `picked` with that one's digits, and the owner is asked for it by an item of its own.
- AC2 — `python release_fixture.py --case pick-unverified-floor` — `unverified` is planted on the newest landing, over one with no
  record and a `verified` one, which `derive_pick_floor` answers. The next tick prints `nothing · stopped at` with the newest
  one's digits and `unverified`, and runs no `promote`. One later green landing is then picked, and ends `verified`.

**The line for every outcome.** `pick-stop` asserts the whole line after each of `RELEASE_OUTCOMES`: the commit and the outcome,
or for `halted` its own skip, and `nothing · stopped at` with `halted` once the owner answered `resume`. `pick-floor` asserts it
after a `verified` and a `rolled-back` release. `pick` asserts it for two environments, and the bare `nothing` of one that has no
release yet. Each was run again and held, and so was `on-fail`, whose halted environment keeps its skip.

**The arm against a break.** Both new cases were run over a copy of `read_pick_candidate` that passes over every record but a
`verified` one. Both missed: each tick picked the unrecorded landing under the stopped one. In each case the landings under the
stop are first shown green and unrecorded, so a walk that went on has something to pick.

**What is OWED at the close:** the leg `integrations release`, whose row in the budgets was estimated before these cases, and the
seen-red line of the new arm.

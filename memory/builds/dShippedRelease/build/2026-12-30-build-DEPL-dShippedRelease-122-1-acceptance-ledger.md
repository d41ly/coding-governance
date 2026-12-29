# DEPL-dShippedRelease-122 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-122
**Caused-by:** DEPL-dShippedRelease-122

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. No mint and no
prepare ran in this repository: each ran in a scratch clone under the temp folder.

**Evidences:** DEPL-dShippedRelease-122
- AC1 — `python tools/govkit/matrix.py --case mint-moved-kit` — by deviation the case is the matrix's and not the emitter's. Over a
  clone that holds gov's own `.governance/deploy.toml` and this tree's edits, `mint` exits 0, prints
  `mint: integrations · ci-not-declared · regenerate stopped`, and the kit's version line has moved.
- AC2 — `check_mint_outcomes`, called alone by `python -c` over its own fixture — `mint` exits 1 printing `FAILED` for a stub that
  exits 1 where only exit 3 has a row. So it does for a kit with no row, for a row whose file is absent, for one with no `ok`, and
  for an exit 0 whose row asks for a file that is not there. An accepted stop goes on to the next argv, and a kit with no
  regenerate row is raised as before.
- AC3 — `bash tools/push-main.sh --prepare --slug tMint` — in a scratch clone whose `origin` is a bare scratch remote, the kit's
  move committed on a run branch, it exits 0. It takes its ticket there, prints the raise and the accepted stop, and the branch
  holds the prepared merge with the new version line in it. The tree is clean after it. By deviation no arm holds this run.

**Seen to miss.** Three breaks of `cmd_mint` were staged in a scratch clone, each alone. With `rc != 0` restored, `mint-moved-kit`
missed on the refused stop, and two rows of `check_mint_outcomes` missed: the accepted stop, and the exit 0 with no result. With
every exit accepted, the five refused rows missed and the rest held. With `target_context` restored, `mint-moved-kit` missed on
`answers.stream_ownership`, the answer the builder plants, and the arm raised over a fixture with no `deploy.toml`. OWED: both arms
seen red by the main loop, on those breaks.

**One read of the rule.** By `ast` over the engine, `classify_outcome` has five calls. Both of `_cmd_update`, the one of
`run_kit_check` and the one of `cmd_mint` go on to `outcome_accepted`. The one of `_cmd_apply` does not: it reads the row's `ok`
itself, the same answer at a non-zero exit, and at an exit 0 with no result it refuses nothing where `update` does. That stands, since
this spec names `mint` alone. No other reader of an adopter's or a regenerate's exit compares it with zero to judge it.

**What this route accepts beside the kit it is for.** Asked in `derive_home_ctx` at gov's root, three more rows of kits with a
regenerate accept a stop: `not-rendered-here` of memory-tree, `no-governing-doc` of roles, and `ci-file-not-ours` of the integrations
kit. A memory-tree render that stops there would raise the version over documents nobody rendered. S31 of DEPL-dShippedRelease-138
closes that by a key on the row. Until it is built the route is wider than its goal.

**Beyond the case.** The same clone was minted once with every kit of a regenerate row moved. All were raised, exit 0, and the
integrations kit alone printed a stop.

**The repair.** The two lines of `tools/integrations/ci_import.py` that spelled the common remote's name read `FX_HUB` now. The cases
`leg`, `walk` and `plan` of its `--fixture` hold. The shapes of the check that a Python line can meet find nothing there by
`python -c`. OWED: the leg `remote literals (kit code names no remote)`, which the hook refuses here.

**What the cases took**, each by itself on node d beside other sessions:
- `check_mint_outcomes` took 3 s, PINNED at `43405c9e`.
- `mint-moved-kit` took 28 s at the most, PINNED at `43405c9e`.

No ceiling moved. `govkit selftest` and `govkit acceptance matrix` pay them.

**Not driven.** `matrix.py` with no argument, where the case runs beside the shapes. The attended landing, which calls the same
minter. The leg of `check_roles.py`, owed as the brief says.

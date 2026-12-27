# DEPL-dShippedRelease-15 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-15
**Caused-by:** DEPL-dShippedRelease-15

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case of
`release_fixture.py` was run alone by `--case`, over a bare remote, two clones, `RUN_CLAIMS` on, a stub engine and a stub
verify. Where a criterion names a leg's own command, the hook refuses it to this role, so the same function was called by
`python -c` and the command is OWED.

**Evidences:** DEPL-dShippedRelease-15
- AC1 — `python core.py new tool-kit integrations --layer layer.integrations` — it wrote the descriptor, the README, a version
  module and the registry row, with `--purpose` given, which it requires. `kit_factory.py`'s `check_kits` over the tree then
  prints `kit integrations · tools/integrations/kit.toml · ok` and no red. OWED: the leg `kit conformance`.
- AC2 — `python adapters.py new` — over a scratch registry it refuses a row that lacks each of the fields and a `deploy-engine`
  row with no `cas`, the file unchanged each time, then writes a conforming row and refuses its double. `check_headers`, what
  `--check` runs, names each of six planted rows by its field and answers 1, the row with no `probe` among them, and answers 2
  over a registry with no header. OWED: the leg `integrations adapters`.
- AC3 — `python release_fixture.py --case slot` — the core's green road prints `1 runner(s)` and the stub ran in a process of
  its own; with no row it prints `0 runner(s)`, and a runner whose kit is missing prints `unarmed`. `grep -c
  "import.*integrations" deploy_items.py` prints 0.
- AC4 — `python release_fixture.py --case environments` — `a..b` is refused by name with no lease ref made, `["staging"]` alone
  is refused naming `release.env.staging.engine`, and `[]` prints `no environments`.
- AC5 — `python release_fixture.py --case stale-rollback` — the second session took the lease over after the sightings were
  moved back past the expiry, and promoted over the id it read. The first one's rollback then reached the engine with the old
  id: exit 3, the deployment unchanged, `dropped · compare-and-swap refused`, no record. With `--blind`, an engine that ignores
  `--expect`, the same case exits 1 and the deployment has changed.
- AC6 — `python release_fixture.py --case pick` — the middle landing is picked, then promoted in the second environment only
  once the first verified it. A lease held live elsewhere prints `skip · held elsewhere`, and `nothing` is printed when none is
  left. A red commit is passed over too, and a remote that does not answer is refused.
- AC7 — `python release_fixture.py --case approvals` — `auto-on-green` raises no item, `owner-approves-prod` one and
  `owner-approves-each` two more; a refusal reads `held`, and an unapproved promotion by hand is refused.
- AC8 — `python release_fixture.py --case no-cas` — under `landing-node` the refusal names `cas = none` and the engine took no
  call. Under `operator` the item `release-operator` is raised, a `read-back` that does not answer confirms nothing, and one
  that does lets the pass go on. The same case fails an engine twice, which raises `release-retry`.
- AC9 — `python release_fixture.py --case verify` — 0, 1, 3 and 127 end `verified`, `rolled-forward`, a wait for a judgment and
  a wait for the owner. `judge` with `real-failure` routes the held one as red, and `undecided` asks the owner.
- AC10 — `python release_fixture.py --case on-fail` — `roll-forward`, `rollback-and-ask` and `halt-and-alert` end as named, the
  rollback with the last verified commit back and a halt with no such commit. Each filed one intake, a second filing none, and
  a later tick refuses the halted environment, before the item is answered and after `keep-halted`.
- AC11 — `python release_fixture.py --case record` — one ref an environment, `refs/gov/release-exit/<sha>` reading `verified`
  with the second one's name and its record's commit, both leases `released`. A second run writes nothing, and the record of
  `artifact:https://example.invalid/a` has an `env-` segment. An exit deleted as a killed pass would leave it is written again.
- AC12 — `python release_fixture.py --case runs` — under `adopter-ci` the node's tick promotes nothing, `tick --ci` runs the
  pass, and `--ci` under `landing-node` exits 2. A second run on one node stands aside while the first holds the pass.
- AC13 — `python release_fixture.py --case wake` — with the build's lease a tombstone the pass completes, and an approval is
  asked for and answered in that build's name. `python cadence.py --check` prints `1 item(s) registered`, the row `release`,
  and a dry run of that row reads its budget and would run.
- AC14 — `python loop_lib.py --check` — `check_program` over the definition returns the seven items in the program `release`,
  `check_termination` over gov's composition returns no finding, and `record_kinds.py`'s `check_row` returns none for `release`,
  `release-exit` and `release-passes`. OWED: the three commands themselves, each a leg's.
- AC15 — `git grep` — each of the four keys is read in `release.py` by the literal call, and neither
  `tools/policy/unsummarised-keys.txt` nor `memory/project/docs-undocumented.txt` holds one of them.

**States not driven.** Two passes of two nodes at the same instant, which the engine's compare-and-swap decides. A process
killed inside a pass: the resumed pass, the missing exit and the engine that already runs the commit were each driven, and no
process was killed. A real engine or a slow remote. An owner's silence, which the owner items' own fixture drives. The daily
row through a registered node tick. A release after `deploy.unlease` has pruned the build's mail: an item that is gone is raised
again by the code, and no case shows it.

**The loop kit's own cases** over the changed `deploy_items.py`: `core-routes`, `core-record`, `core-walk-unplanted` and
`landing-forged` held. The last line of `deploy.core` is still its own, since the slot's line comes before it.

**The arms.** `integrations release` and `integrations adapters` are OWED their first reading as legs. The first is held on an
automatic bar, and its budget row is an estimate from these single runs.

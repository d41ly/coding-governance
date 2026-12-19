# TOOL-dWellOiledMachine-53 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-53
**Caused-by:** TOOL-dWellOiledMachine-53

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, OK, its `VERB_OFFENDER_PIN` re-measured 1468 for the two arrivals <!-- PINNED 2026-12-14 -->
`charge_reservation` and `release_reservation`). The criteria were observed on 2026-12-14 at base `95c802544` <!-- PINNED 2026-12-14 -->
with this pass's change applied. `python ledgers.py fixture`, run in `tools/runtime/`, printed
`ledgers: PASS — 0 failed` over 17 checks in 68 s. <!-- PINNED 2026-12-14 -->
`python admission.py fixture` and `python slots.py --fixture` printed PASS; `python inflight.py --fixture`, under a
scratch `GOV_NODE_HOME`, printed PASS; `python supervise.py --fixture` printed `supervise: PASS — 0 failed` in 13 min. <!-- PINNED 2026-12-14 -->

Folded by M3, against citations that predate units 9, 43, 45 and 70:

- `admit`'s checks and charge live in `ledgers.py` as `check_ledgers_admission` and `write_admitted_charge`, the
  two calls `admit` makes around `slots.add_reservation`; a refused read or a failed check keeps the call waiting,
  its line printed once on standard error, since `admit` never refuses for want of room.
- `release_reservation` is called by `slots.remove_reservation`, the project derived from the clone the slot
  ledger sits in. A session's slots also end through the in-flight ledger's sweep and its SubagentStop, which
  call no `remove_reservation`, so each admission drops this project's rows whose id holds no slot in its clone
  (`remove_dead_rows`); `expires-utc` stays the backstop for a holder that dies.
- `check_admission_scope` and `derive_project_caps` take the profile as a further argument beside the spec's,
  read once per admission by `read_node_profile`; an invalid profile refuses the admission as a newer ledger does.
- The act harness's pool is the profile's `[[harness]]` row named by `runtime.act-harness`, read through the same
  `policy.py get`; a pool whose `hold-until` has passed reads as no reading, so the limit hold ends at its reset.
- The estimate reads act records only for an `item.` kind, the kind an act record's `Item` holds; a hook's
  `agent` or `workflow` call takes the ceiling with no `find`. The p90 of a repository and kind is kept 600 s per <!-- PINNED 2026-12-14 -->
  process, and the whole read is bounded at 30 s, since one `find --kind act` over this repository ran 23 min. <!-- PINNED 2026-12-14 -->
- `read_act_records` already names a function in `session_node.py` (the `(act, session)` pairs from one `git
  grep`); the spec's `ledgers.read_act_records(repo, build=None)` is minted beside it as the spec spells it.
- The supervisor's call carries the item kind as `item`; its fixture policy answers `runtime.admission-scope` and
  `runtime.act-ceiling`, and its and the admission fixture's node home is scratch, so no plant charges this node.
- AC4's `charge` and `release` verbs are on the CLI beside the inventory's `checks`, `status` and `fixture`.

**Evidences:** TOOL-dWellOiledMachine-53
- AC1 — `--case charge`: the fan-three call in `pa` admitted; `hardware.json` one row of `slots` 3 for `pa` and <!-- PINNED 2026-12-14 -->
  `plan.json` one of `hours` 4.5, one id, the hardware row carrying `plan-source` and `plan-age-seconds`, both <!-- PINNED 2026-12-14 -->
  files under the scratch node home; `slots.remove_reservation` emptied both.
- AC2 — `--case one-plan`: `pa` under `session` admitted fan three and stood in both files; `pb`'s fan two <!-- PINNED 2026-12-14 -->
  waited, `past its allowance 6.0`; under a limit hold an hour ahead `pb` printed `held until <reset>`, and was <!-- PINNED 2026-12-14 -->
  admitted once the hold's reset had passed. `--plant skip-charge-session`: `pb` admitted, FAIL, 2 failed. <!-- PINNED 2026-12-14 -->
- AC3 — `--case shares` (capacity 8, shares 3 and 1): `pa` admitted 6 and `pb` 2; `checks --scope` printed the <!-- PINNED 2026-12-14 -->
  four cumulative lists. `--plant equal-caps`: `(4, 4)`, FAIL, 1 failed. <!-- PINNED 2026-12-14 -->
- AC4 — `--case forged`: `charge --project pb` and `release <pb's id>` run from `pa` each exited 2 printing <!-- PINNED 2026-12-14 -->
  `forged`, both files byte-equal. `--plant forged-admitted`: the charge exited 0 and the files changed, FAIL, 2 failed. <!-- PINNED 2026-12-14 -->
- AC5 — `--case schema`: `hardware.json` at `2.0` printed `ledgers — refused · hardware.json · schema 2.0 is newer <!-- PINNED 2026-12-14 -->
  than 1`, the call held, and `runtime.log` gained one `class=ledger-refused` line. `--plant newer-read`: admitted, <!-- PINNED 2026-12-14 -->
  no line, FAIL, 2 failed. <!-- PINNED 2026-12-14 -->
- AC6 — `--case estimate`, a stub `find` capped at 4 rows so the `--paths` split ran: ten records walling 1 to 10 <!-- PINNED 2026-12-14 -->
  minutes sized a fan-one reservation at 0.15 hours, nine at 1.5. `--plant ignore-rows`: `[1.5, 1.5]`, FAIL, 1 failed. <!-- PINNED 2026-12-14 -->
  figure: DERIVED, the p90 of the planted walls at observation time.
- AC7 — `--case unaccounted`: `status` printed `unaccounted — pc` and no line for `pa` or `pb`.
- AC8 — run in `help/`, `grep -n "runtime.admission-scope" runtime.md` printed lines 1034, 1057 and 1061: the <!-- PINNED 2026-12-14 -->
  heading naming `ledgers.py status` and line 1057 naming `session`, `project`, `node` and `pool`. <!-- PINNED 2026-12-14 -->

Owed at the close: the `runtime selftest` leg's new arm `test_ledgers` (its RED-first observation by the plants
above), `govkit acceptance matrix`, `straggler-guard arms`, `memory hygiene` and `runtime points registry`.

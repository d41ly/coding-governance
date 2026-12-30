# DEPL-dShippedRelease-141 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-141
**Caused-by:** DEPL-dShippedRelease-141

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon. The unit is a proof:
the row `deploy items` holds no guard at the base of this pass, since DEPL-dShippedRelease-138 gave it none, so neither
`tools/govkit/registry.toml` nor `tools/gate-legs.json` is changed, by deviation 1353.

**Evidences:** DEPL-dShippedRelease-141
- AC1 — `tools/gate-legs.json` — a read of the row `deploy items` finds no `guard` key, there and in the registry, and its `argv` ends in
  `deploy_fixture.py`, `--all`. `leg_factory.py --write` says that the manifest is fresh, and it moves no byte and no other row.
- AC2 — `derive_guarded_legs` — `deploy items` sits in neither half. With the paths of S27 planted as its guard it sits in the joined one, so the
  read can fail. The compare of `memory/project/spec-token-waivers.txt` against the base of this pass prints nothing.
- AC3 — `check_guard_trips` — over a scratch row holding the paths of S27, `tools/unattended/unattended.sh` prints `skipped` and so does
  `tools/push-main.sh`, while `tools/loop/deploy_items.py` prints `selected`. Over the real row all three print `selected`.

**Two reds repaired**, both made by DEPL-dShippedRelease-138, by deviation 1354.
- `verb_landed` reads the landing command into a variable ahead of the third refusal of check 80. By `branches` and `armed_signatures` of
  `check-arms.py` no line of the suite held its signature, and now both rows that assert it do. The printed line is as it was.
- The row that DEPL-dShippedRelease-138 added stubs neither `observe_anchor` nor `refuse_if_terminal`: it runs both over the fixture's origin.
  `lexicon.py --offenders` lost those two keys and gained none, and the naming lexicon holds at its pin, which did not move.
- Both rows were run by a sourced driver over the suite's own fixtures and hold. The new one reds with the condition of
  `render_land_command` cut, naming the lander alone, and it took 2 s, PINNED at `5641a922`.
- Neither file moved its count of code lines, so no row of `memory/project/shell-role.txt` is owed.

**What the bar now pays.** `deploy_fixture.py --all` is budgeted by the `ceiling` of its row, 1000 s for six cases at once, PINNED at `5641a922`.
No ceiling moved. Each case below ran alone, beside other sessions on the node, and held.
- `landing-dark` took 7 s, PINNED at `5641a922`.
- `distill-no-reader` took 17 s, PINNED at `5641a922`.
- `landing-field-guard` took 26 s, PINNED at `5641a922`.
- `core-record` took 33 s, PINNED at `5641a922`.
- `landing-field-race` took 35 s, PINNED at `5641a922`.
- `distill-empty-join` took 39 s, PINNED at `5641a922`.
- `distill-unarmed` took 44 s, PINNED at `5641a922`.
- `landing-idempotent` took 44 s, PINNED at `5641a922`.
- `core-undeclared` took 44 s, PINNED at `5641a922`.
- `landing-forged` took 48 s, PINNED at `5641a922`.
- `core-settled-filed` took 50 s, PINNED at `5641a922`.
- `engine-queue-exit-fails` took 54 s, PINNED at `5641a922`.
- `core-ci` took 55 s, PINNED at `5641a922`.
- `landing-carries` took 63 s, PINNED at `5641a922`.
- `engine-spec-run-reentry` took 67 s, PINNED at `5641a922`.
- `lease-draw` took 74 s, PINNED at `5641a922`.
- `double-filing` took 75 s, PINNED at `5641a922`.
- `engine-spec-run-land` took 76 s, PINNED at `5641a922`.
- `core-walk-unplanted` took 118 s, PINNED at `5641a922`.
- `release-answers` took 250 s, PINNED at `5641a922`.
- `release-hold` took 264 s, PINNED at `5641a922`.
- These cases sum to 1483 s, PINNED at `5641a922`.
- The cases DEPL-dShippedRelease-138 timed in its ledger sum to 1944 s, PINNED at `506d4a27`, and were not run again. `landing-written`, the longest, bounds
  the leg from below by itself.
- `keep-waiting-third` was stopped at a bound of 180 s with no verdict, PINNED at `5641a922`, and was not run again.
- Not timed: `engine-two-runs-queue`, `engine-landed`, `core-republish`, `engine-records`, `release-walk`, `landing-squash`, `concurrent-draws`,
  `patch-chain` and `release-retry`.

Owed at the close: `deploy items` whole, against its ceiling, the row of `tools/unattended/unattended.test.sh`,
`harness arms (fail branches armed or pinned)`, the legs of section 7, and `python tools/roles/check_roles.py`.

# DEPL-dShippedRelease-10 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-10
**Caused-by:** DEPL-dShippedRelease-10

Two builder passes on 2026-12-26, node d: the build at `798b75cb79` and the fix pass this record lands with. Unless a line
says otherwise, the fix pass made each observation again, over its own tree. It ran no merge bar, no self-test suite and
no gate leg but the naming lexicon. A leg's verdict below is the main loop's pass legs over `724545df24`. OWED names what
the main loop has still to observe; UNMET names what was observed and does not hold.

**Evidences:** DEPL-dShippedRelease-10
- AC1 — `--plant wrong-type` — `kit_factory.py --fixture` with `unknown-key`, `missing-required` and `wrong-type` exits 1,
  each naming the key and the kit `beta` with its descriptor, and `no-descriptors` exits 2, refusing an empty population.
  OWED: `--conform` over the tree, which is the leg `kit conformance`. The build pass graded the tree through the gate's
  own function with no red.
- AC2 — `--plant unresolved-policy` — it exits 1 naming `no.such.key`, `unresolved-record` exits 1 naming `no-such-record`,
  and `no-registries` exits 0 printing `not graded here` for the `records` arm and the `policies` arm.
- AC3 — `--fixture --plant none-version` — it exits 1 naming the kit and the first file it ships, and `none-no-files`, the
  same declaration over a kit shipping nothing, exits 0.
- AC4 — `python core.py new tool-kit fixture-kit --layer layer.memory` — in a scratch clone it wrote the three files and the
  registry row. The second run exited 2 naming `fixture-kit` as taken, and `--layer layer.nosuch` exited 2. The plant
  `new-kit` writes a kit and grades it in one run, exit 0. The build pass graded the clone green after the write; the fix
  pass did not repeat that.
- AC5 — `--fixture --plant undeclared-edge` — it exits 1 naming `beta`, the file and line that probe, and `alpha`;
  `stale-resolves` exits 1 naming the row, and `resolved-edge` exits 0.
- AC6 — `kind.tool-kit` — `core-pending.txt` names it nowhere, its row in `kinds.toml` carries the factory and the gate, and
  the gate's leg enforces `principle.p16`, the one tag the row binds. OWED: `core.py kinds` over the tree, the leg `core kinds`.
- AC7 — `python kit_factory.py --list` — it prints `memory-tree` before `memory-recall`, and `requires-cycle` exits 2 naming
  `alpha -> beta -> alpha`.
- AC8 — `read_python_floor` — it returns the one value `tools/lib/python-floor.txt` declares, and `malformed-floor`, a file
  holding `3`, exits 2 naming the file.
- AC9 — `--base` — seen through `derive_version_findings` over a scratch clone, one commit per plant. A moved byte of
  `check-line-length.sh` with no bump is one finding naming the entry. A marker behind its constant is one naming the file.
  A template with no marker is one, and the clean tip has none. PARTLY UNMET: a malformed constant is a finding only where its
  line holds no other dotted number. `derive_version_value` reads the first one after the pattern, so
  `KIT_CHECK_LINE_LENGTH_VERSION=one` beside its own `gov:kit check-line-length@1.0` marker passes, and S7 puts that marker on
  the same line. OWED: `govkit.py version` over the tree, the leg `kit version (one check)`.
- AC10 — `dates` — in the same clone, a moved byte of `tools/check-spec-tokens.py`, which only the memory-tree descriptor's
  `dates` names, is one finding naming `memory-tree`.
- AC11 — `update` — `tools/gate-legs.json` holds none of the four legs, and the leg `govkit selfcheck` read ok. Over a scratch
  target applied from the commit before the build, claiming `check-kit-versions` and `branch-reconcile`, the update releases
  the claim through the `[[retired]]` row. UNMET: it exits 1. Before the fix pass it stopped at
  `runtime/unattended-hooks-to-packs`; that step and `runtime/resume-tick-to-runtime` now pass as not applicable, and it stops
  at `runtime/node-salt-to-secret-ref`, whose witness and up both refuse a target with no runtime kit. With that step stubbed
  in the scratch clone alone, the next stop is `kickoff-manifest/card-into-binding`, whose witness does not hold after its up.
- AC12 — `[check.gov]` — on a scratch tree of two kits `kit_wiring.py` prints one line per kit and exits 0; with one check
  exiting 1 it exits 1 naming that kit; the gov row is not read with no govkit, and replaces the argv once
  `govkit/govkit.py` sits in the tree. OWED: the run over the tree, the leg `kit wiring (every descriptor's check)`, whose
  first reading also re-prices its ceiling.
- AC13 — `item.kits.version` — `tools/loop/loop_lib.py#check_program` over the tree's definition places it in the program of
  `step.test`, and `layers.toml` holds `point.flow.version` more than twice. OWED: `loop_lib.py --check` over the tree, a leg's
  own command, and the `not-installed` line, which the held suite `push-main self-test` reads and no pass has run.
- AC14 — `--plant end-on-kits-step` — it exits 1 naming `item.kits.version` and its route to `end`, and `kits-no-step` exits 1
  naming the same item's missing step. `item.kits.version` sits in `step.test` alone, by AC13's reading.

**The arms.** None of the four `New arm:` suites of the spec has been run, so each is OWED its red and its green:
`tools/playbook/adopt-playbook.sh`, `tools/govkit/selftest.py`, `tools/run-gates/adopt-run-gates.test.sh` and
`tools/loop/loop_lib.py`. The fix pass adds two cases to `check_unattended_dissolve_steps`. Their own lines, cut out and
run alone, read `no-unattended` red over the step as it stood before the pass and green after it; `no-runtime`, the control,
reads green over both.

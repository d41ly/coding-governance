**Serves:** log TOOL-aForeignRunner-2
**Caused-by:** TOOL-aForeignRunner-2

# Acceptance ledger — the wiring check forks alike on every machine

Node `a`, 2026-12-30, over the pass commit `10fe3123`. The builder made the observations of AC1 to AC5 by direct probes, and the main loop
read AC1 and AC2 again in a fresh clone, with the counter's own `--selftest` and the whole ceilings file. No suite and no merge bar ran.

**Evidences:** TOOL-aForeignRunner-2

- AC1 — `bash tools/gate-lint/fork-count.sh <scratch>/two.txt .` — both rows `measured 46`; the base printed 48 and 46. Over the real ceilings
  file under an empty home, `ok check-wiring · measured 46 · ceiling 46`, and the other seven rows at their ceilings.
- AC2 — the marker row under the marker home and an empty one — 1 and 1; the base printed 7 and 1. `--selftest` prints `PASS (7 assertions)`.
- AC3 — `HOME=<empty dir> bash tools/check-wiring.sh --check` — the whole output byte-identical to the base, here and in an empty repository.
- AC4 — the same under `_WG=yes` in an empty repository — both lines open with `skip`; with the reset out, both read `UNWIRED`.
- AC5 — `grep -n 'HOME' tools/gate-lint/README.md` — the sentence is there, and the counter's header names what still reaches a count.

# TOOL-dLeanLanding-3 — acceptance ledger

**Serves:** log TOOL-dLeanLanding-3
**Made-by:** lease-dLeanLanding
**Caused-by:** TOOL-dLeanLanding-3

The pass ran no merge bar, no self-test suite and no gate leg except the naming lexicon. Every observation
below is the builder's own probe of this unit's code, made on 2026-12-21 on node d from base `4857bec`. The
`tools/run-gates/` code that section 4 cites there is the same as at section 6's `8350e9ec`, with TOOL-dLeanLanding-2's
warn scan added. BASE's runner is `git show 4857bec:tools/run-gates/run-gates.sh`. The pass did not run the
runner itself, because the role may not run it. Two probes stood in for it:
- **The program probe.** The manifest program was cut out of each runner and run as Python over scratch
  manifests.
- **The loop probe.** A harness in the run's scratch directory cut out each runner's reader loop, its
  `run_tail_retry` and the `EXCL_FROM` block, and ran them over stub legs. Each stub leg recorded its own
  `EPOCHREALTIME` interval. A stub leg marked `once` slept one second on its first attempt, then left its
  `.defer` marker and exit 124.

Two suite arms are owed a RED-first observation at the close, named by the spec's `New arm:` lines:
- `run-gates.test.sh` arm 1a's `exclusive` control pair and section 9x.
- The `leg_factory.py --selftest` cases `exclusive: a value of yes` and `exclusive: a value of false`.
The direct probes below saw the base behave as each arm's red case describes. None of them ran the arms.

**Evidences:** TOOL-dLeanLanding-3
- AC1 — `EXCL_FROM` — the loop probe at width 4, over `x` (exclusive, first in the walk) and four one-second legs, gave intervals `a` 0.000–1.020, `b` 0.008–1.036, `c` 0.015–1.036, `d` 0.022–1.051 and `x` 1.062–1.583. Six pairs of ordinary legs overlapped and no pair held `x`. The program probe printed the order `2 1 0` for `x`, `a` and `b` (ceiling 5), with `x` last. Under BASE the same loop with BASE's order `0 1 2 3 4` overlapped `x` with `a`, `b` and `c`, and BASE's program printed `2 0 1`.
- AC2 — `report_one` — that width-4 loop probe reported `x`, `a`, `b`, `c`, `d` in manifest order, each `rc=0`, and none with no result. The reader did not hang on `x`, which it reached first.
- AC3 — `GATE_JOBS=1` — the loop probe at width 1 ran `a`, `b`, `c`, `d`, then `x`, with no two intervals overlapping, and reported all five in manifest order.
- AC4 — `run_tail_retry` — the loop probe at width 4 ran `x` (exclusive, `once`), `o` (`once`) and a 2.5 s sleeper `s`. `o`'s retry was released in the tail at 1.037–1.050, beside `s`. `x` ran alone at 2.542–3.563, after `s` ended at 2.532. `x`'s retry was the serial one, at 3.739–3.756. Under BASE, `x` started at 0.000 beside `o` and `s`, and its retry was released in the tail at 1.049, while `s` still ran.
- AC4 — `.retry.leg` — the fix pass for the closing diff review's H1 and M3, made on 2026-12-21 from base `de70edbf`, rebuilt section 9x's AC4 fixture: `s` is dropped, so `o` is the only ordinary leg, `x`'s retry sleeps 0.5 s, and both ceilings stay 1. Every bound now comes from fields 5 and 6 of a `.leg` row, in nanoseconds, and each is asserted to be a nineteen-digit integer before any comparison. The retry-order assertion also requires `x`'s retry to start after `o`'s retry ends (deviation 9). A loop probe in the run's scratch directory cut the reader loop, `run_tail_retry` and the `EXCL_FROM` block out of three copies of the runner at blob `e5769c39`: the unchanged one; one with only `[ "${exclusives[$j]:-}" = 1 ] && continue` deleted; and one with only the hold loop over `EXCL_FROM` to `di - 1` deleted. It ran them over two stub legs shaped as the fixture. The stub `runleg` stamps `s` and `e` in nanoseconds and writes the `.leg` row before `.defer` and `.rc`, as the real one does. The suite's own two AC4 predicates, cut out of the edited `run-gates.test.sh`, then read the rows. Each copy ran three times. The unchanged runner was GREEN on all three: `apart`, `after-drain`, and only `o` released in the tail. Without the exclusive skip, both predicates were RED on all three: `overlaps` and `in-tail`, with `x` and then `o` released in the tail. Without the hold, the overlap predicate was RED on all three (`overlaps`, because `o`'s retry started beside `x`'s first attempt) and the order predicate stayed green. With `x`'s first-attempt end rewritten as an `$EPOCHREALTIME` reading in seconds, both predicates read `unread`. The third AC4 assertion, the `beside 0 neighbours` line, reads `report_one`'s output, which the probe does not cut out, so the main loop observes it at the close. The block still counts three assertions, so `FLOOR_ASSERTIONS` does not move.
- AC5 — `run-gates: leg 'x' declares exclusive 'yes': the key is true or absent` — the program probe exited 3 for `"exclusive": "yes"` with that stderr line. For `false` it exited 3 with `... declares exclusive False: ...`. BASE's program exited 0 for both. A `python -c` call of `check_declarations` on one declaration carrying `exclusive = "yes"` returned one finding, whose arm is `exclusive`. A value of `false` and a `1` under `[gate_leg.gov]` were each refused, and `true` gave no finding. The three new selftest cases, run one at a time over the selftest's own fixture in the scratch directory, each read as planted: `yes` red, `false` red, and `true` green, which also rendered `exclusive: true` onto the row.
- AC6 — `leak shapes (every leftover ends within its bound)` — `python tools/run-gates/leg_factory.py --check` exited 0, reading `fresh · 242 legs`. A `python -c` call over `tools/gate-legs.json` printed one row carrying `exclusive`: that leg's row, with the value `True`. The `LEG_KEYS=` line of `run-gates.test.sh` holds `exclusive` once, and `'exclusive' in govkit.LEG_RENDERED_KEYS.split()` printed `True`. `derive_catalog_gaps` over gov printed 116 pairs and no finding.
- AC7 — `Leg-row keys:` — `git grep -n exclusive -- tools/run-gates/README.md memory/guides/MERGE-BAR.md` printed three kinds of line: the `Leg-row keys:` line; the key's paragraph, whose line `"Alone" does not cover another bar on the node` names what "alone" does not cover; and the MERGE-BAR line opening `` `GATE_JOBS=1` stays the rollback for the exclusive legs too ``.

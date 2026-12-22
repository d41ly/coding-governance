**Serves:** journal TOOL-dWellOiledMachine-1016
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 1016 rev-3 — the spec lint's own parity arm, which the same legs red

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The unit's builder made S1 to S7 and found one more arm the same manifest legs red. It joins the unit, as rev-3.

### Items

1. Add one scope item, S8, to spec 1016 and leave S1 to S7 as they stand. The parity arm of
   `tools/check-spec-tokens.test.sh` feeds each whole-suite leg of the manifest to `check_bar`, and eight legs this build
   added are not matched: seven bare `*_fixture.py` scripts over the bound, and the hook-cap replay under it.
2. The reader stays as it is, which section 3 already says. A spec names these scripts in prose, as
   `tools/runtime/waits_fixture.py`, and a reader with no command head cannot tell that mention from a run. The gate
   guard refuses the run. So the arm's exemptions change, and nothing else:
   - a leg at or under the bound is exempt and printed, whatever its words, as S2 has it for the guard's arm;
   - a leg over the bound whose whole argv is a launcher and one `*_fixture.py` script, no argument behind it, is exempt
     by that shape and printed as such. Any other unmatched leg still reds the arm, so a new convention is still found.
   The arm's comment block states both, and why the shape is not graded.
3. A criterion: the arm's block, cut into a scratch script with its set-up, finds nothing unmatched and its counts add up.
   Its red is the base arm, which names the eight. A planted leg `planted_bare.py` over the bound is still named.
4. Update section 1's one sentence if it counts suites, section 4's table and files, sections 6 and 7, and the log.

### Acceptance

- Spec 1016 reads rev-3 with its status word as it stands, S8 and its criterion added.
- `python tools/check-spec-tokens.py --spec <path>` and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no self-test suite runs.

### Non-goals

- No change to S1 to S7, to `tools/check-spec-tokens.py`, or to any file under `tools/` in this pass.

### Limitations

Write only spec 1016. Pin every figure on its line. Do not commit: the harness commits it.

### Reuse

S2 of the same spec, which made the same exemption in the gate guard's arm.

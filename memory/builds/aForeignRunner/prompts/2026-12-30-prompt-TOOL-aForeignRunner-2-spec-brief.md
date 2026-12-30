# Spec brief — TOOL-aForeignRunner-2: the wiring check forks alike on every machine

**Serves:** research TOOL-aForeignRunner-2
**Caused-by:** TOOL-aForeignRunner-2

Evidence: `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-1-causes.md`. A claim about code here is a pointer: the code wins. Tier-1.

## Settled

- In `tools/check-wiring.sh`, `check_routed` and `check_skill_install` ask one question in the same words: is a PreToolUse scratch-guard group wired for a write tool. It is asked once per run and kept in a shell variable, in the main shell, as `matchers_of` keeps its view. Both arms read the answer, and each arm's printed lines stay byte-identical.
- In `tools/gate-lint/fork-count.sh`, the traced command and the row's setup run with `HOME` set to the row's own scratch directory, so a count no longer depends on what the operator installed. The other seven rows measured their ceilings under an empty `HOME`.
- The ceiling stays 46 and `memory/project/fork-ceilings.txt` is not touched.
- An answer inherited from the environment must not stand in for the read: the variable is reset, as `_LS` is.

## To settle in the spec

- The arms. In `fork-count.sh --selftest`: a row whose command forks more where `HOME` holds a marker counts the same with and without it. For `check-wiring.sh`: the count with no kickoff skill equals the count with one. The red to observe first: `HOME=<empty dir> bash tools/gate-lint/fork-count.sh memory/project/fork-ceilings.txt . --only check-wiring` prints 48 against 46 today.
- The `WHAT THIS DOES NOT CHECK` header lines, if either file's claim moves.

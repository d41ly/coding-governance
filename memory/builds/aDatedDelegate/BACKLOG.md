# aDatedDelegate — asks

## Asks
- TOOL-aDatedDelegate-2 · filed 2026-12-24 · FOUR INPUTS OF THE GOVKIT SELFTEST STAND OUTSIDE ITS LEG'S GUARD. The suite's last arm, check_selftest_guard_inputs, names tools/lexicon/kit.toml, tools/runtime/dispatch.js, tools/runtime/harnesses/claude-code.toml and tools/unattended/resume-tick.sh, so a diff touching only one of them does not select the leg, and the leg is red whenever it runs. They stood before this build. · seen `tools/govkit/selftest.py` matching `def check_selftest_guard_inputs` run `python tools/govkit/selftest.py` · accept check_selftest_guard_inputs, called alone with the leg factory loaded, ends with no failure
- TOOL-aDatedDelegate-3 · filed 2026-12-24 · FOUR TEXTS STILL SAY THE VERSION-BUMP RULE READS SHIPPED BYTES ALONE. Since TOOL-aDatedDelegate-1 it also reads the delegates a descriptor declares. The old wording stands in tools/runtime/points.toml, in the run_minter comment of tools/push-main.sh, and in the held-tier texts of tools/run-gates/README.md and tools/run-gates/run-gates.sh. Each is another kit's file, and the last is on the kickoff manifest's watch line. · seen `tools/runtime/points.toml` matching `shipped bytes moved` run `git grep -n 'shipped bytes moved' -- tools` · accept each of the four texts names the delegates or no longer states the measured set

## Dispositions
- SEV · TOOL-aDatedDelegate-2 · LOW · the suite is held and no boundary runs it
- SEV · TOOL-aDatedDelegate-3 · LOW · text only, no behaviour depends on it
- KEEP · TOOL-aDatedDelegate-3 · each text is another kit's file, which this build does not hold
- CLOSED · TOOL-aDatedDelegate-2 · by TOOL-dFurnishedOrders-48 · that unit derives the guard from the registry, and check_selftest_guard_inputs over origin/main at 0561beeb0b names no uncovered input

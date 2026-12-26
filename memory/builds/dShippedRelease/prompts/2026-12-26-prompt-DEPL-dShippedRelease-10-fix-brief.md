# Fix brief: unit 10's pass-leg reds and the half of AC11 it left unmet

**Serves:** research DEPL-dShippedRelease-10
**Caused-by:** DEPL-dShippedRelease-10

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs over `798b75cb79` and the builder's own return name the findings below.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-10`, which is built at `798b75cb79`: repair the four findings below in one commit, and nothing else of the spec.

### Items

1. **`govkit runbook parity` is red.** The unit retired one anchored entry, so `tools/govkit/check_runbook_parity.py#PROBLEM_PIN` stands one above the count. Lower it to the count the check prints, with its comment, as the check's own remedy says.
2. **`every held leg is budgeted, every budget row resolves` is red.** The row `loop definition fixtures` of `tools/run-gates/selftest-budgets.txt` carries a `plants=` token two below what `tools/loop/loop_lib.py#PLANTS` holds, since S13 added two plants. Re-price it by the row's own proxy method, name this unit in it, and set the token. Do not time the suite.
3. **AC11's update half is unmet, filed as `DEPL-dShippedRelease-146`.** `tools/govkit/steps/unattended_dissolve.py`'s U1 refuses a target that installs no unattended kit, from its witness and its `up` alike, so an `update` there exits 1 and following the ordered step clears nothing. A target with no unattended kit has no moved hook to unwire: U1's `up` writes nothing and exits 0, and its witness exits 0, each printing that the step does not apply. A target that has the unattended kit and no runtime kit keeps its refusal. Read U2 and U3 for the same fault and repair it where a probe shows it. Move the module docstring, and any help page that states the refusal, in the same commit. Observe it on a scratch target: `update` over a fixture receipt claiming `check-kit-versions` releases the claim and exits 0. If another cause still makes it exit 1, say which and stop there.
4. **The unit has no acceptance ledger.** Write `memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-10-1-acceptance-ledger.md`, kind `log`, by the grammar of `memory/HYGIENE.md` "Acceptance ledger", one line per criterion of the spec. State what was observed and by what. A criterion only a gate or a held suite can observe says so and names what the main loop owes: an unobserved half is written as unobserved, never as met.

### Acceptance

Items 1 to 3 by a probe of the code you changed, and item 4 by the grammar. Give each finding's outcome in your return.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, and no kit's `adopt-*.sh --check`, which is a wiring leg's own command.

### Non-goals

No other unit, no spec edit, no push, no merge. `.governance/install.json` stays as it is: the lander's update rewrites it, and the dead-path red it causes stands until then.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-10`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- A record states no bare figure without a pin, and cites code as `path#symbol`.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.

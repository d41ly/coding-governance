# Fix brief: unit 12's fixture spells a kit path

**Serves:** research DEPL-dShippedRelease-12
**Caused-by:** DEPL-dShippedRelease-12

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs over `439e0551c8` name the finding below.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-12`, which is built at `9e9336ebb3` and merged into the run's branch: repair the one finding below in one commit, and nothing else of the spec.

### Items

1. **`install-prefix (shipped surface)` is red, one spelling on one line.** In `tools/loop/deploy_items.py`, the fixture that writes the stub launchers keys the unattended driver's stub by a literal kit path, the kit's folder name joined to its script's name inside one string. The ban has no waiver. Build that key the way the loop two lines above builds its own, from the home and the anchor as separate values, so no string holds a kit's folder and its file together. Check the rest of the file for a second spelling of the same shape.

### Acceptance

`deploy_items.py --fixture --plant two-nodes-one-turn`, `--plant turn-released-on-failure` and `--plant stale-holder` each give the exit they gave at `9e9336ebb3`. A search of the file finds no string joining a kit's folder to one of its files.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`.

### Non-goals

No other unit, no spec edit, no push, no merge. `.governance/install.json` stays as it is.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-12`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.

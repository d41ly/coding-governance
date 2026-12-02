# TOOL-aHonedLegs-4 acceptance ledger

**Serves:** log TOOL-aHonedLegs-4
**Made-by:** owner
**Caused-by:** TOOL-aHonedLegs-1

One builder pass, `3b4af4e31`, over base `feee4b32b`. No merge bar ran in it. The unit adds no
arm, so no seen-red line is owed; AC4 is the staged break that shows each arm reads its own child.
Every timing was taken beside a running bar on node `a`, so each is a contended reading.

**Evidences:** TOOL-aHonedLegs-4
- AC1 — the spec's probe of `run_fixture_children` printed the four results in command order, the builder's reading at `3b4af4e31`.
- AC2 — the same probe with one command listed twice raised `ValueError`, the builder's reading at `3b4af4e31`.
- AC3 — `render_playbook.py --selftest` run with the old file and with the new one in one copy of the matrix's scratch install: `cmp` reads the two outputs identical, exit 0 both, and the old file matches the blob at `d10208f4a`. (DERIVED from the wrapper's `render-selftest.out.txt` and `render-selftest-new.out.txt`)
- AC4 — with the futures handed back reversed, the new self-test printed `render_playbook.selftest FAILED — 65 of 212 arm(s)` and exited 1, the main loop's run in that copy. (DERIVED from `ac4.out.txt`)
- AC5 — the wrapper counted 621 direct child processes before and 621 after, with the same count per kind: 53 row plants, 11 composition plants, 1 overlay fixture and 1 pins fixture. (DERIVED from the wrapper's `render-selftest.json` and `render-selftest-new.json`)

## The walls

| Run | Old wall | New wall | Source |
|---|---|---|---|
| `render_playbook.py --selftest` alone | 2291.6 s (PINNED) | 457.4 s (PINNED) | the wrapper's `render-selftest.json` and `render-selftest-new.json` |

No quiet reading exists yet, and the matrix was not re-run whole with the new file.

## How the self-test was run

The spec, in its gates section, names the self-test's own run a slow suite. The main loop ran the script
directly through the profile wrapper in a scratch copy, the way the matrix's scratch install runs
it; the bar's leg `playbook render selftest` was not started and no grant was written.

## Pass legs

`bash tools/run-gates/pass-legs.sh --base feee4b32b` over `3b4af4e31`: every other leg green and
`writing practice (records and units)` red. (DERIVED from the run's output) Three of its rows named
this build's two specs, each a figure with no source tag; the three lines are pinned in the commit
that carries this ledger. Its other red rows name records of aDietedBar and aTetheredBrood.

## Owed to the close

Every leg section 6 of the spec names, at the landing's bar.

# dSummedRow - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-dSummedRow-3=OPEN TOOL-dSummedRow-4=OPEN
units-at-landing: TOOL-dSummedRow-1 TOOL-dSummedRow-2
gates-inherited: 2c86de81 product-test contract (tests.product)
gates-run: unattended-179791260029151424690-594244 75cff807
parked-surfaced: yes
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: ecbb8c8f04edca9b5acaf72a0c5f3b9fead23ded
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/nervous-volhard-d6db24
anchor-kind: local
cli-version: 2.1.353
lease-utc: 2026-12-21T22:42:13Z
pid-image: claude.exe
host: compeeto
pid: 25016
session: 09d4295d-42f9-4f50-93e9-ae9a9a644125
keepalive: ccda2c4d
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: efe3c08f98ba61f1a2e2f5ddc8125a4badcd4fa9
anchor-ref: refs/heads/main
base: 83efb38c74eba69b61da7ff2f6f4075f3244ad6a

## Parked

2026-12-21T22:58:56Z brief · item TOOL-dSummedRow-1 · reason 485b37ce477b memory/builds/dSummedRow/prompts/2026-12-22-prompt-TOOL-dSummedRow-1-build-brief.md

2026-12-21T22:59:11Z dispatch · item f5e966d7 TOOL-dSummedRow-1 · reason tools/memory-tree/merge-rows.py tools/memory-tree/merge-rows.test.sh tools/memory-tree/README.md memory/builds/dSummedRow/spec/2026-12-22-spec-TOOL-dSummedRow-1.md memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-1-1-acceptance-ledger.md
2026-12-21T23:12:11Z budget · frozen · 2 unit(s) · 8
2026-12-21T23:12:11Z draw · re-dispatch · TOOL-dSummedRow-1 · 1/8 · 20261221T231211Z-990498

2026-12-21T23:12:11Z dispatch · item 847971ea TOOL-dSummedRow-1 · reason memory/map/generated/symbols.json
2026-12-21T23:13:35Z draw · re-dispatch · TOOL-dSummedRow-1 · 2/8 · 20261221T231335Z-312c1d

2026-12-21T23:13:35Z dispatch · item 847971ea TOOL-dSummedRow-1 · reason memory/map/generated/symbols.json memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-1-1-acceptance-ledger.md memory/builds/dSummedRow/spec/2026-12-22-spec-TOOL-dSummedRow-1.md tools/memory-tree/README.md tools/memory-tree/merge-rows.py tools/memory-tree/merge-rows.test.sh

2026-12-21T23:20:59Z brief · item TOOL-dSummedRow-2 · reason dc3c01cefe59 memory/builds/dSummedRow/prompts/2026-12-22-prompt-TOOL-dSummedRow-2-build-brief.md

2026-12-21T23:21:20Z dispatch · item 87c5c2f0 TOOL-dSummedRow-2 · reason tools/memory-tree/merge-rows.py,tools/memory-tree/merge-rows.test.sh,memory/map/generated/symbols.json,memory/builds/dSummedRow/spec/2026-12-22-spec-TOOL-dSummedRow-2.md,memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-2-1-acceptance-ledger.md
2026-12-21T23:31:47Z draw · re-dispatch · TOOL-dSummedRow-2 · 3/8 · 20261221T233147Z-b4b65d

2026-12-21T23:31:47Z dispatch · item 2c5dc7d7 TOOL-dSummedRow-2 · reason memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-2-1-acceptance-ledger.md memory/builds/dSummedRow/spec/2026-12-22-spec-TOOL-dSummedRow-2.md tools/memory-tree/merge-rows.py tools/memory-tree/merge-rows.test.sh memory/map/generated/symbols.json

2026-12-22T01:05:15Z review · item dSummedRow · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 0 · round-minors 6 · CONVERGED · highs 0 · minors 6 · to units · disposition promote

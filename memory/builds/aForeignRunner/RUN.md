# aForeignRunner - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-aForeignRunner-4=OPEN TOOL-aForeignRunner-5=OPEN TOOL-aForeignRunner-6=OPEN
units-at-landing: TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 TOOL-aForeignRunner-3
gates-run: unattended-17986552649206529905-2628571 3170cc20
parked-surfaced: yes, 0 surfaced
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 9d4f07bf327015d6570046a72541ea90cb38780f
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/heuristic-shamir-f80158
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-30T09:43:47Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 30944
session: fcc28ec5-48fd-4726-b6cd-4be18ea9acc8
keepalive: 571ad65b
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: 0ac52fdf9fb7a71608514b34cce5784739eff488
anchor-ref: refs/heads/main
base: b709f77b2e186feffc3dc4e500c2aa8f4f9fc439

## Parked

2026-12-30T10:29:11Z dispatch · item ba243175 TOOL-aForeignRunner-1 · reason tools/memory-tree/record_causes.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/README.md help/runtime.md memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-30T10:29:29Z brief · item TOOL-aForeignRunner-1 · reason f8b1568a36e6 memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-unit-brief.md

2026-12-30T10:58:43Z dispatch · item cfaf8d46 TOOL-aForeignRunner-2 · reason tools/check-wiring.sh tools/check-wiring.test.sh tools/gate-lint/fork-count.sh tools/gate-lint/README.md memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-30T10:58:46Z brief · item TOOL-aForeignRunner-2 · reason 241fe3cd8b79 memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-2-unit-brief.md

2026-12-30T11:17:46Z dispatch · item 10fe3123 TOOL-aForeignRunner-3 · reason tools/unattended/lib-unattended.sh tools/unattended/check-brief-recorded.sh tools/unattended/check-pass-order.sh tools/unattended/check-brief-recorded.test.sh tools/unattended/check-pass-order.test.sh tools/unattended/check-unattended.test.sh memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-30T11:17:49Z brief · item TOOL-aForeignRunner-3 · reason c1f0f91ecd5d memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-unit-brief.md
2026-12-30T13:24:38Z budget · frozen · 3 unit(s) · 10
2026-12-30T13:24:38Z draw · fix-pass · TOOL-aForeignRunner-1 · 1/10 · 20261230T132438Z-a83295

2026-12-30T13:24:38Z dispatch · item caeab018 TOOL-aForeignRunner-1 · reason tools/memory-tree/record_causes.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/README.md help/runtime.md tools/runtime/intake.py tools/unattended/lib-unattended.sh tools/unattended/check-brief-recorded.sh tools/unattended/check-brief-recorded.test.sh tools/unattended/check-pass-order.sh tools/unattended/check-pass-order.test.sh tools/unattended/check-unattended.test.sh tools/check-wiring.sh tools/check-wiring.test.sh tools/playbook/code_enrich.py memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-30T13:24:41Z brief · item TOOL-aForeignRunner-1 · reason 1b7082a8df33 memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-fix-round1.md

2026-12-30T14:19:43Z review · item aForeignRunner · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 0 · round-minors 12 · CONVERGED · highs 0 · minors 0

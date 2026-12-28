# aSparedStart - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-aSparedStart-4=OPEN
units-at-landing: TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3
gates-run: unattended-179843048212199522786-2106290 c52f030a
parked-surfaced: yes
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 107a3b647e9adde7952ec67700a133deceb22f0f
phase: LANDING
may: none
mode: slug
run-branch: refs/heads/branch/aSparedStart
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-27T18:37:02Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 9120
session: 908e4ec1-ae39-4bed-b7b4-ce0eacb0421e
keepalive: 1b01198b
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: 7bc5c93dee232fba7fc82a34c0177cef23bb65b2
anchor-ref: refs/heads/main
base: bced244de1c34ece619f06510ec8897d8049677d

## Parked

2026-12-27T19:03:16Z dispatch · item 7efd9280 TOOL-aSparedStart-1 · reason tools/runtime/dispatch.js tools/runtime/dispatch.test.sh tools/settings-merge.py tools/runtime/breaker-gate.fragment.json tools/runtime/points.toml .claude/hook-packs.json help/runtime.md

2026-12-27T19:03:47Z brief · item TOOL-aSparedStart-1 · reason b8c26c13f18e memory/builds/aSparedStart/prompts/2026-12-27-prompt-TOOL-aSparedStart-1-brief.md

2026-12-27T19:18:35Z dispatch · item 98a866fd TOOL-aSparedStart-2 · reason tools/hooks/annotations-read.js tools/hooks/annotations-read.test.sh help/annotations.md memory/map/generated/symbols.json

2026-12-27T19:18:39Z brief · item TOOL-aSparedStart-2 · reason 6b8a6aee48d8 memory/builds/aSparedStart/prompts/2026-12-27-prompt-TOOL-aSparedStart-1-brief.md

2026-12-27T19:53:21Z dispatch · item f7c9f9df TOOL-aSparedStart-3 · reason tools/process-monitor/procmon-hook.js tools/process-monitor/selftest.py tools/process-monitor/adopt-process-monitor.test.sh tools/process-monitor/README.md help/process-cleanup.md memory/map/generated/symbols.json

2026-12-27T19:53:25Z brief · item TOOL-aSparedStart-3 · reason 6b8a6aee48d8 memory/builds/aSparedStart/prompts/2026-12-27-prompt-TOOL-aSparedStart-1-brief.md
2026-12-27T20:38:27Z budget · frozen · 3 unit(s) · 10
2026-12-27T20:38:27Z draw · fix-pass · TOOL-aSparedStart-1 · 1/10 · 20261227T203827Z-81de28

2026-12-27T20:38:27Z dispatch · item 4dfefff2 TOOL-aSparedStart-1 · reason tools/runtime/breaker.py tools/runtime/selftest.py memory/map/generated/symbols.json

2026-12-27T20:38:31Z brief · item TOOL-aSparedStart-1 · reason ab4968744faf memory/builds/aSparedStart/prompts/2026-12-27-prompt-TOOL-aSparedStart-1-fix.md
2026-12-27T20:39:09Z draw · fix-pass · TOOL-aSparedStart-2 · 2/10 · 20261227T203909Z-89f1d0

2026-12-27T20:39:09Z dispatch · item 4dfefff2 TOOL-aSparedStart-2 · reason tools/hooks/annotations-read.js tools/hooks/annotations-read.test.sh help/annotations.md memory/map/generated/symbols.json

2026-12-27T20:39:12Z brief · item TOOL-aSparedStart-2 · reason 044e1d7fbed7 memory/builds/aSparedStart/prompts/2026-12-27-prompt-TOOL-aSparedStart-2-fix.md
2026-12-27T21:23:14Z draw · fix-pass · TOOL-aSparedStart-2 · 3/10 · 20261227T212314Z-8333de

2026-12-27T21:23:14Z dispatch · item 9d68ba7d TOOL-aSparedStart-2 · reason tools/hooks/annotations-read.js tools/hooks/annotations-read.test.sh memory/map/generated/symbols.json

2026-12-27T21:23:17Z brief · item TOOL-aSparedStart-2 · reason 9d62451dcb4f memory/builds/aSparedStart/prompts/2026-12-27-prompt-TOOL-aSparedStart-2-fix-2.md

2026-12-27T22:12:41Z review · item aSparedStart · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 0

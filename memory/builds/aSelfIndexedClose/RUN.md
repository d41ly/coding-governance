# aSelfIndexedClose - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
units-at-landing: TOOL-aSelfIndexedClose-1 TOOL-aSelfIndexedClose-2
hold-run: 
hold-streak: 1 · at f2598c8c
resume-owed: none · owner
held-at: 2026-12-30T02:38:50Z
hold-reason: the work is done and the full bar is green over 6fae5630c7; the owner asked to be asked before any merge or push
hold-until: owner
hold-code: owner-decision
held-from: VERIFYING
parked-surfaced: yes
keepalive-reaped: yes
refreshed-at: 0ac52fdf9fb7a71608514b34cce5784739eff488 · handoff · 0 touching
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: f2598c8caa5ba675ee8e5e074f6cb38127526447
phase: HELD
may: none
mode: slug
run-branch: refs/heads/branch/aSelfIndexedClose
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-29T23:12:57Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 44176
session: 81b2aa47-1a9a-4c2d-bf59-da971690c082
keepalive: 20aa55f2
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: 0ac52fdf9fb7a71608514b34cce5784739eff488
anchor-ref: refs/heads/main
base: ae71ccf857b576ed324d69780a9c84062dbc18e0

## Parked

2026-12-29T23:13:32Z decision · item may this branch be merged into main and pushed · reason the owner's request says do not push or merge, report the branch and ask; their typed answer opened the run only · withheld permission

2026-12-29T23:17:49Z dispatch · item f4968a01 TOOL-aSelfIndexedClose-1 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/README.md help/commit-render.md memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-29T23:18:04Z brief · item TOOL-aSelfIndexedClose-1 · reason 5c2ae75498d3 memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md

2026-12-29T23:53:54Z dispatch · item deda256e TOOL-aSelfIndexedClose-2 · reason tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/roles/SKILL.template.md .claude/skills/build/SKILL.md tools/roles/render_agents.py help/deviation-close.md memory/map/generated/symbols.json

2026-12-29T23:53:57Z brief · item TOOL-aSelfIndexedClose-2 · reason 5c2ae75498d3 memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md

2026-12-30T00:22:58Z brief · item TOOL-aSelfIndexedClose-1 · reason b312b6838217 memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md
2026-12-30T00:24:02Z budget · frozen · 2 unit(s) · 8
2026-12-30T00:24:02Z draw · fix-pass · TOOL-aSelfIndexedClose-1 · 1/8 · 20261230T002402Z-b79cb9

2026-12-30T00:24:03Z dispatch · item b9aeca25 TOOL-aSelfIndexedClose-1 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/README.md help/commit-render.md memory/project/shell-role.txt memory/project/code-purpose-pending.txt memory/map/generated/symbols.json

2026-12-30T00:24:06Z brief · item TOOL-aSelfIndexedClose-1 · reason 827f9249d232 memory/builds/aSelfIndexedClose/prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-1-fix-round1.md

2026-12-30T00:24:17Z brief · item TOOL-aSelfIndexedClose-1 · reason 79dcd49089db memory/builds/aSelfIndexedClose/prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-1-fix-round1.md
2026-12-30T00:56:29Z draw · fix-pass · TOOL-aSelfIndexedClose-2 · 2/8 · 20261230T005629Z-cbaf53

2026-12-30T00:56:29Z dispatch · item 79307fb9 TOOL-aSelfIndexedClose-2 · reason tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/roles/SKILL.template.md .claude/skills/build/SKILL.md tools/roles/render_agents.py help/deviation-close.md memory/project/code-purpose-pending.txt memory/map/generated/symbols.json

2026-12-30T00:56:32Z brief · item TOOL-aSelfIndexedClose-2 · reason d12483ff7fec memory/builds/aSelfIndexedClose/prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-fix-round1.md

2026-12-30T01:17:23Z review · item aSelfIndexedClose · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 0

2026-12-30T02:38:54Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug aSelfIndexedClose && bash tools/push-main.sh --land --slug aSelfIndexedClose && bash tools/unattended/unattended.sh --settle aSelfIndexedClose

2026-12-30T02:38:54Z hold · item owner-decision · reason until owner · reaped 20aa55f2 · resume none(owner)

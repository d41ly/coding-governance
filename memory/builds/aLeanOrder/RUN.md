# aLeanOrder - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
gates-run: unattended-179848077195047322405-2825737 5203d888
parked-surfaced: yes
keepalive-reaped: yes
units-at-landing: TOOL-aLeanOrder-1
hold-run: 
hold-streak: 1 · at 8cb1098f
resume-owed: none · owner
held-at: 2026-12-27T14:28:48Z
hold-reason: the build is complete and closed; its branch carries the commits of aNumberedPlace and aKeenWhetstone, which the owner has not approved publishing, and the bar's four reds are in those builds' records
hold-until: owner
hold-code: owner-decision
held-from: VERIFYING
refreshed-at: a030d58b0df7daac535555a8e1aa62ffe3fa8f43 · handoff · 0 touching
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 0325a714c1f60e65ced786c42c24eee7bb10128e
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/straight-to-task-efa03a
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-28T17:15:37Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 12736
session: b192cd67-f242-4183-98c4-fb1571c2f45c
keepalive: c6c9f96c
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: a030d58b0df7daac535555a8e1aa62ffe3fa8f43
anchor-ref: refs/heads/main
base: ecb1e197e719c705c724a65dfb7630a1c95d0523

## Parked

2026-12-27T05:08:32Z brief · item TOOL-aLeanOrder-1 · reason eefbe608b46c memory/builds/aLeanOrder/prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md

2026-12-27T05:24:22Z dispatch · item 142e1760 TOOL-aLeanOrder-1 · reason tools/roles/handoff.py tools/roles/agents/gov-spec-writer.agent.md tools/roles/render_agents.py tools/roles/adopt-roles.test.sh tools/roles/README.md help/roles.md memory/project/shell-role.txt
2026-12-27T08:06:57Z budget · frozen · 1 unit(s) · 6
2026-12-27T08:06:57Z draw · fix-pass · TOOL-aLeanOrder-1 · 1/6 · 20261227T080657Z-5b7dbe

2026-12-27T08:06:57Z dispatch · item 596a6232 TOOL-aLeanOrder-1 · reason tools/roles/handoff.py tools/roles/adopt-roles.test.sh tools/roles/render_agents.py tools/roles/README.md help/roles.md memory/project/shell-role.txt
2026-12-27T08:48:57Z draw · fix-pass · TOOL-aLeanOrder-1 · 2/6 · 20261227T084857Z-1033f1

2026-12-27T08:48:57Z dispatch · item a54ce73d TOOL-aLeanOrder-1 · reason tools/roles/handoff.py tools/roles/adopt-roles.test.sh tools/roles/README.md help/roles.md memory/project/shell-role.txt
2026-12-27T09:36:46Z draw · fix-pass · TOOL-aLeanOrder-1 · 3/6 · 20261227T093646Z-3d6df9

2026-12-27T09:36:46Z dispatch · item 785b7bdf TOOL-aLeanOrder-1 · reason tools/roles/handoff.py tools/roles/adopt-roles.test.sh tools/roles/agents/gov-builder.agent.md tools/roles/agents/gov-spec-writer.agent.md tools/runtime/owner_fixture.py memory/project/shell-role.txt
2026-12-27T10:22:08Z draw · fix-pass · TOOL-aLeanOrder-1 · 4/6 · 20261227T102208Z-bb5cda

2026-12-27T10:22:08Z dispatch · item 8cb466ff TOOL-aLeanOrder-1 · reason tools/roles/handoff.py tools/roles/adopt-roles.test.sh tools/roles/agents/gov-builder.agent.md tools/roles/agents/gov-spec-writer.agent.md memory/project/shell-role.txt

2026-12-27T10:45:10Z review · item aLeanOrder · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 1 · round-minors 10
2026-12-27T10:46:41Z draw · fix-pass · TOOL-aLeanOrder-1 · 5/6 · 20261227T104641Z-283652

2026-12-27T10:46:42Z dispatch · item 19dae8fd TOOL-aLeanOrder-1 · reason tools/roles/agents/gov-builder.agent.md tools/roles/agents/gov-spec-writer.agent.md
2026-12-27T11:06:00Z draw · review-round · aLeanOrder · 6/6 · 20261227T110600Z-b4e7b3

2026-12-27T11:06:00Z review · item aLeanOrder · reason verdict CLEAN WITH FIXES · blockers 0 · round-minors 4 · CONVERGED · highs 0 · minors 0

2026-12-27T11:07:16Z decision · item Publish the commits of aNumberedPlace and aKeenWhetstone that this branch carries from local main, so that this build can land — options: push those builds first from local main; keep them local and let this build wait · reason the task says the owner has not approved publishing them, and the lander refuses a landing that carries another build's commits · withheld others-work

2026-12-27T14:28:54Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug aLeanOrder && bash tools/push-main.sh --land --slug aLeanOrder && bash tools/unattended/unattended.sh --settle aLeanOrder

2026-12-27T14:28:55Z hold · item owner-decision · reason until owner · reaped 8b03d794 · resume none(owner)

2026-12-28T17:15:52Z resume · item aLeanOrder · reason held · keepalive c6c9f96c · manual

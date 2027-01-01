# aStraightErrand - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-aStraightErrand-4=OPEN TOOL-aStraightErrand-5=OPEN TOOL-aStraightErrand-6=OPEN TOOL-aStraightErrand-7=OPEN TOOL-aStraightErrand-9=OPEN
units-at-landing: TOOL-aStraightErrand-3 TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-8
hold-run: 
hold-streak: 1 · at bc4996c9
resume-owed: none · owner
held-at: 2026-12-26T11:12:34Z
hold-reason: the last bar's own reds are repaired but for two that need an owner's word: a waiver of the brief check over TOOL-aStraightErrand-8, and publishing the unpushed aNumberedPlace; the full bar has not run since the repairs
hold-until: owner
hold-code: owner-decision
held-from: VERIFYING
refreshed-at: bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f · handoff · 0 touching
gates-run: unattended-179827766044850327750-995582 026fa8d6
parked-surfaced: yes
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 3925cfe26565c5bcba3ab9f8145e7f25a70fb1e6
phase: VERIFYING
may: none
mode: prompt
run-branch: refs/heads/branch/exciting-shtern-a1edfc
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2027-01-01T11:14:43Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 36620
session: 2a134b22-d1ee-4416-9363-a5e72441d64f
keepalive: d30fc1b0
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: 04fefcde5c7c891fe1cff6781731507e20a77a59
anchor-ref: refs/heads/main
base: 23fb5e46cb4ade18fd28080c1692705e86557344

## Parked

2026-12-26T04:03:55Z rescope · item add TOOL-aStraightErrand-2 · reason the diagnosis found 53% of builders reading the record door source for fields its help omits

2026-12-26T04:03:59Z rescope · item add TOOL-aStraightErrand-3 · reason a commit made inside a run is refused over the order of its trailers, met on this run second commit

2026-12-26T04:26:20Z brief · item TOOL-aStraightErrand-3 · reason d2169f6e9c4a memory/builds/aStraightErrand/prompts/2026-12-26-prompt-TOOL-aStraightErrand-1-brief.md

2026-12-26T04:31:04Z dispatch · item 28f3845e TOOL-aStraightErrand-3 · reason .githooks/prepare-commit-msg tools/runtime/commit_keys.py help/runtime.md memory/map/generated/symbols.json

2026-12-26T04:43:03Z brief · item TOOL-aStraightErrand-1 · reason d2169f6e9c4a memory/builds/aStraightErrand/prompts/2026-12-26-prompt-TOOL-aStraightErrand-1-brief.md

2026-12-26T04:47:02Z dispatch · item 254f37a5 TOOL-aStraightErrand-1 · reason tools/roles/close_pass.py tools/roles/agents/gov-builder.agent.md tools/roles/roles_lib.py tools/roles/check_roles.py tools/roles/render_agents.py tools/roles/adopt-roles.test.sh tools/roles/README.md tools/workflows/instructions.toml tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh tools/workflows/README.md help/roles.md memory/project/shell-role.txt

2026-12-26T05:32:34Z dispatch · item ccd46f15 TOOL-aStraightErrand-2 · reason tools/memory-tree/gov_record.py tools/memory-tree/build_records.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/README.md help/record-origin.md memory/project/shell-role.txt

2026-12-26T05:32:38Z brief · item TOOL-aStraightErrand-2 · reason d2169f6e9c4a memory/builds/aStraightErrand/prompts/2026-12-26-prompt-TOOL-aStraightErrand-1-brief.md

2026-12-26T06:11:23Z rescope · item add TOOL-aStraightErrand-8 · reason blocker B1 of the closing review round 1: a second unit's close overwrites the first unit's committed ledger

2026-12-26T06:11:41Z review · item aStraightErrand · reason verdict BLOCKED · blockers 1

2026-12-26T06:16:35Z dispatch · item ff19cd2f TOOL-aStraightErrand-8 · reason tools/roles/close_pass.py tools/roles/render_agents.py tools/roles/README.md help/roles.md

2026-12-26T06:21:05Z brief · item TOOL-aStraightErrand-8 · reason d2169f6e9c4a memory/builds/aStraightErrand/prompts/2026-12-26-prompt-TOOL-aStraightErrand-1-brief.md
2026-12-26T06:38:50Z budget · frozen · 4 unit(s) · 12
2026-12-26T06:38:50Z draw · fix-pass · TOOL-aStraightErrand-1 · 1/12 · 20261226T063850Z-523f37

2026-12-26T06:38:51Z dispatch · item 814cf63b TOOL-aStraightErrand-1 · reason tools/roles/close_pass.py tools/roles/render_agents.py tools/roles/check_roles.py tools/roles/roles_lib.py tools/roles/adopt-roles.test.sh tools/roles/README.md help/roles.md tools/memory-tree/check-memory-hygiene.test.sh tools/workflows/unattended-build.test.sh memory/project/shell-role.txt
2026-12-26T08:07:37Z draw · fix-pass · TOOL-aStraightErrand-1 · 2/12 · 20261226T080737Z-800fdc

2026-12-26T08:07:37Z dispatch · item a08b05de TOOL-aStraightErrand-1 · reason tools/roles/close_pass.py tools/roles/render_agents.py tools/roles/README.md help/roles.md
2026-12-26T08:38:13Z draw · review-round · aStraightErrand · 3/12 · 20261226T083813Z-280d86

2026-12-26T08:38:13Z review · item aStraightErrand · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 0

2026-12-26T11:09:40Z decision · item May the brief-recorded check carry a waiver for TOOL-aStraightErrand-8, whose brief row was staged before its build commit and rode the next records commit? · reason The check reads RUN.md at the build commit e1fbf83a83, which cannot change, and the waiver would exempt this run's own unit from a check that grades this run · withheld safety

2026-12-26T11:11:38Z decision · item May this landing publish the finished build aNumberedPlace, which sits unpushed on local main and is in this run's BASE? · reason Its owner session never pushed it, and landing this branch publishes its commits too · withheld permission

2026-12-26T11:12:42Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug aStraightErrand && bash tools/push-main.sh --land --slug aStraightErrand && bash tools/unattended/unattended.sh --settle aStraightErrand

2026-12-26T11:12:42Z hold · item owner-decision · reason until owner · reaped c1290984 · resume none(owner)

2027-01-01T11:14:58Z resume · item aStraightErrand · reason held · keepalive d30fc1b0 · manual

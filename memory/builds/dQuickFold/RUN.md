# dQuickFold - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
landed-by: attended
landed-derived: 98d85fdd85b07cd193976569460da4c6733e5bbf a1502d0fd10155b22cda7f13fda80041b93f681c
units-at-landing: TOOL-dQuickFold-1 TOOL-dQuickFold-3 TOOL-dQuickFold-4 TOOL-dQuickFold-2 TOOL-dQuickFold-5
hold-run: 
hold-streak: 1 · at 1d7a9a1e
resume-owed: none · owner
held-at: 2026-12-19T14:03:05Z
hold-reason: the owner answered skip it and the landing is on main at 1d7a9a1e, pushed once without the pre-push hook; only the settle remains
hold-until: owner
hold-code: owner-decision
held-from: VERIFYING
parked-surfaced: yes
keepalive-reaped: yes
refreshed-at: 1d7a9a1e043fc7436f9e69cf639c79646598b1c1 · handoff · 0 touching
gates-run: unattended-179727896985608930668-1090471 69efc198
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 98d85fdd85b07cd193976569460da4c6733e5bbf
phase: LANDED
may: none
mode: prompt
run-branch: refs/heads/branch/vibrant-mestorf-45cddc
anchor-kind: local
cli-version: 2.1.345
lease-utc: 2026-12-19T13:51:40Z
pid-image: claude.exe
host: compeeto
pid: 8972
session: e8dc286d-1d71-489a-a15f-1669b053915b
keepalive: 8c29bcaf
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: cbfe5ed878d6ae8cebf9abdd681591252f7791f4
anchor-ref: refs/heads/main
base: dccec423989b37efd0f67397a1d8b70fa4d726ea

## Parked

2026-12-14T14:40:04Z brief · item TOOL-dQuickFold-1 · reason f3f55d80490e memory/builds/dQuickFold/prompts/2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md

2026-12-14T14:41:41Z dispatch · item fa81982f TOOL-dQuickFold-1 · reason tools/memory-tree/build_records.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/README.md help/deviation-close.md memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-1.md
2026-12-14T15:01:46Z budget · frozen · 4 unit(s) · 12
2026-12-14T15:01:46Z draw · re-dispatch · TOOL-dQuickFold-1 · 1/12 · 20261214T150146Z-6fe06e

2026-12-14T15:01:46Z dispatch · item 2c3422d5 TOOL-dQuickFold-1 · reason memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-1-1-acceptance-ledger.md
2026-12-14T15:04:07Z draw · re-dispatch · TOOL-dQuickFold-1 · 2/12 · 20261214T150407Z-46b415

2026-12-14T15:04:07Z dispatch · item 2c3422d5 TOOL-dQuickFold-1 · reason tools/memory-tree/build_records.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/README.md help/deviation-close.md memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-1.md memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-1-1-acceptance-ledger.md

2026-12-14T15:10:28Z brief · item TOOL-dQuickFold-3 · reason f3f55d80490e memory/builds/dQuickFold/prompts/2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md

2026-12-14T15:12:08Z dispatch · item e99e8bac TOOL-dQuickFold-3 · reason tools/roles/handoff.py tools/roles/render_agents.py tools/roles/README.md memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-3.md memory/map/generated/symbols.json
2026-12-14T15:35:13Z draw · re-dispatch · TOOL-dQuickFold-3 · 3/12 · 20261214T153513Z-65d3a8

2026-12-14T15:35:13Z dispatch · item afc634f2 TOOL-dQuickFold-3 · reason tools/roles/handoff.py tools/roles/render_agents.py tools/roles/README.md memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-3.md memory/map/generated/symbols.json memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-3-1-acceptance-ledger.md

2026-12-14T15:41:01Z brief · item TOOL-dQuickFold-4 · reason f3f55d80490e memory/builds/dQuickFold/prompts/2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md

2026-12-14T15:42:31Z dispatch · item b2395a2e TOOL-dQuickFold-4 · reason tools/roles/agents/gov-spec-writer.agent.md .claude/agents/gov-spec-writer.md .claude/roles.json help/roles.md tools/hooks/scratch-guard.js memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-4.md memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-4-1-acceptance-ledger.md memory/map/generated/symbols.json
2026-12-14T15:50:29Z draw · re-dispatch · TOOL-dQuickFold-4 · 4/12 · 20261214T155029Z-b3828a

2026-12-14T15:50:29Z dispatch · item ec41685d TOOL-dQuickFold-4 · reason tools/roles/agents/gov-spec-writer.agent.md .claude/agents/gov-spec-writer.md .claude/roles.json help/roles.md tools/hooks/scratch-guard.js memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-4.md memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-4-1-acceptance-ledger.md memory/map/generated/symbols.json memory/builds/dQuickFold/README.md memory/LIVE.md

2026-12-14T16:13:38Z brief · item TOOL-dQuickFold-2 · reason c0e2c316ae04 memory/builds/dQuickFold/prompts/2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md

2026-12-14T16:16:14Z dispatch · item aa0a0c26 TOOL-dQuickFold-2 · reason tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh tools/workflows/README.md help/deviation-close.md memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-2.md memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-2-1-acceptance-ledger.md memory/map/generated/symbols.json memory/builds/dQuickFold/README.md memory/LIVE.md

2026-12-14T16:46:57Z rescope · item add TOOL-dQuickFold-5 · reason promoted at the exit of the closing diff review, round 1 (2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1): its seven MEDIUMs and two LOWs, batched into one unit

2026-12-14T16:47:06Z review · item dQuickFold · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 9 · to units · disposition promote

2026-12-14T17:14:20Z brief · item TOOL-dQuickFold-5 · reason a15bde756a0f memory/builds/dQuickFold/prompts/2026-12-14-prompt-TOOL-dQuickFold-5-brief.md

2026-12-14T17:19:00Z dispatch · item 9a6cf262 TOOL-dQuickFold-5 · reason tools/memory-tree/build_records.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/README.md tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/roles/render_agents.py help/deviation-close.md memory/gotchas/INDEX.md memory/gotchas/record-address-trusted-over-its-file-name.md memory/gotchas/one-crlf-line-sets-the-whole-file-ending.md memory/map/features/memory-tree-hygiene.md memory/map/generated/symbols.json memory/map/generated/inventories.json memory/map/generated/CARDS.md memory/map/generated/MAP.md memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-5.md memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-5-1-acceptance-ledger.md memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-4-deviation-3.md memory/builds/dQuickFold/README.md memory/LIVE.md
2026-12-14T17:54:57Z draw · fix-pass · TOOL-dQuickFold-5 · 5/12 · 20261214T175457Z-f8f185

2026-12-14T17:54:57Z dispatch · item e9d79b56 TOOL-dQuickFold-5 · reason tools/memory-tree/build_records.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/README.md tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/roles/render_agents.py help/deviation-close.md memory/gotchas/INDEX.md memory/gotchas/record-address-trusted-over-its-file-name.md memory/gotchas/one-crlf-line-sets-the-whole-file-ending.md memory/map/features/memory-tree-hygiene.md memory/map/generated/symbols.json memory/map/generated/inventories.json memory/map/generated/CARDS.md memory/map/generated/MAP.md memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-5.md memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-5-1-acceptance-ledger.md memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-4-deviation-3.md memory/builds/dQuickFold/README.md memory/LIVE.md memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-4.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md

2026-12-14T21:14:40Z decision · item land dQuickFold over the inherited leak-shapes red? · reason The close's full bar at 69efc1986 reads 3 of 128 legs red: positional and tags were this run's own leg-tail records quoting path:line output, now pinned and green when run directly; leak shapes reads every case blind (the tether's git-bash read does not answer within 20s) and is red at main cbfe5ed8 too (32 red, scratch clone), carried by OPEN asks TOOL-aTetheredBrood-19 and -47, but gates-green attributes it MIXED because the leg's output varies run to run, so the run cannot close or hand off owner-landing itself. Options: land as is through push-main.sh --land (the pre-push bar may red on the same leg); or hold until the git-bash reader is fixed (aTetheredBrood-19). Recommendation: land as is; the leg is red on main without this build's change.

2026-12-14T21:16:21Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug dQuickFold && bash tools/push-main.sh --land --slug dQuickFold && bash tools/unattended/unattended.sh --settle dQuickFold

2026-12-14T21:16:21Z hold · item owner-decision · reason until owner · reaped 35a5711e · resume none(owner)

2026-12-19T11:02:38Z resume · item dQuickFold · reason held · keepalive 13d7b244 · manual

2026-12-19T12:27:20Z decision · item push dQuickFold to main once with the pre-push hook skipped? · reason the landing is prepared on main 16191ff7 and the build's own reds are fixed; the hook still refuses over two reds main already has, routed commits at 9d651247 and record-kinds on the retired lookup log in the shared git directory. Options: skip the hook for one push, or waive the commit and move the log aside and run another full bar. Refused unasked: skipping a hook and moving shared machine state are the owner's. Leak shapes is green run alone at main and here, so the earlier records calling it inherited are wrong

2026-12-19T12:27:53Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug dQuickFold && bash tools/push-main.sh --land --slug dQuickFold && bash tools/unattended/unattended.sh --settle dQuickFold

2026-12-19T12:27:53Z hold · item owner-decision · reason until owner · reaped 13d7b244 · resume none(owner)

2026-12-19T13:51:47Z resume · item dQuickFold · reason held · keepalive 8c29bcaf · manual

2026-12-19T14:03:07Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug dQuickFold && bash tools/push-main.sh --land --slug dQuickFold && bash tools/unattended/unattended.sh --settle dQuickFold

2026-12-19T14:03:07Z hold · item owner-decision · reason until owner · reaped 8c29bcaf · resume none(owner)

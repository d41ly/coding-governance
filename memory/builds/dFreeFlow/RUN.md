# dFreeFlow - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
landed-by: attended
landed-derived: cb7b7019c5e4a4553d57544b797fa127644f8038 cbfe5ed878d6ae8cebf9abdd681591252f7791f4
asks-at-landing: TOOL-dFreeFlow-5=OPEN TOOL-dFreeFlow-6=OPEN TOOL-dFreeFlow-7=OPEN TOOL-dFreeFlow-8=OPEN TOOL-dFreeFlow-9=OPEN TOOL-dFreeFlow-10=OPEN TOOL-dFreeFlow-11=OPEN TOOL-dFreeFlow-12=OPEN TOOL-dFreeFlow-16=OPEN TOOL-dFreeFlow-17=OPEN TOOL-dFreeFlow-18=OPEN TOOL-dFreeFlow-19=OPEN
units-at-landing: TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15
hold-run: 
hold-streak: 1 · at 77593436
resume-owed: none · owner
held-at: 2026-12-14T08:51:30Z
hold-reason: all seven units are built and closed; the landing waits on four parked owner decisions: a replay of this branch so red-fix 31f5bc80 names an exact leg, the date-cutoffs row correction, the shell rows the new suite arms grew, and roles suite arms 8 and 31
hold-until: owner
hold-code: owner-decision
held-from: BUILDING
parked-surfaced: yes
keepalive-reaped: yes
refreshed-at: c9e179d518d2ca268d7cf1d23b3186d9826cf2fa · handoff · 0 touching
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: cb7b7019c5e4a4553d57544b797fa127644f8038
phase: LANDED
may: none
mode: prompt
run-branch: refs/heads/branch/silly-heisenberg-a9d159
anchor-kind: local
cli-version: 2.1.345
lease-utc: 2026-12-13T23:11:55Z
pid-image: claude.exe
host: compeeto
pid: 16032
session: 2c7e26dd-be0b-472b-a18e-3227ab213130
keepalive: 71664884
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: c9e179d518d2ca268d7cf1d23b3186d9826cf2fa
anchor-ref: refs/heads/main
base: 71ac11eebd1cecf4408dd9a171e073c12fadeda4

## Parked

2026-12-13T23:44:05Z brief · item TOOL-dFreeFlow-1 · reason a3e6692cab69 memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md

2026-12-13T23:45:41Z dispatch · item b87cd097 TOOL-dFreeFlow-1 · reason memory/builds/dFreeFlow/build memory/builds/dFreeFlow/BACKLOG.md memory/builds/dFreeFlow/README.md
2026-12-14T00:02:09Z budget · frozen · 4 unit(s) · 12
2026-12-14T00:02:09Z draw · re-dispatch · TOOL-dFreeFlow-1 · 1/12 · 20261214T000209Z-beca47

2026-12-14T00:02:09Z dispatch · item 5252557e TOOL-dFreeFlow-1 · reason memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-1.md
2026-12-14T00:06:37Z draw · re-dispatch · TOOL-dFreeFlow-1 · 2/12 · 20261214T000637Z-a5208e

2026-12-14T00:06:37Z dispatch · item 5252557e TOOL-dFreeFlow-1 · reason memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-1.md memory/builds/dFreeFlow/BACKLOG.md memory/builds/dFreeFlow/README.md memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-1-acceptance-ledger.md memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-drag-census.md memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-drag-census.py

2026-12-14T00:24:00Z brief · item TOOL-dFreeFlow-2 · reason d500de0f0a07 memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md

2026-12-14T00:28:59Z dispatch · item d8d8f853 TOOL-dFreeFlow-2 · reason tools/policy/catalogue.toml tools/policy/presets.toml tools/policy/unscanned-readers.txt tools/workflows/unattended-unit.js tools/workflows/unattended-build.js tools/workflows/unattended-build.template.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/roles/agents/gov-builder.agent.md tools/roles/SKILL.template.md tools/roles/README.md .claude/agents/gov-builder.md .claude/roles.json .claude/skills/build/SKILL.md tools/unattended/lib-unattended.sh tools/unattended/unattended.sh tools/unattended/check-unattended.sh tools/unattended/unattended.test.sh tools/unattended/check-unattended.test.sh tools/unattended/README.md tools/memory-tree/deviation_join.py tools/memory-tree/routed_commits.py tools/memory-tree/.memory-tree.conf.example tools/memory-tree/README.md .memory-tree.conf memory/guides/SESSION-KICKOFF.md help/roles.md help/policy.md help/reference/policy.md
2026-12-14T00:47:41Z draw · re-dispatch · TOOL-dFreeFlow-2 · 3/12 · 20261214T004741Z-5ca4b9

2026-12-14T00:47:42Z dispatch · item c2487001 TOOL-dFreeFlow-2 · reason tools/policy/catalogue.toml tools/policy/presets.toml tools/policy/unscanned-readers.txt tools/workflows/unattended-unit.js tools/workflows/unattended-build.js tools/workflows/unattended-build.template.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/roles/agents/gov-builder.agent.md tools/roles/SKILL.template.md tools/roles/README.md .claude/agents/gov-builder.md .claude/roles.json .claude/skills/build/SKILL.md tools/unattended/lib-unattended.sh tools/unattended/unattended.sh tools/unattended/check-unattended.sh tools/unattended/unattended.test.sh tools/unattended/check-unattended.test.sh tools/unattended/README.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/SKILL.template.md .claude/skills/unattended/SKILL.md tools/memory-tree/deviation_join.py tools/memory-tree/routed_commits.py tools/memory-tree/.memory-tree.conf.example tools/memory-tree/README.md .memory-tree.conf memory/guides/SESSION-KICKOFF.md help/roles.md help/policy.md help/reference/policy.md
2026-12-14T01:40:48Z draw · re-dispatch · TOOL-dFreeFlow-2 · 4/12 · 20261214T014048Z-e47204

2026-12-14T01:40:48Z dispatch · item bef6971b TOOL-dFreeFlow-2 · reason tools/policy/catalogue.toml tools/policy/presets.toml tools/policy/unscanned-readers.txt tools/workflows/unattended-unit.js tools/workflows/unattended-build.js tools/workflows/unattended-build.template.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/roles/agents/gov-builder.agent.md tools/roles/SKILL.template.md tools/roles/README.md .claude/agents/gov-builder.md .claude/roles.json .claude/skills/build/SKILL.md tools/unattended/lib-unattended.sh tools/unattended/unattended.sh tools/unattended/check-unattended.sh tools/unattended/unattended.test.sh tools/unattended/check-unattended.test.sh tools/unattended/README.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/SKILL.template.md .claude/skills/unattended/SKILL.md tools/memory-tree/deviation_join.py tools/memory-tree/routed_commits.py tools/memory-tree/.memory-tree.conf.example tools/memory-tree/README.md .memory-tree.conf memory/guides/SESSION-KICKOFF.md help/roles.md help/policy.md help/reference/policy.md
2026-12-14T01:57:06Z draw · re-dispatch · TOOL-dFreeFlow-2 · 5/12 · 20261214T015706Z-3ef721

2026-12-14T01:57:06Z dispatch · item 79cb0d8a TOOL-dFreeFlow-2 · reason memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-2-1-acceptance-ledger.md memory/map/generated/symbols.json memory/builds/dFreeFlow/README.md
2026-12-14T02:02:57Z draw · re-dispatch · TOOL-dFreeFlow-2 · 6/12 · 20261214T020257Z-278e92

2026-12-14T02:02:57Z dispatch · item 79cb0d8a TOOL-dFreeFlow-2 · reason memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-2-1-acceptance-ledger.md memory/map/generated/symbols.json memory/builds/dFreeFlow/README.md .claude/skills/build/SKILL.md .claude/skills/unattended/SKILL.md .memory-tree.conf help/policy.md help/reference/policy.md help/roles.md memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-2.md memory/guides/SESSION-KICKOFF.md memory/guides/UNATTENDED-VERBS.md tools/memory-tree/.memory-tree.conf.example tools/memory-tree/README.md tools/memory-tree/deviation_join.py tools/memory-tree/routed_commits.py tools/policy/catalogue.toml tools/policy/presets.toml tools/policy/unscanned-readers.txt tools/roles/README.md tools/roles/SKILL.template.md tools/roles/agents/gov-builder.agent.md tools/unattended/README.md tools/unattended/SKILL.template.md tools/unattended/VERBS.template.md tools/unattended/check-unattended.sh tools/unattended/check-unattended.test.sh tools/unattended/lib-unattended.sh tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/workflows/README.md tools/workflows/unattended-build.js tools/workflows/unattended-build.template.js tools/workflows/unattended-build.test.sh tools/workflows/unattended-unit.js

2026-12-14T02:28:52Z brief · item TOOL-dFreeFlow-3 · reason d500de0f0a07 memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md

2026-12-14T02:31:05Z dispatch · item 1c89c757 TOOL-dFreeFlow-3 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/README.md tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/roles/SKILL.template.md .claude/skills/build/SKILL.md tools/roles/agents/gov-spec-writer.agent.md .claude/agents/gov-spec-writer.md help/deviation-close.md help/README.md
2026-12-14T02:57:17Z draw · re-dispatch · TOOL-dFreeFlow-3 · 7/12 · 20261214T025717Z-e18ee0

2026-12-14T02:57:17Z dispatch · item 7e41cac0 TOOL-dFreeFlow-3 · reason memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-3-1-acceptance-ledger.md memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md
2026-12-14T02:59:26Z draw · re-dispatch · TOOL-dFreeFlow-3 · 8/12 · 20261214T025926Z-2f0d28

2026-12-14T02:59:26Z dispatch · item 7e41cac0 TOOL-dFreeFlow-3 · reason memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-3-1-acceptance-ledger.md memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md .claude/skills/build/SKILL.md help/README.md help/deviation-close.md memory/guides/UNATTENDED-VERBS.md tools/roles/SKILL.template.md tools/roles/agents/gov-spec-writer.agent.md tools/unattended/README.md tools/unattended/VERBS.template.md tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/workflows/README.md tools/workflows/unattended-build.test.sh tools/workflows/unattended-unit.js

2026-12-14T03:11:08Z brief · item TOOL-dFreeFlow-4 · reason d500de0f0a07 memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md

2026-12-14T03:13:11Z dispatch · item a5868d60 TOOL-dFreeFlow-4 · reason tools/roles/handoff.py tools/roles/adopt-roles.test.sh tools/roles/README.md tools/policy/catalogue.toml tools/policy/presets.toml .governance/policy.json help/reference/policy.md help/roles.md
2026-12-14T03:56:20Z draw · re-dispatch · TOOL-dFreeFlow-4 · 9/12 · 20261214T035620Z-3daf06

2026-12-14T03:56:20Z dispatch · item 7ee83bc3 TOOL-dFreeFlow-4 · reason tools/roles/handoff.py tools/roles/adopt-roles.test.sh tools/roles/README.md tools/policy/catalogue.toml tools/policy/presets.toml .governance/policy.json help/reference/policy.md help/roles.md memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-4-1-acceptance-ledger.md memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-4.md tools/workflows/unattended-build.test.sh

2026-12-14T04:29:31Z review · item dFreeFlow · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 1 · round-minors 9

2026-12-14T04:30:10Z rescope · item add TOOL-dFreeFlow-13 · reason promoted at the exit of the closing diff review, round 1 (2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1): its one HIGH, H1, as a unit of its own

2026-12-14T04:30:12Z rescope · item add TOOL-dFreeFlow-14 · reason promoted at the exit of the closing diff review, round 1 (2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1): its eight MEDIUMs and one LOW, batched into one unit

2026-12-14T04:51:45Z brief · item TOOL-dFreeFlow-13 · reason 609b08efe0a1 memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-brief.md

2026-12-14T04:54:08Z dispatch · item dc108053 TOOL-dFreeFlow-13 · reason tools/roles/roles_lib.py tools/roles/handoff.py tools/roles/check_roles.py tools/roles/adopt-roles.test.sh tools/roles/README.md tools/policy/unscanned-readers.txt help/roles.md

2026-12-14T05:31:14Z rescope · item add TOOL-dFreeFlow-15 · reason TOOL-dFreeFlow-13's pass legs redded positional on four spawned handoffs copying a brief's citation; a spawned handoff cannot be re-cited without breaking its task-sha and the Framed-by chain, so positional grades a handed copy at its source (M10 discovery)

2026-12-14T05:44:15Z brief · item TOOL-dFreeFlow-14 · reason 01d541d4e613 memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-brief.md

2026-12-14T05:46:22Z dispatch · item 8c1dcfdc TOOL-dFreeFlow-14 · reason tools/roles/handoff.py tools/roles/adopt-roles.test.sh tools/roles/check_roles.py tools/roles/kit.toml tools/gate-legs.json memory/guides/SESSION-KICKOFF.md tools/roles/agents/gov-spec-writer.agent.md tools/roles/README.md tools/roles/SKILL.template.md .claude/skills/build/SKILL.md tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/unattended.test.sh tools/unattended/check-unattended.test.sh tools/memory-tree/deviation_join.py tools/memory-tree/README.md memory/map/generated/symbols.json help/deviation-close.md help/size-caps.md
2026-12-14T06:21:43Z draw · re-dispatch · TOOL-dFreeFlow-14 · 10/12 · 20261214T062143Z-cd8c03

2026-12-14T06:21:43Z dispatch · item d2694987 TOOL-dFreeFlow-14 · reason tools/roles/handoff.py tools/roles/adopt-roles.test.sh tools/roles/check_roles.py tools/roles/kit.toml tools/gate-legs.json memory/guides/SESSION-KICKOFF.md tools/roles/agents/gov-spec-writer.agent.md tools/roles/README.md tools/roles/SKILL.template.md .claude/skills/build/SKILL.md tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh tools/workflows/README.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/unattended.test.sh tools/unattended/check-unattended.test.sh tools/memory-tree/deviation_join.py tools/memory-tree/README.md memory/map/generated/symbols.json help/deviation-close.md help/size-caps.md memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-14-1-acceptance-ledger.md

2026-12-14T06:37:32Z brief · item TOOL-dFreeFlow-15 · reason ca9a6cf0a9d7 memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-brief.md

2026-12-14T06:40:14Z dispatch · item 9ee66820 TOOL-dFreeFlow-15 · reason tools/playbook/positional.py tools/playbook/gov_tag.py tools/playbook/tag_index.py tools/playbook/edge_grammar.py tools/playbook/README.md help/tags.md memory/project/positional-refs.txt
2026-12-14T06:41:09Z draw · re-dispatch · TOOL-dFreeFlow-15 · 11/12 · 20261214T064109Z-7783d3

2026-12-14T06:41:09Z dispatch · item 9ee66820 TOOL-dFreeFlow-15 · reason tools/playbook/positional.py tools/playbook/gov_tag.py tools/playbook/tag_index.py tools/playbook/edge_grammar.py tools/playbook/README.md help/tags.md memory/project/positional-refs.txt memory/map/generated/symbols.json memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-15-1-acceptance-ledger.md

2026-12-14T08:50:09Z decision · item Replay this branch so red-fix 31f5bc80 names an exact leg · reason routed-commits' push-boundary RANGE half reads no waiver and 31f5bc80's Red-fix trailer names no leg of tools/gate-legs.json; options: a tree-preserving replay of origin/main..HEAD (the lane-limit recipe) with a lease force-push, or land as is through the owner-landing recipe; refused unattended because a branch history rewrite is the owner's call

2026-12-14T08:50:12Z decision · item Correct the date-cutoffs row DEVIATION_BUILDS_CUTOFF from 1 to 20261214 · reason unit 2's widen wrote a count into the cutoff ledger's value column, so ratchet both-ways and drift-audit cutoff_keys_armed red; the one-cell correction was refused by the session's oversight classifier, so it waits for the owner

2026-12-14T08:50:15Z decision · item Shrink or widen the shell rows the new suite arms grew · reason portability and shell hygiene red on adopt-roles.test.sh and five unattended-kit shell files past their shrink-only rows, plus three unregistered fork idioms; options: move the arms' logic to Python, or widen each row through the ledger with its reason; ledger widenings of a shrink-only check were refused unattended

2026-12-14T08:50:18Z decision · item Fix roles suite arms 8 and 31 · reason adopt-roles.test.sh fails 4 of 277 arms: arm 31 expects 4 unit tags where the tree resolves 5, plus ac4b and ac6a, and arm 8's roster line count; diagnosing needs the suite rerun, which the gate guard allows only at VERIFYING with the owner's slow suites: opt-in

2026-12-14T08:51:32Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug dFreeFlow && bash tools/push-main.sh --land --slug dFreeFlow && bash tools/unattended/unattended.sh --settle dFreeFlow

2026-12-14T08:51:32Z hold · item owner-decision · reason until owner · reaped 71664884 · resume none(owner)

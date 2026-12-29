# aNamedLanding - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
units-at-landing: TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3 TOOL-aNamedLanding-4
refreshed-at: c17b23892977b55da79ff3b2c6e0f67341f06986 · handoff · 0 touching
hold-run: 
hold-streak: 1 · at af370f31
resume-owed: none · owner
held-at: 2026-12-29T14:02:09Z
hold-reason: the owner approved the push on 2026-12-29; it lands attended, from local main, with push-main.sh
hold-until: owner
hold-code: owner-decision
held-from: VERIFYING
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: af370f31791c0fa0f271bc75345f2edb39b31e2f
phase: HELD
may: none
mode: slug
run-branch: refs/heads/branch/aNamedLanding
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-29T13:43:24Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 43724
session: 95d7775b-96d5-4219-a6f7-d8398fe0788d
keepalive: c2ad12e7
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: f995d2c6ff7ac86718d895d33b4ef5f94141e27a
anchor-ref: refs/heads/main
base: 576b5d3dc83501f2db2b242eb85b4a8e6da369ea

## Parked

2026-12-28T12:04:13Z dispatch · item 07d13838 TOOL-aNamedLanding-1 · reason .githooks/pre-commit .githooks/pre-commit.test.sh .githooks/pre-push .githooks/pre-push.test.sh .githooks/straggler-guard.sh .githooks/straggler-guard.test.sh WIRE-INTO-PROJECT.md help/landing.md help/policy.md skills/session-kickoff/SKILL.md tools/branch-reconcile/branch_reconcile.py tools/branch-reconcile/selftest.py tools/check-remote-literals.sh tools/check-remote-literals.test.sh tools/check-wiring.sh tools/check-wiring.test.sh tools/drift-audit/README.md tools/drift-audit/drift_report.py tools/gate-lint/coverage_join.py tools/govkit/govkit.py tools/govkit/upgrade_steps.py tools/lib/resolve-python.test.sh tools/lib/resolve-remote.sh tools/lib/resolve_remote.py tools/loop/claim.py tools/loop/claims.py tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/coverage_join.py tools/memory-tree/gov-claim.sh tools/memory-tree/migrate_backlog.py tools/memory-tree/routed_commits.py tools/memory-tree/row_grammar.py tools/playbook/render_playbook.py tools/policy/policy-shim.sh tools/policy/policy.py tools/push-main.sh tools/run-gates/post-merge.sh tools/run-gates/remote_verdict.py tools/run-gates/run-gates.sh tools/run-gates/run-held-wsl.sh tools/runlog/model.py tools/runlog/selftest.py tools/runtime/facts.py tools/runtime/points.toml tools/runtime/supervise.py tools/unattended/README.md tools/unattended/VERBS.template.md tools/unattended/unattended.sh memory/guides/SESSION-KICKOFF.md memory/guides/UNATTENDED-VERBS.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt

2026-12-28T12:04:16Z brief · item TOOL-aNamedLanding-1 · reason 1be2e61c2aa7 memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md

2026-12-28T12:06:53Z hold · item host-owner-action · reason until owner · reaped f3471474 · resume none(owner)

2026-12-28T20:11:13Z resume · item aNamedLanding · reason held · keepalive c3350f53 · manual
2026-12-28T20:16:20Z budget · frozen · 3 unit(s) · 10
2026-12-28T20:16:20Z draw · re-dispatch · TOOL-aNamedLanding-1 · 1/10 · 20261228T201620Z-f3b482

2026-12-28T20:16:20Z dispatch · item e74540c5 TOOL-aNamedLanding-1 · reason .githooks/pre-commit .githooks/pre-commit.test.sh .githooks/pre-push .githooks/pre-push.test.sh .githooks/straggler-guard.sh .githooks/straggler-guard.test.sh WIRE-INTO-PROJECT.md help/landing.md help/policy.md skills/session-kickoff/SKILL.md tools/branch-reconcile/branch_reconcile.py tools/branch-reconcile/selftest.py tools/check-remote-literals.sh tools/check-remote-literals.test.sh tools/check-wiring.sh tools/check-wiring.test.sh tools/drift-audit/README.md tools/drift-audit/drift_report.py tools/gate-lint/coverage_join.py tools/govkit/govkit.py tools/govkit/upgrade_steps.py tools/lib/resolve-python.test.sh tools/lib/resolve-remote.sh tools/lib/resolve_remote.py tools/loop/claim.py tools/loop/claims.py tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/coverage_join.py tools/memory-tree/gov-claim.sh tools/memory-tree/migrate_backlog.py tools/memory-tree/routed_commits.py tools/memory-tree/row_grammar.py tools/playbook/render_playbook.py tools/policy/policy-shim.sh tools/policy/policy.py tools/push-main.sh tools/run-gates/post-merge.sh tools/run-gates/remote_verdict.py tools/run-gates/run-gates.sh tools/run-gates/run-held-wsl.sh tools/runlog/model.py tools/runlog/selftest.py tools/runtime/facts.py tools/runtime/points.toml tools/runtime/supervise.py tools/unattended/README.md tools/unattended/VERBS.template.md tools/unattended/unattended.sh memory/guides/SESSION-KICKOFF.md memory/guides/UNATTENDED-VERBS.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt tools/improve/improve.py tools/improve/prove.py tools/improve/selftest.py tools/improve/README.md

2026-12-28T20:57:02Z brief · item TOOL-aNamedLanding-2 · reason 17931219213d memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-2-4-builder.md

2026-12-28T21:15:46Z brief · item TOOL-aNamedLanding-1 · reason 3c04915f4c8c memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-7-builder.md

2026-12-28T21:17:06Z dispatch · item a2ec2992 TOOL-aNamedLanding-2 · reason memory/guides/UNATTENDED-PROTOCOL.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt tools/template-size-limits.txt tools/unattended/PROTOCOL.template.md tools/unattended/check-pass-order.test.sh tools/unattended/check-unattended.sh tools/unattended/check-unattended.test.sh tools/unattended/lib-unattended.sh tools/unattended/unattended.sh tools/unattended/unattended.test.sh

2026-12-28T22:16:28Z dispatch · item d2078141 TOOL-aNamedLanding-3 · reason .githooks/pre-push .githooks/pre-push.test.sh .githooks/pre-push.runlog.test.sh tools/check-remote-literals.sh help/landing.md memory/project/shell-role.txt
2026-12-28T23:31:24Z draw · fix-pass · TOOL-aNamedLanding-1 · 2/10 · 20261228T233124Z-6d7f15

2026-12-28T23:31:24Z dispatch · item 2569c1d0 TOOL-aNamedLanding-1 · reason .githooks/pre-commit .githooks/pre-push .githooks/straggler-guard.sh .githooks/pre-push.test.sh .githooks/pre-push.runlog.test.sh tools/check-wiring.sh tools/lib/resolve-remote.sh tools/lib/resolve-python.test.sh tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/gov-claim.sh tools/policy/policy-shim.sh tools/push-main.sh tools/push-main.test.sh tools/run-gates/post-merge.sh tools/run-gates/run-gates.sh tools/run-gates/run-held-wsl.sh tools/unattended/lib-unattended.sh tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/hooks/annotations-read.js tools/hooks/annotations-read.test.sh help/annotations.md help/landing.md tools/loop/claim.py tools/loop/loop_parents.py tools/loop/loop_transition.py tools/runtime/unit_holder.py tools/runtime/bindings.py tools/runtime/selftest.py tools/govkit/selftest.py memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt

2026-12-28T23:34:40Z brief · item TOOL-aNamedLanding-1 · reason b911dd7e444a memory/builds/aNamedLanding/prompts/2026-12-29-prompt-TOOL-aNamedLanding-1-fix-1.md
2026-12-29T00:24:23Z draw · re-dispatch · TOOL-aNamedLanding-1 · 3/10 · 20261229T002423Z-49d2fa

2026-12-29T00:24:24Z dispatch · item fcd2a84b TOOL-aNamedLanding-1 · reason .githooks/pre-commit .githooks/pre-push .githooks/straggler-guard.sh .githooks/pre-push.test.sh .githooks/pre-push.runlog.test.sh tools/check-wiring.sh tools/lib/resolve-remote.sh tools/lib/resolve-python.test.sh tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/gov-claim.sh tools/policy/policy-shim.sh tools/push-main.sh tools/push-main.test.sh tools/run-gates/post-merge.sh tools/run-gates/run-gates.sh tools/run-gates/run-held-wsl.sh tools/unattended/lib-unattended.sh tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/hooks/annotations-read.js tools/hooks/annotations-read.test.sh help/annotations.md help/landing.md tools/loop/claim.py tools/loop/loop_parents.py tools/loop/loop_transition.py tools/runtime/unit_holder.py tools/runtime/bindings.py tools/runtime/selftest.py tools/govkit/selftest.py memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/guides/SESSION-KICKOFF.md
2026-12-29T00:27:40Z draw · fix-pass · TOOL-aNamedLanding-2 · 4/10 · 20261229T002740Z-85264a

2026-12-29T00:27:41Z dispatch · item 2274bab2 TOOL-aNamedLanding-2 · reason tools/unattended/lib-unattended.sh tools/unattended/unattended.sh tools/unattended/check-unattended.sh tools/unattended/unattended.test.sh tools/unattended/check-unattended.test.sh tools/unattended/check-pass-order.test.sh memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt

2026-12-29T00:27:44Z brief · item TOOL-aNamedLanding-2 · reason e2957ea81306 memory/builds/aNamedLanding/prompts/2026-12-29-prompt-TOOL-aNamedLanding-2-fix-1.md

2026-12-29T01:20:16Z rescope · item add TOOL-aNamedLanding-4 · reason the naming tool counts no PHP file whose class is final or readonly, or whose methods carry two modifiers; found while SDR adopted the lexicon kit, and two lines of one pattern close it

2026-12-29T01:42:11Z review · item aNamedLanding · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 1 · round-minors 8

2026-12-29T01:45:01Z dispatch · item 554caba9 TOOL-aNamedLanding-4 · reason tools/lexicon/lexicon.py tools/lexicon/selftest.py

2026-12-29T01:45:05Z brief · item TOOL-aNamedLanding-4 · reason 7cfe79bc58e1 memory/builds/aNamedLanding/prompts/2026-12-29-prompt-TOOL-aNamedLanding-4-brief.md
2026-12-29T02:09:18Z draw · fix-pass · TOOL-aNamedLanding-1 · 5/10 · 20261229T020918Z-78576f

2026-12-29T02:09:18Z dispatch · item 577a6a22 TOOL-aNamedLanding-1 · reason tools/runtime/session_node.py tools/runtime/act_binding.py tools/runtime/act-binding.js tools/runtime/selftest.py tools/push-main.sh tools/push-main.test.sh help/landing.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt

2026-12-29T02:09:23Z brief · item TOOL-aNamedLanding-1 · reason bf56c3c75053 memory/builds/aNamedLanding/prompts/2026-12-29-prompt-TOOL-aNamedLanding-1-fix-2.md
2026-12-29T02:25:01Z draw · review-round · aNamedLanding · 6/10 · 20261229T022501Z-d4701b

2026-12-29T02:25:01Z review · item aNamedLanding · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 0 · round-minors 2 · CONVERGED · highs 0 · minors 0

2026-12-29T03:45:29Z brief · item TOOL-aNamedLanding-3 · reason 94399be076e1 memory/builds/aNamedLanding/prompts/2026-12-29-prompt-TOOL-aNamedLanding-3-2-builder.md

2026-12-29T05:21:31Z decision · item whether this build may be pushed to coding-governance on GitHub · reason the owner approved the lease and the build card alone, and a push of the default branch and the lander's landing ticket publish more than that; the build is finished, reviewed twice and green on the bar at e885e774, and stands on local main · withheld permission

2026-12-29T05:22:36Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug aNamedLanding && bash tools/push-main.sh --land --slug aNamedLanding && bash tools/unattended/unattended.sh --settle aNamedLanding

2026-12-29T05:22:37Z hold · item owner-decision · reason until owner · reaped c3350f53 · resume none(owner)

2026-12-29T13:43:53Z resume · item aNamedLanding · reason held · keepalive c2ad12e7 · manual

2026-12-29T14:02:13Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug aNamedLanding && bash tools/push-main.sh --land --slug aNamedLanding && bash tools/unattended/unattended.sh --settle aNamedLanding

2026-12-29T14:02:13Z hold · item owner-decision · reason until owner · reaped c2ad12e7 · resume none(owner)

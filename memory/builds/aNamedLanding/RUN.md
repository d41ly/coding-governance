# aNamedLanding - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 07d13838ef16f7b0da06202fabe31e5e97cae933
phase: BUILDING
may: none
mode: slug
run-branch: refs/heads/branch/aNamedLanding
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-28T11:56:35Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 45248
session: 95d7775b-96d5-4219-a6f7-d8398fe0788d
keepalive: f3471474
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: f995d2c6ff7ac86718d895d33b4ef5f94141e27a
anchor-ref: refs/heads/main
base: 576b5d3dc83501f2db2b242eb85b4a8e6da369ea

## Parked

2026-12-28T12:04:13Z dispatch · item 07d13838 TOOL-aNamedLanding-1 · reason .githooks/pre-commit .githooks/pre-commit.test.sh .githooks/pre-push .githooks/pre-push.test.sh .githooks/straggler-guard.sh .githooks/straggler-guard.test.sh WIRE-INTO-PROJECT.md help/landing.md help/policy.md skills/session-kickoff/SKILL.md tools/branch-reconcile/branch_reconcile.py tools/branch-reconcile/selftest.py tools/check-remote-literals.sh tools/check-remote-literals.test.sh tools/check-wiring.sh tools/check-wiring.test.sh tools/drift-audit/README.md tools/drift-audit/drift_report.py tools/gate-lint/coverage_join.py tools/govkit/govkit.py tools/govkit/upgrade_steps.py tools/lib/resolve-python.test.sh tools/lib/resolve-remote.sh tools/lib/resolve_remote.py tools/loop/claim.py tools/loop/claims.py tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/coverage_join.py tools/memory-tree/gov-claim.sh tools/memory-tree/migrate_backlog.py tools/memory-tree/routed_commits.py tools/memory-tree/row_grammar.py tools/playbook/render_playbook.py tools/policy/policy-shim.sh tools/policy/policy.py tools/push-main.sh tools/run-gates/post-merge.sh tools/run-gates/remote_verdict.py tools/run-gates/run-gates.sh tools/run-gates/run-held-wsl.sh tools/runlog/model.py tools/runlog/selftest.py tools/runtime/facts.py tools/runtime/points.toml tools/runtime/supervise.py tools/unattended/README.md tools/unattended/VERBS.template.md tools/unattended/unattended.sh memory/guides/SESSION-KICKOFF.md memory/guides/UNATTENDED-VERBS.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt

2026-12-28T12:04:16Z brief · item TOOL-aNamedLanding-1 · reason 1be2e61c2aa7 memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md

# dShippedRelease - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: b7d96623d31a91500a90e9b5993243cf9cdc94c1
phase: VERIFYING
may: PLAY-dClosedLoop-3
mode: slug
run-branch: refs/heads/branch/angry-blackburn-eca782
anchor-kind: default-branch
cli-version: 2.1.358
lease-utc: 2026-12-26T10:35:22Z
pid-image: claude.exe
host: compeeto
pid: 36920
session: 4350e87b-48b5-4861-b9cb-297ad5440f0a
keepalive: b38d39ab
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f
anchor-ref: refs/heads/main
base: bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f

## Parked

2026-12-26T10:45:28Z dispatch · item d25b4c21 DEPL-dShippedRelease-10 · reason .governance/deploy.toml .memory-tree.conf WIRE-INTO-PROJECT.md help/README.md help/adopt.md help/kits.md help/roles.md help/step-gate.md help/upgrade-steps.md memory/guides/SESSION-KICKOFF.md memory/map/baseline.txt memory/map/features/branch-reconcile.md memory/map/features/govkit.md memory/map/features/lexicon.md memory/map/features/memory-recall.md memory/map/features/memory-tree-hygiene.md memory/map/features/playbook.md memory/map/features/process-monitor.md memory/map/features/roles.md memory/map/features/run-gates.md memory/map/features/runlog.md memory/map/features/unattended.md memory/map/generated/symbols.json memory/project/code-purpose-pending.txt memory/project/docs-undocumented.txt memory/project/positional-refs.txt memory/project/quoting-sites.txt memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/project/substitution-fed-loops.txt memory/project/testsuite-count-waivers.txt memory/project/unarmed-branches.txt memory/project/untouched-long-blocks.txt skills/session-kickoff/manifest-check.sh tools/branch-reconcile/README.md tools/branch-reconcile/kit.toml tools/check-agent-cap-restatement.sh tools/check-install-prefix.sh tools/check-kit-versions.sh tools/check-line-length.sh tools/check-microformats.sh tools/check-placeholders.sh tools/check-placeholders.test.sh tools/check-testsuite-counts.sh tools/check-wiring.sh tools/codebase-map/kit.toml tools/drift-audit/README.md tools/drift-audit/drift_report.py tools/drift-audit/kit.toml tools/gate-legs.json tools/gate-lint/kit.toml tools/gate-lint/sh_hygiene.py tools/govkit/adopters.toml tools/govkit/entries/check-agent-cap-restatement.kit.toml tools/govkit/entries/check-install-prefix.kit.toml tools/govkit/entries/check-kit-versions.kit.toml tools/govkit/entries/check-line-length.kit.toml tools/govkit/entries/check-microformats.kit.toml tools/govkit/entries/check-placeholders.kit.toml tools/govkit/entries/check-testsuite-counts.kit.toml tools/govkit/entries/check-wiring.kit.toml tools/govkit/entries/kickoff-manifest.kit.toml tools/govkit/entries/playbook.kit.toml tools/govkit/entries/push-main.kit.toml tools/govkit/entries/settings-merge.kit.toml tools/govkit/fixtures/release-0/arms.toml tools/govkit/fixtures/release-0/deploy.toml tools/govkit/govkit.py tools/govkit/matrix.py tools/govkit/refusal_join.py tools/govkit/registry.toml tools/govkit/selftest.py tools/govkit/step_gate.py tools/govkit/subject-pins.tsv tools/govkit/upgrade_steps.py tools/govkit/usage.toml tools/hooks/kit.toml tools/lexicon/README.md tools/lexicon/adopt-lexicon.sh tools/lexicon/kit.toml tools/lexicon/selftest.py tools/loop/kit.toml tools/loop/loop.toml tools/loop/loop_lib.py tools/memory-recall/kit.toml tools/memory-tree/README.md tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/check-verdict-epoch.test.sh tools/memory-tree/hygiene-parity.test.sh tools/memory-tree/import_walk.py tools/memory-tree/kit.toml tools/memory-tree/marker-words.toml tools/memory-tree/row_grammar.py tools/playbook/README.md tools/playbook/adopt-playbook.sh tools/playbook/check_layers.py tools/playbook/core-pending.txt tools/playbook/core.py tools/playbook/instructions.toml tools/playbook/kinds.toml tools/playbook/kit-schema.toml tools/playbook/kit.toml tools/playbook/kit_factory.py tools/playbook/overlay_rows.py tools/playbook/row_checks.py tools/policy/kit.toml tools/process-monitor/adopt-process-monitor.sh tools/process-monitor/kit.toml tools/push-main.sh tools/push-main.test.sh tools/pytest-parallel-guardrails/kit.toml tools/roles/README.md tools/roles/adopt-roles.test.sh tools/roles/kit.toml tools/run-gates/README.md tools/run-gates/adopt-run-gates.test.sh tools/run-gates/ceiling-evidence.txt tools/run-gates/kit.toml tools/run-gates/kit_wiring.py tools/run-gates/pass-leg-evidence.txt tools/run-gates/run-gates.sh tools/run-gates/selftest-budgets.txt tools/runlog/README.md tools/runlog/kit.toml tools/runtime/kit.toml tools/unattended/check-brief-recorded.sh tools/unattended/check-pass-order.sh tools/unattended/check-unattended.sh tools/unattended/kit.toml tools/unattended/unattended.sh tools/workflows/README.md tools/workflows/kit.toml

2026-12-26T10:45:49Z brief · item DEPL-dShippedRelease-10 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md
2026-12-26T13:27:02Z budget · frozen · 126 unit(s) · 256
2026-12-26T13:27:02Z draw · fix-pass · DEPL-dShippedRelease-10 · 1/256 · 20261226T132702Z-50e1ea

2026-12-26T13:27:02Z dispatch · item 724545df DEPL-dShippedRelease-10 · reason tools/govkit/check_runbook_parity.py tools/run-gates/selftest-budgets.txt tools/govkit/steps/unattended_dissolve.py help/upgrade-steps.md tools/runtime/README.md memory/map/generated/symbols.json memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-10-1-acceptance-ledger.md

2026-12-26T13:27:40Z brief · item DEPL-dShippedRelease-10 · reason 446c8b93c484 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-fix-brief.md

2026-12-26T13:43:20Z fix-pass · item DEPL-dShippedRelease-10 · reason reds 2
2026-12-26T13:43:54Z draw · fix-pass · DEPL-dShippedRelease-10 · 2/256 · 20261226T134354Z-994e46

2026-12-26T13:43:54Z dispatch · item 7f31c0c0 DEPL-dShippedRelease-10 · reason tools/govkit/upgrade_steps.py tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/steps/node_salt.py tools/govkit/step_gate.py help/upgrade-steps.md help/step-gate.md memory/map/generated/symbols.json memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-10-1-acceptance-ledger.md

2026-12-26T13:44:04Z brief · item DEPL-dShippedRelease-10 · reason f1c2d3268c60 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-fix-brief-2.md

2026-12-26T14:14:21Z fix-pass · item DEPL-dShippedRelease-10 · reason reds 0 · CONVERGED

2026-12-26T14:21:04Z dispatch · item 043ce4a5 DEPL-dShippedRelease-21 · reason tools/branch-reconcile/kit.toml tools/codebase-map/kit.toml tools/drift-audit/kit.toml tools/gate-lint/kit.toml tools/govkit/entries/check-agent-cap-restatement.kit.toml tools/govkit/entries/check-install-prefix.kit.toml tools/govkit/entries/check-line-length.kit.toml tools/govkit/entries/check-microformats.kit.toml tools/govkit/entries/check-placeholders.kit.toml tools/govkit/entries/check-testsuite-counts.kit.toml tools/govkit/entries/check-wiring.kit.toml tools/govkit/entries/kickoff-manifest.kit.toml tools/govkit/entries/playbook.kit.toml tools/govkit/entries/push-main.kit.toml tools/govkit/entries/settings-merge.kit.toml tools/hooks/kit.toml tools/lexicon/kit.toml tools/loop/kit.toml tools/memory-recall/kit.toml tools/memory-tree/kit.toml tools/playbook/kit.toml tools/policy/kit.toml tools/process-monitor/kit.toml tools/pytest-parallel-guardrails/kit.toml tools/roles/kit.toml tools/run-gates/kit.toml tools/runlog/kit.toml tools/runtime/kit.toml tools/unattended/kit.toml tools/workflows/kit.toml tools/lib/kit.toml tools/govkit/kit.toml tools/lib/inline_blocks.py tools/playbook/kit-schema.toml tools/playbook/kit_factory.py tools/govkit/registry.toml tools/govkit/govkit.py tools/govkit/selftest.py tools/playbook/namespaces.toml tools/playbook/tag_index.py tools/memory-tree/record_kinds.py tools/run-gates/regen.py tools/run-gates/run-gates.sh tools/check-kit-placeholders.py tools/check-kit-placeholders.test.sh tools/check-hook-destinations.sh tools/check-hook-destinations.test.sh tools/playbook/render_playbook.py tools/playbook/adopt-playbook.sh tools/unattended/lib-unattended.sh tools/playbook/check_layers.py tools/playbook/layers.toml tools/lib/resolve-python.test.sh tools/lib/region.py tools/lib/resolve-python.sh tools/run-gates/README.md help/kits.md memory/map/generated/symbols.json

2026-12-26T14:21:24Z dispatch · item 043ce4a5 DEPL-dShippedRelease-66 · reason tools/check-spec-tokens.py memory/project/ended-legs.txt .memory-tree.conf tools/check-spec-tokens.test.sh memory/map/features/spec-tokens.md

2026-12-26T14:21:32Z brief · item DEPL-dShippedRelease-21 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T14:21:33Z brief · item DEPL-dShippedRelease-66 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T14:38:34Z brief · item DEPL-dShippedRelease-100 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md
2026-12-26T15:18:26Z draw · fix-pass · DEPL-dShippedRelease-21 · 3/256 · 20261226T151826Z-edd38e

2026-12-26T15:18:26Z dispatch · item 0512ef10 DEPL-dShippedRelease-21 · reason help/kits.md help/README.md tools/lib/resolve-python.test.sh memory/map/generated/symbols.json

2026-12-26T15:18:27Z brief · item DEPL-dShippedRelease-21 · reason d81980a52a3a memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-21-fix-brief.md

2026-12-26T15:23:55Z fix-pass · item DEPL-dShippedRelease-21 · reason reds 0 · CONVERGED

2026-12-26T15:31:03Z dispatch · item cba44f13 DEPL-dShippedRelease-100 · reason tools/check-spec-tokens.py memory/project/ended-legs.txt tools/check-spec-tokens.test.sh memory/map/features/spec-tokens.md

2026-12-26T15:37:59Z dispatch · item 7e9a18fd DEPL-dShippedRelease-65 · reason tools/govkit/govkit.py tools/govkit/selftest.py

2026-12-26T15:38:33Z dispatch · item 7e9a18fd DEPL-dShippedRelease-23 · reason tools/roles/agents/gov-deployer.agent.md tools/roles/workflows.toml tools/roles/roles_lib.py tools/roles/handoff.py tools/roles/README.md tools/loop/loop.toml tools/loop/loop_items.py tools/playbook/layers.toml tools/playbook/check_layers.py help/roles.md .claude/agents/gov-deployer.md .claude/roles.json

2026-12-26T15:38:42Z brief · item DEPL-dShippedRelease-65 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T15:38:43Z brief · item DEPL-dShippedRelease-23 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T15:59:52Z dispatch · item b20bceaf DEPL-dShippedRelease-31 · reason tools/govkit/adopters.toml tools/govkit/govkit.py tools/govkit/selftest.py tools/memory-tree/record-kinds.toml tools/codebase-map/README.md tools/codebase-map/map_lib.py tools/codebase-map/test_codebase_map.py tools/codebase-map/test_codebase_map.template.py WIRE-INTO-PROJECT.md help/kits.md tools/unattended/check-unattended.sh tools/unattended/check-unattended.test.sh tools/unattended/cross-component.test.sh tools/unattended/.unattended.conf.example tools/unattended/PROTOCOL.template.md .unattended.conf memory/guides/UNATTENDED-PROTOCOL.md tools/drift-audit/drift_report.py tools/drift-audit/selftest.py tools/drift-audit/README.md tools/process-monitor/README.md tools/process-monitor/procmon-hook.js

2026-12-26T15:59:54Z brief · item DEPL-dShippedRelease-31 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md
2026-12-26T16:34:45Z draw · fix-pass · DEPL-dShippedRelease-23 · 4/256 · 20261226T163445Z-8f6c11

2026-12-26T16:34:45Z dispatch · item 312d02c5 DEPL-dShippedRelease-23 · reason tools/run-gates/selftest-budgets.txt tools/policy/guarded-paths.txt

2026-12-26T16:34:47Z brief · item DEPL-dShippedRelease-23 · reason ab80194a34f7 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-23-fix-brief.md

2026-12-26T16:40:22Z fix-pass · item DEPL-dShippedRelease-23 · reason reds 0 · CONVERGED

2026-12-26T16:41:13Z dispatch · item 20f83483 DEPL-dShippedRelease-11 · reason tools/loop/deploy_items.py tools/loop/loop.toml tools/runtime/waits.py tools/runtime/waits_fixture.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md help/loop.md

2026-12-26T16:41:15Z brief · item DEPL-dShippedRelease-11 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T17:09:32Z dispatch · item d98134e7 DEPL-dShippedRelease-49 · reason tools/loop/deploy_items.py help/loop.md

2026-12-26T17:09:34Z brief · item DEPL-dShippedRelease-49 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T17:25:16Z dispatch · item b95c33af DEPL-dShippedRelease-50 · reason tools/loop/deploy_items.py help/loop.md

2026-12-26T17:25:19Z brief · item DEPL-dShippedRelease-50 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T17:40:11Z dispatch · item 53eb28e6 DEPL-dShippedRelease-12 · reason help/landing.md help/loop.md help/reference/policy.md memory/project/docs-undocumented.txt tools/loop/deploy_items.py tools/loop/loop.toml tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt tools/push-main.sh tools/push-main.test.sh tools/runtime/owner_items.py tools/runtime/waits.py

2026-12-26T17:40:14Z brief · item DEPL-dShippedRelease-12 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T18:18:59Z dispatch · item 439e0551 DEPL-dShippedRelease-1 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/govkit/registry.toml tools/gate-legs.json tools/memory-tree/record-kinds.toml tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md help/deploy.md help/README.md

2026-12-26T18:19:01Z brief · item DEPL-dShippedRelease-1 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T18:27:00Z brief · item DEPL-dShippedRelease-12 · reason 159abbf9eb45 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-12-fix-brief.md

2026-12-26T18:28:01Z rescope · item defer DEPL-dShippedRelease-1 · reason frees tools/loop/deploy_items.py for DEPL-dShippedRelease-12's fix pass; not started, and dispatched again as soon as that fix is in
2026-12-26T18:28:24Z draw · fix-pass · DEPL-dShippedRelease-12 · 5/256 · 20261226T182824Z-a50175

2026-12-26T18:28:24Z dispatch · item e8f96b5b DEPL-dShippedRelease-12 · reason tools/loop/deploy_items.py

2026-12-26T18:37:15Z fix-pass · item DEPL-dShippedRelease-12 · reason reds 0 · CONVERGED
2026-12-26T18:38:07Z draw · re-dispatch · DEPL-dShippedRelease-1 · 6/256 · 20261226T183807Z-44d802

2026-12-26T18:38:07Z dispatch · item 57084b08 DEPL-dShippedRelease-1 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/govkit/registry.toml tools/gate-legs.json tools/memory-tree/record-kinds.toml tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md help/deploy.md help/README.md

2026-12-26T19:08:48Z dispatch · item c6373c70 DEPL-dShippedRelease-70 · reason tools/loop/deploy_items.py help/loop.md

2026-12-26T19:08:49Z brief · item DEPL-dShippedRelease-70 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T19:27:41Z dispatch · item 8a88d0b4 DEPL-dShippedRelease-72 · reason tools/push-main.sh tools/push-main.test.sh tools/loop/deploy_items.py

2026-12-26T19:27:43Z brief · item DEPL-dShippedRelease-72 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md
2026-12-26T19:52:42Z draw · fix-pass · DEPL-dShippedRelease-72 · 7/256 · 20261226T195242Z-f15e4d

2026-12-26T19:52:42Z dispatch · item f6e2a56f DEPL-dShippedRelease-72 · reason tools/push-main.sh tools/push-main.test.sh tools/loop/deploy_items.py

2026-12-26T19:52:43Z brief · item DEPL-dShippedRelease-72 · reason ef657cc80300 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-72-fix-brief.md

2026-12-26T20:11:29Z fix-pass · item DEPL-dShippedRelease-72 · reason reds 0 · CONVERGED

2026-12-26T20:11:54Z dispatch · item e6c663b2 DEPL-dShippedRelease-71 · reason tools/loop/deploy_items.py tools/runtime/waits.py

2026-12-26T20:11:56Z brief · item DEPL-dShippedRelease-71 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T20:34:47Z dispatch · item 3b58c8a8 DEPL-dShippedRelease-81 · reason tools/loop/deploy_items.py help/loop.md

2026-12-26T20:34:49Z brief · item DEPL-dShippedRelease-81 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T20:59:36Z dispatch · item 2cb9bbec DEPL-dShippedRelease-82 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md

2026-12-26T20:59:39Z brief · item DEPL-dShippedRelease-82 · reason ae9c4be8bd47 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md

2026-12-26T21:22:01Z dispatch · item ea480ad8 DEPL-dShippedRelease-93 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/push-main.sh tools/push-main.test.sh tools/run-gates/selftest-budgets.txt tools/govkit/registry.toml tools/gate-legs.json

2026-12-26T21:22:03Z brief · item DEPL-dShippedRelease-93 · reason 8e5b5c068df9 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-93-build-brief.md

2026-12-26T21:54:17Z dispatch · item dd8ed7dd DEPL-dShippedRelease-103 · reason tools/loop/deploy_items.py

2026-12-26T21:54:19Z brief · item DEPL-dShippedRelease-103 · reason ef54f0a39cc4 memory/builds/dShippedRelease/prompts/2026-12-26-prompt-DEPL-dShippedRelease-103-build-brief.md

2026-12-26T22:11:53Z dispatch · item 603f4aa0 DEPL-dShippedRelease-2 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/loop.toml tools/unattended/unattended.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md help/deploy.md tools/govkit/registry.toml tools/gate-legs.json

2026-12-26T22:11:56Z brief · item DEPL-dShippedRelease-2 · reason 7280970ecb7c memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-2-build-brief.md

2026-12-26T23:20:11Z dispatch · item 1d417e70 DEPL-dShippedRelease-13 · reason tools/run-gates/post-merge.sh tools/push-main.sh tools/push-main.test.sh tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/loop.toml tools/runtime/owner_items.py tools/runtime/intake.py help/runtime.md tools/unattended/unattended.sh tools/run-gates/README.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md help/deploy.md tools/govkit/registry.toml tools/gate-legs.json

2026-12-26T23:20:13Z brief · item DEPL-dShippedRelease-13 · reason 78ff174caaa0 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-build-brief.md
2026-12-27T00:39:16Z draw · fix-pass · DEPL-dShippedRelease-13 · 8/256 · 20261227T003916Z-266cb2

2026-12-27T00:39:16Z dispatch · item 68a25007 DEPL-dShippedRelease-13 · reason .lexicon.conf tools/push-main.test.sh tools/govkit/usage.toml help/deploy.md tools/run-gates/selftest-budgets.txt

2026-12-27T00:39:18Z brief · item DEPL-dShippedRelease-13 · reason 953db8e380e7 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-fix-brief.md

2026-12-27T01:34:14Z fix-pass · item DEPL-dShippedRelease-13 · reason reds 0 · CONVERGED

2026-12-27T01:35:00Z dispatch · item 29506b0b DEPL-dShippedRelease-53 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/unattended/unattended.sh

2026-12-27T01:35:02Z brief · item DEPL-dShippedRelease-53 · reason a8d3963c522f memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-53-build-brief.md

2026-12-27T02:09:46Z dispatch · item 8c50afb9 DEPL-dShippedRelease-4 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/loop.toml tools/loop/loop_table.py tools/loop/loop_transition.py tools/loop/README.md tools/loop/kit.toml tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/memory-tree/gov_record.py tools/memory-tree/door_fixture.py tools/memory-tree/record-kinds.toml tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/runtime/waits.py tools/runtime/waits_fixture.py tools/runtime/points.toml tools/runtime/supervise.py tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/STOPS.template.md memory/guides/UNATTENDED-STOPS.md help/deploy.md help/runtime.md tools/govkit/usage.toml tools/govkit/registry.toml tools/gate-legs.json

2026-12-27T02:09:48Z brief · item DEPL-dShippedRelease-4 · reason 4f48183abcb9 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-4-build-brief.md

2026-12-27T04:15:23Z dispatch · item bca1c97d DEPL-dShippedRelease-56 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md tools/govkit/registry.toml tools/gate-legs.json

2026-12-27T04:15:26Z brief · item DEPL-dShippedRelease-56 · reason b27ecd2375d8 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-56-build-brief.md
2026-12-27T06:18:04Z draw · fix-pass · DEPL-dShippedRelease-56 · 9/256 · 20261227T061804Z-7d111f

2026-12-27T06:18:04Z dispatch · item cf37f3ec DEPL-dShippedRelease-56 · reason tools/lib/gov-ref.sh tools/memory-tree/gov-claim.sh tools/run-gates/post-merge.sh tools/runtime/bindings.sh tools/unattended/unattended.sh tools/push-main.sh skills/session-kickoff/manifest-check.sh tools/lib/resolve-python.test.sh tools/memory-tree/door_fixture.py tools/loop/deploy_fixture.py tools/unattended/unattended.test.sh

2026-12-27T06:18:05Z brief · item DEPL-dShippedRelease-56 · reason 09e3cf539aa2 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-56-fix-brief.md

2026-12-27T06:42:50Z fix-pass · item DEPL-dShippedRelease-56 · reason reds 1
2026-12-27T06:43:23Z draw · fix-pass · DEPL-dShippedRelease-56 · 10/256 · 20261227T064323Z-49ad26

2026-12-27T06:43:23Z dispatch · item 8c412ffc DEPL-dShippedRelease-56 · reason tools/lib/resolve-python.test.sh

2026-12-27T06:43:25Z brief · item DEPL-dShippedRelease-56 · reason 982bfc9d3156 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-56-fix-brief-2.md

2026-12-27T07:08:27Z fix-pass · item DEPL-dShippedRelease-56 · reason reds 0 · CONVERGED

2026-12-27T07:08:56Z dispatch · item 0650b833 DEPL-dShippedRelease-58 · reason tools/unattended/unattended.sh tools/runtime/points.toml tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md

2026-12-27T07:08:57Z brief · item DEPL-dShippedRelease-58 · reason fdcc6607e35c memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-58-build-brief.md

2026-12-27T07:57:27Z dispatch · item 00161393 DEPL-dShippedRelease-59 · reason tools/loop/deploy_items.py tools/unattended/unattended.sh tools/loop/deploy_fixture.py

2026-12-27T07:57:29Z brief · item DEPL-dShippedRelease-59 · reason cb2b1e17d127 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-59-build-brief.md

2026-12-27T08:55:39Z dispatch · item 76eaa831 DEPL-dShippedRelease-68 · reason tools/push-main.sh tools/push-main.test.sh tools/unattended/unattended.sh tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md

2026-12-27T08:55:41Z brief · item DEPL-dShippedRelease-68 · reason 7a6ed8a4e26f memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-68-build-brief.md
2026-12-27T10:22:37Z draw · fix-pass · DEPL-dShippedRelease-68 · 11/256 · 20261227T102237Z-86cfc5

2026-12-27T10:22:37Z dispatch · item 51eb74e6 DEPL-dShippedRelease-68 · reason tools/unattended/unattended.sh tools/loop/deploy_fixture.py

2026-12-27T10:22:42Z brief · item DEPL-dShippedRelease-68 · reason 82c7a4ebb28c memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-68-fix-brief.md

2026-12-27T11:05:50Z fix-pass · item DEPL-dShippedRelease-68 · reason reds 0 · CONVERGED

2026-12-27T11:07:14Z dispatch · item 7dbcdf4f DEPL-dShippedRelease-69 · reason tools/unattended/unattended.sh tools/unattended/STOPS.template.md memory/guides/UNATTENDED-STOPS.md tools/loop/deploy_items.py tools/loop/budget.py tools/loop/placement.py tools/loop/deploy_fixture.py

2026-12-27T11:07:16Z brief · item DEPL-dShippedRelease-69 · reason 3c1da1634a32 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-69-build-brief.md

2026-12-27T13:58:54Z dispatch · item 68a226e2 DEPL-dShippedRelease-14 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/workflows/review_pin.py tools/workflows/README.md tools/unattended/unattended.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md help/deploy.md

2026-12-27T13:59:01Z brief · item DEPL-dShippedRelease-14 · reason b7c5cd189edf memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-14-build-brief.md
2026-12-27T15:20:07Z draw · fix-pass · DEPL-dShippedRelease-14 · 12/256 · 20261227T152007Z-e6f41e

2026-12-27T15:20:07Z dispatch · item 8db7d0ab DEPL-dShippedRelease-14 · reason tools/unattended/unattended.sh tools/loop/README.md

2026-12-27T15:20:09Z brief · item DEPL-dShippedRelease-14 · reason f19e28674e6c memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-14-fix-brief.md

2026-12-27T15:43:20Z fix-pass · item DEPL-dShippedRelease-14 · reason reds 0 · CONVERGED

2026-12-27T15:44:02Z dispatch · item 7fcfc5c8 DEPL-dShippedRelease-92 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py

2026-12-27T15:44:03Z brief · item DEPL-dShippedRelease-92 · reason 12dae024100c memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-92-build-brief.md

2026-12-27T16:11:37Z dispatch · item eaeb5a2e DEPL-dShippedRelease-51 · reason tools/workflows/review_pin.py tools/loop/deploy_fixture.py tools/workflows/README.md

2026-12-27T16:11:42Z brief · item DEPL-dShippedRelease-51 · reason 3d5d5063f825 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-51-build-brief.md

2026-12-27T16:14:18Z dispatch · item 5e478071 DEPL-dShippedRelease-15 · reason tools/integrations/kit.toml tools/integrations/adapters.py tools/integrations/release.py tools/integrations/release_fixture.py tools/integrations/README.md tools/govkit/registry.toml tools/runtime/points.toml tools/runtime/owner_items.py tools/loop/loop.toml tools/loop/loop_lib.py tools/loop/deploy_items.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md memory/project/docs-undocumented.txt tools/policy/presets.toml memory/project/unnamed-keys.txt tools/memory-tree/record-kinds.toml tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/gate-legs.json help/release.md help/README.md

2026-12-27T16:14:21Z brief · item DEPL-dShippedRelease-15 · reason c9fe3fa582e0 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-15-build-brief.md

2026-12-27T18:25:32Z dispatch · item 67ada4db DEPL-dShippedRelease-94 · reason tools/loop/deploy_items.py tools/push-main.sh tools/push-main.test.sh tools/loop/deploy_fixture.py help/landing.md help/deploy.md

2026-12-27T18:25:34Z brief · item DEPL-dShippedRelease-94 · reason 4fd918be5a93 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-94-build-brief.md

2026-12-27T19:33:22Z dispatch · item fbaf9884 DEPL-dShippedRelease-60 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py help/deploy.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/loop/README.md

2026-12-27T19:33:24Z brief · item DEPL-dShippedRelease-60 · reason b884b7286662 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-60-build-brief.md

2026-12-27T20:00:18Z dispatch · item d11fe2c3 DEPL-dShippedRelease-73 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py

2026-12-27T20:00:19Z brief · item DEPL-dShippedRelease-73 · reason 04be093ea0dc memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-73-build-brief.md

2026-12-27T20:58:25Z dispatch · item fc07c210 DEPL-dShippedRelease-52 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/workflows/review_pin.py tools/workflows/README.md

2026-12-27T20:58:27Z brief · item DEPL-dShippedRelease-52 · reason 72f96660678e memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-52-build-brief.md

2026-12-27T21:41:47Z dispatch · item 9df82ebd DEPL-dShippedRelease-95 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/unattended/unattended.sh tools/memory-tree/record-kinds.toml tools/unattended/SKILL.template.md tools/loop/breakpoints.py tools/loop/composition.py tools/loop/README.md

2026-12-27T21:41:49Z brief · item DEPL-dShippedRelease-95 · reason c9fc1250dfb1 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-95-build-brief.md

2026-12-27T21:44:49Z dispatch · item 840a7f60 DEPL-dShippedRelease-55 · reason tools/integrations/release.py tools/integrations/release_fixture.py

2026-12-27T21:44:51Z brief · item DEPL-dShippedRelease-55 · reason f04202fe0925 memory/builds/dShippedRelease/prompts/2026-12-27-prompt-DEPL-dShippedRelease-55-build-brief.md

2026-12-27T22:19:29Z dispatch · item 91cfc923 DEPL-dShippedRelease-6 · reason tools/integrations/engines/compose_systemd.py tools/integrations/engines/compose-systemd-host.sh tools/integrations/adapters.py tools/integrations/release.py tools/integrations/kit.toml tools/runtime/points.toml tools/policy/catalogue.toml memory/project/unnamed-keys.txt tools/policy/presets.toml help/reference/policy.md tools/gate-legs.json help/release.md

2026-12-27T22:19:31Z brief · item DEPL-dShippedRelease-6 · reason bd6eadfca276 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-6-build-brief.md

2026-12-27T23:05:35Z dispatch · item 738ecd30 DEPL-dShippedRelease-123 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/unattended/unattended.sh tools/memory-tree/record-kinds.toml tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md help/loop.md help/deploy.md tools/loop/README.md tools/unattended/unattended.test.sh

2026-12-27T23:05:36Z brief · item DEPL-dShippedRelease-123 · reason 17b663228afd memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-123-build-brief.md

2026-12-27T23:45:43Z dispatch · item 10b685b7 DEPL-dShippedRelease-79 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py help/deploy.md tools/loop/README.md

2026-12-27T23:45:45Z brief · item DEPL-dShippedRelease-79 · reason 5c681ab250b9 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-79-build-brief.md

2026-12-28T00:08:23Z dispatch · item 74414eef DEPL-dShippedRelease-80 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py help/deploy.md tools/loop/README.md

2026-12-28T00:08:25Z brief · item DEPL-dShippedRelease-80 · reason bde93a1858f3 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-80-build-brief.md

2026-12-28T00:47:02Z dispatch · item 66312893 DEPL-dShippedRelease-83 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py help/deploy.md tools/loop/README.md

2026-12-28T00:47:04Z brief · item DEPL-dShippedRelease-83 · reason fb36b93e2afb memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-83-build-brief.md

2026-12-28T01:19:50Z dispatch · item f8639e04 DEPL-dShippedRelease-84 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py help/deploy.md tools/loop/README.md

2026-12-28T01:19:52Z brief · item DEPL-dShippedRelease-84 · reason f83cce1d7241 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-84-build-brief.md
2026-12-28T01:50:06Z draw · fix-pass · DEPL-dShippedRelease-84 · 13/256 · 20261228T015006Z-1d781e

2026-12-28T01:50:06Z dispatch · item a4c81b74 DEPL-dShippedRelease-84 · reason tools/loop/deploy_fixture.py

2026-12-28T01:50:09Z brief · item DEPL-dShippedRelease-84 · reason f400169e8987 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-84-fix-brief.md

2026-12-28T02:06:37Z fix-pass · item DEPL-dShippedRelease-84 · reason reds 0 · CONVERGED

2026-12-28T02:07:03Z dispatch · item d415724b DEPL-dShippedRelease-85 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py help/deploy.md tools/loop/README.md

2026-12-28T02:07:05Z brief · item DEPL-dShippedRelease-85 · reason c994e48aa87a memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-85-build-brief.md

2026-12-28T02:30:50Z dispatch · item eeb6b3f8 DEPL-dShippedRelease-90 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py help/deploy.md tools/loop/README.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md

2026-12-28T02:30:52Z brief · item DEPL-dShippedRelease-90 · reason 0cd0b805f99a memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-90-build-brief.md

2026-12-28T02:32:58Z dispatch · item cc8d7de4 DEPL-dShippedRelease-77 · reason tools/integrations/engines/compose_systemd.py tools/integrations/engines/compose-systemd-host.sh tools/integrations/kit.toml tools/integrations/README.md tools/policy/catalogue.toml tools/policy/presets.toml memory/project/unnamed-keys.txt help/reference/policy.md help/release.md tools/run-gates/selftest-budgets.txt

2026-12-28T02:33:00Z brief · item DEPL-dShippedRelease-77 · reason bfe8152f0e63 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-build-brief.md

2026-12-28T03:15:38Z dispatch · item 4d758cad DEPL-dShippedRelease-108 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py help/deploy.md tools/loop/README.md

2026-12-28T03:15:39Z brief · item DEPL-dShippedRelease-108 · reason d5109ae30af8 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-108-build-brief.md

2026-12-28T03:29:46Z dispatch · item a32e2252 DEPL-dShippedRelease-86 · reason tools/integrations/release.py tools/integrations/release_fixture.py help/release.md tools/integrations/README.md

2026-12-28T03:29:48Z brief · item DEPL-dShippedRelease-86 · reason f025e402191c memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-86-build-brief.md

2026-12-28T04:01:01Z dispatch · item eac1bbeb DEPL-dShippedRelease-116 · reason tools/workflows/replay_scorer.py tools/workflows/review_replay.py tools/workflows/README.md tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/kit.toml tools/loop/README.md help/deploy.md

2026-12-28T04:01:03Z brief · item DEPL-dShippedRelease-116 · reason 92fac68f25e1 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-116-build-brief.md

2026-12-28T04:11:21Z dispatch · item 7ab1cd4d DEPL-dShippedRelease-91 · reason tools/integrations/release.py tools/integrations/release_fixture.py help/release.md tools/integrations/README.md

2026-12-28T04:11:23Z brief · item DEPL-dShippedRelease-91 · reason d8aaebef7beb memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-91-build-brief.md

2026-12-28T04:42:19Z dispatch · item 9165b6ee DEPL-dShippedRelease-109 · reason tools/workflows/replay_scorer.py tools/workflows/review_replay.py tools/workflows/README.md tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T04:42:20Z brief · item DEPL-dShippedRelease-109 · reason 2fc02b667420 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-109-build-brief.md

2026-12-28T05:19:53Z dispatch · item be810702 DEPL-dShippedRelease-110 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T05:19:55Z brief · item DEPL-dShippedRelease-110 · reason 75dd93882e58 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-110-build-brief.md

2026-12-28T05:50:22Z dispatch · item 60e941c6 DEPL-dShippedRelease-111 · reason tools/loop/deploy_fixture.py

2026-12-28T05:50:24Z brief · item DEPL-dShippedRelease-111 · reason 73d1d34b7b8b memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-111-build-brief.md

2026-12-28T06:20:25Z dispatch · item 595535d6 DEPL-dShippedRelease-112 · reason tools/workflows/replay_scorer.py tools/workflows/review_replay.py tools/workflows/README.md tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T06:20:28Z brief · item DEPL-dShippedRelease-112 · reason d662f809b035 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-112-build-brief.md

2026-12-28T06:42:36Z dispatch · item ba4148c2 DEPL-dShippedRelease-113 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/workflows/unattended-build.js tools/workflows/unattended-build.template.js

2026-12-28T06:42:38Z brief · item DEPL-dShippedRelease-113 · reason 783b4cd5846b memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-113-build-brief.md

2026-12-28T07:17:10Z dispatch · item a8130581 DEPL-dShippedRelease-114 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md

2026-12-28T07:17:11Z brief · item DEPL-dShippedRelease-114 · reason daaddbf923b7 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-114-build-brief.md

2026-12-28T08:01:51Z dispatch · item e6cc7efc DEPL-dShippedRelease-117 · reason tools/workflows/replay_scorer.py tools/workflows/review_replay.py tools/workflows/README.md tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T08:01:53Z brief · item DEPL-dShippedRelease-117 · reason d2ac86eae4cf memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-117-build-brief.md

2026-12-28T09:44:33Z dispatch · item b7692398 DEPL-dShippedRelease-115 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T09:44:34Z brief · item DEPL-dShippedRelease-115 · reason 321fc0796fef memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-115-build-brief.md

2026-12-28T10:20:46Z dispatch · item bc0ca282 DEPL-dShippedRelease-118 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T10:20:48Z brief · item DEPL-dShippedRelease-118 · reason d5eaaed143a2 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-118-build-brief.md

2026-12-28T10:47:45Z dispatch · item fb7c9f4f DEPL-dShippedRelease-129 · reason tools/loop/deploy_fixture.py

2026-12-28T10:47:46Z brief · item DEPL-dShippedRelease-129 · reason 21fe2eb2845f memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-129-build-brief.md

2026-12-28T11:15:36Z dispatch · item e4a869f4 DEPL-dShippedRelease-27 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/README.md tools/push-main.sh tools/push-main.test.sh .githooks/prepare-commit-msg tools/playbook/namespaces.toml tools/playbook/edges.toml tools/memory-tree/record_causes.py tools/runtime/harnesses/codex.toml tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/codex_targets.py tools/govkit/usage.toml tools/govkit/README.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md memory/project/docs-undocumented.txt help/deploy.md

2026-12-28T11:15:38Z brief · item DEPL-dShippedRelease-27 · reason 0b159a308b68 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-27-build-brief.md

2026-12-28T12:14:37Z dispatch · item d80bbf0c DEPL-dShippedRelease-105 · reason tools/integrations/engines/compose_systemd.py tools/integrations/engines/compose-systemd-host.sh tools/integrations/release.py tools/integrations/release_fixture.py tools/integrations/README.md help/release.md

2026-12-28T12:14:39Z brief · item DEPL-dShippedRelease-105 · reason f83a6f92709f memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-105-build-brief.md
2026-12-28T12:42:57Z draw · fix-pass · DEPL-dShippedRelease-27 · 14/256 · 20261228T124257Z-257858

2026-12-28T12:42:58Z dispatch · item 49f81a8f DEPL-dShippedRelease-27 · reason .githooks/prepare-commit-msg tools/push-main.sh tools/push-main.test.sh

2026-12-28T12:42:59Z brief · item DEPL-dShippedRelease-27 · reason 6dc88f06b2cb memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-27-fix-brief.md

2026-12-28T13:03:43Z dispatch · item 969941de DEPL-dShippedRelease-130 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T13:03:45Z brief · item DEPL-dShippedRelease-130 · reason 05c467319885 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-130-build-brief.md

2026-12-28T13:31:47Z dispatch · item be017a1c DEPL-dShippedRelease-124 · reason tools/integrations/release.py tools/integrations/release_fixture.py tools/integrations/README.md help/release.md

2026-12-28T13:31:50Z brief · item DEPL-dShippedRelease-124 · reason 3da4b3696b00 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-124-build-brief.md
2026-12-28T13:52:40Z draw · fix-pass · DEPL-dShippedRelease-27 · 15/256 · 20261228T135240Z-f3b4b0

2026-12-28T13:52:40Z dispatch · item e0d91ec2 DEPL-dShippedRelease-27 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/govkit/govkit.py tools/govkit/selftest.py

2026-12-28T13:52:41Z brief · item DEPL-dShippedRelease-27 · reason 0287644a9b48 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-27-fix-brief-2.md

2026-12-28T14:25:57Z dispatch · item 5adfd5d8 DEPL-dShippedRelease-133 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md

2026-12-28T14:25:59Z brief · item DEPL-dShippedRelease-133 · reason c4a03bf66584 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-133-build-brief.md

2026-12-28T14:27:52Z dispatch · item fba0c806 DEPL-dShippedRelease-132 · reason tools/workflows/replay_scorer.py tools/workflows/review_replay.py tools/workflows/README.md

2026-12-28T14:27:54Z brief · item DEPL-dShippedRelease-132 · reason 004875753880 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-132-build-brief.md

2026-12-28T15:10:55Z dispatch · item ef7248f9 DEPL-dShippedRelease-135 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T15:10:56Z brief · item DEPL-dShippedRelease-135 · reason 016647a96084 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-135-build-brief.md

2026-12-28T15:50:03Z dispatch · item 0046b475 DEPL-dShippedRelease-136 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T15:50:04Z brief · item DEPL-dShippedRelease-136 · reason 8b35d923ae72 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-136-build-brief.md

2026-12-28T16:28:39Z dispatch · item 35147b3f DEPL-dShippedRelease-137 · reason tools/workflows/replay_scorer.py tools/workflows/review_replay.py tools/workflows/README.md tools/loop/deploy_fixture.py

2026-12-28T16:28:41Z brief · item DEPL-dShippedRelease-137 · reason 55a1d59e1c33 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-137-build-brief.md

2026-12-28T17:00:17Z dispatch · item 6f5e562b DEPL-dShippedRelease-5 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md tools/runtime/waits.py tools/runtime/waits_fixture.py tools/runtime/owner_items.py tools/runtime/points.toml tools/runtime/README.md tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md memory/project/docs-undocumented.txt help/deploy.md help/runtime.md

2026-12-28T17:00:18Z brief · item DEPL-dShippedRelease-5 · reason 83145ebc3d13 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-5-build-brief.md

2026-12-28T18:23:56Z dispatch · item 8c374e6f DEPL-dShippedRelease-142 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T18:23:57Z brief · item DEPL-dShippedRelease-142 · reason dbb06ac2c146 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-142-build-brief.md

2026-12-28T18:25:22Z dispatch · item 22118bf1 DEPL-dShippedRelease-134 · reason tools/integrations/release.py tools/integrations/release_fixture.py tools/integrations/README.md help/release.md

2026-12-28T18:25:24Z brief · item DEPL-dShippedRelease-134 · reason 08c53e391337 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-134-build-brief.md

2026-12-28T19:01:17Z dispatch · item f4c76503 DEPL-dShippedRelease-143 · reason tools/workflows/replay_scorer.py tools/workflows/review_replay.py tools/workflows/README.md tools/loop/deploy_fixture.py tools/loop/README.md help/deploy.md

2026-12-28T19:01:19Z brief · item DEPL-dShippedRelease-143 · reason 3ac828d72ee3 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-143-build-brief.md

2026-12-28T19:47:47Z dispatch · item a3192bb4 DEPL-dShippedRelease-30 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/budget.py tools/loop/placement.py tools/loop/claim.py tools/loop/README.md tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/integrations/release.py tools/govkit/usage.toml help/deploy.md

2026-12-28T19:47:49Z brief · item DEPL-dShippedRelease-30 · reason b7144e1fa230 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-30-build-brief.md

2026-12-28T20:06:00Z dispatch · item 14067859 DEPL-dShippedRelease-3 · reason tools/govkit/kit_release.py tools/govkit/govkit.py tools/govkit/shims.py tools/govkit/selftest.py tools/govkit/kit.toml tools/govkit/upgrade_walk.py tools/runtime/kits_cut.py tools/runtime/session-tick.sh tools/runtime/cadence-session.fragment.json tools/runtime/hosts.py tools/runtime/points.toml tools/runtime/owner_items.py tools/runtime/kit.toml tools/runtime/cadence.py tools/runtime/selftest.py tools/runtime/README.md tools/loop/loop.toml tools/memory-tree/record-kinds.toml tools/memory-tree/record_kinds.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/releases.md help/README.md help/runtime.md help/reference/policy.md .claude/settings.json .claude/hook-packs.json

2026-12-28T20:06:02Z brief · item DEPL-dShippedRelease-3 · reason 403016d423cf memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-3-build-brief.md
2026-12-28T21:00:50Z draw · fix-pass · DEPL-dShippedRelease-3 · 16/256 · 20261228T210050Z-cf6990

2026-12-28T21:00:50Z dispatch · item 11a7a913 DEPL-dShippedRelease-3 · reason tools/govkit/kit_release.py tools/runtime/session-tick.sh tools/roles/agents/gov-deployer.agent.md .claude/agents/gov-deployer.md .claude/roles.json

2026-12-28T21:00:51Z brief · item DEPL-dShippedRelease-3 · reason d7970ef27481 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-3-fix-brief.md

2026-12-28T21:29:42Z dispatch · item fa0a0ffe DEPL-dShippedRelease-25 · reason tools/govkit/govkit.py tools/govkit/upgrade_steps.py tools/govkit/upgrade_walk.py tools/govkit/step_gate.py tools/govkit/matrix.py tools/govkit/selftest.py tools/govkit/steps.toml tools/govkit/steps/receipt_schema_5.py tools/govkit/usage.toml tools/run-gates/receipt_fields.py tools/run-gates/check-receipt.py tools/run-gates/kit.toml tools/policy/check_policy.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/upgrade-steps.md help/deploy.md help/reference/policy.md

2026-12-28T21:29:43Z brief · item DEPL-dShippedRelease-25 · reason eb72fdc83c77 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-25-build-brief.md
2026-12-28T21:39:28Z draw · fix-pass · DEPL-dShippedRelease-30 · 17/256 · 20261228T213928Z-3ed74e

2026-12-28T21:39:29Z dispatch · item 018385a6 DEPL-dShippedRelease-30 · reason tools/loop/budget.py tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/placement.py tools/loop/claim.py tools/loop/README.md tools/unattended/unattended.test.sh

2026-12-28T21:39:30Z brief · item DEPL-dShippedRelease-30 · reason fb406a74b2a4 memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-30-fix-brief.md
2026-12-28T22:39:06Z draw · fix-pass · DEPL-dShippedRelease-25 · 18/256 · 20261228T223906Z-78e1b9

2026-12-28T22:39:07Z dispatch · item 171fbb84 DEPL-dShippedRelease-25 · reason tools/govkit/steps/receipt_schema_5.py tools/govkit/selftest.py

2026-12-28T22:39:08Z brief · item DEPL-dShippedRelease-25 · reason 21bb28a00384 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-25-fix-brief.md

2026-12-28T23:09:09Z dispatch · item 0e347b14 DEPL-dShippedRelease-63 · reason tools/govkit/govkit.py tools/govkit/selftest.py

2026-12-28T23:09:13Z brief · item DEPL-dShippedRelease-63 · reason 1567264232c4 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-63-build-brief.md

2026-12-29T00:06:55Z dispatch · item 6a2d070f DEPL-dShippedRelease-64 · reason tools/lib/remote_userinfo.py tools/lib/kit.toml tools/run-gates/receipt_fields.py tools/run-gates/check-receipt.py

2026-12-29T00:06:58Z brief · item DEPL-dShippedRelease-64 · reason e55b3a05c56e memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-64-build-brief.md

2026-12-29T00:09:56Z dispatch · item 9a08331f DEPL-dShippedRelease-61 · reason tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/matrix.py tools/policy/check_policy.py tools/govkit/upgrade_steps.py tools/govkit/upgrade_walk.py tools/govkit/fixtures/retired_edits.py tools/govkit/fixtures/stale_edges.py tools/govkit/docs_leg.py tools/run-gates/adopt-run-gates.test.sh tools/govkit/steps/receipt_schema_5.py help/upgrade-steps.md

2026-12-29T00:10:10Z brief · item DEPL-dShippedRelease-61 · reason a022c03b4655 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-61-build-brief.md

2026-12-29T01:07:31Z dispatch · item e20f4a3b DEPL-dShippedRelease-62 · reason tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/steps/receipt_schema_5.py help/upgrade-steps.md

2026-12-29T01:07:33Z brief · item DEPL-dShippedRelease-62 · reason f89f8d43a237 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-62-build-brief.md

2026-12-29T01:37:42Z dispatch · item a0475cc6 DEPL-dShippedRelease-7 · reason tools/lib/remote_probe.py tools/lib/resolve-python.test.sh tools/lib/kit.toml tools/govkit/govkit.py tools/govkit/kit_release.py tools/govkit/adopter_reading.py tools/govkit/selftest.py tools/govkit/kit.toml tools/govkit/usage.toml tools/run-gates/check_currency.py tools/run-gates/kit.toml tools/run-gates/README.md tools/run-gates/ceiling-evidence.txt tools/run-gates/selftest-budgets.txt tools/gate-legs.json tools/runtime/points.toml tools/runtime/owner_items.py tools/runtime/README.md tools/loop/loop.toml tools/loop/README.md tools/memory-tree/record-kinds.toml tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md help/currency.md help/README.md help/runtime.md help/loop.md

2026-12-29T01:37:45Z brief · item DEPL-dShippedRelease-7 · reason 66e98738fc04 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-7-build-brief.md

2026-12-29T01:43:24Z dispatch · item fc706b48 DEPL-dShippedRelease-97 · reason tools/lib/remote_userinfo.py tools/run-gates/receipt_fields.py tools/run-gates/check-receipt.py

2026-12-29T01:43:27Z brief · item DEPL-dShippedRelease-97 · reason b90bc8161dff memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-97-build-brief.md

2026-12-29T02:56:52Z dispatch · item fdd9932f DEPL-dShippedRelease-102 · reason tools/govkit/harness_census.py tools/govkit/registry.toml tools/gate-legs.json tools/run-gates/ceiling-evidence.txt tools/govkit/subject-pins.tsv

2026-12-29T02:56:53Z brief · item DEPL-dShippedRelease-102 · reason 8671f2c3c667 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-102-build-brief.md

2026-12-29T02:58:34Z dispatch · item cd6b1bc6 DEPL-dShippedRelease-96 · reason tools/govkit/govkit.py tools/govkit/selftest.py

2026-12-29T02:58:36Z brief · item DEPL-dShippedRelease-96 · reason a919fca42435 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-96-build-brief.md

2026-12-29T03:29:51Z dispatch · item a3c415fc DEPL-dShippedRelease-101 · reason tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/steps/receipt_schema_5.py help/upgrade-steps.md

2026-12-29T03:29:53Z brief · item DEPL-dShippedRelease-101 · reason 45dd35629d0c memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-101-build-brief.md

2026-12-29T04:01:30Z dispatch · item 21e81777 DEPL-dShippedRelease-104 · reason tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/steps/receipt_schema_5.py help/upgrade-steps.md

2026-12-29T04:01:33Z brief · item DEPL-dShippedRelease-104 · reason 9a39e8957e2c memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-104-build-brief.md

2026-12-29T04:34:38Z dispatch · item b0af03c9 DEPL-dShippedRelease-99 · reason tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/steps/receipt_schema_5.py

2026-12-29T04:34:40Z brief · item DEPL-dShippedRelease-99 · reason 1a09c28069dd memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-99-build-brief.md

2026-12-29T05:07:23Z dispatch · item fa628168 DEPL-dShippedRelease-98 · reason tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/upgrade_steps.py tools/lib/remote_userinfo.py tools/run-gates/receipt_fields.py tools/run-gates/check-receipt.py

2026-12-29T05:07:24Z brief · item DEPL-dShippedRelease-98 · reason 6063b37a62d0 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-98-build-brief.md

2026-12-29T05:36:33Z dispatch · item f810b92d DEPL-dShippedRelease-16 · reason tools/govkit/govkit.py tools/govkit/offer.py tools/govkit/selftest.py tools/govkit/kit.toml tools/gate-legs.json tools/runtime/owner_items.py tools/loop/loop.toml help/offers.md help/README.md help/upgrade-steps.md WIRE-INTO-PROJECT.md

2026-12-29T05:36:34Z brief · item DEPL-dShippedRelease-16 · reason 60be6eaa753a memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-16-build-brief.md

2026-12-29T07:00:52Z dispatch · item 8832ef1d DEPL-dShippedRelease-76 · reason tools/govkit/offer.py

2026-12-29T07:00:54Z brief · item DEPL-dShippedRelease-76 · reason c423a9354e6e memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-76-build-brief.md

2026-12-29T07:02:40Z dispatch · item 4dcf736f DEPL-dShippedRelease-121 · reason tools/govkit/steps/receipt_schema_5.py tools/govkit/selftest.py

2026-12-29T07:02:41Z brief · item DEPL-dShippedRelease-121 · reason 9625e82473be memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-121-build-brief.md

2026-12-29T07:40:59Z dispatch · item a0b68952 DEPL-dShippedRelease-20 · reason tools/govkit/govkit.py tools/govkit/upgrade_steps.py tools/govkit/offer.py tools/govkit/adopter_reading.py tools/govkit/selftest.py tools/run-gates/check-receipt.py help/offers.md WIRE-INTO-PROJECT.md

2026-12-29T07:41:03Z brief · item DEPL-dShippedRelease-20 · reason 976adb235721 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-20-build-brief.md

2026-12-29T07:43:39Z dispatch · item cb05e453 DEPL-dShippedRelease-119 · reason tools/govkit/harness_census.py

2026-12-29T07:43:41Z brief · item DEPL-dShippedRelease-119 · reason 2d9d0dae8db1 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-119-build-brief.md

2026-12-29T08:24:15Z dispatch · item 758d3a39 DEPL-dShippedRelease-17 · reason tools/govkit/kit_walk.py tools/govkit/govkit.py tools/govkit/upgrade_steps.py tools/govkit/selftest.py tools/govkit/steps/backlog_shards_to_builds.py tools/memory-tree/kit.toml tools/memory-tree/adopt-memory-tree.sh tools/loop/kit.toml tools/process-monitor/kit.toml tools/playbook/kit.toml tools/unattended/kit.toml tools/codebase-map/kit.toml tools/roles/kit.toml tools/govkit/kit.toml tools/govkit/registry.toml tools/gate-legs.json tools/loop/loop.toml tools/runtime/owner_items.py WIRE-INTO-PROJECT.md help/install.md help/README.md help/upgrade-steps.md

2026-12-29T08:24:16Z brief · item DEPL-dShippedRelease-17 · reason db9dc1ab7d8b memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-17-build-brief.md

2026-12-29T09:39:03Z dispatch · item 9e69d53c DEPL-dShippedRelease-75 · reason tools/govkit/codex_targets.py tools/govkit/govkit.py tools/govkit/kit_walk.py tools/govkit/selftest.py tools/govkit/usage.toml help/upgrade-steps.md help/runtime.md

2026-12-29T09:39:05Z brief · item DEPL-dShippedRelease-75 · reason a847d4a19b87 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-75-build-brief.md

2026-12-29T10:05:16Z dispatch · item c50b3462 DEPL-dShippedRelease-28 · reason tools/playbook/core.py tools/playbook/kit.toml tools/playbook/adopt_declarations.py tools/playbook/adopt-playbook.sh tools/govkit/govkit.py tools/loop/loop.toml help/adopt.md

2026-12-29T10:05:18Z brief · item DEPL-dShippedRelease-28 · reason 6064b71b551a memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-28-build-brief.md

2026-12-29T10:06:31Z dispatch · item b6b2f7db DEPL-dShippedRelease-67 · reason tools/govkit/kit_walk.py

2026-12-29T10:06:33Z brief · item DEPL-dShippedRelease-67 · reason a82b408ac3f2 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-67-build-brief.md

2026-12-29T11:11:36Z dispatch · item b15c1091 DEPL-dShippedRelease-29 · reason tools/playbook/render_playbook.py tools/playbook/fixtures/composition.py tools/playbook/fixtures/update_report.py tools/playbook/adopt-playbook.sh tools/govkit/govkit.py tools/govkit/kit_walk.py tools/govkit/offer.py tools/govkit/selftest.py tools/govkit/registry.toml tools/gate-legs.json tools/loop/loop.toml help/overlay-rows.md WIRE-INTO-PROJECT.md

2026-12-29T11:11:47Z brief · item DEPL-dShippedRelease-29 · reason 52ad337320e4 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-29-build-brief.md

2026-12-29T12:27:37Z dispatch · item 33ea60a9 DEPL-dShippedRelease-18 · reason tools/govkit/upgrade_steps.py tools/govkit/govkit.py tools/govkit/kit_release.py tools/govkit/selftest.py tools/govkit/usage.toml help/upgrade-steps.md tools/improve/kit.toml tools/loop/kit.toml tools/run-gates/kit.toml tools/runtime/kit.toml tools/playbook/fixtures/update_report.py

2026-12-29T12:27:38Z brief · item DEPL-dShippedRelease-18 · reason 1b9a68401a0c memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-18-build-brief.md

2026-12-29T13:07:37Z dispatch · item 46b3a828 DEPL-dShippedRelease-24 · reason tools/settings-merge.py tools/check-wiring.sh tools/check-wiring.test.sh tools/runtime/dispatch.js tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/usage.toml tools/hooks/README.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md memory/project/docs-undocumented.txt help/managed-guards.md help/README.md WIRE-INTO-PROJECT.md

2026-12-29T13:07:40Z brief · item DEPL-dShippedRelease-24 · reason 19d5abf63809 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-24-build-brief.md

2026-12-29T14:33:02Z dispatch · item 638b20b6 DEPL-dShippedRelease-8 · reason tools/integrations/ci/action-pins.toml tools/integrations/ci/ci_emit.py tools/integrations/ci/gov-bar.template.yml tools/integrations/kit.toml tools/gate-legs.json tools/run-gates/selftest-budgets.txt .github/workflows/remote-ci.yml tools/govkit/govkit.py tools/check-kit-placeholders.py tools/check-kit-placeholders.test.sh tools/check-wiring.sh tools/govkit/usage.toml help/emitted-ci.md help/README.md

2026-12-29T14:33:03Z brief · item DEPL-dShippedRelease-8 · reason b31d8c5d7d3a memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-8-build-brief.md

2026-12-29T16:28:51Z dispatch · item 4020ee14 DEPL-dShippedRelease-54 · reason tools/integrations/ci/ci_emit.py tools/integrations/ci/gov-bar.template.yml tools/integrations/kit.toml tools/integrations/engines/compose-systemd-host.sh tools/integrations/engines/compose_systemd.py tools/integrations/release_fixture.py tools/run-gates/adopt-run-gates.test.sh tools/runtime/session-tick.sh tools/runtime/selftest.py tools/push-main.sh tools/unattended/unattended.sh tools/unattended/check-driver-populations.sh tools/govkit/govkit.py tools/govkit/offer.py tools/govkit/selftest.py tools/govkit/kit_walk.py tools/govkit/registry.toml tools/govkit/entries/check-placeholders.kit.toml tools/gate-legs.json tools/memory-tree/marker-words.toml tools/workflows/review_replay.py help/currency.md

2026-12-29T16:28:53Z brief · item DEPL-dShippedRelease-54 · reason f8f56994c542 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-54-build-brief.md

2026-12-29T17:21:53Z dispatch · item 0625dda1 DEPL-dShippedRelease-57 · reason tools/integrations/ci/ci_emit.py tools/integrations/release.py tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/budget.py tools/loop/claim.py tools/loop/placement.py tools/loop/kit.toml tools/loop/termination-pending.txt tools/playbook/core-pending.txt tools/govkit/kit_release.py tools/govkit/kit_walk.py tools/govkit/registry.toml tools/settings-merge.py tools/gate-legs.json

2026-12-29T17:21:56Z brief · item DEPL-dShippedRelease-57 · reason 3ea5cfc2df32 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-57-build-brief.md

2026-12-29T18:04:43Z dispatch · item fb18d679 DEPL-dShippedRelease-74 · reason tools/integrations/kit.toml tools/integrations/ci/ci_emit.py

2026-12-29T18:04:45Z brief · item DEPL-dShippedRelease-74 · reason 9adb50395ae9 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-74-build-brief.md

2026-12-29T18:46:13Z dispatch · item 99857fce DEPL-dShippedRelease-26 · reason tools/run-gates/platform_matrix.py tools/run-gates/held_halves.py tools/run-gates/run-held-wsl.sh tools/run-gates/kit.toml tools/run-gates/README.md tools/runtime/points.toml tools/integrations/ci/ci_emit.py tools/integrations/ci/gov-bar.template.yml tools/integrations/kit.toml tools/govkit/govkit.py tools/govkit/kit_release.py tools/govkit/selftest.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md memory/project/docs-undocumented.txt tools/govkit/usage.toml tools/gate-legs.json help/platforms.md help/README.md

2026-12-29T18:46:16Z brief · item DEPL-dShippedRelease-26 · reason 19bdf0985eb8 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-26-build-brief.md

2026-12-29T19:57:16Z dispatch · item 9e59bd65 DEPL-dShippedRelease-87 · reason tools/integrations/ci/ci_emit.py tools/integrations/kit.toml

2026-12-29T19:57:18Z brief · item DEPL-dShippedRelease-87 · reason aeb0558a1db5 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-87-build-brief.md

2026-12-29T20:56:57Z dispatch · item fd7fc6f7 DEPL-dShippedRelease-88 · reason tools/integrations/kit.toml tools/integrations/ci/ci_emit.py

2026-12-29T20:56:59Z brief · item DEPL-dShippedRelease-88 · reason 342b17e0ea5f memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-88-build-brief.md

2026-12-29T21:40:48Z dispatch · item 4d202848 DEPL-dShippedRelease-89 · reason tools/integrations/ci/ci_emit.py tools/integrations/kit.toml

2026-12-29T21:40:50Z brief · item DEPL-dShippedRelease-89 · reason 1cb31cbcb9a1 memory/builds/dShippedRelease/prompts/2026-12-29-prompt-DEPL-dShippedRelease-89-build-brief.md

2026-12-29T22:08:57Z dispatch · item d9bb02d5 DEPL-dShippedRelease-19 · reason tools/integrations/ci_import.py tools/integrations/adapters.py tools/integrations/kit.toml tools/integrations/README.md tools/runtime/points.toml tools/playbook/layers.toml tools/run-gates/remote_verdict.py tools/govkit/usage.toml tools/gate-legs.json help/ci-import.md help/README.md

2026-12-29T22:09:07Z brief · item DEPL-dShippedRelease-19 · reason a7387a7233e4 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-19-build-brief.md

2026-12-29T23:01:41Z dispatch · item 528c564d DEPL-dShippedRelease-120 · reason tools/integrations/kit.toml tools/integrations/ci/ci_emit.py

2026-12-29T23:01:42Z brief · item DEPL-dShippedRelease-120 · reason 3a3c77374f83 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-120-build-brief.md

2026-12-29T23:29:25Z dispatch · item f5b513d0 DEPL-dShippedRelease-122 · reason tools/govkit/govkit.py tools/govkit/matrix.py tools/govkit/selftest.py tools/integrations/ci/ci_emit.py tools/integrations/ci_import.py

2026-12-29T23:29:27Z brief · item DEPL-dShippedRelease-122 · reason 007e5ef83760 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-122-build-brief.md

2026-12-30T00:09:17Z dispatch · item 28cf62cb DEPL-dShippedRelease-22 · reason tools/integrations/tracker_mirror.py tools/integrations/adapters.py tools/integrations/kit.toml tools/integrations/README.md tools/runtime/points.toml tools/loop/loop.toml tools/loop/guard.py tools/playbook/layers.toml tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md memory/project/docs-undocumented.txt tools/govkit/usage.toml tools/gate-legs.json help/tracker-mirror.md help/README.md

2026-12-30T00:09:19Z brief · item DEPL-dShippedRelease-22 · reason 390aee988cec memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-22-build-brief.md

2026-12-30T00:46:46Z dispatch · item 419cc69b DEPL-dShippedRelease-126 · reason tools/govkit/govkit.py tools/govkit/matrix.py tools/loop/loop.toml tools/loop/guard.py tools/loop/README.md tools/run-gates/selftest-budgets.txt help/tracker-mirror.md

2026-12-30T00:46:48Z brief · item DEPL-dShippedRelease-126 · reason 9ad567b4d454 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-126-build-brief.md

2026-12-30T01:13:17Z dispatch · item 77f337fd DEPL-dShippedRelease-127 · reason tools/govkit/matrix.py tools/integrations/ci/ci_emit.py

2026-12-30T01:13:19Z brief · item DEPL-dShippedRelease-127 · reason 11d9f4572bb2 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-127-build-brief.md

2026-12-30T01:40:53Z dispatch · item a8d45e5d DEPL-dShippedRelease-128 · reason tools/govkit/matrix.py

2026-12-30T01:40:55Z brief · item DEPL-dShippedRelease-128 · reason 63acdbf37516 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-build-brief.md

2026-12-30T02:20:32Z dispatch · item cfe1488e DEPL-dShippedRelease-9 · reason WIRE-INTO-PROJECT.md tools/playbook/render_playbook.py tools/playbook/instruction_units.py tools/playbook/renderers.toml tools/govkit/check_runbook_parity.py tools/govkit/selftest.py

2026-12-30T02:20:34Z brief · item DEPL-dShippedRelease-9 · reason d32a742357d8 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-9-build-brief.md

2026-12-30T02:23:12Z dispatch · item f2c963b4 DEPL-dShippedRelease-140 · reason tools/govkit/matrix.py tools/integrations/ci/ci_emit.py

2026-12-30T02:23:14Z brief · item DEPL-dShippedRelease-140 · reason c7829cf33924 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-140-build-brief.md

2026-12-30T03:16:25Z dispatch · item 508d54a1 DEPL-dShippedRelease-145 · reason tools/govkit/matrix.py tools/govkit/govkit.py tools/playbook/render_playbook.py tools/memory-tree/marker-words.toml tools/playbook/instruction_units.py

2026-12-30T03:16:27Z brief · item DEPL-dShippedRelease-145 · reason 5aeb945ccbdb memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-145-build-brief.md

2026-12-30T03:43:23Z dispatch · item f2a1f9d4 DEPL-dShippedRelease-78 · reason tools/loop/deploy_items.py tools/govkit/matrix.py tools/loop/deploy_fixture.py tools/loop/loop.toml tools/push-main.sh tools/push-main.test.sh tools/unattended/unattended.sh .claude/hook-packs.json tools/runtime/waits.py tools/runtime/points.toml tools/runtime/kits_cut.py tools/runtime/kit.toml tools/playbook/kit-schema.toml tools/playbook/kit_factory.py tools/playbook/adopt_declarations.py tools/playbook/render_playbook.py tools/lib/kit.toml tools/govkit/registry.toml tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/kit_release.py tools/govkit/offer.py tools/govkit/kit_walk.py tools/govkit/adopter_reading.py tools/govkit/check_runbook_parity.py tools/govkit/subject-pins.tsv tools/integrations/release.py tools/integrations/release_fixture.py tools/integrations/ci/ci_emit.py tools/integrations/ci_import.py tools/integrations/kit.toml tools/integrations/tracker_mirror.py tools/integrations/engines/compose_systemd.py tools/run-gates/kit_wiring.py tools/run-gates/platform_matrix.py tools/run-gates/remote_verdict.py tools/run-gates/check_currency.py tools/run-gates/selftest-budgets.txt tools/gate-legs.json tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/record-kinds.toml memory/guides/SESSION-KICKOFF.md skills/session-kickoff/manifest-check.sh tools/unattended/PROTOCOL.template.md memory/guides/UNATTENDED-PROTOCOL.md memory/map/features/row-grammar.md memory/map/baseline.toml WIRE-INTO-PROJECT.md help/roles.md help/loop.md help/managed-guards.md

2026-12-30T03:43:25Z brief · item DEPL-dShippedRelease-78 · reason e61ac73e621c memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-build-brief.md

2026-12-30T05:29:43Z dispatch · item 23150bca DEPL-dShippedRelease-106 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/push-main.sh tools/push-main.test.sh tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/SKILL.template.md tools/unattended/PROTOCOL.template.md tools/unattended/VERBS.template.md tools/unattended/STOPS.template.md memory/guides/UNATTENDED-PROTOCOL.md memory/guides/UNATTENDED-VERBS.md memory/guides/UNATTENDED-STOPS.md tools/runtime/waits.py tools/runtime/owner_items.py tools/runtime/cadence.py tools/runtime/cadence_dispatch.py tools/check-spec-tokens.py tools/check-spec-tokens.test.sh memory/project/ended-legs.txt memory/project/spawn-idiom-sites.txt memory/project/substitution-fed-loops.txt memory/project/testsuite-count-waivers.txt memory/project/unarmed-branches.txt tools/govkit/registry.toml tools/govkit/upgrade_steps.py tools/govkit/upgrade_walk.py tools/govkit/fixtures/retired_edits.py tools/govkit/fixtures/stale_edges.py tools/govkit/docs_leg.py tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/matrix.py tools/govkit/harness_census.py tools/govkit/kit_walk.py tools/govkit/offer.py tools/govkit/codex_targets.py tools/govkit/steps/receipt_schema_5.py tools/integrations/release.py tools/integrations/release_fixture.py tools/integrations/ci/ci_emit.py tools/integrations/engines/compose_systemd.py tools/integrations/engines/compose-systemd-host.sh tools/workflows/review_pin.py tools/workflows/kit.toml tools/workflows/README.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt tools/policy/check_policy.py tools/playbook/core.py tools/playbook/README.md tools/run-gates/receipt_fields.py tools/run-gates/check_currency.py tools/run-gates/verdict_backends.py tools/run-gates/kit.toml tools/gate-legs.json tools/govkit/subject-pins.tsv memory/map/features/memory-tree-hygiene.md memory/map/features/govkit.md memory/map/features/lexicon.md memory/map/features/run-gates.md memory/map/features/row-grammar.md memory/map/features/spec-tokens.md help/loop.md help/deploy.md help/release.md help/offers.md help/upgrade-steps.md help/managed-guards.md

2026-12-30T05:29:50Z brief · item DEPL-dShippedRelease-106 · reason a75989824a0f memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-106-build-brief.md

2026-12-30T06:54:21Z dispatch · item 0acccb77 DEPL-dShippedRelease-125 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/push-main.sh tools/push-main.test.sh tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/SKILL.template.md tools/unattended/PROTOCOL.template.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-PROTOCOL.md memory/guides/UNATTENDED-VERBS.md .claude/skills/unattended/SKILL.md tools/govkit/harness_census.py tools/govkit/matrix.py tools/govkit/selftest.py tools/govkit/steps/receipt_schema_5.py tools/govkit/registry.toml tools/integrations/release.py tools/integrations/release_fixture.py tools/integrations/ci/ci_emit.py tools/integrations/kit.toml tools/integrations/engines/compose_systemd.py tools/integrations/engines/compose-systemd-host.sh tools/policy/check_policy.py tools/memory-tree/record-kinds.toml tools/run-gates/adopt-run-gates.test.sh tools/check-spec-tokens.py tools/check-spec-tokens.test.sh tools/gate-legs.json tools/template-size-highwater.txt help/deploy.md help/release.md tools/loop/loop.toml

2026-12-30T06:54:23Z brief · item DEPL-dShippedRelease-125 · reason 818de1a42063 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-125-build-brief.md

2026-12-30T08:05:28Z dispatch · item e5a03f07 DEPL-dShippedRelease-131 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/workflows/review_pin.py tools/run-gates/check_currency.py tools/policy/check_policy.py

2026-12-30T08:05:29Z brief · item DEPL-dShippedRelease-131 · reason f83b70e8ce07 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-131-build-brief.md

2026-12-30T08:54:20Z dispatch · item aae1c3aa DEPL-dShippedRelease-138 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/workflows/review_replay.py tools/workflows/replay_scorer.py tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/SKILL.template.md .claude/skills/unattended/SKILL.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/harness_census.py tools/govkit/matrix.py tools/integrations/kit.toml tools/integrations/release.py tools/integrations/release_fixture.py tools/lib/resolve-python.test.sh tools/govkit/registry.toml tools/gate-legs.json help/deploy.md help/release.md

2026-12-30T08:54:22Z brief · item DEPL-dShippedRelease-138 · reason d2a558ca195c memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-138-build-brief.md

2026-12-30T10:06:47Z dispatch · item cc9aa771 DEPL-dShippedRelease-141 · reason tools/govkit/registry.toml tools/gate-legs.json tools/unattended/unattended.sh tools/unattended/unattended.test.sh

2026-12-30T10:06:48Z brief · item DEPL-dShippedRelease-141 · reason 7ab2b2b9b2c9 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-141-build-brief.md

2026-12-30T11:01:31Z dispatch · item dd6e1252 DEPL-dShippedRelease-144 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/govkit/matrix.py tools/govkit/govkit.py tools/govkit/registry.toml tools/gate-legs.json tools/govkit/subject-pins.tsv tools/run-gates/ceiling-evidence.txt memory/map/features/govkit.md tools/push-main.test.sh tools/integrations/release.py tools/integrations/release_fixture.py tools/lib/path_key.py tools/lib/resolve-python.test.sh tools/runlog/model.py tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md help/deploy.md help/release.md tools/runtime/cadence.py tools/govkit/kit_walk.py tools/integrations/ci_import.py

2026-12-30T11:01:33Z brief · item DEPL-dShippedRelease-144 · reason c77fd3f7333f memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-144-build-brief.md
2026-12-30T13:43:30Z draw · fix-pass · DEPL-dShippedRelease-144 · 19/256 · 20261230T134330Z-d1db8e

2026-12-30T13:43:30Z dispatch · item 2b5b3e68 DEPL-dShippedRelease-144 · reason tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/runtime/owner_items.py tools/runtime/owner_fixture.py tools/unattended/unattended.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/govkit/kit_release.py tools/integrations/release.py tools/integrations/release_fixture.py help/deploy.md help/landing.md

2026-12-30T13:43:32Z brief · item DEPL-dShippedRelease-144 · reason 41dedda54e20 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-144-fix-brief.md
2026-12-30T13:58:51Z draw · fix-pass · DEPL-dShippedRelease-78 · 20/256 · 20261230T135851Z-c3dd38

2026-12-30T13:58:51Z dispatch · item 7817589d DEPL-dShippedRelease-78 · reason tools/govkit/govkit.py tools/govkit/kit_walk.py tools/govkit/codex_targets.py tools/govkit/offer.py tools/govkit/steps/receipt_schema_5.py tools/govkit/upgrade_steps.py tools/govkit/matrix.py tools/govkit/registry.toml tools/gate-legs.json tools/govkit/selftest.py tools/govkit/subject-pins.tsv memory/map/features/govkit.md help/install.md help/offers.md help/update-edits.md WIRE-INTO-PROJECT.md

2026-12-30T13:58:53Z brief · item DEPL-dShippedRelease-78 · reason ede1109d1067 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-fix-brief.md

2026-12-30T14:02:23Z rescope · item add DEPL-dShippedRelease-178 · reason closing diff review round 1, area B, item B1: an offer runs Python the adopter's tree holds, a BLOCKER, promoted to a unit of its own (memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md)

2026-12-30T14:02:25Z rescope · item add DEPL-dShippedRelease-179 · reason closing diff review round 1, area C, item B1: the imported-CI leg passes on an older commit's green, a BLOCKER, promoted to a unit of its own with H1, H2 and H3 of the same functions (memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md)
2026-12-30T15:09:53Z draw · fix-pass · DEPL-dShippedRelease-125 · 21/256 · 20261230T150953Z-e666ad

2026-12-30T15:09:53Z dispatch · item aa98c703 DEPL-dShippedRelease-125 · reason tools/runtime/waits.py tools/runtime/waits_fixture.py tools/runtime/lifecycle.py tools/runtime/lifecycle_fixture.py tools/runtime/intake.py tools/runtime/cadence.py tools/runtime/kits_cut.py tools/runtime/selftest.py tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/push-main.sh tools/push-main.test.sh tools/unattended/unattended.test.sh tools/loop/README.md tools/runtime/README.md help/runtime.md help/deploy.md help/releases.md help/landing.md

2026-12-30T15:09:55Z brief · item DEPL-dShippedRelease-125 · reason d81975240678 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-125-fix-brief.md
2026-12-30T15:14:11Z draw · fix-pass · DEPL-dShippedRelease-24 · 22/256 · 20261230T151411Z-a28303

2026-12-30T15:14:11Z dispatch · item 69cfaaa4 DEPL-dShippedRelease-24 · reason tools/settings-merge.py tools/check-wiring.sh tools/check-wiring.test.sh tools/runtime/dispatch.js tools/runtime/dispatch.test.sh tools/playbook/overlay_rows.py tools/playbook/render_playbook.py tools/govkit/selftest.py help/managed-guards.md help/overlay-rows.md

2026-12-30T15:14:13Z brief · item DEPL-dShippedRelease-24 · reason 2cdd382cc22d memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-24-fix-brief.md

2026-12-30T15:38:56Z dispatch · item 2d5ab099 DEPL-dShippedRelease-178 · reason tools/govkit/offer.py tools/govkit/registry.toml tools/gate-legs.json memory/guides/SESSION-KICKOFF.md help/offers.md tools/govkit/selftest.py tools/govkit/subject-pins.tsv memory/map/features/govkit.md

2026-12-30T15:38:58Z brief · item DEPL-dShippedRelease-178 · reason 983ebfccbbd5 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-178-build-brief.md

2026-12-30T16:03:34Z dispatch · item 9d64b7c9 DEPL-dShippedRelease-179 · reason tools/integrations/ci_import.py tools/run-gates/remote_verdict.py tools/run-gates/platform_matrix.py help/ci-import.md tools/runtime/dispatch.js

2026-12-30T16:03:36Z brief · item DEPL-dShippedRelease-179 · reason b0dad10a4d4b memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-build-brief.md
2026-12-30T16:13:33Z draw · fix-pass · DEPL-dShippedRelease-22 · 23/256 · 20261230T161333Z-d8d573

2026-12-30T16:13:33Z dispatch · item f6fada2a DEPL-dShippedRelease-22 · reason tools/integrations/adapters.py tools/integrations/release.py tools/integrations/release_fixture.py tools/integrations/kit.toml tools/integrations/README.md tools/integrations/ci/gov-bar.template.yml tools/integrations/ci/ci_emit.py tools/integrations/engines/compose_systemd.py tools/run-gates/check_currency.py tools/run-gates/run-held-wsl.sh tools/runtime/points.toml tools/runtime/cadence.py tools/gate-legs.json memory/guides/SESSION-KICKOFF.md help/release.md help/emitted-ci.md help/currency.md

2026-12-30T16:13:36Z brief · item DEPL-dShippedRelease-22 · reason 779d0929f79c memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-22-fix-brief.md
2026-12-30T16:28:56Z draw · fix-pass · DEPL-dShippedRelease-26 · 24/256 · 20261230T162856Z-3d4791

2026-12-30T16:28:56Z dispatch · item 50f76db6 DEPL-dShippedRelease-26 · reason tools/run-gates/platform_matrix.py tools/run-gates/remote_verdict.py tools/run-gates/verdict_backends.py tools/run-gates/run-gates.test.sh tools/run-gates/held_halves.py tools/run-gates/kit.toml tools/run-gates/kit_wiring.py tools/run-gates/adopt-run-gates.test.sh tools/playbook/kit_factory.py tools/govkit/kit.toml tools/memory-tree/kit.toml tools/policy/catalogue.toml tools/runtime/intake.py tools/runtime/ratify.py tools/runtime/selftest.py tools/loop/placement.py memory/gotchas memory/map/features help/platforms.md help/runtime.md help/loop.md help/reference

2026-12-30T16:28:58Z brief · item DEPL-dShippedRelease-26 · reason bca451c636e6 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-26-fix-brief.md

2026-12-30T17:34:36Z review · item dShippedRelease · reason verdict BLOCKED · blockers 2 · round-highs 21 · round-minors 38
2026-12-30T18:00:08Z draw · fix-pass · DEPL-dShippedRelease-144 · 25/256 · 20261230T180008Z-82ca05

2026-12-30T18:00:09Z dispatch · item fb72e8b7 DEPL-dShippedRelease-144 · reason tools/runtime/owner_items.py tools/runtime/owner_fixture.py tools/runtime/intake.py tools/runtime/selftest.py tools/runtime/README.md tools/unattended/unattended.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/loop/deploy_items.py tools/loop/deploy_fixture.py tools/loop/loop_parents.py tools/loop/README.md tools/push-main.sh tools/push-main.test.sh tools/memory-tree/door_fixture.py help/runtime.md help/deploy.md

2026-12-30T18:00:12Z brief · item DEPL-dShippedRelease-144 · reason e23eeb5789b5 memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-144-fix-round2.md
2026-12-30T18:02:28Z draw · fix-pass · DEPL-dShippedRelease-78 · 26/256 · 20261230T180228Z-584af5

2026-12-30T18:02:28Z dispatch · item bb614b6b DEPL-dShippedRelease-78 · reason tools/govkit/codex_targets.py tools/govkit/govkit.py tools/govkit/offer.py tools/govkit/kit_walk.py tools/govkit/upgrade_steps.py tools/govkit/selftest.py tools/govkit/docs_leg.py tools/govkit/usage.toml tools/govkit/registry.toml tools/gate-legs.json tools/run-gates/run-gates.test.sh tools/run-gates/README.md tools/policy/catalogue.toml tools/runtime/points.toml tools/runtime/points.py help/reference .governance/policy.json help/offers.md help/install.md help/update-edits.md help/currency.md memory/gotchas memory/map/features memory/guides/SESSION-KICKOFF.md

2026-12-30T18:02:33Z brief · item DEPL-dShippedRelease-78 · reason a1264c2217de memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-fix-round2.md

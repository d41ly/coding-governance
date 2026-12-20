# dEarlyRed - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
gates-run: unattended-179772599831877330183-1458 d54cb6bf
parked-surfaced: yes
keepalive-reaped: yes
asks-at-landing: TOOL-dEarlyRed-11=OPEN TOOL-dEarlyRed-14=OPEN TOOL-dEarlyRed-15=OPEN
units-at-landing: TOOL-dEarlyRed-1 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9
hold-run: 
hold-streak: 1 · at 942aec3b
resume-owed: none · owner
held-at: 2026-12-19T09:03:36Z
hold-reason: all 12 units built and VERIFYING; the reconcile merge with origin/main 16191ff7 is refused by memory-hygiene's spec-template check, which reads the pre-merge HEAD (still holding the retired reuse_lookup.py) and so grades main's spec TOOL-dLinkedLibrary-116 against the retired form; the resolved merge is saved as tag gov-dEarlyRed-reconcile-tree; the owner decides an override for that merge commit or a check-12 fix, then the run resumes to close and land after dQuickFold, dReboundCard and dEarlyVerdict
hold-until: owner
hold-code: owner-decision
held-from: VERIFYING
refreshed-at: 16191ff71dc3347ae990907b0d3de9448000b884 · handoff · 99 touching
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: d17dfd585d59439ecf1c046a3fc9be87cab94efb
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/zealous-shannon-2de8ff
anchor-kind: local
cli-version: 2.1.345
lease-utc: 2026-12-19T18:17:06Z
pid-image: claude.exe
host: compeeto
pid: 15016
session: 6effcc10-37f8-4599-b4fa-eca392bc612a
keepalive: d0053c8e
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: cbfe5ed878d6ae8cebf9abdd681591252f7791f4
anchor-ref: refs/heads/main
base: 0ce348c940c69bc6a66e81c17397d3941ea3ab1a

## Parked

2026-12-14T14:59:51Z brief · item TOOL-dEarlyRed-4 · reason 023e006ef24e memory/builds/dEarlyRed/prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md

2026-12-14T14:59:53Z brief · item TOOL-dEarlyRed-6 · reason 023e006ef24e memory/builds/dEarlyRed/prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md

2026-12-14T15:02:07Z dispatch · item 12d10b81 TOOL-dEarlyRed-4 · reason tools/unattended/gate-guard.js tools/unattended/gate-guard.test.sh tools/unattended/README.md help/slow-suites.md memory/map/generated/symbols.json

2026-12-14T15:02:31Z brief · item TOOL-dEarlyRed-2 · reason 023e006ef24e memory/builds/dEarlyRed/prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md

2026-12-14T15:04:24Z dispatch · item 12d10b81 TOOL-dEarlyRed-2 · reason tools/roles/agents/gov-tester.agent.md tools/roles/agents/gov-prompt-writer.agent.md tools/roles/adopt-roles.test.sh .claude/agents/gov-tester.md .claude/agents/gov-prompt-writer.md AGENTS.md

2026-12-14T15:06:01Z dispatch · item 12d10b81 TOOL-dEarlyRed-6 · reason tools/memory-tree/asbuilt_view.py tools/memory-tree/gen_build_index.py
2026-12-14T15:17:35Z budget · frozen · 7 unit(s) · 18
2026-12-14T15:17:35Z draw · re-dispatch · TOOL-dEarlyRed-2 · 1/18 · 20261214T151735Z-11104d

2026-12-14T15:17:35Z dispatch · item 8de8eda2 TOOL-dEarlyRed-2 · reason tools/roles/agents/gov-tester.agent.md tools/roles/agents/gov-prompt-writer.agent.md tools/roles/adopt-roles.test.sh .claude/agents/gov-tester.md .claude/agents/gov-prompt-writer.md AGENTS.md .governance/instructions.lock
2026-12-14T15:29:01Z draw · re-dispatch · TOOL-dEarlyRed-6 · 2/18 · 20261214T152901Z-4d34e3

2026-12-14T15:29:01Z dispatch · item fd77f9a1 TOOL-dEarlyRed-6 · reason tools/memory-tree/asbuilt_view.py tools/memory-tree/gen_build_index.py memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-6-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-6.md
2026-12-14T15:36:59Z draw · re-dispatch · TOOL-dEarlyRed-4 · 3/18 · 20261214T153659Z-027b14

2026-12-14T15:36:59Z dispatch · item 20b8d1e3 TOOL-dEarlyRed-4 · reason tools/unattended/gate-guard.js tools/unattended/gate-guard.test.sh tools/unattended/README.md help/slow-suites.md memory/map/generated/symbols.json memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-4-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-4.md memory/project/shell-role.txt
2026-12-14T15:47:05Z draw · re-dispatch · TOOL-dEarlyRed-4 · 4/18 · 20261214T154705Z-71d2c7

2026-12-14T15:47:05Z dispatch · item 20b8d1e3 TOOL-dEarlyRed-4 · reason tools/unattended/gate-guard.js tools/unattended/gate-guard.test.sh tools/unattended/README.md help/slow-suites.md memory/map/generated/symbols.json memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-4-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-4.md memory/project/shell-role.txt memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-4-widen-1.md
2026-12-14T15:58:59Z draw · re-dispatch · TOOL-dEarlyRed-2 · 5/18 · 20261214T155859Z-dcb5b0

2026-12-14T15:58:59Z dispatch · item 9079772d TOOL-dEarlyRed-2 · reason tools/roles/agents/gov-tester.agent.md tools/roles/agents/gov-prompt-writer.agent.md tools/roles/adopt-roles.test.sh .claude/agents/gov-tester.md .claude/agents/gov-prompt-writer.md AGENTS.md .governance/instructions.lock memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-2-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-2.md

2026-12-14T16:16:58Z brief · item TOOL-dEarlyRed-1 · reason 023e006ef24e memory/builds/dEarlyRed/prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md

2026-12-14T16:17:01Z brief · item TOOL-dEarlyRed-7 · reason 023e006ef24e memory/builds/dEarlyRed/prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md

2026-12-14T16:19:50Z dispatch · item 187a42c7 TOOL-dEarlyRed-1 · reason tools/run-gates/pass_shell.py tools/run-gates/pass-legs.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md help/pass-legs.md memory/project/shell-role.txt memory/map/features/run-gates.md memory/map/generated/symbols.json memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-1-widen-1.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-1-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-1.md

2026-12-14T16:22:13Z dispatch · item 187a42c7 TOOL-dEarlyRed-7 · reason tools/unattended/replay.py tools/unattended/unattended.test.sh tools/unattended/README.md help/replay.md help/README.md memory/map/features/unattended.md memory/map/generated/symbols.json memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-7-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-7.md
2026-12-14T16:51:33Z draw · re-dispatch · TOOL-dEarlyRed-1 · 6/18 · 20261214T165133Z-6c8eb7

2026-12-14T16:51:33Z dispatch · item 79417e92 TOOL-dEarlyRed-1 · reason tools/run-gates/pass_shell.py tools/run-gates/pass-legs.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md help/pass-legs.md memory/project/shell-role.txt memory/map/features/run-gates.md memory/map/generated/symbols.json memory/map/generated/CARDS.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-1-widen-2.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-1-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-1.md
2026-12-14T17:19:14Z draw · fix-pass · TOOL-dEarlyRed-7 · 7/18 · 20261214T171914Z-3e2dec

2026-12-14T17:19:14Z dispatch · item 7828735c TOOL-dEarlyRed-7 · reason tools/unattended/replay.py tools/unattended/unattended.test.sh tools/unattended/README.md help/replay.md help/README.md memory/map/features/unattended.md memory/map/generated/symbols.json memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-7-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-7.md tools/govkit/usage.toml memory/project/shell-role.txt memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-7-widen-3.md

2026-12-14T17:23:28Z brief · item TOOL-dEarlyRed-5 · reason 023e006ef24e memory/builds/dEarlyRed/prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md

2026-12-14T17:27:08Z dispatch · item 6b7a2ca1 TOOL-dEarlyRed-5 · reason tools/run-gates/attr_cache.py tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md help/bar-attribution.md help/README.md tools/govkit/usage.toml memory/project/shell-role.txt memory/map/features/run-gates.md memory/map/generated/symbols.json memory/map/generated/CARDS.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-widen-4.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-widen-5.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-5.md
2026-12-14T17:59:41Z draw · re-dispatch · TOOL-dEarlyRed-5 · 8/18 · 20261214T175941Z-26e6c7

2026-12-14T17:59:41Z dispatch · item 079361b1 TOOL-dEarlyRed-5 · reason tools/run-gates/attr_cache.py tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md help/bar-attribution.md help/README.md tools/govkit/usage.toml memory/project/shell-role.txt memory/map/features/run-gates.md memory/map/generated/symbols.json memory/map/generated/CARDS.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-widen-4.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-widen-5.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-5.md memory/guides/SESSION-KICKOFF.md
2026-12-14T18:07:51Z draw · fix-pass · TOOL-dEarlyRed-1 · 9/18 · 20261214T180751Z-4de4d3

2026-12-14T18:07:51Z dispatch · item 73cab180 TOOL-dEarlyRed-1 · reason tools/run-gates/run-gates.test.sh

2026-12-14T18:11:02Z brief · item TOOL-dEarlyRed-3 · reason 023e006ef24e memory/builds/dEarlyRed/prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md

2026-12-14T18:13:48Z dispatch · item ef785039 TOOL-dEarlyRed-3 · reason .githooks/pre-push.runlog.test.sh .githooks/pre-push.test.sh tools/branch-reconcile/selftest.py tools/chain-packet.test.sh tools/check-kit-placeholders.test.sh tools/check-spec-tokens.test.sh tools/codebase-map/selftest.py tools/govkit/selftest.py tools/memory-recall/selftest.py tools/memory-tree/check-method-carriers.test.sh tools/memory-tree/merge-rows.test.sh tools/process-monitor/adopt-process-monitor.test.sh tools/process-monitor/selftest.py tools/roles/adopt-roles.test.sh tools/run-gates/run-gates.evidence.test.sh tools/run-gates/run-gates.test.sh tools/run-gates/run-selftests.test.sh tools/runlog/selftest.py tools/unattended/check-brief-recorded.test.sh tools/unattended/check-unattended.test.sh tools/unattended/unattended.test.sh tools/workflows/check-verifier-fanout.test.sh tools/workflows/tier2-review.test.sh memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-literal-sweep.md memory/builds/dEarlyRed/BACKLOG.md memory/gotchas/a-suite-types-a-count-the-tree-grows.md memory/gotchas/INDEX.md memory/map/features/govkit.md memory/project/shell-role.txt memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-widen-6.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-widen-7.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-widen-8.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-3.md
2026-12-14T18:34:32Z draw · re-dispatch · TOOL-dEarlyRed-3 · 10/18 · 20261214T183432Z-839e5e

2026-12-14T18:34:32Z dispatch · item 64fe4eb7 TOOL-dEarlyRed-3 · reason .githooks/pre-push.runlog.test.sh .githooks/pre-push.test.sh tools/branch-reconcile/selftest.py tools/chain-packet.test.sh tools/check-kit-placeholders.test.sh tools/check-spec-tokens.test.sh tools/codebase-map/selftest.py tools/govkit/selftest.py tools/memory-recall/selftest.py tools/memory-tree/check-method-carriers.test.sh tools/memory-tree/merge-rows.test.sh tools/process-monitor/adopt-process-monitor.test.sh tools/process-monitor/selftest.py tools/roles/adopt-roles.test.sh tools/run-gates/run-gates.evidence.test.sh tools/run-gates/run-gates.test.sh tools/run-gates/run-selftests.test.sh tools/runlog/selftest.py tools/unattended/check-brief-recorded.test.sh tools/unattended/check-unattended.test.sh tools/unattended/unattended.test.sh tools/workflows/check-verifier-fanout.test.sh tools/workflows/tier2-review.test.sh memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-literal-sweep.md memory/builds/dEarlyRed/BACKLOG.md memory/gotchas/a-suite-types-a-count-the-tree-grows.md memory/gotchas/INDEX.md memory/map/features/govkit.md memory/project/shell-role.txt memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-widen-6.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-widen-7.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-widen-8.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-3.md memory/map/generated/inventories.json memory/map/generated/MAP.md memory/map/generated/CARDS.md

2026-12-14T18:55:22Z review · item dEarlyRed · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 3 · round-minors 11

2026-12-14T18:57:15Z rescope · item add TOOL-dEarlyRed-8 · reason closing review round 1 H1 (findings 4, 8): the cached-R path of the attributed bar labels a silent red leg INHERITED where a live R run reads DEAD PROBE

2026-12-14T18:57:19Z rescope · item add TOOL-dEarlyRed-9 · reason closing review round 1 H2 (finding 3): the attribution cache can be planted to pass an own regression as INHERITED

2026-12-14T18:57:23Z rescope · item add TOOL-dEarlyRed-10 · reason closing review round 1 H3 (finding 11): gate-guard suite arm GR4 can never fail, its fixture lacking the runner it excludes

2026-12-14T19:37:41Z dispatch · item 10c6f821 TOOL-dEarlyRed-8 · reason tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md help/bar-attribution.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-8.md

2026-12-14T19:38:42Z dispatch · item 10c6f821 TOOL-dEarlyRed-10 · reason tools/unattended/gate-guard.test.sh memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-10-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-10.md
2026-12-14T19:50:36Z draw · re-dispatch · TOOL-dEarlyRed-8 · 11/18 · 20261214T195036Z-09842a

2026-12-14T19:50:36Z dispatch · item 7bd0a9af TOOL-dEarlyRed-8 · reason tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md help/bar-attribution.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-8.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-widen-7.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-widen-8.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-widen-9.md
2026-12-14T20:07:41Z draw · re-dispatch · TOOL-dEarlyRed-8 · 12/18 · 20261214T200741Z-4d83d4

2026-12-14T20:07:41Z dispatch · item 56b5317f TOOL-dEarlyRed-8 · reason tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md help/bar-attribution.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-8.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-widen-7.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-widen-8.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-widen-9.md memory/guides/SESSION-KICKOFF.md

2026-12-14T20:19:35Z dispatch · item 9e285b3f TOOL-dEarlyRed-9 · reason tools/run-gates/attr_cache.py tools/run-gates/run-gates.test.sh tools/run-gates/run-gates.sh tools/run-gates/README.md help/bar-attribution.md memory/builds/dEarlyRed/BACKLOG.md memory/map/generated/symbols.json memory/map/generated/CARDS.md memory/map/generated/MAP.md memory/map/generated/inventories.json memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/guides/SESSION-KICKOFF.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-9-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-9.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-9-widen-9.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-9-widen-10.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-9-widen-11.md
2026-12-14T21:15:18Z draw · review-round · dEarlyRed · 13/18 · 20261214T211518Z-15d145

2026-12-14T21:15:19Z review · item dEarlyRed · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 0 · round-minors 2 · CONVERGED · highs 3 · minors 13 · to units · disposition promote

2026-12-14T21:16:03Z rescope · item add TOOL-dEarlyRed-12 · reason closing review exit, round 2 CONVERGED: round 1 M2, M3 and L3, the suite grant's mediums and low, batched by write set

2026-12-14T21:16:05Z rescope · item add TOOL-dEarlyRed-13 · reason closing review exit, round 2 CONVERGED: round 1 M1, M4 to M8, L1, L2 and round 2 M1, M2, the attribution cache and pass-shell mediums and lows, batched by write set

2026-12-14T21:41:01Z dispatch · item 602ec902 TOOL-dEarlyRed-12 · reason tools/unattended/gate-guard.js tools/unattended/gate-guard.test.sh tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/README.md help/slow-suites.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-12-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-12.md

2026-12-14T21:42:17Z dispatch · item 602ec902 TOOL-dEarlyRed-13 · reason tools/run-gates/pass_shell.py tools/run-gates/pass-legs.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md help/pass-legs.md memory/map/generated/symbols.json memory/map/generated/CARDS.md memory/map/generated/MAP.md memory/map/generated/inventories.json memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-1-acceptance-ledger.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-deviation-18.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-deviation-19.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-13-widen-11.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-13-widen-12.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-13-widen-13.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-13-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-13.md
2026-12-14T22:32:20Z draw · fix-pass · TOOL-dEarlyRed-13 · 14/18 · 20261214T223220Z-57b0ea

2026-12-14T22:32:20Z dispatch · item 8d8111b3 TOOL-dEarlyRed-13 · reason tools/run-gates/run-gates.test.sh memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-13-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-13.md
2026-12-14T22:39:41Z draw · re-dispatch · TOOL-dEarlyRed-12 · 15/18 · 20261214T223941Z-db3b8e

2026-12-14T22:39:41Z dispatch · item 87f6da75 TOOL-dEarlyRed-12 · reason tools/unattended/gate-guard.js tools/unattended/gate-guard.test.sh tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/README.md help/slow-suites.md memory/map/generated/symbols.json memory/map/generated/CARDS.md memory/map/generated/MAP.md memory/map/generated/inventories.json memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-12-1-acceptance-ledger.md memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-12.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-12-widen-12.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-12-widen-13.md memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-12-widen-14.md memory/builds/dEarlyRed/build/2026-12-15-build-TOOL-dEarlyRed-12-widen-12.md memory/builds/dEarlyRed/build/2026-12-15-build-TOOL-dEarlyRed-12-widen-13.md memory/builds/dEarlyRed/build/2026-12-15-build-TOOL-dEarlyRed-12-widen-14.md
2026-12-19T08:40:14Z draw · fix-pass · TOOL-dEarlyRed-9 · 16/18 · 20261219T084014Z-dfef33

2026-12-19T08:40:14Z dispatch · item 9b57870a TOOL-dEarlyRed-9 · reason memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-9-1-acceptance-ledger.md
2026-12-19T08:42:47Z draw · fix-pass · TOOL-dEarlyRed-10 · 17/18 · 20261219T084247Z-b7b647

2026-12-19T08:42:47Z dispatch · item 9b57870a TOOL-dEarlyRed-10 · reason memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-10-1-acceptance-ledger.md
2026-12-19T08:44:52Z draw · re-dispatch · TOOL-dEarlyRed-9 · 18/18 · 20261219T084452Z-817eb3

2026-12-19T08:44:52Z dispatch · item 9b57870a TOOL-dEarlyRed-9 · reason memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-9-1-acceptance-ledger.md

2026-12-19T09:02:11Z decision · item Reconcile with origin/main 16191ff7 cannot commit: memory-hygiene's spec-template check decides the §10 evidence form from git ls-tree HEAD, and in a merge commit HEAD is this branch's tip, which still holds tools/codebase-map/reuse_lookup.py (main retired it at b4199ec1, TOOL-dLinkedLibrary-3), so main's spec TOOL-dLinkedLibrary-116 is graded against the retired form and reds. The resolved merge is saved as tag gov-dEarlyRed-reconcile-tree (3167f804). Options: the owner of tools/memory-tree/check-memory-hygiene.sh grades the cutoff against the index or MERGE_HEAD; or the owner records an override for this one merge commit · reason the defect is in tools/memory-tree, outside this build's write scope, and no hook bypass is allowed

2026-12-19T09:03:39Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug dEarlyRed && bash tools/push-main.sh --land --slug dEarlyRed && bash tools/unattended/unattended.sh --settle dEarlyRed

2026-12-19T09:03:39Z hold · item owner-decision · reason until owner · reaped 364e96a6 · resume none(owner)

2026-12-19T18:17:20Z resume · item dEarlyRed · reason held · keepalive d0053c8e · manual

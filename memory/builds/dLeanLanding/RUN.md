# dLeanLanding - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
units-at-landing: TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 TOOL-dLeanLanding-5
gates-run: unattended-179782720563809317388-64786 bcbef8b9
parked-surfaced: yes
keepalive-reaped: yes
refreshed-at: 5de5f342fef17ab851b9e309c4eb4b304af725ad · park · 0 touching
hold-run: 
hold-streak: 1 · at 89bee747
resume-owed: unattended-resume-dleanlanding · fire 2026-12-21T02:17:44Z
held-at: 2026-12-21T01:47:44Z
hold-reason: every unit is built, merged and folded at VERIFYING; the close bar waits for the node's one full-bar slot, held by another session's full bar, and dGradedGrowth, prepared at 81403975 and not yet on origin/main, lands first
hold-until: probe gate
hold-code: host-degraded
held-from: VERIFYING
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 32e8daf83ac401a8fcbdc73b8cbe7caa505d0432
phase: LANDING
may: none
mode: slug
run-branch: refs/heads/branch/dLeanLanding
anchor-kind: local
cli-version: 2.1.352
lease-utc: 2026-12-21T02:55:57Z
pid-image: claude.exe
host: compeeto
pid: 23288
session: 71f0cd7d-d561-45a0-a406-8b6ec0bf1b80
keepalive: b004a20d
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: 5de5f342fef17ab851b9e309c4eb4b304af725ad
anchor-ref: refs/heads/main
base: 8350e9ec10fd381c65e4621618fc753f25574622

## Parked

2026-12-20T21:04:05Z brief · item TOOL-dLeanLanding-1 · reason 4bfbe682b686 memory/builds/dLeanLanding/prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md

2026-12-20T21:04:07Z brief · item TOOL-dLeanLanding-2 · reason 4bfbe682b686 memory/builds/dLeanLanding/prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md

2026-12-20T21:07:14Z dispatch · item baae6e5f TOOL-dLeanLanding-1 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/README.md tools/unattended/STOPS.template.md memory/guides/UNATTENDED-STOPS.md help/deviation-close.md memory/map/generated/symbols.json memory/map/generated/MAP.md memory/map/generated/CARDS.md memory/map/generated/inventories.json memory/project/code-purpose-pending.txt memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-1-1-acceptance-ledger.md memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-1.md

2026-12-20T21:09:08Z dispatch · item baae6e5f TOOL-dLeanLanding-2 · reason tools/memory-tree/routed_commits.py tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md tools/memory-tree/README.md help/size-caps.md memory/map/generated/symbols.json memory/map/generated/MAP.md memory/map/generated/CARDS.md memory/map/generated/inventories.json memory/project/code-purpose-pending.txt memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-2-1-acceptance-ledger.md memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md
2026-12-20T21:37:12Z budget · frozen · 4 unit(s) · 12
2026-12-20T21:37:12Z draw · re-dispatch · TOOL-dLeanLanding-2 · 1/12 · 20261220T213712Z-ddf791

2026-12-20T21:37:12Z dispatch · item 35cafed2 TOOL-dLeanLanding-2 · reason tools/memory-tree/routed_commits.py tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh tools/run-gates/README.md tools/memory-tree/README.md help/size-caps.md memory/map/generated/symbols.json memory/map/generated/MAP.md memory/map/generated/CARDS.md memory/map/generated/inventories.json memory/project/code-purpose-pending.txt memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-2-1-acceptance-ledger.md memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md memory/guides/SESSION-KICKOFF.md memory/builds/dLeanLanding/README.md memory/LIVE.md memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-2-deviation-1.md memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-2-deviation-2.md
2026-12-20T22:00:10Z draw · fix-pass · TOOL-dLeanLanding-1 · 2/12 · 20261220T220010Z-d11605

2026-12-20T22:00:10Z dispatch · item b032e050 TOOL-dLeanLanding-1 · reason tools/unattended/unattended.sh memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-1-1-acceptance-ledger.md memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-1.md memory/builds/dLeanLanding/README.md memory/LIVE.md memory/project/substitution-fed-loops.txt memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt
2026-12-20T22:01:43Z draw · fix-pass · TOOL-dLeanLanding-2 · 3/12 · 20261220T220143Z-85732f

2026-12-20T22:01:43Z dispatch · item b032e050 TOOL-dLeanLanding-2 · reason tools/run-gates/run-gates.test.sh memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-2-1-acceptance-ledger.md memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md memory/builds/dLeanLanding/README.md memory/LIVE.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt

2026-12-20T22:24:40Z fix-pass · item TOOL-dLeanLanding-1 · reason reds 0 · CONVERGED

2026-12-20T22:24:43Z fix-pass · item TOOL-dLeanLanding-2 · reason reds 0 · CONVERGED

2026-12-20T22:25:09Z brief · item TOOL-dLeanLanding-3 · reason 4bfbe682b686 memory/builds/dLeanLanding/prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md

2026-12-20T22:25:11Z brief · item TOOL-dLeanLanding-4 · reason 4bfbe682b686 memory/builds/dLeanLanding/prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md

2026-12-20T22:29:47Z dispatch · item daf2d179 TOOL-dLeanLanding-3 · reason tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh tools/run-gates/leg_factory.py tools/run-gates/README.md tools/govkit/govkit.py tools/govkit/registry.toml tools/gate-legs.json memory/guides/MERGE-BAR.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json memory/map/generated/MAP.md memory/map/generated/CARDS.md memory/map/generated/inventories.json memory/builds/dLeanLanding/README.md memory/LIVE.md memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-3-1-acceptance-ledger.md memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-3.md

2026-12-20T22:31:19Z dispatch · item daf2d179 TOOL-dLeanLanding-4 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/README.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-4-1-acceptance-ledger.md memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-4.md

2026-12-20T23:46:55Z review · item dLeanLanding · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 1 · round-minors 6
2026-12-20T23:51:09Z draw · fix-pass · TOOL-dLeanLanding-3 · 4/12 · 20261220T235109Z-bb6a1f

2026-12-20T23:51:09Z dispatch · item abc1d255 TOOL-dLeanLanding-3 · reason tools/run-gates/run-gates.test.sh memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-3-1-acceptance-ledger.md memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-3.md memory/builds/dLeanLanding/README.md memory/LIVE.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/project/code-purpose-pending.txt

2026-12-21T00:24:54Z fix-pass · item TOOL-dLeanLanding-3 · reason reds 0 · CONVERGED
2026-12-21T00:28:52Z draw · review-round · dLeanLanding · 5/12 · 20261221T002852Z-99a7cb

2026-12-21T00:28:54Z review · item dLeanLanding · reason verdict CLEAN · blockers 0 · round-highs 0 · round-minors 0 · CONVERGED · highs 0 · minors 5 · to units · disposition promote

2026-12-21T00:29:10Z rescope · item add TOOL-dLeanLanding-5 · reason the closing diff review converged at round 2 with five minors standing from round 1 (M1 M2 L1 L2 L3 of memory/builds/dLeanLanding/reviews/2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md); M8 batches them into one unit

2026-12-21T00:58:48Z brief · item TOOL-dLeanLanding-5 · reason 944bbad6a2d6 memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-brief.md

2026-12-21T01:02:46Z dispatch · item 7c5d1d8e TOOL-dLeanLanding-5 · reason tools/unattended/unattended.test.sh tools/run-gates/run-gates.test.sh tools/run-gates/selftest-budgets.txt memory/gotchas/timestamp-units-mixed-in-one-comparison.md memory/gotchas/INDEX.md memory/map/features/run-gates.md memory/map/generated/CARDS.md memory/map/generated/MAP.md memory/map/generated/inventories.json memory/map/generated/symbols.json memory/builds/dLeanLanding/build/2026-12-21-build-TOOL-dLeanLanding-5-1-acceptance-ledger.md memory/builds/dLeanLanding/spec/2026-12-21-spec-TOOL-dLeanLanding-5.md memory/builds/dLeanLanding/README.md memory/LIVE.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/project/code-purpose-pending.txt

2026-12-21T01:47:45Z hold · item host-degraded · reason until probe gate · reaped 91ad595c · resume unattended-resume-dleanlanding

2026-12-21T01:48:59Z decision · item the durable one-shot restart unattended-resume-dleanlanding (fire 2026-12-21T02:17:44Z) is unfiled: options are the owner approving the scheduler's create tool in this session, or the owner running --resume dLeanLanding by hand once the node's bar slot frees · reason auto mode's permission classifier refused both the scheduler's delete and its create tool; no delegated resolver can grant a tool permission

2026-12-21T02:56:07Z resume · item dLeanLanding · reason held · keepalive b004a20d · manual

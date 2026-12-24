# dOwnedPocket - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-dOwnedPocket-3=OPEN
units-at-landing: TOOL-dOwnedPocket-1 TOOL-dOwnedPocket-2
gates-inherited: 56995f49 product-test contract (tests.product)
gates-run: unattended-179792085911788231681-1371 b41c1f4e
parked-surfaced: yes — the Parked region is empty; no fork was parked, and the owed flagged self-test bar is named in the final report
keepalive-reaped: yes — cron 236a66b8 deleted by CronDelete before the close
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 06954ee8f03e1edd88a55e9092cf74998cacfc91
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/vigilant-swartz-f81614
anchor-kind: local
cli-version: 2.1.353
lease-utc: 2026-12-21T23:36:07Z
pid-image: claude.exe
host: compeeto
pid: 15836
session: cd99cc53-bad1-43dc-9ac1-bcdc95cc98b0
keepalive: 236a66b8
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: 743781bdbfaffc60927c2d522bcbbff459826f26
anchor-ref: refs/heads/main
base: f2236caf4556826f7fb86fa936693bb5442ce288

## Parked

2026-12-22T00:14:09Z dispatch · item 442d0d21 TOOL-dOwnedPocket-1 · reason tools/memory-tree/record_kinds.py tools/memory-tree/README.md memory/builds/dOwnedPocket/spec/2026-12-22-spec-TOOL-dOwnedPocket-1.md memory/builds/dOwnedPocket/build/2026-12-22-build-TOOL-dOwnedPocket-1-1-acceptance-ledger.md

2026-12-22T00:14:25Z brief · item TOOL-dOwnedPocket-1 · reason f9cd36703e09 memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md

2026-12-22T00:49:41Z review · item dOwnedPocket · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 0 · round-minors 9 · CONVERGED · highs 0 · minors 9 · to units · disposition promote

2026-12-22T00:49:53Z rescope · item add TOOL-dOwnedPocket-2 · reason the closing diff review's round 1 exit promotes its 9 confirmed minors (items M1 M2 L1 L2 of memory/builds/dOwnedPocket/reviews/2026-12-22-review-TOOL-dOwnedPocket-1-diff-review-round1.md) into one batched unit, per M4

2026-12-22T01:09:17Z dispatch · item a41518b9 TOOL-dOwnedPocket-2 · reason tools/memory-tree/record_kinds.py memory/builds/dOwnedPocket/spec/2026-12-22-spec-TOOL-dOwnedPocket-2.md memory/builds/dOwnedPocket/build/2026-12-22-build-TOOL-dOwnedPocket-2-1-acceptance-ledger.md

2026-12-22T01:09:18Z brief · item TOOL-dOwnedPocket-2 · reason f9cd36703e09 memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md

# dHeldStamp - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-dHeldStamp-3=OPEN TOOL-dHeldStamp-4=OPEN
units-at-landing: TOOL-dHeldStamp-1 TOOL-dHeldStamp-2
gates-inherited: 5a2644f0 product-test contract (tests.product)
gates-run: unattended-179790926515289017525-530562 45a933e7
parked-surfaced: yes
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: c7ad2bf0696a6dce121498756ba67014088611b2
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/heuristic-mccarthy-5d62e1
anchor-kind: local
cli-version: 2.1.353
lease-utc: 2026-12-21T22:42:27Z
pid-image: claude.exe
host: compeeto
pid: 23500
session: a11466a3-fee9-401d-a2c3-5cd178755532
keepalive: 7005b13a
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: efe3c08f98ba61f1a2e2f5ddc8125a4badcd4fa9
anchor-ref: refs/heads/main
base: f38077162855559c9c2b9ce85cf9c12f4e6a5f20

## Parked

2026-12-21T23:06:21Z brief · item TOOL-dHeldStamp-1 · reason 343aaf3a653e memory/builds/dHeldStamp/prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-brief.md

2026-12-21T23:06:44Z dispatch · item bcfa6acd TOOL-dHeldStamp-1 · reason tools/playbook/positional.py tools/playbook/code_enrich.py tools/playbook/README.md memory/map/generated/symbols.json memory/builds/dHeldStamp/spec/2026-12-22-spec-TOOL-dHeldStamp-1.md memory/builds/dHeldStamp/build/2026-12-22-build-TOOL-dHeldStamp-1-1-acceptance-ledger.md
2026-12-21T23:19:56Z budget · frozen · 1 unit(s) · 6
2026-12-21T23:19:56Z draw · re-dispatch · TOOL-dHeldStamp-1 · 1/6 · 20261221T231956Z-997143

2026-12-21T23:19:56Z dispatch · item bcfa6acd TOOL-dHeldStamp-1 · reason memory/LIVE.md memory/builds/dHeldStamp/README.md

2026-12-21T23:41:58Z rescope · item add TOOL-dHeldStamp-2 · reason the closing diff review's round 1 (memory/builds/dHeldStamp/reviews/2026-12-22-review-TOOL-dHeldStamp-1-closing-diff-round1.md) confirmed one MEDIUM and two LOWs; `doc.build-method#m8-closing-the-build` batches them into one promoted unit

2026-12-21T23:42:06Z review · item dHeldStamp · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 3 · to units · disposition promote

2026-12-22T00:05:34Z brief · item TOOL-dHeldStamp-2 · reason 0aaced51c2c1 memory/builds/dHeldStamp/prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-brief.md

2026-12-22T00:06:01Z dispatch · item 02e2694b TOOL-dHeldStamp-2 · reason tools/playbook/code_enrich.py tools/playbook/README.md memory/gotchas/fixture-value-equals-the-fallback-it-must-tell-apart.md memory/gotchas/INDEX.md memory/map/features/playbook.md memory/map/generated/symbols.json memory/builds/dHeldStamp/spec/2026-12-22-spec-TOOL-dHeldStamp-2.md memory/builds/dHeldStamp/build/2026-12-22-build-TOOL-dHeldStamp-2-1-acceptance-ledger.md memory/LIVE.md memory/builds/dHeldStamp/README.md
2026-12-22T00:17:07Z draw · re-dispatch · TOOL-dHeldStamp-2 · 2/6 · 20261222T001707Z-eaa820

2026-12-22T00:17:07Z dispatch · item 02e2694b TOOL-dHeldStamp-2 · reason memory/builds/dHeldStamp/build/2026-12-22-build-TOOL-dHeldStamp-2-1-acceptance-ledger.md memory/builds/dHeldStamp/README.md memory/LIVE.md
2026-12-22T00:17:25Z draw · re-dispatch · TOOL-dHeldStamp-2 · 3/6 · 20261222T001725Z-878587

2026-12-22T00:17:26Z dispatch · item 02e2694b TOOL-dHeldStamp-2 · reason memory/map/generated/CARDS.md memory/map/generated/MAP.md memory/map/generated/inventories.json memory/builds/dHeldStamp/build/2026-12-22-build-TOOL-dHeldStamp-2-deviation-1.md

# aGoodNeighbour - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
halt-code: repo-state-out-of-mandate
refreshed-at: a030d58b0df7daac535555a8e1aa62ffe3fa8f43 · abort · 0 touching
parked-surfaced: yes
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 050f05d210d727153e40f1a24ea48507de9222b2
phase: ABORTED
may: none
mode: prompt
run-branch: refs/heads/branch/recursing-cerf-107ffb
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-27T14:13:04Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 49452
session: 121e7c99-2624-469b-be1b-e7439b362410
keepalive: 76a251fb
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: a030d58b0df7daac535555a8e1aa62ffe3fa8f43
anchor-ref: refs/heads/main
base: e2dcaf5c249c12c443ceb0c8acdbf295de70b782

## Parked

2026-12-27T14:54:01Z dispatch · item 8bd4d729 TOOL-aGoodNeighbour-1 · reason tools/playbook/tag_index.py tools/playbook/gov_tag.py tools/playbook/tag_bundle.py tools/playbook/README.md help/tags.md memory/map/generated/symbols.json

2026-12-27T14:55:12Z brief · item TOOL-aGoodNeighbour-1 · reason 46f7afdaefa3 memory/builds/aGoodNeighbour/prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-build-brief.md

2026-12-27T16:18:47Z review · item aGoodNeighbour · reason verdict CLEAN · blockers 0 · CONVERGED · highs 0 · minors 0

2026-12-27T16:28:52Z abort · item aGoodNeighbour · reason the branch was cut from local main, which holds the unpushed landings of aNumberedPlace, aKeenWhetstone and aSkippedRung, and their push is the owner's; the lander refuses to publish them. The work is sound and finished: a second run carries the same build folder and the same diff on a branch cut from the advertised tip

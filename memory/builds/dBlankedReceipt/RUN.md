# dBlankedReceipt - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 99e630970d8c2c7590d7b4196579beae7ce42bc2
phase: BUILDING
may: none
mode: prompt
run-branch: refs/heads/branch/focused-blackwell-020491
anchor-kind: local
cli-version: 2.1.345
lease-utc: 2026-12-14T14:40:40Z
pid-image: claude.exe
host: compeeto
pid: 44196
session: ea2bf7e0-7438-4486-bdab-37cf14ce1d12
keepalive: 59a043b4
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: cbfe5ed878d6ae8cebf9abdd681591252f7791f4
anchor-ref: refs/heads/main
base: 2a194c4b1c4945747b380695dcc10ef2b8cd9921

## Parked

2026-12-14T15:12:41Z brief · item DEPL-dBlankedReceipt-1 · reason deadab96da2f memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-1-brief.md

2026-12-14T15:15:59Z dispatch · item 99e63097 DEPL-dBlankedReceipt-1 · reason tools/memory-tree/kit.toml
2026-12-14T15:36:24Z budget · frozen · 2 unit(s) · 8
2026-12-14T15:36:24Z draw · re-dispatch · DEPL-dBlankedReceipt-1 · 1/8 · 20261214T153624Z-0b05de

2026-12-14T15:36:24Z dispatch · item 7ad1bd01 DEPL-dBlankedReceipt-1 · reason memory/builds/dBlankedReceipt/build/2026-12-14-build-DEPL-dBlankedReceipt-1-1-acceptance-ledger.md memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-1.md
2026-12-14T15:38:51Z draw · re-dispatch · DEPL-dBlankedReceipt-1 · 2/8 · 20261214T153851Z-0684ad

2026-12-14T15:38:51Z dispatch · item 7ad1bd01 DEPL-dBlankedReceipt-1 · reason memory/builds/dBlankedReceipt/build/2026-12-14-build-DEPL-dBlankedReceipt-1-1-acceptance-ledger.md memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-1.md tools/memory-tree/kit.toml

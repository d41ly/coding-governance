# dLinkedLibrary - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1
phase: RUNNING
may: PLAY-dClosedLoop-3
mode: slug
run-branch: refs/heads/branch/nifty-jennings-f8bf80
anchor-kind: default-branch
cli-version: 2.1.335
lease-utc: 2026-12-04T17:32:51Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 12752
session: 1f60312d-68a7-4435-8d63-cdaff146e165
keepalive: 91d2066d
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1
anchor-ref: refs/heads/main
base: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1

## Parked

2026-12-04T18:03:15Z dispatch · item 65dc9738 TOOL-dLinkedLibrary-25 · reason memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-25.md
2026-12-04T18:22:46Z budget · frozen · 91 unit(s) · 186
2026-12-04T18:22:46Z draw · re-dispatch · TOOL-dLinkedLibrary-25 · 1/186 · 20261204T182246Z-63b940

2026-12-04T18:22:46Z dispatch · item 65dc9738 TOOL-dLinkedLibrary-25 · reason tools/codebase-map/gen_map.py memory/map/README.md tools/codebase-map/selftest.py tools/codebase-map/map_lib.py tools/memory-tree/backlog.py memory/project/row-duplicates.txt tools/memory-tree/SPEC-TEMPLATE.template.md memory/TEMPLATE-SPEC.md memory/builds/dLinkedLibrary/README.md tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/gotchas.py tools/memory-tree/check-memory-hygiene.sh memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-25.md memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-25-acceptance-ledger.md

2026-12-04T18:25:56Z brief · item TOOL-dLinkedLibrary-25 · reason fda2704a330b memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-build-brief.md
2026-12-04T18:58:20Z draw · re-dispatch · TOOL-dLinkedLibrary-25 · 2/186 · 20261204T185820Z-6405c1

2026-12-04T18:58:20Z dispatch · item c9b0fb8b TOOL-dLinkedLibrary-25 · reason .memory-tree.conf tools/memory-tree/check-memory-hygiene.test.sh
2026-12-04T19:19:39Z draw · re-dispatch · TOOL-dLinkedLibrary-25 · 3/186 · 20261204T191939Z-722749

2026-12-04T19:19:39Z dispatch · item ed387fcd TOOL-dLinkedLibrary-25 · reason memory/guides/SESSION-KICKOFF.md
2026-12-04T19:32:13Z draw · re-dispatch · TOOL-dLinkedLibrary-25 · 4/186 · 20261204T193213Z-7ce454

2026-12-04T19:32:13Z dispatch · item ed387fcd TOOL-dLinkedLibrary-25 · reason memory/guides/SESSION-KICKOFF.md .memory-tree.conf memory/HYGIENE.md memory/TEMPLATE-SPEC.md memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-25-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-25.md memory/guides/ANNOTATION-STYLE.md memory/map/README.md tools/codebase-map/gen_map.py tools/codebase-map/selftest.py tools/memory-tree/ANNOTATION-STYLE.template.md tools/memory-tree/HYGIENE.template.md tools/memory-tree/SPEC-TEMPLATE.template.md tools/memory-tree/backlog.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/gotchas.py

2026-12-04T20:31:32Z dispatch · item c9267c6c TOOL-dLinkedLibrary-18 · reason tools/lib/region.py tools/lib/region.sh tools/lib/region.js tools/lib/resolve-python.test.sh tools/memory-tree/marker-contract.test.sh tools/memory-tree/tree_lib.py tools/memory-tree/gen_build_index.py tools/playbook/render_playbook.py tools/roles/check_roles.py tools/roles/roles_lib.py tools/runlog/prose.py tools/govkit/selftest.py tools/codebase-map/map_lib.py tools/drift-audit/drift_report.py tools/unattended/check-unattended.sh tools/unattended/unattended.sh tools/unattended/lib-unattended.sh skills/session-kickoff/manifest-check.sh tools/hooks/format-guard.js memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-18-acceptance-ledger.md

2026-12-04T20:31:39Z brief · item TOOL-dLinkedLibrary-18 · reason a0afb040bde0 memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md
2026-12-04T21:39:33Z draw · re-dispatch · TOOL-dLinkedLibrary-18 · 5/186 · 20261204T213933Z-934eb8

2026-12-04T21:39:33Z dispatch · item 0868b102 TOOL-dLinkedLibrary-18 · reason .lexicon.conf
2026-12-04T22:37:32Z draw · re-dispatch · TOOL-dLinkedLibrary-18 · 6/186 · 20261204T223732Z-dbda99

2026-12-04T22:37:32Z dispatch · item 0868b102 TOOL-dLinkedLibrary-18 · reason memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json
2026-12-04T22:53:54Z draw · re-dispatch · TOOL-dLinkedLibrary-18 · 7/186 · 20261204T225354Z-36a5cc

2026-12-04T22:53:54Z dispatch · item 0868b102 TOOL-dLinkedLibrary-18 · reason memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-18-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md skills/session-kickoff/manifest-check.sh tools/drift-audit/drift_report.py tools/govkit/selftest.py tools/hooks/format-guard.js tools/lib/region.js tools/lib/region.py tools/lib/region.sh tools/lib/resolve-python.test.sh tools/memory-tree/gen_build_index.py tools/memory-tree/marker-contract.test.sh tools/memory-tree/tree_lib.py tools/playbook/render_playbook.py tools/roles/check_roles.py tools/roles/roles_lib.py tools/runlog/prose.py tools/unattended/check-unattended.sh tools/unattended/lib-unattended.sh tools/unattended/unattended.sh

2026-12-04T23:44:16Z brief · item TOOL-dLinkedLibrary-12 · reason ee6457a06898 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md

2026-12-04T23:56:06Z dispatch · item f4058032 TOOL-dLinkedLibrary-12 · reason tools/memory-tree/annotations.py tools/memory-tree/marker-words.toml .githooks/pre-commit tools/memory-tree/kit.toml tools/memory-tree/README.md help/tags.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-12-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json

2026-12-05T00:36:29Z brief · item TOOL-dLinkedLibrary-12 · reason 8bfd6d18a08b memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md
2026-12-05T00:45:03Z draw · re-dispatch · TOOL-dLinkedLibrary-12 · 8/186 · 20261205T004503Z-eccf67

2026-12-05T00:45:04Z dispatch · item 040db143 TOOL-dLinkedLibrary-12 · reason tools/memory-tree/annotations.py tools/memory-tree/marker-words.toml .githooks/pre-commit tools/memory-tree/kit.toml tools/memory-tree/README.md help/tags.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-12-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json

2026-12-05T01:27:26Z brief · item TOOL-dLinkedLibrary-43 · reason e536de00859e memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-build-brief.md

2026-12-05T01:38:20Z dispatch · item 2470ac2a TOOL-dLinkedLibrary-43 · reason tools/lib/region.py tools/lib/resolve-python.test.sh tools/check-microformats.sh .lexicon.conf tools/govkit/shims.py tools/memory-tree/record_kinds.py tools/playbook/instruction_units.py tools/playbook/render_playbook.py memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-43.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-43-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json
2026-12-05T01:57:36Z draw · re-dispatch · TOOL-dLinkedLibrary-43 · 9/186 · 20261205T015736Z-de97b9

2026-12-05T01:57:36Z dispatch · item 2470ac2a TOOL-dLinkedLibrary-43 · reason memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-43-deviation-432.md

2026-12-05T02:48:15Z brief · item TOOL-dLinkedLibrary-45 · reason 6bf1a08d5871 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-45-build-brief.md

2026-12-05T03:10:18Z dispatch · item 0d791446 TOOL-dLinkedLibrary-45 · reason tools/govkit/govkit.py tools/govkit/selftest.py tools/lib/region.py tools/lib/resolve-python.test.sh .lexicon.conf memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-45.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-45-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json
2026-12-05T03:24:14Z draw · re-dispatch · TOOL-dLinkedLibrary-45 · 10/186 · 20261205T032414Z-b145f5

2026-12-05T03:24:14Z dispatch · item 0d791446 TOOL-dLinkedLibrary-45 · reason memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-45-deviation-452.md

2026-12-05T04:05:25Z brief · item TOOL-dLinkedLibrary-22 · reason 3f5166e0ec36 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-build-brief.md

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

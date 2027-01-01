# aPunctualBrief - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-aPunctualBrief-4=OPEN TOOL-aPunctualBrief-5=OPEN
units-at-landing: TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3
gates-run: unattended-179882516740986127945-3206984 de016708
parked-surfaced: yes, 0 surfaced
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: be4f3e6133498b2edd14c6d01de9f020348351e4
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/brief-record-fix-ddfc21
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2027-01-01T11:56:53Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 54664
session: 161721c5-1c18-4d0e-a249-10f90a3c6d52
keepalive: e4eb8c9c
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: c19b841698949cae7b02cb2477bfb1d532b0559c
anchor-ref: refs/heads/main
base: e49ce6a11dff1be1805beb045ffa29cc16aa7359

## Parked

2027-01-01T12:35:38Z dispatch · item ca9d59cb TOOL-aPunctualBrief-1 · reason tools/unattended/brief_row.py tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/README.md help/commit-checks.md memory/project/shell-role.txt

2027-01-01T12:36:04Z brief · item TOOL-aPunctualBrief-1 · reason 647dab3f5064 memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-unit-brief.md

2027-01-01T13:12:48Z dispatch · item 83a4d207 TOOL-aPunctualBrief-2 · reason tools/roles/handoff.py tools/roles/render_agents.py tools/roles/adopt-roles.test.sh tools/roles/README.md help/roles.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md memory/project/shell-role.txt

2027-01-01T13:12:51Z brief · item TOOL-aPunctualBrief-2 · reason efcb6ec77fb3 memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-2-unit-brief.md

2027-01-01T13:35:25Z dispatch · item 35cc9615 TOOL-aPunctualBrief-3 · reason tools/unattended/brief_row.py tools/unattended/check-brief-recorded.sh tools/unattended/check-brief-recorded.test.sh memory/project/brief-recorded-waiver.txt tools/unattended/PROTOCOL.template.md memory/guides/UNATTENDED-PROTOCOL.md tools/unattended/README.md tools/unattended/.unattended.conf.example help/commit-checks.md memory/project/shell-role.txt

2027-01-01T13:35:28Z brief · item TOOL-aPunctualBrief-3 · reason 4b9e654fa589 memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-3-unit-brief.md
2027-01-01T14:41:38Z budget · frozen · 3 unit(s) · 10
2027-01-01T14:41:38Z draw · fix-pass · TOOL-aPunctualBrief-3 · 1/10 · 20270101T144138Z-2a7a86

2027-01-01T14:41:38Z dispatch · item 4236b71d TOOL-aPunctualBrief-3 · reason tools/unattended/brief_row.py tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/check-brief-recorded.sh tools/unattended/check-brief-recorded.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/README.md help/commit-checks.md tools/roles/handoff.py tools/roles/render_agents.py tools/roles/close_pass.py tools/roles/adopt-roles.test.sh tools/roles/README.md help/roles.md tools/workflows/unattended-build.template.js tools/workflows/unattended-build.js tools/workflows/unattended-build.test.sh tools/improve/improve.py tools/improve/selftest.py memory/project/shell-role.txt

2027-01-01T14:41:45Z fix-pass · item TOOL-aPunctualBrief-3 · reason reds 12

2027-01-01T14:41:48Z brief · item TOOL-aPunctualBrief-3 · reason 0940eec93959 memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-3-fix-round1.md

2027-01-01T15:11:22Z review · item aPunctualBrief · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 1 · round-minors 10

2027-01-01T15:11:28Z fix-pass · item TOOL-aPunctualBrief-3 · reason reds 0 · CONVERGED
2027-01-01T15:26:38Z draw · fix-pass · TOOL-aPunctualBrief-1 · 2/10 · 20270101T152638Z-fdb062

2027-01-01T15:26:38Z dispatch · item 5a325578 TOOL-aPunctualBrief-1 · reason tools/unattended/brief_row.py tools/roles/render_agents.py tools/workflows/README.md tools/workflows/unattended-unit.js tools/workflows/unattended-build.test.sh memory/project/shell-role.txt

2027-01-01T15:26:41Z brief · item TOOL-aPunctualBrief-1 · reason b37c0da6f9e2 memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-fix-round2.md

2027-01-01T15:30:27Z brief · item TOOL-aPunctualBrief-1 · reason 5f555e9f1971 memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-fix-round2.md

2027-01-01T15:47:35Z fix-pass · item TOOL-aPunctualBrief-1 · reason reds 0 · CONVERGED
2027-01-01T15:47:59Z draw · review-round · aPunctualBrief · 3/10 · 20270101T154759Z-e6d0d1

2027-01-01T15:47:59Z review · item aPunctualBrief · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 0 · round-minors 5 · CONVERGED · highs 0 · minors 0
2027-01-01T16:04:05Z draw · fix-pass · TOOL-aPunctualBrief-2 · 4/10 · 20270101T160405Z-63b013

2027-01-01T16:04:05Z dispatch · item de43e727 TOOL-aPunctualBrief-2 · reason tools/roles/adopt-roles.test.sh

2027-01-01T16:04:08Z brief · item TOOL-aPunctualBrief-2 · reason 11a37217618d memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-2-fix-merge.md

2027-01-01T16:11:31Z fix-pass · item TOOL-aPunctualBrief-2 · reason reds 0 · CONVERGED

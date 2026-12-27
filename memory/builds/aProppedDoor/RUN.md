# aProppedDoor - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-aProppedDoor-9=OPEN TOOL-aProppedDoor-10=OPEN TOOL-aProppedDoor-11=OPEN TOOL-aProppedDoor-12=OPEN TOOL-aProppedDoor-13=OPEN TOOL-aProppedDoor-14=OPEN TOOL-aProppedDoor-15=OPEN TOOL-aProppedDoor-16=OPEN
units-at-landing: TOOL-aProppedDoor-1 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-5 TOOL-aProppedDoor-4 TOOL-aProppedDoor-8
gates-run: unattended-179839700595277130085-1190585 4a04001f
parked-surfaced: yes
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: c271627c97ea0bf5015795d92204ac46e5af280d
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/aProppedDoor
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-26T10:20:51Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 19120
session: 6b479739-1863-4042-94e3-1220e2837740
keepalive: 8f6a3604
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f
anchor-ref: refs/heads/main
base: b6ce1ea539aae838f5cdd45623970f3d264f2820

## Parked

2026-12-26T10:49:33Z dispatch · item b6a97039 TOOL-aProppedDoor-1 · reason tools/run-gates/regen.py tools/run-gates/README.md tools/run-gates/run-gates.test.sh tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md help/commit-checks.md memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-26T10:50:23Z dispatch · item b6a97039 TOOL-aProppedDoor-6 · reason tools/runlog/extract.py tools/runlog/selftest.py tools/runlog/README.md help/roles.md memory/map/generated/symbols.json

2026-12-26T10:50:26Z brief · item TOOL-aProppedDoor-1 · reason f3766de816b1 memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-build-brief.md

2026-12-26T10:50:30Z brief · item TOOL-aProppedDoor-6 · reason 6ac943676d98 memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-6-build-brief.md

2026-12-26T11:22:10Z dispatch · item 02627412 TOOL-aProppedDoor-7 · reason tools/runtime/run.py help/runtime.md memory/map/generated/symbols.json

2026-12-26T11:22:15Z brief · item TOOL-aProppedDoor-7 · reason b7ac07d280eb memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-7-build-brief.md

2026-12-26T11:39:22Z dispatch · item 268d5752 TOOL-aProppedDoor-2 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md tools/unattended/SKILL.template.md memory/guides/UNATTENDED-VERBS.md .claude/skills/unattended/SKILL.md tools/template-size-limits.txt tools/memory-tree/gen_build_index.py tools/memory-tree/README.md tools/runlog/extract.py tools/runlog/model.py tools/runlog/selftest.py help/README.md memory/project/shell-role.txt memory/map/generated/symbols.json help/open-build.md

2026-12-26T11:39:26Z brief · item TOOL-aProppedDoor-2 · reason bd2dbd8facae memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-2-build-brief.md

2026-12-26T13:07:05Z dispatch · item 3b2f5b7e TOOL-aProppedDoor-3 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md tools/unattended/STOPS.template.md tools/unattended/SKILL.template.md memory/guides/UNATTENDED-VERBS.md memory/guides/UNATTENDED-STOPS.md .claude/skills/unattended/SKILL.md tools/template-size-limits.txt tools/runtime/lifecycle.py tools/runtime/lifecycle_fixture.py tools/runtime/gate-guard.js tools/runtime/gate-guard.test.sh tools/runtime/run-lease.js tools/runtime/README.md tools/loop/breakpoints.py tools/loop/README.md tools/memory-tree/record-kinds.toml help/runtime.md help/loop.md memory/project/shell-role.txt memory/map/generated/symbols.json help/open-build.md

2026-12-26T13:07:08Z brief · item TOOL-aProppedDoor-3 · reason 557c5b4232d7 memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-3-build-brief.md

2026-12-26T13:51:39Z dispatch · item efe94a2e TOOL-aProppedDoor-5 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/.unattended.conf.example tools/unattended/PROTOCOL.template.md tools/unattended/VERBS.template.md memory/guides/UNATTENDED-PROTOCOL.md memory/guides/UNATTENDED-VERBS.md tools/template-size-limits.txt .githooks/commit-msg .githooks/pre-push .githooks/pre-push.test.sh .unattended.conf memory/guides/SESSION-KICKOFF.md help/commit-checks.md memory/project/date-cutoffs.txt memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-26T13:51:42Z brief · item TOOL-aProppedDoor-5 · reason f846b9a87651 memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-5-build-brief.md

2026-12-26T14:44:12Z dispatch · item 6e65d2f2 TOOL-aProppedDoor-4 · reason skills/session-kickoff/SKILL.md skills/session-kickoff/manifest-check.sh memory/guides/SESSION-KICKOFF.md tools/roles/SKILL.template.md .claude/skills/build/SKILL.md tools/roles/README.md tools/unattended/VERBS.template.md tools/unattended/PROTOCOL.template.md tools/unattended/SKILL.template.md memory/guides/UNATTENDED-VERBS.md memory/guides/UNATTENDED-PROTOCOL.md .claude/skills/unattended/SKILL.md tools/unattended/check-unattended.sh tools/unattended/check-unattended.test.sh help/open-build.md help/roles.md help/parallel-passes.md WIRE-INTO-PROJECT.md memory/builds/aProppedDoor/BACKLOG.md

2026-12-26T14:44:15Z brief · item TOOL-aProppedDoor-4 · reason 1c20185ac957 memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-4-build-brief.md

2026-12-26T15:13:04Z dispatch · item cdaf22dc TOOL-aProppedDoor-8 · reason tools/runtime/stop-guard.js tools/runtime/stop-guard.test.sh tools/unattended/PROTOCOL.template.md tools/unattended/.unattended.conf.example memory/guides/UNATTENDED-PROTOCOL.md memory/guides/SESSION-KICKOFF.md .unattended.conf help/runtime.md memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-26T15:13:07Z brief · item TOOL-aProppedDoor-8 · reason 028192633c46 memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-8-build-brief.md
2026-12-26T15:55:54Z budget · frozen · 8 unit(s) · 20
2026-12-26T15:55:54Z draw · fix-pass · TOOL-aProppedDoor-2 · 1/20 · 20261226T155554Z-92170e

2026-12-26T15:55:54Z dispatch · item 8dae163d TOOL-aProppedDoor-2 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/STOPS.template.md memory/guides/UNATTENDED-STOPS.md tools/runtime/lifecycle.py tools/runtime/lifecycle_fixture.py help/open-build.md help/commit-checks.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/map/generated/symbols.json

2026-12-26T15:56:05Z brief · item TOOL-aProppedDoor-2 · reason c4e71e70139d memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-2-fix-round1.md

2026-12-26T15:56:08Z brief · item TOOL-aProppedDoor-4 · reason a4d989361c04 memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-4-fix-round1.md
2026-12-26T15:57:01Z draw · fix-pass · TOOL-aProppedDoor-7 · 2/20 · 20261226T155701Z-8a8ce5

2026-12-26T15:57:01Z dispatch · item 8dae163d TOOL-aProppedDoor-7 · reason tools/roles/SKILL.template.md .claude/skills/build/SKILL.md tools/unattended/SKILL.template.md .claude/skills/unattended/SKILL.md tools/runtime/run.py help/runtime.md memory/map/generated/symbols.json

2026-12-26T15:57:04Z brief · item TOOL-aProppedDoor-7 · reason bc3367f219e2 memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-7-fix-round1.md

2026-12-26T17:30:13Z fix-pass · item TOOL-aProppedDoor-2 · reason reds 0 · CONVERGED

2026-12-26T17:30:22Z fix-pass · item TOOL-aProppedDoor-7 · reason reds 0 · CONVERGED

2026-12-26T17:30:31Z review · item aProppedDoor · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 7 · round-minors 11
2026-12-26T17:59:48Z draw · review-round · aProppedDoor · 3/20 · 20261226T175948Z-bc3a00

2026-12-26T17:59:48Z review · item aProppedDoor · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 2 · round-minors 16
2026-12-26T18:02:14Z draw · fix-pass · TOOL-aProppedDoor-3 · 4/20 · 20261226T180214Z-9ea408

2026-12-26T18:02:14Z dispatch · item 35e5c269 TOOL-aProppedDoor-3 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/STOPS.template.md memory/guides/UNATTENDED-STOPS.md tools/runtime/lifecycle.py tools/runtime/lifecycle_fixture.py tools/runtime/run.py tools/gate-legs.json tools/govkit/registry.toml tools/memory-tree/gen_build_index.py tools/memory-tree/README.md help/open-build.md help/commit-checks.md help/runtime.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/map/generated/symbols.json

2026-12-26T18:02:19Z brief · item TOOL-aProppedDoor-3 · reason 9998788a941c memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-3-fix-round2.md

2026-12-26T20:20:31Z brief · item TOOL-aProppedDoor-3 · reason 82f3857cc036 memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-3-fix-round3.md
2026-12-26T20:56:05Z draw · fix-pass · TOOL-aProppedDoor-3 · 5/20 · 20261226T205605Z-74dd1e

2026-12-26T20:56:05Z dispatch · item 6a55d834 TOOL-aProppedDoor-3 · reason tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/STOPS.template.md memory/guides/UNATTENDED-STOPS.md tools/runtime/lifecycle.py tools/runtime/lifecycle_fixture.py help/open-build.md help/commit-checks.md help/runtime.md memory/project/shell-role.txt memory/project/spawn-idiom-sites.txt memory/map/generated/symbols.json
2026-12-26T22:09:28Z draw · review-round · aProppedDoor · 6/20 · 20261226T220928Z-afc237

2026-12-26T22:09:28Z review · item aProppedDoor · reason verdict CLEAN WITH FIXES · blockers 0 · round-minors 9 · CONVERGED · highs 0 · minors 0

2026-12-26T22:21:34Z fix-pass · item TOOL-aProppedDoor-3 · reason reds 0 · CONVERGED
2026-12-26T23:09:41Z draw · fix-pass · TOOL-aProppedDoor-4 · 7/20 · 20261226T230941Z-d25776

2026-12-26T23:09:42Z dispatch · item ecf8e8b2 TOOL-aProppedDoor-4 · reason tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/unattended/SKILL.template.md .claude/skills/unattended/SKILL.md skills/session-kickoff/SKILL.md help/open-build.md help/unattended.md

2026-12-26T23:09:46Z brief · item TOOL-aProppedDoor-4 · reason 34075c0aee36 memory/builds/aProppedDoor/prompts/2026-12-27-prompt-TOOL-aProppedDoor-4-fix-guide.md

2026-12-26T23:29:41Z fix-pass · item TOOL-aProppedDoor-4 · reason reds 0 · CONVERGED

2026-12-27T13:49:25Z override · item reuse-probed · reason no gov-reuse-scout ran for this build, so it holds no scout record; the five Tier-2 specs carry a reuse audit their writer took from the code, and the three Tier-1 specs carry none

2026-12-27T19:28:26Z override · item reuse-probed · reason no gov-reuse-scout ran for this build, so it holds no scout record; the five Tier-2 specs carry a reuse audit their writer took from the code, and the three Tier-1 specs carry none

# aHonedEdge - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-aHonedEdge-5=OPEN TOOL-aHonedEdge-6=OPEN TOOL-aHonedEdge-8=OPEN TOOL-aHonedEdge-9=OPEN TOOL-aHonedEdge-15=OPEN
units-at-landing: TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16
hold-run: 
hold-streak: 1 · at 6591973d
resume-owed: none · owner
held-at: 2026-12-28T12:17:19Z
hold-reason: the build is finished, reviewed and green on the full bar at b3dddf40a1, and its branch carries seven other builds from local main that are not on the remote, aNumberedPlace among them, whose push waits for the owner; it lands once they are on the remote's main
hold-until: owner
hold-code: owner-decision
held-from: VERIFYING
parked-surfaced: yes
refreshed-at: f995d2c6ff7ac86718d895d33b4ef5f94141e27a · handoff · 69 touching
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 6591973dfc6bbb565ce543629114b480f2500a21
phase: HELD
may: none
mode: prompt
run-branch: refs/heads/branch/aHonedEdge
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-27T01:02:17Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 20536
session: a061112a-d378-4b0c-862f-f634d7fd3fd3
keepalive: b75aa8d7
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: a030d58b0df7daac535555a8e1aa62ffe3fa8f43
anchor-ref: refs/heads/main
base: b27853ec2fa5e5c54cb26e0f3cd4caf44e3b23d4

## Parked

2026-12-27T02:32:33Z dispatch · item 93702957 TOOL-aHonedEdge-1 · reason tools/improve/prove.py tools/improve/selftest.py tools/improve/kit.toml tools/improve/README.md tools/govkit/registry.toml tools/govkit/usage.toml tools/govkit/subject-pins.tsv tools/gate-legs.json tools/run-gates/selftest-budgets.txt help/improve.md help/README.md WIRE-INTO-PROJECT.md memory/map/features/improve.md memory/guides/SESSION-KICKOFF.md

2026-12-27T02:33:57Z brief · item TOOL-aHonedEdge-1 · reason 02a3d531554d memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-1-spec-brief.md

2026-12-27T04:49:45Z dispatch · item 888ae53f TOOL-aHonedEdge-2 · reason tools/improve/measure.py tools/improve/prove.py tools/improve/selftest.py tools/improve/README.md tools/govkit/usage.toml tools/run-gates/selftest-budgets.txt help/improve.md help/README.md WIRE-INTO-PROJECT.md memory/map/features/improve.md

2026-12-27T04:52:20Z brief · item TOOL-aHonedEdge-2 · reason 551ca29b54f1 memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-2-spec-brief.md

2026-12-27T06:05:59Z dispatch · item 20de7da2 TOOL-aHonedEdge-3 · reason tools/improve/improve.py tools/improve/selftest.py tools/improve/README.md tools/improve/kit.toml tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/kit.toml tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md tools/policy/catalogue.toml tools/policy/presets.toml help/reference/policy.md memory/project/unnamed-keys.txt tools/memory-tree/gen_build_index.py tools/memory-tree/record-kinds.toml tools/govkit/usage.toml tools/govkit/registry.toml tools/gate-legs.json tools/run-gates/selftest-budgets.txt help/improve.md help/README.md WIRE-INTO-PROJECT.md memory/map/features/improve.md

2026-12-27T06:06:10Z brief · item TOOL-aHonedEdge-3 · reason e593da8cec40 memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-3-spec-brief.md

2026-12-27T08:12:16Z dispatch · item 74e3c5cb TOOL-aHonedEdge-4 · reason memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-4-1-trial.py

2026-12-27T08:12:21Z brief · item TOOL-aHonedEdge-4 · reason 79bb88741384 memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-4-spec-brief.md

2026-12-27T15:28:49Z rescope · item add TOOL-aHonedEdge-7 · reason a defect of prove.py met by the trial: it leaves folders in a copy's git folder and so refuses a commit that changed nothing; the trial's verdicts need the repair

2026-12-27T16:07:13Z dispatch · item 0693d490 TOOL-aHonedEdge-7 · reason tools/improve/prove.py tools/improve/selftest.py memory/map/generated/symbols.json

2026-12-27T16:07:19Z brief · item TOOL-aHonedEdge-7 · reason bcc5e666200f memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-7-spec-brief.md

2026-12-27T16:29:57Z brief · item TOOL-aHonedEdge-3 · reason 4fe1917d72f2 memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-3-spec-brief.md

2026-12-27T16:30:01Z brief · item TOOL-aHonedEdge-7 · reason 69a4d13554bf memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-7-spec-brief.md

2026-12-27T22:14:29Z review · item aHonedEdge · reason verdict BLOCKED · blockers 1

2026-12-27T22:15:15Z rescope · item add TOOL-aHonedEdge-10 · reason a repair of the closing review's round 1, which was BLOCKED: its items are named in the unit's brief

2026-12-27T22:15:18Z rescope · item add TOOL-aHonedEdge-11 · reason a repair of the closing review's round 1, which was BLOCKED: its items are named in the unit's brief

2026-12-27T22:15:21Z rescope · item add TOOL-aHonedEdge-12 · reason a repair of the closing review's round 1, which was BLOCKED: its items are named in the unit's brief

2026-12-27T22:37:12Z dispatch · item bf41044c TOOL-aHonedEdge-10 · reason tools/improve/prove.py tools/improve/selftest.py tools/improve/README.md help/improve.md memory/map/generated/symbols.json

2026-12-27T22:37:16Z brief · item TOOL-aHonedEdge-10 · reason e9d998bfc953 memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-10-spec-brief.md

2026-12-27T23:23:27Z dispatch · item e9c023d8 TOOL-aHonedEdge-11 · reason tools/improve/prove.py tools/improve/measure.py tools/improve/improve.py tools/improve/selftest.py tools/improve/README.md help/improve.md memory/map/generated/symbols.json

2026-12-27T23:23:30Z brief · item TOOL-aHonedEdge-11 · reason 823adddc9ce0 memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-11-spec-brief.md

2026-12-28T00:13:07Z dispatch · item 99e72287 TOOL-aHonedEdge-12 · reason tools/improve/improve.py tools/improve/selftest.py tools/improve/README.md help/improve.md help/loop.md memory/map/generated/symbols.json tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md memory/project/shell-role.txt

2026-12-28T00:13:10Z brief · item TOOL-aHonedEdge-12 · reason 7383ab16c041 memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-12-spec-brief.md

2026-12-28T01:07:32Z rescope · item add TOOL-aHonedEdge-13 · reason the fix pass over round 2 of the closing review: its one high, eight medium and one low item, all accepted
2026-12-28T01:07:53Z budget · frozen · 8 unit(s) · 20
2026-12-28T01:07:53Z draw · review-round · aHonedEdge · 1/20 · 20261228T010753Z-0c662e

2026-12-28T01:07:55Z review · item aHonedEdge · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 3 · minors 11 · to units · disposition promote

2026-12-28T01:27:15Z dispatch · item b98aa01e TOOL-aHonedEdge-13 · reason tools/improve/prove.py tools/improve/improve.py tools/improve/selftest.py tools/improve/README.md help/improve.md memory/map/generated/symbols.json

2026-12-28T01:27:17Z brief · item TOOL-aHonedEdge-13 · reason 13e0f30e0f7a memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-13-spec-brief.md

2026-12-28T02:16:56Z rescope · item add TOOL-aHonedEdge-14 · reason round 3 confirmed eleven items and no blocker; the counts 17, 3, 11 do not converge, so the proof for gate files is made simple and strict and the review ends by that decision

2026-12-28T03:03:01Z dispatch · item 34d2c166 TOOL-aHonedEdge-14 · reason tools/improve/prove.py tools/improve/improve.py tools/improve/selftest.py tools/improve/README.md help/improve.md memory/map/generated/symbols.json

2026-12-28T03:03:05Z brief · item TOOL-aHonedEdge-14 · reason e0291e53e619 memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-spec-brief.md

2026-12-28T04:27:04Z decision · item brief item 6: the connections to the Build, Maintain and Review builds of dClosedLoop as each one lands · reason those builds are specced and not built, so there is nothing to connect to · pick TOOL-aHonedEdge-5 names each connection and waits for the three builds

2026-12-28T09:17:18Z rescope · item add TOOL-aHonedEdge-16 · reason the regrading of the trial makes the aimed look lose, and the rule set before it makes the plain order the default

2026-12-28T09:43:14Z dispatch · item a0ad6805 TOOL-aHonedEdge-16 · reason tools/improve/improve.py tools/improve/measure.py tools/improve/selftest.py tools/improve/README.md help/improve.md tools/govkit/usage.toml memory/map/generated/symbols.json

2026-12-28T09:43:17Z brief · item TOOL-aHonedEdge-16 · reason dae845e28114 memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-16-spec-brief.md

2026-12-28T12:14:32Z decision · item the push of this build carries seven other builds of local main, aNumberedPlace among them · reason aNumberedPlace waits for the owner's word, and the lander refuses to publish another build's commits from this run · withheld permission

2026-12-28T12:17:33Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug aHonedEdge && bash tools/push-main.sh --land --slug aHonedEdge && bash tools/unattended/unattended.sh --settle aHonedEdge

2026-12-28T12:17:33Z hold · item owner-decision · reason until owner · reaped b75aa8d7 · resume none(owner)

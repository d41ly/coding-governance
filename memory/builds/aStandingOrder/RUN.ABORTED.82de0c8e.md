# aStandingOrder - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
halt-code: repo-state-out-of-mandate
refreshed-at: ccbb7bf1e83239cf8225a97f2be3ebe1c4787199 · abort · 0 touching
parked-surfaced: yes
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: f9a7dbc02648e888b5f47a00ccb7630fe9e55296
phase: ABORTED
may: none
mode: prompt
run-branch: refs/heads/branch/ecstatic-merkle-4777b5
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-26T01:46:27Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 26680
session: 6b479739-1863-4042-94e3-1220e2837740
keepalive: 1b63234f
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: 04fefcde5c7c891fe1cff6781731507e20a77a59
anchor-ref: refs/heads/main
base: 01c06ed7caaf6ae718055df734dc4f7be5c8401f

## Parked

2026-12-26T02:17:23Z brief · item PLAY-aStandingOrder-1 · reason 567ca062aba6 memory/builds/aStandingOrder/prompts/2026-12-26-prompt-PLAY-aStandingOrder-1-brief.md

2026-12-26T02:22:49Z dispatch · item 4245f99c PLAY-aStandingOrder-1 · reason memory/builds/aStandingOrder/build

2026-12-26T03:01:26Z fix-pass · item PLAY-aStandingOrder-1 · reason reds 29
2026-12-26T03:03:03Z budget · frozen · 1 unit(s) · 6
2026-12-26T03:03:03Z draw · fix-pass · PLAY-aStandingOrder-1 · 1/6 · 20261226T030303Z-e72336

2026-12-26T03:03:04Z dispatch · item 1b0eb676 PLAY-aStandingOrder-1 · reason memory/builds/aStandingOrder/build

2026-12-26T03:06:52Z review · item aStandingOrder · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 9 · round-minors 20
2026-12-26T03:28:50Z draw · review-round · aStandingOrder · 2/6 · 20261226T032850Z-21ae93

2026-12-26T03:28:51Z review · item aStandingOrder · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 6 · round-minors 23

2026-12-26T03:30:24Z fix-pass · item PLAY-aStandingOrder-1 · reason reds 29 · NON-CONVERGENT · to units

2026-12-26T03:31:23Z rescope · item add PLAY-aStandingOrder-5 · reason round 2 of the closing review found faults in the report's plan; unit 1's fix-pass loop ended on a count typed wrongly (29 findings where the verb asks for criteria still red, which was 0), so its repair is a unit of its own

2026-12-26T03:35:39Z brief · item PLAY-aStandingOrder-5 · reason 567ca062aba6 memory/builds/aStandingOrder/prompts/2026-12-26-prompt-PLAY-aStandingOrder-1-brief.md

2026-12-26T03:39:16Z dispatch · item 453aba5b PLAY-aStandingOrder-5 · reason memory/builds/aStandingOrder/build memory/builds/aStandingOrder/BACKLOG.md
2026-12-26T03:57:41Z draw · review-round · aStandingOrder · 3/6 · 20261226T035741Z-632b04

2026-12-26T03:57:41Z review · item aStandingOrder · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 0

2026-12-26T03:57:57Z fix-pass · item PLAY-aStandingOrder-5 · reason reds 0 · CONVERGED

2026-12-26T04:17:24Z abort · item aStandingOrder · reason the branch was cut from local main, which holds aNumberedPlace's unpushed landing; the owner said to stop there, so this run may not publish it. The work is sound and finished: a second run carries the same build folder on a branch cut from the advertised tip

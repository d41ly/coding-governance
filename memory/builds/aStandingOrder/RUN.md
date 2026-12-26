# aStandingOrder - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: PLAY-aStandingOrder-2=OPEN PLAY-aStandingOrder-3=OPEN PLAY-aStandingOrder-4=OPEN PLAY-aStandingOrder-6=OPEN PLAY-aStandingOrder-7=OPEN PLAY-aStandingOrder-8=OPEN PLAY-aStandingOrder-9=OPEN PLAY-aStandingOrder-10=OPEN PLAY-aStandingOrder-11=OPEN PLAY-aStandingOrder-12=OPEN PLAY-aStandingOrder-13=OPEN PLAY-aStandingOrder-14=OPEN PLAY-aStandingOrder-15=OPEN
units-at-landing: PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
gates-run: unattended-17982666608377915422-679468 2db7b354
parked-surfaced: yes
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 7b573ce9420e49576c44c3b60894dbd36b4f1b7a
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/aStandingOrder-land
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-26T04:25:25Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 26680
session: 6b479739-1863-4042-94e3-1220e2837740
keepalive: c5e9dd34
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: ccbb7bf1e83239cf8225a97f2be3ebe1c4787199
anchor-ref: refs/heads/main
base: 7b573ce9420e49576c44c3b60894dbd36b4f1b7a

## Parked

2026-12-26T04:26:16Z review · item aStandingOrder · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 0

2026-12-26T07:14:23Z override · item closing-review-recorded · reason three diff-review rounds stand under reviews/, but they name commits of this build's first run, whose branch could not land; the folder was carried here byte for byte, and what came after round 3 is unreviewed: the landing-trap rows of the report, and the form repairs the first bar asked for, which the acceptance ledger lists

2026-12-26T07:14:24Z override · item reuse-probed · reason a research build that adds no code and no behaviour, so no scout was sent; the recall query and the reused parts are in section 10 of unit 1's spec

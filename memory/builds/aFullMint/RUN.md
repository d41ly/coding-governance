# aFullMint - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: KICK-aFullMint-3=OPEN KICK-aFullMint-4=CLOSED KICK-aFullMint-5=OPEN TOOL-aFullMint-6=OPEN TOOL-aFullMint-7=OPEN
units-at-landing: KICK-aFullMint-2 TOOL-aFullMint-1
gates-run: unattended-179853046102034821769-231744 746ebc76
parked-surfaced: yes
keepalive-reaped: yes
refreshed-at: da038a1a164e22f2ad2d3e3be9a4bad93bcf5021 · park · unlisted
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: a4c9b43f435ad50c52173c13799bf1252d852831
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/sharp-villani-7553ef
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-28T23:22:55Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 24320
session: 102f83e0-803f-41f9-8eac-d8d11bb0c359
keepalive: b8d17838
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: b917efc76fae87c494f6971e1c8de768f9bd03dc
anchor-ref: refs/heads/main
base: acef60b26a495389b13faf3334048689e32351dd

## Parked

2026-12-28T23:49:35Z dispatch · item acef60b2 TOOL-aFullMint-1 · reason tools/govkit/govkit.py tools/govkit/selftest.py memory/map/generated/symbols.json

2026-12-28T23:50:19Z dispatch · item acef60b2 KICK-aFullMint-2 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/manifest-check.test.sh skills/session-kickoff/MANIFEST-TEMPLATE.md tools/push-main.sh WIRE-INTO-PROJECT.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json

2026-12-28T23:50:35Z brief · item TOOL-aFullMint-1 · reason 17a912ce4f56 memory/builds/aFullMint/prompts/2026-12-29-prompt-TOOL-aFullMint-1-unit-brief.md

2026-12-28T23:50:38Z brief · item KICK-aFullMint-2 · reason d81cc63372eb memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-unit-brief.md
2026-12-29T00:55:22Z budget · frozen · 2 unit(s) · 8
2026-12-29T00:55:22Z draw · fix-pass · KICK-aFullMint-2 · 1/8 · 20261229T005522Z-202a63

2026-12-29T00:55:22Z dispatch · item db29e8ee KICK-aFullMint-2 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/manifest-check.test.sh tools/govkit/selftest.py tools/run-gates/selftest-budgets.txt memory/guides/SESSION-KICKOFF.md memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-29T00:55:50Z brief · item KICK-aFullMint-2 · reason 8c954eb77a98 memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-fix-brief.md
2026-12-29T01:38:33Z draw · fix-pass · KICK-aFullMint-2 · 2/8 · 20261229T013833Z-2584ee

2026-12-29T01:38:33Z dispatch · item 850b2fa1 KICK-aFullMint-2 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/manifest-check.test.sh memory/guides/SESSION-KICKOFF.md memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-29T01:38:37Z brief · item KICK-aFullMint-2 · reason 039631b332d1 memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-fix-brief-2.md

2026-12-29T02:11:04Z review · item aFullMint · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 1 · round-minors 6

2026-12-29T02:50:02Z decision · item Which commit vouches for the watched files in check 5 of the kickoff manifest check? · reason options: the newest stamp by date with two more conditions, as the round 2 report proposes; the commit that introduced the stamp HEAD carries, asked only for a watched commit the stamp does not cover; the same commit, always compared. The last turns none of 976 landed commits red, needs the least code and closes KICK-aFullMint-4 · pick the commit that introduced the stamp HEAD carries, its watched files always compared with HEAD's
2026-12-29T02:52:19Z draw · fix-pass · KICK-aFullMint-2 · 3/8 · 20261229T025219Z-10769c

2026-12-29T02:52:19Z dispatch · item 45004d38 KICK-aFullMint-2 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/manifest-check.test.sh tools/run-gates/selftest-budgets.txt memory/guides/SESSION-KICKOFF.md memory/project/shell-role.txt memory/map/generated/symbols.json

2026-12-29T02:52:27Z brief · item KICK-aFullMint-2 · reason 5e2672640b8a memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-fix-brief-3.md
2026-12-29T04:02:31Z draw · review-round · aFullMint · 4/8 · 20261229T040231Z-99d968

2026-12-29T04:02:32Z review · item aFullMint · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 0

2026-12-29T04:17:18Z brief · item TOOL-aFullMint-1 · reason 8024d8e120df memory/builds/aFullMint/prompts/2026-12-29-prompt-TOOL-aFullMint-1-unit-brief.md

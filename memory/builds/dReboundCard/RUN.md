# dReboundCard - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-dReboundCard-1=OPEN TOOL-dReboundCard-2=OPEN TOOL-dReboundCard-3=OPEN TOOL-dReboundCard-4=OPEN TOOL-dReboundCard-5=OPEN KICK-dReboundCard-6=OPEN TOOL-dReboundCard-6=OPEN KICK-dReboundCard-7=OPEN TOOL-dReboundCard-7=OPEN KICK-dReboundCard-8=OPEN TOOL-dReboundCard-8=OPEN TOOL-dReboundCard-9=OPEN TOOL-dReboundCard-10=OPEN
units-at-landing: KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 KICK-dReboundCard-5
hold-run: 
hold-streak: 1 · at 33b28fec
resume-owed: none · owner
held-at: 2026-12-19T08:46:25Z
hold-reason: main at 16191ff7 conflicts with the branch; the resolved reconcile merge is parked at refs/gov/scratch/dReboundCard-resolved-merge (86d1c975), and its commit is refused by pre-commit hygiene check 12 on TOOL-dLinkedLibrary-116's spec, inherited byte-identical from main; the parked decision names the two ways on
hold-until: owner
hold-code: owner-decision
held-from: VERIFYING
parked-surfaced: yes
keepalive-reaped: yes
refreshed-at: 16191ff71dc3347ae990907b0d3de9448000b884 · handoff · 81 touching
gates-run: unattended-17977152440237122520-88029 b4bebdf2
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 25394f5ebf7b2b445cb90bd5ff62f12b92ea0694
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/awesome-goodall-eb8cca
anchor-kind: local
cli-version: 2.1.345
lease-utc: 2026-12-19T19:36:08Z
pid-image: claude.exe
host: compeeto
pid: 12000
session: 98141db0-f9d3-448f-b051-4b9ef41f957d
keepalive: 3e2c117d
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: cbfe5ed878d6ae8cebf9abdd681591252f7791f4
anchor-ref: refs/heads/main
base: 8eb206180fa13319100631ec55f8ba7327cb7551

## Parked

2026-12-14T14:55:31Z brief · item KICK-dReboundCard-1 · reason 61b678140266 memory/builds/dReboundCard/prompts/2026-12-14-prompt-KICK-dReboundCard-1-brief.md

2026-12-14T14:57:45Z dispatch · item e06b829c KICK-dReboundCard-1 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/manifest-check.test.sh help/orientation-card.md memory/guides/SESSION-KICKOFF.md memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-1.md memory/builds/dReboundCard/build

2026-12-14T15:23:15Z brief · item KICK-dReboundCard-2 · reason 61b678140266 memory/builds/dReboundCard/prompts/2026-12-14-prompt-KICK-dReboundCard-1-brief.md

2026-12-14T15:26:43Z dispatch · item 0bcd7fa3 KICK-dReboundCard-2 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/manifest-check.test.sh skills/session-kickoff/RESUME.md help/orientation-card.md memory/builds/dReboundCard/BACKLOG.md memory/map/generated/symbols.json memory/guides/SESSION-KICKOFF.md memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-2.md memory/builds/dReboundCard/build

2026-12-14T16:17:47Z brief · item KICK-dReboundCard-3 · reason 61b678140266 memory/builds/dReboundCard/prompts/2026-12-14-prompt-KICK-dReboundCard-1-brief.md

2026-12-14T16:20:26Z dispatch · item ed8fbf15 KICK-dReboundCard-3 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/manifest-check.test.sh help/orientation-card.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-3.md memory/builds/dReboundCard/build

2026-12-14T17:12:28Z brief · item KICK-dReboundCard-4 · reason 61b678140266 memory/builds/dReboundCard/prompts/2026-12-14-prompt-KICK-dReboundCard-1-brief.md

2026-12-14T17:16:31Z dispatch · item baed25f1 KICK-dReboundCard-4 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/card-store.fixture.sh skills/session-kickoff/manifest-check.test.sh help/orientation-card.md memory/builds/dReboundCard/BACKLOG.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-4.md memory/builds/dReboundCard/build

2026-12-14T18:13:42Z review · item dReboundCard · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 8 · to units · disposition promote

2026-12-14T18:51:17Z brief · item KICK-dReboundCard-5 · reason 7e070cccc19f memory/builds/dReboundCard/prompts/2026-12-14-prompt-KICK-dReboundCard-5-brief.md

2026-12-14T18:56:13Z dispatch · item b9d9d857 KICK-dReboundCard-5 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/manifest-check.test.sh skills/session-kickoff/card-store.fixture.sh help/orientation-card.md memory/gotchas memory/builds/dReboundCard/BACKLOG.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-5.md memory/builds/dReboundCard/build
2026-12-14T19:38:11Z budget · frozen · 5 unit(s) · 14
2026-12-14T19:38:11Z draw · re-dispatch · KICK-dReboundCard-5 · 1/14 · 20261214T193811Z-5f33ef

2026-12-14T19:38:11Z dispatch · item b9d9d857 KICK-dReboundCard-5 · reason skills/session-kickoff/manifest-check.sh skills/session-kickoff/manifest-check.test.sh skills/session-kickoff/card-store.fixture.sh help/orientation-card.md memory/gotchas memory/builds/dReboundCard/BACKLOG.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-5.md memory/builds/dReboundCard/build memory/builds/dReboundCard/README.md memory/map/features/session-kickoff.md

2026-12-19T08:44:51Z decision · item Land dReboundCard over the inherited check-12 red on TOOL-dLinkedLibrary-116's spec, or have dLinkedLibrary's spec writer record its §10 probe result first? · reason options: (a) dLinkedLibrary's spec writer adds the reuse_lookup citation to TOOL-dLinkedLibrary-116 §10 on main, then this run recommits the parked merge 86d1c975 and closes; (b) the owner authorizes the merge commit past pre-commit check 12. Refused to the run: the hook may not be bypassed, and the spec is another build's

2026-12-19T08:46:28Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug dReboundCard && bash tools/push-main.sh --land --slug dReboundCard && bash tools/unattended/unattended.sh --settle dReboundCard

2026-12-19T08:46:28Z hold · item owner-decision · reason until owner · reaped 3e2c117d · resume none(owner)

2026-12-19T19:36:15Z resume · item dReboundCard · reason held · keepalive 3e2c117d · manual

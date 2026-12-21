# dEarlyVerdict - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
landed-by: attended
landed-derived: 5de5f342fef17ab851b9e309c4eb4b304af725ad 5de5f342fef17ab851b9e309c4eb4b304af725ad
asks-at-landing: TOOL-dEarlyVerdict-9=OPEN TOOL-dEarlyVerdict-11=OPEN TOOL-dEarlyVerdict-12=OPEN TOOL-dEarlyVerdict-13=OPEN
units-at-landing: TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 TOOL-dEarlyVerdict-10
hold-run: 
hold-streak: 1 · at 8bc0e029
resume-owed: none · owner
held-at: 2026-12-20T16:00:07Z
hold-reason: the owner answered on 2026-12-20: land without slow suites; red fixes 3 and 5 name the routed-commits selftest, a held leg with no green in the ledger, so the close cannot meet gates-green; the owner's answer approves the landing with that leg owed
hold-until: owner
hold-code: owner-decision
held-from: VERIFYING
parked-surfaced: yes
keepalive-reaped: yes
refreshed-at: 4ee3c011313a5d2ecc30ecb106e1b287dec77e24 · handoff · 0 touching
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 5de5f342fef17ab851b9e309c4eb4b304af725ad
phase: LANDED
may: none
mode: prompt
run-branch: refs/heads/branch/awesome-bouman-d3ec49
anchor-kind: local
cli-version: 2.1.345
lease-utc: 2026-12-20T15:44:37Z
pid-image: claude.exe
host: compeeto
pid: 13828
session: 16d3a7df-8f5c-4bd1-b339-95406fcab09b
keepalive: 91fbafd9
anchor-url: https://github.com/d41ly/coding-governance
anchor-sha: cbfe5ed878d6ae8cebf9abdd681591252f7791f4
anchor-ref: refs/heads/main
base: 527e0c25c343d626cf793e5531dd115abfce5469

## Parked

2026-12-14T15:01:46Z dispatch · item 35c5a841 TOOL-dEarlyVerdict-1 · reason tools/memory-tree/routed_commits.py .githooks/commit-msg tools/memory-tree/transition-audit.test.sh tools/memory-tree/README.md help/red-fix-lane.md

2026-12-14T15:02:17Z brief · item TOOL-dEarlyVerdict-1 · reason 89d8a302e664 memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md
2026-12-14T15:20:14Z budget · frozen · 8 unit(s) · 20
2026-12-14T15:20:14Z draw · re-dispatch · TOOL-dEarlyVerdict-1 · 1/20 · 20261214T152014Z-007aac

2026-12-14T15:20:14Z dispatch · item 35c5a841 TOOL-dEarlyVerdict-1 · reason memory/LIVE.md memory/builds/dEarlyVerdict/README.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md memory/map/generated/symbols.json
2026-12-14T15:29:14Z draw · re-dispatch · TOOL-dEarlyVerdict-1 · 2/20 · 20261214T152914Z-60444c

2026-12-14T15:29:14Z dispatch · item 35c5a841 TOOL-dEarlyVerdict-1 · reason memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-1-1-acceptance-ledger.md memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-1.md

2026-12-14T15:59:11Z dispatch · item a8ca3916 TOOL-dEarlyVerdict-2 · reason tools/memory-tree/deviation_join.py .githooks/pre-commit .githooks/pre-commit.test.sh tools/memory-tree/README.md help/deviation-close.md

2026-12-14T15:59:40Z brief · item TOOL-dEarlyVerdict-2 · reason 89d8a302e664 memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md
2026-12-14T16:13:32Z draw · re-dispatch · TOOL-dEarlyVerdict-2 · 3/20 · 20261214T161332Z-308fe5

2026-12-14T16:13:32Z dispatch · item a8ca3916 TOOL-dEarlyVerdict-2 · reason memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-2-1-acceptance-ledger.md
2026-12-14T16:21:57Z draw · re-dispatch · TOOL-dEarlyVerdict-2 · 4/20 · 20261214T162157Z-1870fe

2026-12-14T16:21:57Z dispatch · item a8ca3916 TOOL-dEarlyVerdict-2 · reason memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-2.md

2026-12-14T16:50:19Z dispatch · item aef96bf9 TOOL-dEarlyVerdict-3 · reason tools/memory-tree/deviation_join.py tools/memory-tree/README.md help/deviation-close.md

2026-12-14T16:50:59Z brief · item TOOL-dEarlyVerdict-3 · reason 89d8a302e664 memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md
2026-12-14T17:02:04Z draw · re-dispatch · TOOL-dEarlyVerdict-3 · 5/20 · 20261214T170204Z-ba9f30

2026-12-14T17:02:04Z dispatch · item aef96bf9 TOOL-dEarlyVerdict-3 · reason memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-3-1-acceptance-ledger.md memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-3.md memory/map/generated/symbols.json

2026-12-14T17:27:22Z dispatch · item e9c5025a TOOL-dEarlyVerdict-4 · reason tools/memory-tree/ratchet.py .githooks/pre-commit .githooks/pre-commit.test.sh tools/memory-tree/README.md help/commit-checks.md help/README.md

2026-12-14T17:27:48Z brief · item TOOL-dEarlyVerdict-4 · reason 89d8a302e664 memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md
2026-12-14T17:31:37Z draw · re-dispatch · TOOL-dEarlyVerdict-4 · 6/20 · 20261214T173137Z-490e4a

2026-12-14T17:31:37Z dispatch · item e9c5025a TOOL-dEarlyVerdict-4 · reason memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-4-1-acceptance-ledger.md memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-4.md
2026-12-14T17:41:13Z draw · re-dispatch · TOOL-dEarlyVerdict-4 · 7/20 · 20261214T174113Z-f4e086

2026-12-14T17:41:13Z dispatch · item e9c5025a TOOL-dEarlyVerdict-4 · reason memory/map/generated/symbols.json memory/LIVE.md memory/builds/dEarlyVerdict/README.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md

2026-12-14T18:00:06Z dispatch · item 3e474b26 TOOL-dEarlyVerdict-5 · reason tools/drift-audit/drift_report.py tools/drift-audit/selftest.py tools/drift-audit/README.md memory/project/drift-pins.txt

2026-12-14T18:00:39Z brief · item TOOL-dEarlyVerdict-5 · reason 89d8a302e664 memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md
2026-12-14T18:10:28Z draw · re-dispatch · TOOL-dEarlyVerdict-5 · 8/20 · 20261214T181028Z-91d49a

2026-12-14T18:10:28Z dispatch · item 3e474b26 TOOL-dEarlyVerdict-5 · reason memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-5-1-acceptance-ledger.md memory/map/generated/symbols.json
2026-12-14T18:17:53Z draw · re-dispatch · TOOL-dEarlyVerdict-5 · 9/20 · 20261214T181753Z-eabf43

2026-12-14T18:17:53Z dispatch · item 3e474b26 TOOL-dEarlyVerdict-5 · reason memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-5.md

2026-12-14T18:36:31Z dispatch · item 768f41dc TOOL-dEarlyVerdict-6 · reason tools/lexicon/lexicon.py tools/lexicon/selftest.py tools/lexicon/README.md .githooks/pre-commit .githooks/pre-commit.test.sh help/commit-checks.md help/README.md

2026-12-14T18:37:17Z brief · item TOOL-dEarlyVerdict-6 · reason 89d8a302e664 memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md
2026-12-14T18:52:41Z draw · re-dispatch · TOOL-dEarlyVerdict-6 · 10/20 · 20261214T185241Z-e39907

2026-12-14T18:52:41Z dispatch · item 768f41dc TOOL-dEarlyVerdict-6 · reason memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-6-1-acceptance-ledger.md memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-6.md memory/map/generated/symbols.json memory/LIVE.md memory/builds/dEarlyVerdict/README.md
2026-12-14T19:01:04Z draw · re-dispatch · TOOL-dEarlyVerdict-6 · 11/20 · 20261214T190104Z-0c36fa

2026-12-14T19:01:04Z dispatch · item 768f41dc TOOL-dEarlyVerdict-6 · reason memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md

2026-12-14T19:31:08Z dispatch · item e04aa7d4 TOOL-dEarlyVerdict-7 · reason tools/memory-tree/ratchet.py tools/memory-tree/kit.toml tools/gate-lint/kit.toml tools/memory-tree/README.md

2026-12-14T19:32:17Z brief · item TOOL-dEarlyVerdict-7 · reason 89d8a302e664 memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md
2026-12-14T19:49:37Z draw · re-dispatch · TOOL-dEarlyVerdict-7 · 12/20 · 20261214T194937Z-b7eecd

2026-12-14T19:49:38Z dispatch · item e04aa7d4 TOOL-dEarlyVerdict-7 · reason memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-7-1-acceptance-ledger.md memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-7.md

2026-12-14T20:23:40Z dispatch · item c199818c TOOL-dEarlyVerdict-8 · reason tools/memory-tree/routed_commits.py tools/playbook/edges.toml .memory-tree.conf memory/guides/SESSION-KICKOFF.md memory/builds/dEarlyVerdict/BACKLOG.md help/tags.md tools/memory-tree/README.md

2026-12-14T20:25:08Z brief · item TOOL-dEarlyVerdict-8 · reason 89d8a302e664 memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md
2026-12-14T20:26:05Z draw · re-dispatch · TOOL-dEarlyVerdict-8 · 13/20 · 20261214T202605Z-3617f4

2026-12-14T20:26:05Z dispatch · item c199818c TOOL-dEarlyVerdict-8 · reason memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-8.md
2026-12-14T20:38:36Z draw · re-dispatch · TOOL-dEarlyVerdict-8 · 14/20 · 20261214T203836Z-eb0b01

2026-12-14T20:38:36Z dispatch · item c199818c TOOL-dEarlyVerdict-8 · reason memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-8-1-acceptance-ledger.md memory/map/generated/symbols.json
2026-12-14T20:53:25Z draw · re-dispatch · TOOL-dEarlyVerdict-8 · 15/20 · 20261214T205325Z-afeffc

2026-12-14T20:53:25Z dispatch · item c199818c TOOL-dEarlyVerdict-8 · reason memory/builds/dEarlyVerdict/README.md

2026-12-14T21:40:09Z review · item dEarlyVerdict · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 0 · round-minors 9 · CONVERGED · highs 0 · minors 9 · to units · disposition promote

2026-12-14T21:44:49Z rescope · item add TOOL-dEarlyVerdict-10 · reason the closing diff review's round 1 converged with eight MEDIUM and one LOW confirmed; M8 promotes the minors batched into one unit, and their write sets do not split into two disjoint sets

2026-12-14T22:33:42Z dispatch · item 7bbf0c02 TOOL-dEarlyVerdict-10 · reason tools/memory-tree/deviation_join.py tools/memory-tree/routed_commits.py tools/memory-tree/ratchet.py tools/drift-audit/selftest.py tools/drift-audit/README.md .githooks/pre-commit .githooks/pre-commit.test.sh tools/govkit/registry.toml tools/gate-legs.json memory/guides/SESSION-KICKOFF.md memory/gotchas/commit-time-diff-blind-to-amend.md memory/gotchas/INDEX.md memory/map/features/memory-tree-hygiene.md memory/map/generated memory/project/shell-role.txt help/deviation-close.md help/red-fix-lane.md help/commit-checks.md tools/memory-tree/README.md

2026-12-14T22:34:36Z brief · item TOOL-dEarlyVerdict-10 · reason 89d8a302e664 memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md

2026-12-19T08:36:20Z decision · item Re-arm the keepalive so the run can resume: the owner cancelled keepalive c7a7cdb2 on 2026-12-19, and --resume refuses (check 59) without a live keepalive id. Options: re-arm a new idle-wake and resume to landing, or leave the run stopped. · reason the owner's own cancel instruction is the latest word, and recreating the job was refused as reversing it; no resolver the mandate delegates may overrule an owner instruction, so only the owner can re-arm it
2026-12-19T08:53:45Z draw · re-dispatch · TOOL-dEarlyVerdict-10 · 16/20 · 20261219T085345Z-0211d0

2026-12-19T08:53:45Z dispatch · item 7bbf0c02 TOOL-dEarlyVerdict-10 · reason memory/builds/dEarlyVerdict/build/2026-12-19-build-TOOL-dEarlyVerdict-10-1-acceptance-ledger.md memory/builds/dEarlyVerdict/build/2026-12-19-build-TOOL-dEarlyVerdict-10-widen-4.md memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-10.md

2026-12-19T11:02:14Z resume · item dEarlyVerdict · reason working · keepalive 8dcc16e5 · manual

2026-12-19T11:59:00Z decision · item add main's commit 9d651247 to ROUTED_COMMIT_WAIVED so this build can land? · reason routed-commits reds in its WHOLE half on 9d651247 alone, a dLinkedLibrary red-fix already on main at 16191ff7 whose subject names ask TOOL-dLinkedLibrary-109, which has no spec; no commit of this build is listed. A push-boundary check over another build's commit is the owner's to waive, and the owner's earlier override named dLinkedLibrary's landing only. Options: waive it by a row in the conf's waiver list, the route main took for c9e179d5 and 469e1649, with no hook bypassed; or wait until main carries its own fix. Recommendation: waive it.

2026-12-19T12:08:29Z decision · item run the close's bar with the held self-tests on, so the fixed routed-commits selftest has its green? · reason red-fix 3 repaired the routed-commits selftest, a held leg with no green in the bar's ledger at or after the fix, and the close's red-fix-seen item reads it OWED until the flagged bar runs it. Only the owner's typed opt-in allows that bar. The arms the fix touched pass when called directly, 40 of 40, 4 of 4 and 10 of 10, but that writes no ledger row. Options: the owner types the opt-in for all suites and the close runs the flagged bar, about an hour and a half on node d; or the build is handed off with owner-decision. Recommendation: the opt-in.

2026-12-19T12:47:08Z decision · item what happens to the retired codebase-map lookup log in the shared git directory, which reds record-kinds? · reason record-kinds reds here and on main 16191ff7 on one entry, the codebase-map folder in the shared git directory, left by the lookup dLinkedLibrary retired; dQuickFold parked its landing on the same red. No commit of this build touches it. The folder is shared by every session on this machine, so moving it is the owner's. Options: move it aside, kept as a backup; or wait until main registers or retires it. Recommendation: move it aside.

2026-12-20T14:48:10Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug dEarlyVerdict && bash tools/push-main.sh --land --slug dEarlyVerdict && bash tools/unattended/unattended.sh --settle dEarlyVerdict

2026-12-20T14:48:10Z hold · item owner-decision · reason until owner · reaped 25a28d86 · resume none(owner)

2026-12-20T14:51:36Z resume · item dEarlyVerdict · reason held · keepalive 55d84144 · manual

2026-12-20T14:55:43Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug dEarlyVerdict && bash tools/push-main.sh --land --slug dEarlyVerdict && bash tools/unattended/unattended.sh --settle dEarlyVerdict

2026-12-20T14:55:43Z hold · item owner-decision · reason until owner · reaped 55d84144 · resume none(owner)

2026-12-20T15:44:43Z resume · item dEarlyVerdict · reason held · keepalive 91fbafd9 · manual

2026-12-20T16:00:09Z handoff · item owner-decision · reason in the run worktree: bash tools/push-main.sh --prepare --slug dEarlyVerdict && bash tools/push-main.sh --land --slug dEarlyVerdict && bash tools/unattended/unattended.sh --settle dEarlyVerdict

2026-12-20T16:00:09Z hold · item owner-decision · reason until owner · reaped 91fbafd9 · resume none(owner)

# dWellOiledMachine - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
refreshed-at: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1 · park · 0 touching
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1
phase: RUNNING
may: PLAY-dClosedLoop-3
mode: slug
run-branch: refs/heads/branch/compassionate-antonelli-90535c
anchor-kind: default-branch
cli-version: 2.1.335
lease-utc: 2026-12-04T17:34:55Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 16844
session: e60f74ec-91c8-4520-be9d-4395b8b3fc51
keepalive: b0caba4b
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1
anchor-ref: refs/heads/main
base: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1

## Parked

2026-12-04T18:18:12Z decision · item TOOL-dWellOiledMachine-32 F7: which process calls write_act_record at the act's exit, carrying the lease holder's session id? · reason options: (a) the supervisor, as unit 6 S4 has it; (b) the supervisor passes the lease holder's session id in the writer's environment; (c) a node-writer arm on the record door like unit 63's for the refs door; (d) the act session writes its own record; (e) the lease-holding session writes it later. Refused: the supervisor has no CLAUDE_CODE_SESSION_ID, so read_mint_authority refuses (a) and (d) under every live lease and no record is written; (b) fakes the identity the door checks (veto 3); (c) widens a landed parent door's mint authority (vetoes 2 and 3); (e) misses the exit S7 and F2 require and needs unit 6 amended

2026-12-04T18:18:18Z decision · item TOOL-dWellOiledMachine-48 F8: as which slug are an item's ack, decision and owner answer posted, and how is an acked or expired item still answered? · reason options: (a) post all three as project, the park posting no ack; (b) post as project and ask dKeptSession to let --mail answer take acked or expired rows; (c) the owner's late answer becomes a new item. Refused: BUILD_SLUG_RE matches project, so read_mailbox reads it as build:project and (a) and (b) fail AC1 and AC2; (c) has no slug that reads the item. No survivor of veto 1; the fix is a mailbox-contract change (read_mailbox testing recipient words before the slug shape), the owner's

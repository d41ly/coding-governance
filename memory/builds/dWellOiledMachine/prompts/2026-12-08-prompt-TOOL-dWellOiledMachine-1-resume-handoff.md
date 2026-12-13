**Serves:** journal TOOL-dWellOiledMachine-1
**Caused-by:** TOOL-dWellOiledMachine-62

# Resume brief — the dWellOiledMachine build run, paused on node a for take-over or a later resume

The owner paused this unattended run on 2026-12-08, after unit 37's pass, so that it can be taken over on another
node or resumed later. Node a held it with `--hold --code host-owner-action --until owner` and reaped its keepalive
`ab128690`. Nothing else holds the run, so a `--resume` from any node takes it over. Read this brief whole. Then
read the charter, `memory/guides/UNATTENDED-PROTOCOL.md`, `memory/guides/UNATTENDED-VERBS.md` and
`memory/guides/BUILD-METHOD.md`.

## Where the run stands

- **Branch.** `branch/compassionate-antonelli-90535c` is pushed to origin. Its tip is the commit that records the hold.
  The run's BASE is `1f80ac236`, and its mandate is the build README at that BASE.
- **Not landed.** Nothing of this build is on `main`. The run lands once, after the last unit and the close (directive
  `land-once-done`, `doc.build-method#m8-closing-the-build`).
- **Built.** 45 units are built, each spec CLOSED (DERIVED from `unattended.sh --status` at `8bd322b3b`). The last
  unit built is TOOL-dWellOiledMachine-87, at `b89d1f857`, with its records at `8bd322b3b`. The draw budget reads 72 of
  258 (PINNED 2026-12-08).
- **Unit 37.** Dispatched at `8bd322b3b`. Its builder handed the spec back before any write (run wf_b4b4e687-1fa), and
  nothing of the unit is committed. The hand-back is answered by
  [the revision brief](2026-12-08-prompt-TOOL-dWellOiledMachine-37-handback-brief.md), which the main loop wrote and
  committed. Its fork F4, the measurement-launcher admission, is already decided by M3 in that brief. Spec 37 is
  back at DEFERRED, rev-4.
- **Parked forks.** The two the run's first hold carried, unit 32's F7 and unit 48's F8, are both resolved in their
  specs. Unit 32 is built and its spec CLOSED. Spec 48 rev-7 resolved F8 by option (d). No parked decision stands.
- **Asks.** TOOL-dWellOiledMachine-62, the mandate's ask, derives DEFERRED until the last unit closes. Ask
  TOOL-dWellOiledMachine-131 is HIGH and is surfaced at the wrap-up, never answered by the run.
- **Untracked file.** Node a's tree holds one untracked file,
  `prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-964-4-spec-writer.md`. It is an orphan from a cancelled pass. Never
  stage it. Another node never sees it.

## Still DEFERRED, in build order

DERIVED at the hold from each spec's status cell. `order: units`.

- 29: 37, 78
- 30: 56, 80, 83, 89
- 31: 8, 92 · 32: 7, 74 · 33: 19 · 34: 30 · 35: 9 · 36: 43, 70 · 37: 45, 66 · 38: 53 · 39: 52 · 40: 4
- 41: 27, 75 · 42: 5, 76 · 43: 48 · 44: 18 · 45: 3 · 46: 47 · 47: 50 · 48: 46 · 49: 49 · 50: 41
- 51: 54 · 52: 42 · 53: 34 · 54: 51, 65 · 55: 24, 81 · 56: 59, 91 · 57: 44 · 58: 29 · 59: 26 · 60: 25
- 61: 28 · 62: 64 · 63: 79 · 64: 84, 85 · 65: 90 · 66: 93, 95 · 67: 94, 96, 98, 99, 100, 101
- 68: 97, 102, 103, 104 · 69: 105, 106, 107, 113 · 70: 108, 114 · 71: 109, 110, 111, 112 · 72: 115
- 73: 116 to 120 · 74: 121 · 75: 122 to 125 · 76: 126
- The harness units, last of all: 968 at 81, then 969, 970, 971, 972, and 973 at 86.

Re-derive this list before acting, as above: it is a snapshot, and the status cells own it.

## The owner's standing directives for this run

- **Never ask the owner.** The run is unattended. A fork resolves by `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, or by `principle.p18` where no
  practice decides it. A fork with no survivor is parked, never asked.
- **Do not narrow.** Build every roster unit and defer none again.
- **Work in parallel.** Build passes in parallel only where their write sets are disjoint and the order allows it.
  Write specs ahead of builds.
- **Harness units last.** Units 968 to 973 build after every other unit.

## Take it over

1. `git fetch origin`. Add a worktree on the run branch under the node's worktree root, tracking
   `origin/branch/compassionate-antonelli-90535c`. Keep the branch name: the run-state file's `run-branch` names it.
2. In that worktree run `python tools/policy/policy.py settings --write .claude/settings.local.json`. Without it the
   spawn guard refuses every Agent and Workflow call for missing harness limits.
3. Schedule the idle-wake first: `CronCreate` every 10 minutes (cron `3-59/10 * * * *`). Each tick runs
   `bash tools/unattended/unattended.sh --wake dWellOiledMachine --keepalive-id <id> < /dev/null`. On `FULL` it runs
   `--resume`, then `--audit`. Then run
   `bash tools/unattended/unattended.sh --resume dWellOiledMachine --keepalive-id <id> < /dev/null`, then
   `--status dWellOiledMachine`. Commit and push the record the resume writes before any other work.
4. Run `/session-kickoff` from the worktree. Route the card to the unit you dispatch next. Re-append the card with
   `bash skills/session-kickoff/manifest-check.sh --card --append --session <sid>`, with the READY base at HEAD, after
   every compaction and before every commit.
5. **Two card stores.** Until this build lands, the commit hooks run the primary tree's code, which reads the legacy
   card file. After every append, and before every spawn or commit, copy
   `<common git dir>/gov/session-bindings/<sid>.md` to `<common git dir>/orientation/<sid>.md`.
6. Write every temporary file under the session's scratchpad, never `/tmp`. A `sleep` chained in a Bash command is
   blocked; poll with a bounded loop instead.

## First: unit 37's spec revision, then its build

1. The revision brief is committed. Render the prompt-writer's handoff:
   `python tools/roles/handoff.py render --role gov-prompt-writer --for gov-spec-writer --build dWellOiledMachine
   --unit TOOL-dWellOiledMachine-37 --input "question=How should the spec writer amend spec 37 so its builder can build
   it at HEAD, per the hand-back brief?" --input prompt=<the revision brief> --part task`. Spawn it with the
   description its stderr prints, with the rendered handoff as the prompt, byte for byte.
2. Render the spec-writer's handoff with `--framed-by <the prompt-writer's agent id>`, and spawn it the same way.
3. Check the spec it returns against the brief's Acceptance yourself. Commit the spec, the brief's two prompt files
   and nothing else, with `Pass: none` and a `Decided:` trailer naming F4. Push.
4. Dispatch unit 37 by the recipe below. Its Files touched now holds `act.py`, `selftest.py` and `spike.py` too.

Unit 78, the other order-29 unit, writes `tools/runtime/resume-tick.sh`, `tools/runtime/supervise.py` and
`tools/unattended/resume-tick.sh`. Its write set is disjoint from 37's unless the revision adds one of those
files, so the two may build in parallel. Unit 6 already built the supervisor and the pid file that stops a second
tick from starting a second supervisor. Tell 78's builder to extend what unit 6 built, never to rebuild it.

## The per-unit recipe node a used

- **Dispatch.** Declare one `--writes` per path in the spec's Files touched, plus `memory/LIVE.md`,
  `memory/backlog/TOOL.md`, the unit's acceptance ledger
  (`build/2026-12-06-build-TOOL-dWellOiledMachine-<n>-acceptance-ledger.md`) and the spec itself. Add the build
  README for one pass at a time only. Run
  `bash tools/unattended/unattended.sh --dispatch dWellOiledMachine --pass TOOL-dWellOiledMachine-<n> --writes ...
  < /dev/null`, in the background, because it takes minutes. Wait for its `dispatch effective` line. A check-49
  refusal on the packet's byte compare has been transient: run `python tools/chain-packet.py --check
  dWellOiledMachine`, then retry once.
- **Flip and route.** Flip the spec's status cell from DEFERRED to INPROGRESS. Run `git restore --staged
  memory/builds/dWellOiledMachine/RUN.md`. Re-route the card to the unit, with the READY base at HEAD. Append it, run
  `--card --boundary --build dWellOiledMachine`, and copy the card store.
- **Facts.** `python tools/roles/handoff.py facts --build dWellOiledMachine --unit TOOL-dWellOiledMachine-<n>
  --input prompt=memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-1-build-brief.md
  --input spec=<spec>`. The spec fact holds the H1, the status line and one parenthesised note. The note carries the
  common rules any earlier args file shows (the wf_b4b4e687-1fa run's args are the latest), plus what changed under
  the spec since its alignment base. Name every unit landed since `0689e7fa` and the moved files.
- **Launch.** `Workflow` with `scriptPath: tools/workflows/unattended-unit.js` and these args: `repo`, `slug`,
  `scratch`, `mode: unattended`, `driver: bash tools/unattended/unattended.sh`, `ground` (the GROUND text of
  `tools/workflows/unattended-build.js` with this node's repo and scratch path),
  `checklist: python tools/memory-tree/gotchas.py --for-diff HEAD~1..HEAD`,
  `passLegs: bash tools/run-gates/pass-legs.sh`, `roles {builder: gov-builder}`, `efforts {builder: high}`,
  `unitId`, `specPath`, `briefPath` (the build brief above) and `facts`. Derive the `agent` line with
  `python tools/roles/handoff.py agents --run <wf id>`.
- **On a commit.** Run `bash tools/run-gates/pass-legs.sh --base <the full sha before the pass> < /dev/null` in the
  background. It reads about 965 s against a 690 s ceiling (PINNED 2026-12-08), an overrun owed at the close.
  Read its `GATE FAIL` blocks, leaving out grandfathered and frozen-record rows.
- **A red.** A product fix is committed alone, carrying `Pass: none` and `Red-fix: <exact leg>` trailers. Check it
  with `python tools/memory-tree/routed_commits.py --red-fix-limits HEAD`. Its record goes in the NEXT commit,
  through `python tools/memory-tree/build_records.py new red-fix`. A records-only red takes
  `python tools/playbook/positional.py pin|shrink` or `python tools/memory-tree/ratchet.py widen unpinned-facts`.
  A widen reason must not repeat the flagged phrase.
- **Records commit.** Stage the records. Run `python tools/memory-tree/gen_build_index.py --write`, retrying while
  it exits 9. Stage the README and spec renders. Run `python tools/playbook/writing_practice.py check` and
  `python tools/playbook/positional.py check`. Copy the card store, commit, and push.
- **A hand-back.** Write a brief in the shape of the 37 brief. Run it through a prompt-writer, then a spec writer, as
  above, then dispatch the unit again. A CLOSED spec is frozen: a later spec carries the correction itself, as 87
  rev-3 did for 63's F1.

## Owed at the close

- **RED-first observation of every new arm,** at the main loop, after the last unit is terminal. Derive the list from
  the `New arm:` lines of the CLOSED specs' section 7.
- **The legs each built unit's section 7 names**, which the full bar runs once.
- **Docs.** The docs leg for unit 6's new verbs, and the stale README line for `read_run_session`.
- **Unverified or unrun.** The first run of `resume-tick.test.sh`, waived by the README's build rule. The
  kill-restart "not a git repository" once-off. The `resetsAt` field that `read_stall_reset` reads, UNVERIFIED.
  The quiesce ceiling, never run. The GH11 slow suite, on the owner's typed `slow suites:` opt-in only.
- **Other builds' reds** the bar still grades: the spec-token hits in `aScoutedSeam`'s DEPL-1 spec and one more.
- **Smaller items.** The runtime `kit.toml`'s `requires_if`. Spec 23's size. The pass-leg overrun above.
- **Interrupts at the hold.** The mailbox is unarmed. `origin/main` moved to `c9e179d51` after BASE, so the
  landing reconciles against it.
- **For the owner at wrap-up:** ask TOOL-dWellOiledMachine-131 (HIGH).

## The close

1. Run `--phase dWellOiledMachine VERIFYING --witness <sha>` and commit.
2. Run `python tools/memory-tree/gotchas.py --for-diff 1f80ac236..HEAD`. Then run the closing review through
   `tools/workflows/tier2-review.js` over the cumulative diff from BASE.
3. Under `LANDER_MODE in-place`: `bash tools/push-main.sh --prepare --slug dWellOiledMachine`, then
   `--authorization dWellOiledMachine`, then `--close dWellOiledMachine`.
4. `bash tools/push-main.sh --land --slug dWellOiledMachine`, then `--landed dWellOiledMachine`, then `--settle`.
5. Reap the keepalive with `CronDelete`, attest `keepalive-reaped` and `parked-decisions-surfaced`, and wrap up.

No node runs the merge bar or a self-test suite inside a pass. The owner decides `GATE_SELFTESTS=1` at the close.

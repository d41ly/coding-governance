**Serves:** journal TOOL-dLinkedLibrary-1
**Caused-by:** TOOL-dLinkedLibrary-1

# Takeover brief — the dLinkedLibrary build run, paused for a take-over or a later resume

This brief hands the unattended build run of `dLinkedLibrary` to whichever session picks it up next, on
any node. The run is HELD, not ended: nothing is discarded, and `--resume` is the way back in.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Once this unit is done, pause this build, then fully reground in its state and prepare it for takeover on another node (or to resume it at a later date) - merge to remote, write a fully oriented handoff on the build state and where to pick the build up.

— the owner, 2026-12-08, during the run, while TOOL-dLinkedLibrary-78 built.

The owner's standing requests of 2026-12-06 still bind the run, verbatim: "Parallel builds: build units
in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's
safe." and "Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their
builds, so specs are ready when a builder frees up."

## The brief

### Where the run stands

- Run branch `branch/nifty-jennings-f8bf80`, pushed to `origin`; the hold commit and the records after it are its tip. The work is
  NOT on `main`: a build lands once, after its last unit, its closing review and the bar (the
  `land-once-done` directive). "Merge to remote" was carried out as every pass merged into the run
  branch and the branch pushed.
- Run state `memory/builds/dLinkedLibrary/RUN.md`: phase `HELD`, code `host-owner-action`, condition
  `owner`, held from `RUNNING`; BASE `1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1`, anchor `refs/heads/main`.
  The keepalive `315bbeb0` is reaped and the lease released.
- Units: DERIVED by `bash tools/unattended/unattended.sh --plan dLinkedLibrary` at the hold commit, 56
  of 94 terminal (52 CLOSED, 4 WONTDO) and 38 `DEFERRED`, every one `READY`. Their order, the plan's own:
  23 42 83 84 85 40 57 58 89 52 53 69 70 59 64 68 74 75 79 80 81 82 86 87 88 90 94 91 92 93 99 95 96 100
  101 97 98 102.
- Main has moved: `origin/main` at `c9e179d51` carries dClosedLoop's ask fold (`ca279c19a`), which revised
  this build's specs for units 1, 3, 4, 8, 13, 20, 22, 23, 24 and 53 against the BASE text. Merging it into
  the run branch conflicts in those specs (save 53), this build's README, `memory/DECISIONS.md` and the
  chain packet prompt; DERIVED by `git merge --no-commit origin/main` at `6c1b71ccd`, then aborted. Units
  1, 3, 4, 8, 13, 20, 22 and 24 were built and CLOSED from their earlier text, so the fold's added scope
  for them stays owed on the open ask rows TOOL-dLinkedLibrary-27, -30, -31, -32, -34, -35 and -36. The
  owner said "Yes, land on main" (override record `2026-12-08-build-TOOL-dLinkedLibrary-1-override-1`)
  and then, shown the conflict, "leave it on branch": the reconcile and the landing wait for this
  run's close.
- Last built this session: TOOL-dLinkedLibrary-77 (`078ba88ad`, merged `d6c870e0a`) and
  TOOL-dLinkedLibrary-78 (`ee5f7c617`, merged by the commit before the hold). Unit 23's spec was
  re-aligned to rev-6 (`43ee97fd2`) and is next to build.

### How to pick it up

1. On the node that takes over: `git fetch origin`, then
   `git worktree add .claude/worktrees/<short-name> branch/nifty-jennings-f8bf80`, and start the
   session in that worktree. Never build in the primary tree.
2. Run `/unattended dLinkedLibrary` and take its Resume path: schedule the idle-wake first
   (`CronCreate`, cron `3-59/10 * * * *`), then `bash tools/unattended/unattended.sh --status dLinkedLibrary`
   and `bash tools/unattended/unattended.sh --resume dLinkedLibrary --keepalive-id <the new id>`. The
   condition `owner` is met on any resume; RUN.md names this node's host and pid, so a resume on
   another node is a take-over of the lease.
3. Run `/session-kickoff` so the card carries this build's task, a READY line at the new HEAD and a
   `## route`; a commit is refused without them.
4. Read `memory/guides/BUILD-METHOD.md` whole and `memory/guides/UNATTENDED-VERBS.md` "The paths, in
   order" before the first pass.

### The per-unit loop this run used

- Align a stale spec ahead of its build: write a rev brief in `prompts/`, commit it, route the card to
  the unit, render a `gov-prompt-writer` handoff with `python tools/roles/handoff.py render --role
  gov-prompt-writer --for gov-spec-writer`, spawn it with the file's marker line and its `## Task`
  section byte-exact, then render the `gov-spec-writer` with `--framed-by <its agent id>` and spawn at
  once, since the card re-keys between render and spawn. Commit the spec and both handoff files.
- Build: write the build brief from the last one, `--dispatch dLinkedLibrary --pass <unit> --writes
  <each Files touched path, the spec and the acceptance ledger>`, flip the spec to `INPROGRESS`, run
  `python3 tools/playbook/positional.py pin <brief>` and `python3 tools/memory-tree/gen_build_index.py
  --write`, commit with the `Pass: none` trailer, push, cut facts with `python tools/roles/handoff.py
  facts --build dLinkedLibrary --unit <unit> --input prompt=<brief> --input spec=<spec>`, and launch
  `tools/workflows/unattended-unit.js` with the last unit's args re-keyed.
- On the builder's return: `bash tools/run-gates/pass-legs.sh --base <passBase>` in its pass tree, then
  `bash tools/unattended/pass-tree.sh --merge dLinkedLibrary --pass <unit> --branch <its branch> --from
  <merge-base>` from a clean run tree, then push.

### What the next units owe

- TOOL-dLinkedLibrary-23, rev-6: the gap is open against `tools/playbook/render_playbook.py`; its forks
  F4 to F6 settled under the delegated mandate. Its F6 moves the `legacy` row of `marker-words.toml`
  into unit 23, so TOOL-dLinkedLibrary-40 needs a re-alignment or a `--rescope` retirement; its F5 makes
  TOOL-dLinkedLibrary-52's S10 and S11 stale.
- TOOL-dLinkedLibrary-85 and -86 build on the CI census reader units 73, 77 and 78 left in
  `tools/memory-tree/adopt_program.py#read_ci_jobs`: probe it at their alignment.
- TOOL-dLinkedLibrary-42's closure and TOOL-dLinkedLibrary-52's revision are open for the owner.

### Reds owed before VERIFYING, inherited by the passes

`install-prefix` (three kit-path sites in `tools/codebase-map/house_index.py`); `govkit selfcheck`
(version constants `tools/check-kit-versions.sh` does not assert); `writing practice` (frozen duplicate
headings in a dBoundRoles prompt); the `loop definition fixtures` budget row, `plants=59` against
`tools/loop/loop_lib.py#PLANTS`; and `dead-path carriers`, the names TOOL-dLinkedLibrary-3's retirement
of `reuse_lookup.py` left in `.governance/install.json`, `help/reuse.md`, `tools/codebase-map/kit.toml`
and a govkit fixture receipt, each owed a repoint or a `memory/project/dead-path-waivers.txt` row.

### Owed at the close

- Each `New arm:` line observed RED then GREEN, for units 2, 3, 10, 37, 47, 63, 71, 72, 73, 76, 77 and 78.
- Unit 2's AC10 benchmark; a re-measure of the `adopt program selftest` budget row; unit 3's
  record-kinds `--check` and docs legs; unit 10's manifest-check ceiling; the stale paragraph of
  `tools/memory-tree/README.md`; the node-local `codebase-map/lookups.jsonl` under the git common dir.
- The close itself, in order: the closing review (`tools/workflows/tier2-review.js`), `--phase
  VERIFYING`, `tools/memory-tree/deviations.py --report`, `--write`, `--check`, `push-main.sh --prepare
  --slug dLinkedLibrary`, `--authorization`, `--close`, `push-main.sh --land --slug dLinkedLibrary`,
  `--landed`, the runlog record, the keepalive reaped, and both attestations.

### Resume interrupts already seen

`--resume` prints three known interrupts: the mailbox unarmed, the remote tip of `origin/main` moved
since BASE, and the ask TOOL-dLinkedLibrary-103.

### Kit defects seen, for the wrap-up

The card's tree cell and `## task` section reset by hooks; the card re-keying between render and spawn;
check 49 pairing a live spec with an untracked path; pass-legs' stale code-purpose list after each new
nested function; pass-legs past its wall limit; a transient exit 9 of the `build README slot contract`
leg; the recall query's crash in `tools/playbook/tag_index.py#load_extractors`; and `python` 3.12 crashes
where `python3` 3.15 runs.

### Acceptance

- The taking-over session's `--resume` reports phase `RUNNING` and names the first unit to build.
- `bash tools/unattended/unattended.sh --plan dLinkedLibrary` lists the 38 units above as `READY`.

### Non-goals

- Landing on `main` before the build completes.

**Serves:** journal TOOL-dWellOiledMachine-10
**Caused-by:** TOOL-dWellOiledMachine-10

# Brief: dWellOiledMachine's build run revises spec 10 past the divergence its builder handed back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 10's builder, dispatched at `f9092c997` (run `wf_cf764103-e98`), built the whole spec but committed nothing:
the pre-commit hook refused the commit with three reds that paths outside the spec's Files touched cause.

- The `codebase-map coverage + freshness` leg: `tools/codebase-map/map_extractors.py#_derive_harness_hooks` keys
  every settings command hook as `<event> <script>`, so once S3 renders one `tools/runtime/dispatch.js` entry per
  event, nine `<event> tools/runtime/dispatch.js` keys are unclaimed, the dossier claims under `memory/map/features/`
  that name a pack's script go stale, and `memory/map/generated/` needs a re-render.
- The `unattended skill wiring` leg: `tools/unattended/adopt-unattended.sh --check` reads only
  `.claude/settings.json`, so it reports the gate-guard hook UNWIRED after the render, and
  `tools/process-monitor/adopt-process-monitor.sh#measure_hook_entries` reads the same file.
- Hygiene check 9: closing the spec makes `memory/LIVE.md`, `memory/backlog/TOOL.md` and the build README stale
  against a fresh render.

The builder also lists suites the change reds at the close: the settings-merge selftest and check-wiring.test.sh as
rewritten, govkit selftest's `check_fragment_wiring` fixture with no `tools/runtime`, the memory-recall,
adopt-unattended.test.sh and check-hook-destinations fixtures that carry no pack fields, and
`tools/settings-merge.kit.toml` declaring `requires = []` while the render needs the runtime kit. It also notes that
push-main and check-wiring's Check H refuse in a live clone until `core.hooksPath` names the trusted copy under the
git common directory, which every worktree of one clone shares. Revise spec 10 so a builder can build and commit it
from its own text.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-10.md`.

1. Fold TOOL-dWellOiledMachine-79's S34 into this unit by the build method's fork rule,
   `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`: a new S-item has
   `_derive_harness_hooks` read `.claude/hook-packs.json` beside the settings file and key each pack
   `<event> <its hook script>`, as it keys a settings hook today, so the dossiers' claims stay live and no
   `dispatch.js` key goes unclaimed; the generated map is re-rendered. Add an acceptance criterion in AC34's form.
   Add `tools/codebase-map/map_extractors.py`, any dossier under `memory/map/features/` the render moves, and the
   files under `memory/map/generated/` to Files touched. Add a hands-off edge to TOOL-dWellOiledMachine-79 naming S34
   as built here, and keep the one to TOOL-dWellOiledMachine-94 as that spec states it.
2. A new S-item has `tools/unattended/adopt-unattended.sh` (its `--check`) and
   `tools/process-monitor/adopt-process-monitor.sh#measure_hook_entries` find a fragment's hook in the pack table
   beside the settings file, as `tools/check-wiring.sh` reads it, and in the settings file where no pack table
   exists. Add both paths to Files touched with an acceptance criterion each.
3. Files touched gains the generated renders a closing commit carries: `memory/LIVE.md`, `memory/backlog/TOOL.md`
   and `memory/builds/dWellOiledMachine/README.md`, named as renders of `tools/memory-tree/gen_build_index.py`.
4. Files touched gains every fixture and descriptor the builder named as red after the change, each with the edit
   that keeps its suite green: `tools/settings-merge.kit.toml` requiring the runtime kit, govkit selftest's
   `check_fragment_wiring` fixture, and the memory-recall, adopt-unattended.test.sh and check-hook-destinations
   fixtures that need pack fields. Confirm each path against the tree; name only paths that exist, or that the
   unit creates.
5. Rollout: state how `core.hooksPath` reaches the trusted copy. It is shared by every worktree of one clone, so it
   moves only when the change lands on the default branch, run by the lander or `check-wiring.sh --fix` in the
   primary tree, and never from a unit worktree. Name the acceptance criterion that observes it.
6. Section 7's leg line gains `codebase-map coverage + freshness`, `unattended skill wiring` and any other leg whose
   guard a path items 1 to 4 add trips. Change nothing else on that line.
7. Bump `rev-9` to `rev-10` once, leave the status word as it is (the main loop owns it), and add one revision-log
   line naming the sections moved and this brief by its file stem. Record the fold in section 8 as a RESOLVED open
   question, in the form spec 14's F5 uses, naming this brief by its file stem.
8. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 10 reads rev-10. An S-item and an acceptance criterion cover the harness-hooks extractor reading the pack
table, and another covers the two adopters' checks. Files touched names `map_extractors.py`, the generated map,
both adopters, the three index renders, `settings-merge.kit.toml` and each red fixture. Rollout names when
`core.hooksPath` moves. Section 7 names the two legs. Section 8 holds the RESOLVED fold, Edges hold the hands-off
to unit 79, and section 9 ends with the rev-10 line. Both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. No change to the design of
S1 to S9 beyond what items 1 to 5 state.

### Limitations

Write only spec 10. Commit nothing: the main loop commits, then dispatches unit 10 and hands its builder the
saved patch `C:/Temp/claude/s/555623870651/scratchpad/TOOL-dWellOiledMachine-10.patch`.

### Reuse

Spec 79's S34 and AC34, the design this unit folds; `tools/check-wiring.sh`'s pack-table read, the seam item 2
extends; spec 14 rev-7's F5, the form of a fork resolved inside the spec.

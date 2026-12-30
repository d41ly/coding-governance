# Fold — aSelfIndexedClose: the deviations of both units, into their specs

**Serves:** research TOOL-aSelfIndexedClose-1 TOOL-aSelfIndexedClose-2
**Caused-by:** TOOL-aSelfIndexedClose-1

## The prompt

> build-records: fold · memory/builds/aSelfIndexedClose/build/2026-12-30-build-TOOL-aSelfIndexedClose-1-deviation-2.md · the spec writer folds it · Hand-off spec-to-code, Risk editorial: the fold rewrites a section
> build-records: fold · memory/builds/aSelfIndexedClose/build/2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-1.md · the spec writer folds it · Hand-off spec-to-code, Risk editorial: the fold rewrites a section
> build-records: fold · memory/builds/aSelfIndexedClose/build/2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-3.md · the spec writer folds it · Hand-off spec-to-code, Risk editorial: the fold rewrites a section

## The brief

### Goal

FOLD: `memory/builds/aSelfIndexedClose/build/2026-12-30-build-TOOL-aSelfIndexedClose-1-deviation-2.md` into the spec of TOOL-aSelfIndexedClose-1, and
`memory/builds/aSelfIndexedClose/build/2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-1.md` and
`memory/builds/aSelfIndexedClose/build/2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-3.md` into the spec of TOOL-aSelfIndexedClose-2.

### Items

1. **TOOL-aSelfIndexedClose-1** — the close renders and stages the views its records move before it commits. Files:
   `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`, and the page or guide that describes the
   close's commit.
2. **TOOL-aSelfIndexedClose-2** — the fold and revision instructions order a brief the renderer takes. Files:
   `tools/workflows/unattended-unit.js`, `tools/workflows/unattended-build.test.sh`, `tools/roles/SKILL.template.md` and its
   render `.claude/skills/build/SKILL.md`, `help/deviation-close.md`, and the test that joins the texts to the renderer.

**Unit 1, what was found**

- `write_ask_views` renders only where the close filed an ask. A green bar's flake record, and a red bar's leg-tail and
  flake records, are staged by `run_leg_records` with no render after them.
- Gov does not see it, because `memory.staged-render` reads `on` in gov's policy file and its pre-commit hook renders into
  the commit. The default is `off`, so every default adopter meets check 69. The driver must not lean on the hook.
- The design: one helper beside `write_close_commit`, which calls `render_index_views own` and prints one line on how it
  went, in the shape `write_ask_views` uses. `write_close_commit` calls it after its nothing-staged return and before its
  commit, so a re-close that changed nothing still commits nothing and leaves a clean tree.
- Under `primary` the close stages and names the commit the operator owes, which meets the same hook. It calls the helper
  too, before its last line.
- A miss is named with its repair and refuses nothing, as at the asks: the commit goes on, and the hook decides.
- No render runs over a dirty input, and no path another process changed is staged. `render_index_views own` holds both.

**Unit 2, what was found**

- `gov-spec-writer` reads `brief.prompt`, `goal`, `items`, `acceptance`, `gates` and `non-goals` as required keys, so the
  renderer is right to refuse, and the two texts are stale: both were written before those keys were required. Every fold
  record committed since then carries `## The prompt`.
- The renderer does not change. A brief with the quoted reason tells the spec writer why it was called.
- The design: both texts order a `## The prompt` section quoting what sent the brief there, the fold verb's own lines for a
  fold and the builder's `why` for a revision, and `## The brief` with its Goal as today and every other sub-head copied
  from the build's brief, naming the ones the renderer requires. The count "four" goes, since the skeleton has grown twice.
- A build that holds two such records makes a render without `--input prompt=` refuse as ambiguous, by design. Both texts
  already pass it, and the build Skill says so for later renders.

### Acceptance

- Unit 1: in the fixture of the view-render arms, whose pre-commit is the generator's `--check` and holds no render of its
  own, a close whose green bar leaves a flake record commits `records(<slug>): close — LANDING` holding that record and the
  views it moved. The tree is clean after it, and the commit passes `--check` in a clean checkout. The arm is RED at
  609c8f78ad with check 69.
- Unit 1: under `primary` the operator's commit of what the close staged passes the same hook. A re-close that changes no
  byte of the record still commits nothing. A dirty input stages no view, and the line names it.
- Unit 2: a brief built from the sections each text names renders for `gov-spec-writer`, and each text names every brief key
  that role requires, read from the role file and never typed in the test. Both are RED at 609c8f78ad.

### Gates

`unattended kit gate`, `unattended skill wiring`, `driver populations`, `check-arms`, `roles catalogue`, `roles render wiring`,
`roles render selftest`, `workflow script syntax`, `lexicon`, `memory hygiene`, and the fast bar. The suites
`unattended.test.sh`, `unattended-build.test.sh` and `adopt-roles.test.sh` run only on the owner's typed opt-in, so each new
arm is observed RED and GREEN by a direct run of the arm.

### Non-goals

- No change to `memory.staged-render`, its default or the pre-commit hook.
- No change to `render_index_views`, to what the renderer requires of a brief, or to any role's `reads`.
- No kit version is raised here: the lander does that at the push.

### Limitations

- `unattended.sh` ships to adopters whose memory-tree kit may be absent; the close there must still commit.
- Bash 5, Git Bash on Windows included, and LF line ends.

### Reuse

`render_index_views own`, `write_ask_views`'s line shape and `derive_index_repair` for unit 1, and the `build_rv_fixture` and
`check_rv_commit` helpers of the suite for its arm. `render_agents.py --selftest` or the fold arms of
`unattended-build.test.sh` for unit 2's.

# Brief — aSelfIndexedClose: an unattended close commits its own record, and a fold brief renders as its instructions say

**Serves:** research TOOL-aSelfIndexedClose-1 TOOL-aSelfIndexedClose-2
**Caused-by:** TOOL-aSelfIndexedClose-1

## The prompt

> Fix two bugs in coding-governance, found by the first real unattended run in SDR.
>
> 1. The close cannot commit its own record. In `tools/unattended/unattended.sh`, `--close` runs the merge bar, and
> `run_leg_records ... verdict_flow.py flakes` writes and stages `memory/builds/<slug>/build/<date>-build-<unit>-flake-1.md`.
> `write_close_commit()` then commits without rendering the build index, so the adopter's pre-commit hook fails with
> `HYGIENE check […] FAILED - generated build index differs from a fresh render` and the close ends at check 69 (exit 2),
> although every Definition-of-Done item was met. Expected: the close renders and stages its own build's views before it
> commits; `render_index_views own` already exists and is used by `write_opening_commit()` and `run_attended_hold()`.
> Confirm first that it still fails on the current `origin/main`.
>
> 2. Two instructions for a fold brief contradict the renderer. `tools/workflows/unattended-unit.js` (the `fold` text) and
> `tools/roles/SKILL.template.md` say that a fold brief has `## The brief` and no `## The prompt`, and list fewer sub-heads
> than needed. `tools/roles/handoff.py render --role gov-spec-writer --input prompt=<that record>` refuses such a brief:
> `brief:prompt` and `brief:items` carry no filled value. Make the instructions and the renderer agree, and check every
> other place that states the same rule.
>
> Done looks like: each fix has a test that was seen failing before the fix and passing after it, the gates that repository
> requires are green, and the work is committed on its branch. Do not push or merge: report the branch and ask the user.

— another session wrote this, the one that started this one, 2026-12-29. `[…]` stands for the number of the check, which a record here cites by name

## The brief

### Goal

Take the smallest change that ends each defect at its cause, in two units that share no file.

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

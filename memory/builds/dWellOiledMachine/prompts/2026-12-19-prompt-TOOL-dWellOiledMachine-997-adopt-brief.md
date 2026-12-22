**Serves:** journal TOOL-dWellOiledMachine-997
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 997 — the review's four minor findings, and the goal ask closed

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The closing diff review's round 1 (`memory/builds/dWellOiledMachine/reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md`) exited CONVERGED with blockers 0, highs 3 and minors 4, disposition promote, to units (run-state review row 2026-12-19). BUILD-METHOD M4's diff-exit rule promotes every confirmed finding: one unit per HIGH, and the MEDIUMs and LOWs batched into one. This unit carries the batch: items M1 (id 2), M2 (id 6), L1 (id 3) and L2 (id 7). It is the build's last unit in build order, so its header closes the goal ask, which is M2's fix: spec 973 and spec 126 are CLOSED with `advances TOOL-dWellOiledMachine-62` and frozen (P19).

### Items

1. Write spec 997: ordered after unit 996, the last unit, Tier-2, base `710b9f0c0`, status SPECCED, `closes TOOL-dWellOiledMachine-62`, with the `**Derived:**` line its siblings carry.
2. M1: `tools/runtime/workspace.py#resolve_build_branch` and `#integrate_unit` read the remote ladder's refusal slot (`facts.resolve_remote(repo)[3]`) and raise `WorkspaceRefused` with that line. `resolve_build_branch` refuses, naming `GOV_DEFAULT_BRANCH`, when a remote exists, the branch is `''` and `<remote>/<bb>` is absent, and keeps the HEAD start only when there is no remote at all. This is the skeptic's corrected fix; the finder's was judged unsound. Fixture plants: a clone with no `origin/HEAD` checked out on a side branch, and a clone with two remotes and no `GOV_REMOTE`, both refused.
3. L1: `#check_sweep_entry` keeps the `_build` entry unless the build is finished (its build lease released, stale or terminal), or `integrate_unit` writes a `_build` record carrying the lease; pick by M3. A sweep-plant case runs `integrate_unit` under `per-unit`, sweeps, and confirms `_build` is kept.
4. M2: the header's `closes` cures the instance. The class gate is a backlog verdict: a CLOSED build holds no ask DEFERRED `until` a unit that is already terminal. Name its home in `tools/memory-tree/backlog.py` beside V10, with an arm seen RED on a planted row. Disposition `new:deferred-ask-outlives-its-until-unit`.
5. L2: the comment at `tools/unattended/adopt-unattended.test.sh` that names the retired `RESUME_SCHEDULE` key family is reworded so spec 28's AC8 probe prints none, and a `memory/gotchas/` class `retired-name-reintroduced-by-a-fix-pass` records that a fix pass can reintroduce a retired name its unit's first pass removed.
6. Acceptance criteria with commands for each item, and §7 `New arm:` lines for every new fixture case and verdict arm.

### Acceptance

- Spec 997 is written with status SPECCED and `closes TOOL-dWellOiledMachine-62`.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no suite runs.

### Non-goals

- No edit to any CLOSED spec (P19), and no edit to `tools/`.
- No finding outside the ones this brief names.

### Limitations

Write only spec 997 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-19. Do not commit: the main loop commits it with its records.

### Reuse

Specs 991, 992 and 993, each a unit added to this build during its run, show the header shape to follow. The review item's Fix and Left-shift paragraphs name the seam; read each cited file at HEAD before designing.

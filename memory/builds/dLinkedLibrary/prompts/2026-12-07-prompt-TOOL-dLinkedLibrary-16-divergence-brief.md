**Serves:** journal TOOL-dLinkedLibrary-16
**Caused-by:** TOOL-dLinkedLibrary-16

# Divergence brief — TOOL-dLinkedLibrary-16, its S4 runs refused by the harness's fact door

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-16.md` (rev-7) to rev-8, so the main loop
can run S4 as written at the run branch's head. Unit 16's build pass committed S1 to S3, S5, S6 and S8, merged at
`669b9c8fb` with its fix at `10a3e85fc`. The main loop then prepared the twelve clones of S4 under `%TEMP%`, each
`k<u><a><n>` at its corpus unit's parent and clean, and rendered the three `with` slots. Two refusals stop S4 as
written.

- `tools/roles/handoff.py facts` refuses an input outside the repository it runs in: `--input prompt=<a path
  outside the clone>` prints `names no file inside the repository` (DERIVED, the main loop's run at the head).
- `tools/workflows/unattended-unit.js` refuses a call without `facts` wherever `roles.builder` travels
  (TOOL-dBoundRoles-13 S6), and it reads no file. So the `with` arm's brief must name a file inside its clone, yet
  S4 writes it outside, so the clone's clean check holds.
- Every clone also needed a local `main` at its `HEAD`: a policy read in a clone with no remote and no `main`
  refuses (`memory.code-languages: refs/heads/main names no commit`), which stopped `render_code_slot` until the
  main loop ran `git branch main HEAD` in each clone. The working tree and its status do not move.
- Each call carries its `facts` inline. The six distinct lists, one per corpus unit and arm, run about 49 to 91
  thousand characters each (DERIVED, `handoff.py facts | wc -c` at the head).

### Items

- **R1 — where the `with` arm's brief sits.** Options: (a) the brief is committed inside the clone, at the unit's
  own brief path, as one commit on the clone's branch made before the clean check, so the status is empty and
  `handoff.py facts` reads it; the record names the parent and that commit as the clone's `HEAD`; (b) the brief
  sits under the clone's git directory, which no status lists, a path `handoff.py facts` may not read as inside the
  repository; (c) the runs drop `roles.builder`, so `facts` is optional, against the charter's roles practice. Settle
  it as a section 8 fork with its mark and the delegated mandate, and restate S4, the section 4 "The runs" table and
  AC6 to the pick. The `without` arm keeps the clone's own brief at the parent.
- **R2 — the local `main`.** S4's clone procedure gains `git branch main HEAD` in each clone before any read, and
  section 5's error states name the refusal it prevents.
- **R3 — the inline facts.** AC6's `cost:` line names the six inline fact lists beside the twelve builder runs.
- Every bare `path:line` cite is re-spelled with a symbol or a section. Write no numeric fact without an id, a
  path#symbol, PINNED or DERIVED on its line. Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the
  lander. List these items and this brief in the section 9 rev-8 line.

### Acceptance

- Unit 16 is at rev-8, `INPROGRESS`, and its section 9 rev-8 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-16` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. S1 to S3, S5, S6 and S8 are built and merged; the main loop runs S4 and writes S7 after this.
- Any spec but unit 16.

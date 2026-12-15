**Serves:** journal TOOL-dLinkedLibrary-86
**Caused-by:** TOOL-dLinkedLibrary-86

# Revision brief — TOOL-dLinkedLibrary-86, rev-4 against the units it repairs as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-86.md` (rev-3) to rev-4 at the run
branch's head `8b3b39a6c`, so its build pass reads every unit it repairs as that unit now stands: each is CLOSED or
WONTDO there. The status stays `DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired
unit retired, carries no row, and if none is left to build, retire the unit instead, as units 57 and 75 were.

### Items

- **R1 — unit 75 retired WONTDO at rev-3.** Its section 8 F2 records why: its predicate prints nothing over `tools`
  and `memory/map`, no `.reuse.toml` part is tracked, and `tools/memory-tree/reuse_entries.py` compares each part's
  tag exactly with its stem. S10 to S13, which correct 75's predicate, rewrite, plant and ledger, and S31 and S32,
  which correct its recall line, re-decide on that: a row whose repaired code was never built carries no row.
- **R2 — unit 80 is CLOSED at rev-5.** It built only S11, S19 and S20 and held the rest; S14 to S32, which correct
  80's rows and criteria, re-read against 80 as built and its acceptance ledger: a correction to a row 80 held or
  dropped has no subject.
- **R3 — units 64, 74, 76 to 79, 84 and 85 are CLOSED.** Re-read each row that corrects one of them against its code
  and acceptance ledger at the head, and say for each whether the defect it names is still there.
- **R4 — the mirrors.** The Edges block names units 90 and 91 as hands-off; say whether each still reads true of what
  this revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-4 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 86 is at rev-4, or WONTDO with its retirement recorded in section 8; its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-86` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 86; a mirror it moves is named in the return.

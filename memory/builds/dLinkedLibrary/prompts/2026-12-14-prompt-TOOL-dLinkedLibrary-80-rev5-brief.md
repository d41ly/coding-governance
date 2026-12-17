**Serves:** journal TOOL-dLinkedLibrary-80
**Caused-by:** TOOL-dLinkedLibrary-80

# Revision brief — TOOL-dLinkedLibrary-80, rev-5 after unit 75's retirement and unit 74's close

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-80.md` (rev-4) to rev-5 at the run
branch's head `7834c75f9`. Rev-4 keeps S5, S6, S11, S14, S19 and S20; two of the units it leans on have since moved. The
status stays `DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired unit retired,
carries no row, and if none is left to build, retire the unit instead, as units 57 and 75 were.

### Items

- **R1 — unit 75 retired WONTDO at rev-3.** Its section 8 F2 records why: the AC1 predicate prints nothing over
  `tools` and `memory/map`, no `.reuse.toml` part is tracked under `memory/map`, and
  `tools/memory-tree/reuse_entries.py` already compares each part's tag exactly with its stem. Rev-4's S5, S6 and
  AC3 wait on a pass of unit 75 that will not run, and its consumes-from bullet names a scratch plant 75 no longer
  has. Re-decide each of those rows on the tree as it stands.
- **R2 — unit 74 is CLOSED, merged at `7834c75f9`.** Its S14 built the `refile-later-date` plant
  (`tools/memory-tree/reuse_entries.py#check_refile_plant`) that rev-4's S14 tips; read it as built and re-read S14.
- **R3 — every other row.** Re-observe S11, S19, S20 and each criterion at `7834c75f9`: a criterion already green there
  carries no row. Say whether unit 86's consumes-from-80 bullet still reads true, and name a moved mirror in the
  return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-5 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 80 is at rev-5, or WONTDO with its retirement recorded in section 8; its section 9 rev-5 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-80` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 80; a mirror it moves is named in the return.

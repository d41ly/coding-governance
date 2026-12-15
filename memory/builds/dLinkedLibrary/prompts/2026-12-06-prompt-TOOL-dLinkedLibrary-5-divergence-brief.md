**Serves:** journal TOOL-dLinkedLibrary-5
**Caused-by:** TOOL-dLinkedLibrary-5

# Revision brief — TOOL-dLinkedLibrary-5, the build cell its build pass handed back

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md` (rev-4) to rev-5 so its
build pass can build it as written, and revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md`
(rev-4) to rev-5 so it no longer owns what moves. The pass, workflow run `wf_a5f8afe0-045` at base `b0627f850`,
committed nothing and returned a divergence; it saved its draft as a patch in the run's scratch directory.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it
as an §8 item RESOLVED (agent) with its fork record. Unit 5's status stays `INPROGRESS`; unit 52's stays
`DEFERRED`.

### Items

- **D1 — the `<build>` cell links a README that is not there.** §4 Evidence says `memory/builds/<slug>/README.md`
  exists for each build the log's ids name; at `b0627f850` the live log names three builds with no tracked
  README (`git ls-files memory/builds/<slug>/README.md` prints nothing for `aTaperedSluice`, `aWarmedTether`
  and `bQuiltedLantern`). Built as S3 states, `memory/views/holds-now.md` carries broken relative links and
  the pre-commit hook's hygiene check 2 refuses the commit. Fold unit 52's S25 (id 23, R27) into unit 5's S3:
  the cell links only where `memory/builds/<slug>/README.md` is tracked, else prints the bare slug. Correct
  §4 Evidence, give AC1 (or a new fixture case under S6) a row whose build has no README, and re-point
  unit 5's §3 Edges bullet that hands the cell off to unit 52.
- **D2 — unit 52 gives S25 up.** Retire unit 52's S25 as moved to TOOL-dLinkedLibrary-5, drop it from
  every criterion that observes it (AC13 names it) without renumbering the other items, and re-point
  unit 52's `consumes-from TOOL-dLinkedLibrary-5` edge and Files touched line so neither claims the cell.
- List the items and this brief in each spec's §9 rev-5 line. Cite code as `path#symbol` or blob-pinned,
  never a bare `path:line`. Write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line.

### Acceptance

- Unit 5 is at rev-5 with D1 folded; unit 52 is at rev-5 with D2 folded; each §9 line names this brief.
- `python tools/check-spec-tokens.py` resolves both specs' names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-52`
  admits both.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py`, `python tools/playbook/positional.py check` and
`python tools/playbook/writing_practice.py check pinned-facts`. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Any spec but units 5 and 52, and any item of unit 52 but S25.

**Serves:** journal TOOL-dLinkedLibrary-24
**Caused-by:** TOOL-dLinkedLibrary-24

# Revision brief — TOOL-dLinkedLibrary-24 rev-5, the kit-version bump dropped and the docs owed stated

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md` (rev-4, `6b5d392e5`) so
its builder can build it as written. The builder's pass at `0d2df5f36` returned a DIVERGENCE: the spec
bumps the memory-tree kit version on the branch, which the lander mints instead. Fold the two items below
and nothing else. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent) with its fork record. The status stays `INPROGRESS`.

### Items

- **K1 — the kit-version bump leaves the branch.** `tools/push-main.sh`'s head comment
  (TOOL-aMendedFleet-65) says kit versions are minted at landing and a branch owes no bump, and this
  run's `Decided:` trailer on `1adac31e6` sends every spec that bumps one on the branch back for revision.
  Specs TOOL-dLinkedLibrary-12, -22 and -45 made the same fold; read how each worded it. §4 "Files
  touched" drops `tools/memory-tree/check-memory-hygiene.sh` and `KIT_MEMORY_TREE_VERSION`; §4
  "Migration" says the lander mints the version that announces the retired `--declares`; §3 names the
  bump as out of scope. For §7, drop `kit version markers` and `branch-guard self-test` only where the
  bump or `check-memory-hygiene.sh` was the sole reason a leg is listed: read which guard each remaining
  touched file trips (`tools/gate-legs.json`, generated) and keep a leg any of them still trips.
- **K2 — the docs this unit owes.** §5 says no page under `help/` covers bug classes, while `--observe`
  is a new user-facing flag and `--declares` a retired one. `gotchas.py` has no `[[usage]]` row in
  `tools/govkit/usage.toml`, and `help/reference/drive.md` already shows `gotchas.py --for-diff`. Read
  what the `docs` leg checks for a changed command, then state one answer: this unit adds the row and
  the `help/` anchor (Files touched and an acceptance criterion), or §3 records the gap and names who
  owes it. Either way §5's "user docs" line says which.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-5 line.

### Acceptance

- The spec is at rev-5, with a §9 line naming K1, K2 and this brief, and no `KIT_*_VERSION` bump left
  in its scope or Files touched.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-24` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- TOOL-dLinkedLibrary-105 and -106, and any other spec: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 and K2 move.

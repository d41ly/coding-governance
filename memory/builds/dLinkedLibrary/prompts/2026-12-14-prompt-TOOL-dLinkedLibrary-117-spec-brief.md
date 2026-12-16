**Serves:** journal TOOL-dLinkedLibrary-117
**Caused-by:** TOOL-dLinkedLibrary-117

# Spec brief — TOOL-dLinkedLibrary-117, the ci-census plant under its leg's ceiling, and the one reading

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

This unit is added by `--rescope --act add` on TOOL-dLinkedLibrary-116's rev-4 pick F6, which moved that unit's S8
(the round 1 finding M3, id 5, of `memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md`)
here, with the cost cut the reading now needs.

## The brief

### Goal

Spec one unit that brings the `adopt program selftest` leg back under its ceiling and re-declares its budget row
from one reading. Write it against the run branch's head `6e6e5f183`.

### Items

- **R1 — the cut.** The `ci-census` plant of `tools/memory-tree/adopt_program.py#PLANTS` builds 51 scratch trees, one
  per case of `FX_CI_DEFAULT_LINES`, `FX_CI_JOB_WIDE`, `FX_CI_HEADERS`, `FX_CI_APPLIED_BLOCKS`, `FX_CI_BOM_TREES` and
  `FX_CI_BREAK_TREES` (DERIVED, TOOL-dLinkedLibrary-116's fifth builder at `e8319f496`), each running one
  `adopt census` at about 44 s a tree on node a under `python3` 3.15 after about 200 s of setup (PINNED, that
  builder's return). It projects to about 40 minutes, above the leg's ceiling of 1672 s (PINNED,
  `tools/gate-legs.json`). Units 86 to 102 grew it (DERIVED, `git log b0836ca38..e8319f496 --
  tools/memory-tree/adopt_program.py`). Cut the plant's wall clock below that ceiling with headroom, keeping every
  case's assertion: read the plant's loop and `adopt census`'s per-tree cost first, and say where the 44 s goes (PINNED, TOOL-dLinkedLibrary-116's fifth builder).
  Moving the ceiling is not this unit's to pick (TOOL-dLinkedLibrary-116 F6 option (b), veto 2); if no cut fits,
  that is a fork held for the owner.
- **R2 — the reading.** After the cut, the pass runs each plant once, one at a time, by direct `--fixture --plant`,
  under the pass's 600000 ms bound per command, and rewrites the `adopt program selftest` row of
  `tools/run-gates/selftest-budgets.txt` whole as one ESTIMATE naming each plant's seconds, the interpreter, the node,
  the date and the base, by the file's header rule (sum x 1.5, rounded up, floored at 60). It replaces the unit 47
  reading and the proxies of units 71 and 72. TOOL-dLinkedLibrary-116's fifth builder read the other eight plants
  under `python3` over `e8319f496` (census 49.4 s, practices 73.2 s, split 26.6 s, floor 18.2 s, decline 33.3 s,
  trailers 7.9 s, reconstruct 73.7 s, origin 29.4 s; PINNED, its return); the pass takes its own reading.
- **R3 — the class.** `memory/gotchas/budget-row-not-remeasured-after-added-arms.md` is the class this instance
  belongs to. Say whether a mechanism stops a plant's cost growing past its leg's ceiling unseen, or why the class
  stays a checklist class (TOOL-dLinkedLibrary-116 F2 ruled out a stale-row arm).
- Write the spec new, from `memory/TEMPLATE-SPEC.md`, as
  `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-117.md`, status `READY` once section 8
  holds no open fork, and its section 9 rev-1 line names this brief and TOOL-dLinkedLibrary-116's F6.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- Section 7 names each new arm on a `New arm:` line and the leg that runs it; the arm is observed red by a direct
  check during the build pass, never by running a suite.
- Declare the write set exactly. TOOL-dLinkedLibrary-116 builds before this unit and writes neither
  `tools/memory-tree/adopt_program.py` nor `tools/run-gates/selftest-budgets.txt`.

### Acceptance

- `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-117.md` exists at rev-1.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-117` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above. Run no `adopt_program.py` plant.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 117.

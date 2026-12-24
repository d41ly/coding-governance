---
slug: aMendedLedger
node: a
opened: 2026-08-09
streams: tooling+playbook
roster: TOOL
ids: TOOL-aMendedLedger-1 TOOL-aMendedLedger-2 TOOL-aMendedLedger-3 TOOL-aMendedLedger-4 TOOL-aMendedLedger-5 TOOL-aMendedLedger-6 TOOL-aMendedLedger-7 TOOL-aMendedLedger-8 TOOL-aMendedLedger-9
---

# aMendedLedger — finish the memory rework: drain the ledger, drive the merge, re-true the docs

Node `a` · opened 2026-08-09 · streams tooling + playbook.

Closes the four items `TOOL-aFoldedQuarry-1` left open when it ported upstream
`ARCH-dQuarriedLedger-1`: the authored session ledger, the absent row-keyed merge driver, and the
governing docs that describe a tree this repo no longer has.

Closed 2026-12-24: every unit was built and merged in August 2026. Forks F7 to F9 of `TOOL-aMendedLedger-8` were
settled by its builder, and no owner answer for them is on record. The spec's section 8 still introduces them as
open, in its words of rev-2; each fork's own mark is the current answer.

The table below is
GENERATED from the status header of every spec in this folder — do not hand-edit it.

<!-- roster:units -->

| # | Unit | Tier | Mechanism |
|---|---|---|---|
| 1 | `TOOL-aMendedLedger-1` | 2 | finish the memory rework: drain the ledger, drive the merge, re-true the docs |
| 2 | `TOOL-aMendedLedger-2` | 2 | U1: the journal relocation pass, plus the three .md stub deletions |
| 3 | `TOOL-aMendedLedger-3` | 2 | U2: retire the authored session ledger and resolve the drift probe |
| 4 | `TOOL-aMendedLedger-4` | 2 | U3: make the hygiene gate and the adopter scaffold match the drained tree |
| 5 | `TOOL-aMendedLedger-5` | 2 | U5: the row-keyed merge driver, its launcher shim and its wiring |
| 6 | `TOOL-aMendedLedger-6` | 2 | U6: doc truth, the template edit, the residual sweep and the adopter note |
| 7 | `TOOL-aMendedLedger-7` | 2 | U8: a fully keyed decision corpus |
| 8 | `TOOL-aMendedLedger-8` | 2 | U9: the merge driver, redesigned around what git already gets right |

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 8 unit(s) · node a · opened 2026-08-09 · streams tooling
ids TOOL-aMendedLedger-1 TOOL-aMendedLedger-2 TOOL-aMendedLedger-3 TOOL-aMendedLedger-4 TOOL-aMendedLedger-5 TOOL-aMendedLedger-6 TOOL-aMendedLedger-7 TOOL-aMendedLedger-8 TOOL-aMendedLedger-9

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aMendedLedger-1 — finish the memory rework: drain the ledger, drive the merge, re-true the docs](spec/2026-08-09-spec-aMendedLedger-1.md) | — | 2 | CLOSED | rev-6 | 2026-12-24 |
| [TOOL-aMendedLedger-2 — U1: the journal relocation pass, plus the three .md stub deletions](spec/units/2026-08-09-spec-aMendedLedger-2-u1-journal-relocation.md) | — | 2 | CLOSED | rev-3 | 2026-12-24 |
| [TOOL-aMendedLedger-3 — U2: retire the authored session ledger and resolve the drift probe](spec/units/2026-08-09-spec-aMendedLedger-3-u2-ledger-retirement.md) | — | 2 | CLOSED | rev-3 | 2026-12-24 |
| [TOOL-aMendedLedger-4 — U3: make the hygiene gate and the adopter scaffold match the drained tree](spec/units/2026-08-09-spec-aMendedLedger-4-u3-hygiene-gate.md) | — | 2 | CLOSED | rev-2 | 2026-12-24 |
| [TOOL-aMendedLedger-5 — U5: the row-keyed merge driver, its launcher shim and its wiring](spec/units/2026-08-09-spec-aMendedLedger-5-u5-merge-driver.md) | — | 2 | CLOSED | rev-4 | 2026-12-24 |
| [TOOL-aMendedLedger-6 — U6: doc truth, the template edit, the residual sweep and the adopter note](spec/units/2026-08-09-spec-aMendedLedger-6-u6-doc-truth.md) | — | 2 | CLOSED | rev-4 | 2026-12-24 |
| [TOOL-aMendedLedger-7 — U8: a fully keyed decision corpus](spec/units/2026-08-09-spec-aMendedLedger-7-u8-keyed-corpus.md) | — | 2 | CLOSED | rev-3 | 2026-12-24 |
| [TOOL-aMendedLedger-8 — U9: the merge driver, redesigned around what git already gets right](spec/units/2026-08-10-spec-aMendedLedger-8-u9-driver-redesign.md) | — | 2 | CLOSED | rev-3 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 9 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aMendedLedger-1 TOOL-aMendedLedger-2 TOOL-aMendedLedger-3 TOOL-aMendedLedger-4 TOOL-aMendedLedger-5 TOOL-aMendedLedger-6 TOOL-aMendedLedger-7 TOOL-aMendedLedger-8.

Ids whose spec moved past its audited revision: none — 0 of 8 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

*No spec under this build declares an `order` verb; the build order is whatever its authored plan states.*
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-aMendedLedger-1-brief.md`, `2026-12-24-prompt-TOOL-aMendedLedger-1-2-spec-writer.md` and 1 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aMendedLedger-1-diff-review-round1.md` (CLEAN WITH FIXES), `2026-08-10-review-TOOL-aMendedLedger-1-4-u9-redesign.md` and 3 more under reviews/ |
| logs | `2026-08-10-build-TOOL-aMendedLedger-1-1-driver-repro-corpus.md` |
| open asks | `BACKLOG.md`, 0 open |
| card ref | `refs/gov/builds/aMendedLedger/card` |
<!-- /gen:build-routes -->
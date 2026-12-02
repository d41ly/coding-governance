---
slug: aKeptRoute
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-02
ids: KICK-aKeptRoute-1 KICK-aKeptRoute-2 KICK-aKeptRoute-3 KICK-aKeptRoute-4 KICK-aKeptRoute-5 KICK-aKeptRoute-6 KICK-aKeptRoute-7 KICK-aKeptRoute-8 KICK-aKeptRoute-9 KICK-aKeptRoute-10 KICK-aKeptRoute-11 KICK-aKeptRoute-12 KICK-aKeptRoute-13 KICK-aKeptRoute-14 KICK-aKeptRoute-15 KICK-aKeptRoute-16
authorized-by: slug
asks: TOOL-aTetheredBrood-51
---

# aKeptRoute — the card's session-authored tail survives every card writer

## The problem this build exists to solve
A session's orientation card lost its `## route` four times in one run of aTetheredBrood (node a,
2026-11-30, TOOL-aTetheredBrood-51), and each loss made the write gate refuse every product write
until the route was appended again. Reproduced at `7c685cecc` in a scratch repository: `--card
--replay` and `--card --lookup` replace the session card's tail with the published build card's, so a
route appended after the last publish is lost; and a detached `--card --boundary` overlapping a
`--card --append` lost the appended route in 1 of 8 rounds, since every writer of the stored card
truncates it in place with no lock. The re-key on a moved view key, the filed diagnosis, did NOT
reproduce: it carries the tail byte for byte. This build makes the session-authored tail survive
every card writer, and makes a commit refused for a card reason name every unmet card precondition
at once. The prompt and its brief are in `prompts/`.

## Expected improvements
- A route appended once stays on the card through every replay, lookup, boundary, follow and pointer rewrite.
- No reader sees half a stored card, and two card writers never interleave.
- A commit refused for a card reason lists every unmet card precondition with the command that fixes each.

## Detriments if this is not built
- Every compaction, resume or lookup of a build whose roster grew costs the session its route again.
- A lost update between the boundary verb and an append stays possible on every commit.

## Build-level rules
- **Classification (M2)**: three units, all MISSING at open. Unit 1 is Tier-2, the card engine's write contract; unit 2 is Tier-2, the gate's refusal contract; unit 3 is Tier-1, a fixture.
- **The invariant is enforced in ONE place**: the stored card's write door. A guard per writer is refused at review.
- **The session's own tail wins**: a published build card's tail is adopted only by a card whose READY line is the sentinel `READY — none yet`. Decided 2026-12-02, from the reproduction.
- A candidate cause that did not reproduce is not fixed: the view key and `tools/loop/claims.py` are not touched.
- Out of scope: the route rules R1 and up, the card's cap, the pockets section, the `symbols.json` staging gate, the build-index re-render gate, a preflight over every pre-commit gate, aTetheredBrood's product code.
- No merge and no push: the work stops committed on the session's branch, for the owner.
- No spec audit: not declared; the cue, two or more units, is carried to the wrap-up.
- Units 1 and 2 write disjoint files (`skills/session-kickoff/` and `tools/hooks/`) and build in parallel (M6); unit 3 reads both and builds after them.

## Parked decisions

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `KICK-aKeptRoute-1` | the stored card's one write door in `manifest-check.sh`: a bounded lock, a temp and a rename, the session-authored tail taken from the stored card under the lock, the render written inside it; every card writer routed through it, and the published build card's tail adopted only over a sentinel card |
| 2 | `KICK-aKeptRoute-2` | one refusal in `scratch-guard.js` listing every unmet card precondition of a commit (READY line, tree, route names a unit, item held), each with its command |
| 3 | `KICK-aKeptRoute-3` | the incident's sequence as one fixture over the scratch repository and the real hook: one route append carries a second rostered unit through an untracked file, a tracked edit, a staged generated file, an index re-render and a commit |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-02 · streams kickoff
ids KICK-aKeptRoute-1 KICK-aKeptRoute-2 KICK-aKeptRoute-3 KICK-aKeptRoute-4 KICK-aKeptRoute-5 KICK-aKeptRoute-6 KICK-aKeptRoute-7 KICK-aKeptRoute-8 KICK-aKeptRoute-9 KICK-aKeptRoute-10 KICK-aKeptRoute-11 KICK-aKeptRoute-12 KICK-aKeptRoute-13 KICK-aKeptRoute-14 KICK-aKeptRoute-15 KICK-aKeptRoute-16

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [KICK-aKeptRoute-1 — the stored card's one write door: a lock, a rename, and the session's own tail kept](spec/2026-12-02-spec-KICK-aKeptRoute-1.md) | — | 2 | CLOSED | rev-4 | 2026-12-02 |
| [KICK-aKeptRoute-2 — a commit refused for a card reason lists every unmet card precondition, each with its command](spec/2026-12-02-spec-KICK-aKeptRoute-2.md) | — | 2 | CLOSED | rev-2 | 2026-12-02 |
| [KICK-aKeptRoute-3 — the incident's sequence as one fixture over the real engine and the real hook](spec/2026-12-02-spec-KICK-aKeptRoute-3.md) | — | 1 | CLOSED | rev-3 | 2026-12-02 |
<!-- /gen:build-units -->

Records: 42 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: KICK-aKeptRoute-1 KICK-aKeptRoute-2 KICK-aKeptRoute-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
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
| briefs | `2026-12-02-prompt-KICK-aKeptRoute-3-revision-brief.md`, `2026-12-02-prompt-KICK-aKeptRoute-2-fix-brief.md` and 12 more under prompts/ |
| reviews | `2026-12-02-review-KICK-aKeptRoute-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| red-fix | `2026-12-02-build-KICK-aKeptRoute-1-red-fix-6.md`, `2026-12-02-build-KICK-aKeptRoute-1-red-fix-5.md` and 4 more under build/ |
| widen | `2026-12-02-build-KICK-aKeptRoute-3-widen-5.md`, `2026-12-02-build-KICK-aKeptRoute-1-widen-9.md` and 15 more under build/ |
| logs | `2026-12-02-build-KICK-aKeptRoute-3-1-acceptance-ledger.md`, `2026-12-02-build-KICK-aKeptRoute-2-1-acceptance-ledger.md` and 2 more under build/ |
| open asks | `BACKLOG.md`, 13 open |
| card ref | `refs/gov/builds/aKeptRoute/card` |
<!-- /gen:build-routes -->

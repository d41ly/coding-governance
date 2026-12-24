---
slug: bConvergentLodestar
node: b
opened: 2026-07-22
streams: tooling
roster: TOOL
ids: TOOL-bConvergentLodestar-1
---

# TOOL-bConvergentLodestar-1 — reuse-convergence layer for codebase-map

Closed 2026-12-24: S1, S2 and S4 are live in the codebase-map kit. S3 was built and then retired by
TOOL-dLinkedLibrary-3 in favour of the house index, and S5 was built at 4b1e782288 and deleted by
TOOL-aMendedFleet-38. Building the recommended options settled the forks below.

The convergence half of the reuse-discovery line: `codebase-map` gives identity coverage (what exists,
who owns it); this layer makes a repo *converge* — new work discovers and wires through existing seams
instead of reinventing. Extends `codebase-map`'s engine/project-layer split; extracted from and re-adopted
by inCMS (ARCH-bThriftyCompass-1, which shipped the prevention-forward half).

- **Spec:** [`spec/2026-07-22-spec-bConvergentLodestar-1.md`](spec/2026-07-22-spec-bConvergentLodestar-1.md) — Tier-2, five scope items S1–S5.
- **Reviews:** adversarial review `wf_69de6d2e-926`, folded at rev-2.

## Scope at a glance

- **S1** `## Reuse affordance` pinned dossier section (forward reuse menu, parseable first line).
- **S2** symbol recall index (`symbols.json`: every public symbol + `fanin`) — machine recall over old+new.
- **S3** `reuse-lookup` — behavior→seam discovery entrypoint (CLI corpus + agent ranking).
- **S4** retroactive convergence — touch-triggered backfill + `--seed-affordances --top N` big-bang.
- **S5** the closing loop + metric, as a `map_diff --converge` mode: `collision_flags` (a new export colliding with a high-fan-in seam, no new edge — shipped reinvention, over ALL new code) surfaced as a review WARN → reinvention backlog, plus `new_clones`. Falsifiable; converges when both trend to zero.

rev-2 reframed S5 around the shipped-reinvention closing loop (rev-1's metric was not falsifiable and the design had no force on the reinvention rate — the review's two blockers).

## The §8 forks, settled at the build of 2026-07-22

The menu as it stood before the build. Section 8 of the spec holds each resolution.

- **F1** symbol recall depth: (a) grep-`fanin` heuristic *(rec)* · (b) resolved import graph.
- **F2** affordance enforcement: (a) presence-gated + shrink-only grace + parsed first line *(rec)* · (b) advisory · (c) strict grammar gate.
- **F3** lookup form: (a) CLI corpus + agent-instruction *(rec)* · (b) bundled Workflow · (c) pure-CLI lexical.
- **F4** big-bang scope: (a) top-N by fanin *(rec)* · (b) full sweep · (c) touch-triggered only.
- **F5** metric home: (a) `converge-report` CLI, reporting-only *(rec)* · (b) a gate leg that fails on regression.
- **F6** reuse-decision record: (a) DoD line + optional per-repo spec section *(rec)* · (b) force `## 10` into the shared TEMPLATE-SPEC.
- **F7** collision-WARN / backlog home: (a) append to the reinvention backlog file, dedup by {new,resembles} *(rec)* · (b) stdout-only · (c) per-node sharded log.
- **F8** collision precision knobs: (a) token stem + fan-in threshold · (b) + structural signal *(rec)* · (c) + affordance cross-check; threshold in `.codebase-map.conf`.

<!-- roster:units -->

| # | Unit | Tier | Mechanism |
|---|---|---|---|
| 1 | `TOOL-bConvergentLodestar-1` | 2 | reuse-convergence layer for codebase-map |

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node b · opened 2026-07-22 · streams tooling
ids TOOL-bConvergentLodestar-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-bConvergentLodestar-1 — reuse-convergence layer for codebase-map](spec/2026-07-22-spec-bConvergentLodestar-1.md) | — | 2 | CLOSED | rev-4 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 6 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: none — every unit id has one.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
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
| briefs | `2026-12-24-prompt-TOOL-bConvergentLodestar-1-brief.md`, `2026-12-24-prompt-TOOL-bConvergentLodestar-1-2-spec-writer.md` and 1 more under prompts/ |
| reviews | `2026-07-22-review-TOOL-bConvergentLodestar-1-1.md` |
| widen | `2026-12-24-build-TOOL-bConvergentLodestar-1-widen-2.md`, `2026-12-24-build-TOOL-bConvergentLodestar-1-widen-1.md` |
| card ref | `refs/gov/builds/bConvergentLodestar/card` |
<!-- /gen:build-routes -->
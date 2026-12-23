# TOOL-dSteadyHold-3 — a build scaffold's `status:` key never wedges `--write` once a spec is staged, placed or new

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-aNamedWedge-3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 TOOL-dSteadyHold-11 |
| [2026-12-23-build-TOOL-dSteadyHold-3-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-3-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-3-deviation-10.md](../build/2026-12-23-build-TOOL-dSteadyHold-3-deviation-10.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-3-deviation-11.md](../build/2026-12-23-build-TOOL-dSteadyHold-3-deviation-11.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-3-deviation-12.md](../build/2026-12-23-build-TOOL-dSteadyHold-3-deviation-12.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-3-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-3-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-3-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-3-fold.md) | research | — |
| [2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md) | diff-review | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 |

<!-- /gen:spec-records -->

## 1. Goal

Both build scaffolds write `status: OPEN` into a README's front matter, and `gen_build_index.py` refuses
that key the moment one spec under the build carries a status header. A placed build's session then
cannot render its README, and the guard refuses the hand edit that would clear it. This unit makes
`--write` retire the scaffold's key on the first spec header, so no session needs a hand edit.

## 2. Scope (IN)

- **S1** — `derive_status` stops refusing a front-matter `status: OPEN` once a spec under the build
  carries a parseable status header. It returns the status derived from the specs and flags the
  README for the rewrite S2 makes. A front-matter `status:` holding any other value beside a spec header still
  raises the refusal it raises today. Observed by AC1 and AC3.
- **S2** — `plan` rewrites that README's front matter without the scaffold's `status:` line, that
  one line and nothing else, beside the `ids:` rewrite. `--write` writes the README so, and `--check` reports
  it as drift with `--write` as the remedy, never as a Problem. Observed by AC1 and AC2.
- **S3** — One new build-index selftest arm scaffolds a placed patch with `--placed-build`, stages one
  spec under it carrying an `OPEN` status header, and runs `--write`. It wants exit 0, a README holding
  the units pair and no `status:` line. The arm is seen red on the `derive_status` of `e0f261ed` first.
  Observed by AC1.
- **S4** — The same path serves `--new-build`'s scaffold, which writes the same key. Observed by AC4.

## 3. Non-goals (OUT)

- Removing `status: OPEN` from either scaffold. A build with no spec has nothing to derive from, and the
  key is what answers its status then (`FRONT_MATTER_KEYS` types it `authored-until-spec`).
- Editing any landed README by hand; the next `--write` of the tree retires each such key.
- The scratch guard, the orientation card and `position.py`. Each reads the README `--write` renders,
  so none of them moves.

### Edges

none

## 4. Design

`FRONT_MATTER_KEYS` in `tools/memory-tree/gen_build_index.py@e4d9ed8ce0ec` already types `status` as
`authored-until-spec`: authored until a spec lands, then derived. `derive_status`
(`gen_build_index.py#derive_status`) enforces only the second half, by refusing. The README is the
generator's to rewrite in one place already: `apply_front_matter_ids` rewrites the `ids:` line in
place, bounded to the front-matter block. Retiring the scaffold's key is the same act on one more
line, so the key's life ends where its type says it ends.

The retirement is narrow. Only the value `OPEN` retires, because `OPEN` is the value both scaffolds
write (`render_new_build_readme` and `render_placed_build_readme`). Any other typed value beside a spec
header is an author's declaration contradicting the specs. Two answers to one question stay a
refusal, as the message in `derive_status` says today.

A new function beside `apply_front_matter_ids` removes the line. It walks only the front-matter block,
as that function does, and it removes nothing when the key is absent. `--check` and `--write` both reach
it through `plan`, so `--check` sees the README drift and names `--write`, and `--write-staged`
renders it under the pre-commit hook.

### Files touched (estimate)

- `tools/memory-tree/gen_build_index.py`
- `tools/memory-tree/README.md`, the user-docs line section 5 owes
- `memory/map/generated/symbols.json`, regenerated by `gen_map.py --write` for the new
  `remove_front_matter_status`, which the codebase-map freshness gate requires
- `memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-3-1-acceptance-ledger.md`, the
  acceptance-ledger log record memory-hygiene check 23 requires of a CLOSED unit

### Alternatives rejected

- Writing no `status:` key at scaffold time, the ask's second branch. A spec-less build's status then
  has no source, and every README already carrying `status: OPEN` stays wedged, this build's own
  included. That fails the ask's own clause that a session reaches its first item with no hand edit.
- Retiring any typed value. An owner's `status: DEFERRED` beside live specs would be deleted silently.

## 5. Production-readiness checklist

- security — N/A: the generator already rewrites this README's front matter; no surface is added.
- perf / scale — N/A: one bounded walk over the front-matter lines of a README `plan` already reads.
- error / empty / loading states — an absent key removes nothing; a non-OPEN value still refuses.
- observability — `--check` names the README as drift, where it raised a Problem before.
- risks — the walk eating prose below the front matter; it stops at the closing `---`, as the `ids:` walk does.
- testing — AC1 is the new arm's observation; AC2 to AC4 are direct probes.
- migration — every landed README holding `status: OPEN` beside a spec header renders through the next `--write`.
- user docs — the memory-tree README has no front-matter table, so one sentence in its
  `gen_build_index.py` row names when the `status:` key retires, and what `--check` and `--write` do then.

## 6. Acceptance criteria

- **AC1** — When `gen_build_index.py --write` runs over a tree holding a `--placed-build` patch and one
  staged spec with an `OPEN` header, it exits 0 and the README holds `<!-- gen:build-units -->` and no
  `status:` line.
  Red when: `derive_status` refuses the key as at `e0f261ed`.
- **AC2** — When `gen_build_index.py --check` runs over that tree before the `--write`, it exits 1 and
  names the README under `build-index DRIFT`.
  Red when: the retirement runs under `--write` alone.
- **AC3** — When the README's key reads `status: DEFERRED` beside the same spec, `--write` exits 1
  with the message `Delete the 'status:' key.`
  Red when: the retirement accepts any value.
- **AC4** — When `--new-build` scaffolds a build and one spec is staged under it, `--write` exits 0
  and the README holds no `status:` line.
  Red when: the retirement is keyed to the placed scaffold's keys.

## 7. Gates

`build-index selftest` · `memory hygiene` · `lexicon naming predicates` · `memory-hygiene self-test` · `policy fixtures` · `govkit selftest` · `tier2-review self-test` · `recall floor` · `recall floor arms`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 · the derive_status of e0f261ed restored · none

The close runs the bar once. The regenerated `symbols.json` and the ledger, both in §4's files touched,
trip the guards of the last two legs. The build-index selftest is a held suite, so the new arm is
observed RED by a direct check and its whole run is the owner's typed `slow suites:`, named owed until
then.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the ask's two branches and the code at e0f261ed.
- rev-2 · 2026-12-23 · §4 · §5 · §7 · the fold of `2026-12-23-prompt-TOOL-dSteadyHold-3-fold`, folding
  `2026-12-23-build-TOOL-dSteadyHold-3-deviation-10` (§4: the kit README joins Files touched),
  `2026-12-23-build-TOOL-dSteadyHold-3-deviation-11` (§5: the retirement is said in the README's
  `gen_build_index.py` row, no front-matter table existing) and
  `2026-12-23-build-TOOL-dSteadyHold-3-deviation-12` (§4: the symbol map and the acceptance ledger join
  Files touched). §7 names the two recall-floor legs those last two paths trip.

## 10. Reuse audit

The seam is `apply_front_matter_ids` and its caller in `plan`, extended by one sibling function, and
`derive_status`, changed in place. Beyond them, no existing seam fits: no other function in the kit
rewrites a front-matter line. Recall named two sibling asks the same wedge filed:
`TOOL-aSmoothedDispatch-14`, the spec-commit stage finishing its commit by hand, and
`PLAY-dClosedLoop-31`, the chain READMEs. Neither is on this unit's `closes` list, which the roster sets.

Recall terms used: "how does a placed build's README status key wedge gen_build_index --write once a spec is staged"
--terms "placed-build scaffold status OPEN front matter derive_status authored-until-spec --write refuses staged spec"

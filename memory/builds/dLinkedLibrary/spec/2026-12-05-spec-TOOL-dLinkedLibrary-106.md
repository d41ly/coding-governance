# TOOL-dLinkedLibrary-106 — the bug-class catalogue backfilled: each leg-named class planted and observed, a class whose script one leg runs marked partly-gated, and each class's shape

**Status:** INPROGRESS · rev-1 · 2026-12-05 · node d · Tier-1 · base 5fede642 · streams tooling · order 10 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0261@6566da73 part 3/3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-prompt-TOOL-dLinkedLibrary-106-build-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-106-build-brief.md) | journal | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-106-revision-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-106-revision-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

After TOOL-dLinkedLibrary-24 no class carries `gate:`, so every class reads `ungated` and the checklist
cut leaves none off. This unit writes the catalogue's gate fields by that spec's §8 F4 pick (a): a plant
and an observation for each class that names a manifest leg in a gated sentence, `gate:` alone where one
leg runs the script a class names, and `shape:` where a class is syntactic. It is the third part of the
clause TOOL-dLinkedLibrary-24 split (that spec's §8 F8).

## 2. Scope (IN)

Build-run precondition: TOOL-dLinkedLibrary-24's fields and `--observe`, as TOOL-dLinkedLibrary-49 and
TOOL-dLinkedLibrary-61 bound and run it (orders 6 and 7).

- **S1** — The leg-named classes. Each class of the table in Design, the 10 records (PINNED at
  `165108ea`) whose gated sentence backticks a leg of `tools/gate-legs.json`, gains `gate:` naming that
  leg, a `planted:` diff at `memory/gotchas/planted/<class>.patch` staging the class's mistake against the
  tree, and the `observed:` line `python tools/memory-tree/gotchas.py --observe <class>` writes. Observed
  by AC1.
- **S2** — The script-named classes. A class whose gated sentence backticks a tracked script that exactly
  one leg's argv runs gains `gate:` naming that leg and reads `partly-gated` until a plant is written:
  39 records (PINNED at `165108ea`). The 9 whose script several legs run (PINNED at `165108ea`) gain
  none, since no one leg is named. Observed by AC2.
- **S3** — The shapes. A class gains `shape: syntactic` where its mistake is visible in the changed text
  alone, so a predicate over a diff can refuse it; every other class keeps the default `judgement`. The
  pass's commit body names each record it marks syntactic, with a one-line reason. Observed by AC3.

## 3. Non-goals (OUT)

- Any change to `tools/memory-tree/gotchas.py`: the fields, the derivation, the verb and the check are
  TOOL-dLinkedLibrary-24's, the verdicts TOOL-dLinkedLibrary-49's.
- A plant for an S2 class: rejected at TOOL-dLinkedLibrary-24 §8 F4.
- The derived leg-named population and the class-to-leg cross-read against each leg's `tests`:
  TOOL-dLinkedLibrary-52 S30 and S31.
- Any record's prose: the gated sentences stay as history.

## 4. Design

### The population

The 10 classes of S1 and their legs, read at `165108ea` (PINNED) from each class's gated sentences:

| Class | `gate:` |
|---|---|
| `allowlist-narrower-than-the-root-it-guards` | `scratch-guard self-test` |
| `carried-forward-row-read-as-current` | `scratch-guard self-test` |
| `check-grades-one-layer-of-a-layered-config` | `policy fixtures` |
| `failed-stage-reads-as-nothing-staged` | `push-main self-test` |
| `held-suite-guard-misses-a-sibling-kit` | `python reads (a name never bound, an import outside its guard)` |
| `inherited-git-dir-pins-the-work-tree-to-the-cwd` | `shell hygiene (a location probe asked from a moved directory)` |
| `kit-argument-dropped-at-an-inner-call` | `policy fixtures` |
| `naming-leg-grades-what-python-named` | `lexicon naming predicates` |
| `node-check-is-not-a-syntax-gate` | `workflow script syntax` |
| `shipped-checker-edit-is-an-adopter-contract-change` | `manifest-check self-test` |

S2's population is each class outside that table whose gated sentence backticks a tracked path that one
leg's argv runs as `{prefix}/<path under the tool root>`. At `165108ea`, 48 records (PINNED) name such
a script, 39 of them (PINNED) run by exactly one leg.

A plant is a unified diff `git apply` takes at the clone's root. Under unit 49's reading, the leg exits 0
on the clean tree and 1 with the plant applied. A plant that cannot be made to fail its leg leaves its
class `partly-gated` with the observation's reason, and the pass record says so.

The structure lint reads only the memory root's own entries
(`tools/memory-tree/check-memory-hygiene.sh@239eb8158b23:1071`), and `records`
(`tools/memory-tree/gotchas.py#records`) lists only `*.md` files of `gotchas/`, so `planted/` is read as a
record by neither.

### Files touched (estimate)

- `memory/gotchas/`: S1's and S2's `gate:`, `planted:` and `observed:` lines, S3's `shape:` lines
- `memory/gotchas/planted/`: S1's planted diffs

## 5. Acceptance criteria

- **AC1** — When `python tools/memory-tree/gotchas.py --check` runs at the pass tip, it exits 0, and
  `git grep -l "^observed: refused" -- memory/gotchas/` lists the 10 classes of the population table.
  Red when: one of them is not observed refusing, or any class reads `passed`.
  cost: `--observe --all` runs each of the 10 legs (PINNED) twice, each bounded by its manifest ceiling.
  figure: PINNED, 10 at `165108ea`.
- **AC2** — When `python tools/memory-tree/gotchas.py --report` runs at the pass tip, its `gate status`
  line counts 10 `gated`, it lists each S2 class `partly-gated` with the reason that no tracked plant
  exists, and `git grep -c "^gate: " -- memory/gotchas/` totals 49.
  Red when: an S2 class carries no `gate:`, or a class whose script several legs run carries one.
  figure: PINNED, 10 and 39 at `165108ea`.
- **AC3** — When `python tools/memory-tree/gotchas.py --check` runs at the pass tip, it prints no
  `class fields:` line, and `git grep -l "^shape: syntactic" -- memory/gotchas/` lists exactly the
  records the pass's commit body names as syntactic.
  Red when: a `shape` value is malformed, or a record is marked syntactic with no reason in the commit
  body.

## 6. Gates

`memory hygiene` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)`

## 7. Open questions

none — the backfill's extent is TOOL-dLinkedLibrary-24 §8 F4, resolved (a), and this unit builds that
pick.

## 8. Revision log

- rev-1 · 2026-12-05 · initial draft, split from TOOL-dLinkedLibrary-24 rev-3's S8 and AC10 by that
  spec's rev-4 §8 F8, under the brief 2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief item R5,
  the population re-measured at `165108ea`.

## 9. Reuse audit

The seam extended is TOOL-dLinkedLibrary-24's `--observe`, run once per S1 class; this unit writes data
and no code. `python tools/codebase-map/reuse_lookup.py "derive whether a bug class is gated by running
its leg on a planted case"`, re-run at `165108ea` for the parent unit, found no other writer of a class's
gate fields, so no existing seam fits beyond the verb.

Recall terms used: `python tools/memory-recall/query.py "how is a bug class's gate status derived and when does it leave the review checklist" --terms "gotcha gate status gated ungated planted case leg manifest left-shift second occurrence checklist check_ungated derive_gate_status"`

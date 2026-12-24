# TOOL-dFurnishedOrders-4 — the work order's optional slots in three states, and bug classes as a core field the spec names

**Status:** CLOSED · rev-6 · 2026-12-24 · node d · Tier-2 · base 2193e25d · streams tooling · order 4 · advances TOOL-dFurnishedOrders-21

**Carries:** cl-dClosedLoop-0195@d3ad9dda whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dFurnishedOrders-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dFurnishedOrders-1-reuse-scout-b.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 |
| [2026-10-26-build-TOOL-dFurnishedOrders-1-spec-fix-return.md](../build/2026-10-26-build-TOOL-dFurnishedOrders-1-spec-fix-return.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 |
| [2026-10-26-build-TOOL-dFurnishedOrders-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dFurnishedOrders-1-spec-stage-returns.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-1-acceptance-ledger.md) | journal | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-637.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-637.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-638.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-638.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-639.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-639.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-640.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-640.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-641.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-641.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-642.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-642.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-643.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-643.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-644.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-644.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-645.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-645.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-646.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-646.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-647.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-647.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-648.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-648.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-4-widen-5.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-4-widen-5.md) | widen | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-4-deviation-865.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-4-deviation-865.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-4-deviation-871.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-4-deviation-871.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-4-deviation-891.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-4-deviation-891.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-4-red-fix-35.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-4-red-fix-35.md) | red-fix | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-73-2-seen-red.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-73-2-seen-red.md) | log | TOOL-dFurnishedOrders-73 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-46 |
| [2026-10-26-prompt-TOOL-dFurnishedOrders-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dFurnishedOrders-1-spec-brief.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 |
| [2026-10-26-prompt-TOOL-dFurnishedOrders-1-spec-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dFurnishedOrders-1-spec-fix-brief.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-4-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-4-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-4-2-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-4-2-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-4-fold.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-4-fold.md) | research | — |
| [2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md](../reviews/2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-16 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

Bug classes selected by the files a change touches miss at the moment of the mistake: the edited file
selects the confirmed class 18% of the time, and 1,127 checklist runs led to 45 reads of a class
(gap-mem-44, the owner's NT-24). This unit gives the work order one renderer for a field an optional
component fills, in its three states, renders the bug classes the unit's spec names as a core field of
that order, and retires every build-side selection by a write set's paths: the per-pass checklist, the
default-off `prebuild`, and the lookups in the build method's and the unattended Skill's text, with
their readers inventoried by value and an upgrade step for each.

## 2. Scope (IN)

- **S1** — The slot renderer (shared interface J4). `render_slot(point, state, body)` in
  `tools/roles/roles_lib.py` returns one block: `### <point>`, then the state line of
  PLAY-dOrderedCharter-17 S9's grammar, `slot <point> · <state>`, then, for `filled`, a blank line and
  `body`. `point` is one of `ORDER_SLOTS = ("memory", "code-notes", "legacy", "house-index", "map",
  "code", "problems", "bug-classes", "instructions")`, J4's eight heads and `instructions`, the
  feature-selected instruction block TOOL-dFurnishedOrders-18 S2 renders (its §8 F3); `state` is one of `SLOT_STATES = ("filled", "searched-empty",
  "not-installed")`, and `not-installed` renders `slot <point> · not-installed: <body>`, `body` being
  the fallback. An unknown point or state, or `filled` with an empty body, raises `RolesError` naming
  both. A slot block always carries its state line, so TOOL-dBoundRoles-23's rule for a frame slot with
  no block never applies to it. Observed by AC1.
- **S2** — The bug classes as a spec field (shared interface J5): `### Bug classes` joins the spec
  format's recurring §4 sub-heads (`tools/memory-tree/SPEC-TEMPLATE.template.md:151-154`, rendered to
  `memory/TEMPLATE-SPEC.md`), one bullet per class, `` - `<name>` — <why this unit can hit it> ``,
  `<name>` the `name` front-matter key of a `memory/gotchas/*.md` record of `kind: class`, chosen from
  the catalogue's one-line index `memory/gotchas/INDEX.md`. Observed by AC8.
- **S3** — The named lookup. `gotchas.py --for-names <name>...` (`tools/memory-tree/gotchas.py`, its
  dispatch at `:1366-1381`) prints the checklist for exactly the named class records, each
  `- [ ] <name> (named)` with its description and path, after every universal record as `--for-diff`
  prints them (`:738-739`), under a header naming the counts. A name with no record, or naming a record
  whose `kind` is not `class`, is one `HYGIENE gotchas: --for-names: <name>: <why>` line at exit 1,
  the refusal shape `--for-diff` uses for a bad range. `cmd_for_names(root, conf, names)` reads
  `records` (`:289`) and selects by name, never by anchor. Observed by AC2.
- **S4** — The core field rendered. `tools/roles/handoff.py#render_handoff` renders
  `render_slot("bug-classes", ...)` on every order rendered for a unit, in TOOL-dBoundRoles-23's
  `boundaries` frame slot: `read_bug_class_names(spec_text)` in `roles_lib.py` takes the names from the
  `### Bug classes` sub-head of the spec the order's `input:spec` hands, and the memory-tree kit's
  `gotchas.py --for-names`, run as a subprocess found by `resolve_kit_dir("memory-tree", "gotchas.py",
  KIT_DIR)`, fills it. The states: `filled` with that stdout; `searched-empty` when the spec names no
  class or the order hands no spec; `not-installed: no memory-tree kit; read the spec's ### Bug
  classes` when the kit is absent. An exit 1 from the lookup refuses the render, naming the spec and
  the lookup's line, and a bullet under the sub-head that opens with no backticked name exits 1
  quoting it, as an unknown class does. `FRAME_ORDER` in `tools/roles/render_agents.py`, the heading
  order the render selftest compares a framed order with, lists the block after the launch blocks
  `### script` and `### allow`. Observed by AC3 and AC4.
- **S5** — The build-side selections retired, per §4 "### What retires and what stays". The unit
  harness `tools/workflows/unattended-unit.js` loses its required `checklist` key, and its optional
  `prebuild` key with that key's validation and log. Its prompt text is rendered from instruction
  units, so the paragraphs go at their source: `tools/workflows/instructions.toml` drops the units
  `unit.harness.unattended-unit.prebuild-attended.p1` and
  `unit.harness.unattended-unit.prebuild-declared.p1` and re-words
  `unit.harness.unattended-unit.orders.p5`, the orders section's last unit, which held the
  post-commit instruction; `tools/playbook/templates/harness-prompt.template.md` drops the two
  paragraphs' sections and the orders section's `checklist` slot; and the script's `PROMPTS` region is
  re-rendered, a hand edit of it being drift. The re-worded unit tells the builder to check its change,
  before it returns, against each class in its work order's `### bug-classes` block or, where it was
  handed no such block, against each class its spec names under `### Bug classes`, because this harness
  hands the brief and the spec as facts and no rendered work order. A caller passing either
  retired key is refused before any spawn, naming the key and the upgrade step of S6; `RETIRED_KEY`
  joins the second key from its halves, so the refusal prints it whole and no line of the file spells
  it. The build harness
  `tools/workflows/unattended-build.template.js` loses `CHECKLIST` (`:562-565`) and the hand-out's
  `checklist: CHECKLIST` (`:2485`). Observed by AC5 and AC6.
  **Readers:** by name: `tools/workflows/unattended-unit.js` (`:43-49`, `:105`, `:135-143`,
  `:273-281`, `:322`, `:325`), its prompt's two sources `tools/workflows/instructions.toml` and
  `tools/playbook/templates/harness-prompt.template.md`, `tools/workflows/unit-harness-probe.js`, whose
  base call drops the `checklist` argument, `tools/workflows/unattended-build.template.js` and its render
  `unattended-build.js` (`:562-565`, `:605-607`, `:1286`, `:1619`, `:2485`),
  `tools/workflows/unattended-build.test.sh` (the `prebuild` arms at `:1115-1134`; the hand-out's
  `checklist` arms; `check_layout`, whose fourth verdict reads the spec commit's checklist out of the
  rendered script, its negative controls kept; and the arms comparing the harness's command with the
  Skill's, removed with both carriers), `tools/workflows/README.md` (`:40`), `tools/govkit/selftest.py:14562-14566`,
  whose fixture harness spells its own `CHECKLIST` line and reads no real harness, kept ·
  by value: `SPEC_COMMIT_CHECKLIST` (`:605-607`), which falls back to `CHECKLIST`'s value and is
  re-pointed by §8 F1; the two compares at `:1286` and `:1619`, which test that fallback by equality
  and are re-pointed to test `auditBase`; and every caller that passes the hand-out's `args` to
  `unattended-unit.js`, which S5's refusal names.
- **S6** — The build method and the Skill's text: BUILD-METHOD M6's per-pass checklist paragraph and
  its command (`tools/memory-tree/BUILD-METHOD.template.md:185-193`) give way to one sentence, M8's
  "the M6 checklist" (`:253`) names its command, `gotchas.py --for-diff <BASE>..HEAD`, and M5's path-set
  context (`:164-169`) keeps the bug-class lookup for kickoff's entrypoints alone, a spec naming its
  own classes under `### Bug classes`; the unattended Skill's command line
  (`tools/unattended/SKILL.template.md:121`) and the verbs file's bullet
  (`tools/unattended/VERBS.template.md:764-769`) go; `tools/roles/agents/gov-builder.agent.md:42-43`
  reads "every bug class the spec names was checked against your change". A few clauses of the same
  M5, M6 and M8 paragraphs are shortened, no rule changed, so AC7's size bound holds. The `build` row
  of `tools/roles/workflows.toml` names `unit.checklist.named`, a new unit of
  `tools/roles/instructions.toml` that orders the change checked against each class the work order's
  `### bug-classes` block carries, in place of `unit.checklist.for-paths`; no criterion observes that
  row. Each render follows its source. Observed by AC7 and AC10.
  **Readers:** by name: the renders `memory/guides/BUILD-METHOD.md`, `.claude/skills/unattended/SKILL.md`,
  `memory/guides/UNATTENDED-VERBS.md` and `.claude/agents/gov-builder.md`; the memory-tree kit's
  `[[contract]]` for `memory-tree/gotchas` (`tools/memory-tree/kit.toml:433-439`), whose `consumer`
  drops `unattended:SKILL.template.md`; `tools/unattended/README.md:51-56`,
  `tools/unattended/kit.toml:57-61` and `tools/unattended/adopt-unattended.sh:215-222` and `:575-579`,
  whose prose says the Skill names the checklist and is re-worded, `MEMORY_TREE_DIR` kept because
  `SKILL.template.md:67` and the conf stamp (`adopt-unattended.sh:596-622`) still read it;
  `tools/unattended/adopt-unattended.test.sh`, whose arms witnessing that a flat, nested and overridden
  memory-tree directory reaches the Skill read it through the `migrate_backlog.py` line, the Skill's
  one remaining use of that placeholder; and the kickoff manifest `memory/guides/SESSION-KICKOFF.md`,
  which watches the build method, so its `last-audit` is re-stamped in the pass commit, its lookup
  commands over the entrypoints and over a diff read again and unchanged ·
  by value: the `build-method size` and `unattended skill size` legs, which measure the shrunk files;
  the `kit/dogfood doc parity` leg, which compares each render with its source.
- **S7** — The upgrade steps (shared interface J21): two `[[upgrade]]` rows in TOOL-dSafePassage-1 S1's
  grammar, `unattended/retire-pass-checklist` in `tools/unattended/kit.toml` and
  `review-harness/retire-prebuild` in `tools/workflows/kit.toml` (§8 F5), each running
  `tools/govkit/steps/retired_dispatch_args.py` with `up`, `down` or `witness`, the target and the
  retired key, per §4 "### The upgrade steps". Observed by AC9.
  **Readers:** the retired keys' own readers are S5's. by name: READER NOT IN TREE — the two step
  rows are read by TOOL-dSafePassage-1's `upgrade_steps.py`, absent at base ·
  by value: NO VALUE READERS — the rows' values reach only that reader and the update walk it drives.
- **S8** — The kits' text: `tools/memory-tree/README.md`'s `gotchas.py` row names `--for-names`;
  `tools/roles/README.md` names `render_slot` and the `### bug-classes` block; `help/roles.md`'s "How a
  task reaches an agent" says a builder's order carries the classes its spec names. Observed by AC11.

## 3. Non-goals (OUT)

- The review side, which keeps selecting by range (NT-25): the spec audit's `AUDIT_CHECKLIST` over
  Files touched, `tier2-review`'s checklist and by-design block, M8's closing checklist,
  `MERGE-BAR.md:95`, and kickoff's `--for-paths` over entrypoints. The charter line "run it before any
  review" (`coding-governance-agents.template.md:118`) is TOOL-dFairHearing-15 S4's to retire.
- Which classes a spec names. The writer names them from the index; dIndexedDesign's reuse scout
  naming at most five (NT-26) is that build's arm.
- Any slot but `bug-classes`: units 11, 12, 17, 18 and 20 render theirs through S1's renderer.
- The legacy slot's fourth state `not-seeded`: TOOL-dFurnishedOrders-11 adds it to `SLOT_STATES`.
- Moving a syntactic class to a gate (night-pass-two point 6 item 3): dLinkedLibrary's.

### Edges

- **hands-off** `TOOL-dFurnishedOrders-11` — `render_slot`, through which the memory, code-notes, legacy and house-index slots render, with `not-seeded` added to its states
- **hands-off** `TOOL-dFurnishedOrders-12` — `render_slot`, through which the `map` slot renders
- **hands-off** `TOOL-dFurnishedOrders-17` — `render_slot`, through which the `code` slot renders
- **hands-off** `TOOL-dFurnishedOrders-20` — `render_slot`, through which the `problems` slot renders
- **hands-off** `TOOL-dFurnishedOrders-18` — `render_slot`, through which the code-notes slot's delivery and the `instructions` slot render
- **consumes-from** `TOOL-dFurnishedOrders-8` — `doc.build-method#m6-passes-commits-parallelism`, the slice `gov-builder` carries, so S6's edit to M6 re-renders that role's file
- **consumes-from** external — TOOL-dBoundRoles-3's work order and TOOL-dBoundRoles-23's `boundaries` frame slot (`tools/roles/roles_lib.py#FRAME_SLOTS`, `tools/roles/roles_lib.py#derive_frame`), PLAY-dOrderedCharter-17 S9's slot grammar and TOOL-dSafePassage-1's `[[upgrade]]` rows and `upgrade_steps.py`, each built and CLOSED at `7c685cecc`
- **hands-off** `TOOL-dFurnishedOrders-25` — `retired_dispatch_args.py` and the two `[[upgrade]]` rows, whose `witness` and `up` scan unit 25 bounds to executable call sites (id 50)
- **hands-off** `TOOL-dFurnishedOrders-29` — `render_slot`, `ORDER_SLOTS` and the `--for-names` lookup, whose reader unit 29 S24 bounds and whose slot list S26 holds once (ids 57, 10)
- **hands-off** `TOOL-dFurnishedOrders-30` — the retired dispatch keys, their step ids, the Skill's per-pass line and the gotchas contract, which unit 30 S1, S2, S4 and S10 settle (ids 6, 20, 49, 11, 21, 40, 46)

## 4. Design

### The rendered field

A builder's order for a unit whose spec names two classes:

```
### bug-classes

slot bug-classes · filled

# recurring-bug-class checklist for 2 named class(es) + 6 universal
...
- [ ] fold-text-is-unreviewed-surface (named)
      a review round's fixes are folded into fresh prose nobody has reviewed, ...
      memory/gotchas/fold-text-is-unreviewed-surface.md
```

and for one whose spec names none, `### bug-classes` then `slot bug-classes · searched-empty`. The
universals ride the field because no write set selects them: they are printed on every checklist
today (§8 F2).

### What retires and what stays

| Reader | Selects by | Fate |
|---|---|---|
| per-pass checklist: M6, Skill `:121`, verbs `:764-769`, `unattended-unit.js` `checklist`, `CHECKLIST` | the pass's diff | retired (S5, S6) |
| `prebuild` (`unattended-unit.js`, TOOL-aMendedFleet-74) | the unit's write set | retired (S5) |
| M5's lookup over "a spec's Files touched" | the spec's write set | retired (S6) |
| `gov-builder.agent.md:42-43` | the M6 checklist | re-worded (S6) |
| the `build` row of `tools/roles/workflows.toml`, naming `unit.checklist.for-paths` | the paths the work names | re-pointed to `unit.checklist.named` (S6) |
| `SPEC_COMMIT_CHECKLIST` | the spec commit's paths, read by the audit | kept, fallback re-pointed (§8 F1) |
| `AUDIT_CHECKLIST` (`unattended-build.template.js:588`, `:1374-1460`) | Files touched, for the audit | kept, review (NT-25) |
| `tier2-review`'s checklist (`tier2-review.template.js:519-597`, `:923`) | the pinned range | kept, review |
| M8, `MERGE-BAR.md:95`, `HYGIENE.md:778-806`, `memory/gotchas/INDEX.md:9-10` | the reviewed range | kept, review |
| kickoff (`SESSION-KICKOFF.md:100`, `:113`, `:149`; `card:classes` in `roles_lib.READ_KEYS`) | entrypoints | kept, orientation |
| `memory-tree/kit.toml:437`'s contract probe | the script's own path | kept, an install witness |
| the charter line (`coding-governance-agents.template.md:118`) | a range | TOOL-dFairHearing-15 S4's |
| `unattended.sh:8262` | none | kept, a historical comment |

### The upgrade steps

```toml
# tools/unattended/kit.toml
[[upgrade]]
id = "unattended/retire-pass-checklist"
up = ["python", "{gov}/govkit/steps/retired_dispatch_args.py", "up", "{target}", "checklist"]
down = ["python", "{gov}/govkit/steps/retired_dispatch_args.py", "down", "{target}", "checklist"]
witness = ["python", "{gov}/govkit/steps/retired_dispatch_args.py", "witness", "{target}", "checklist"]
surfaces = ["workflow-arg:unattended-unit.js#checklist", "command:gotchas.py --for-diff HEAD~1..HEAD"]
needs-target = false
```

`review-harness/retire-prebuild` in `tools/workflows/kit.toml` is the same with `prebuild`, and its
surfaces are `workflow-arg:unattended-unit.js#prebuild` and the two instruction units the paragraph
rendered from, `unit:unit.harness.unattended-unit.prebuild-attended.p1` and
`unit:unit.harness.unattended-unit.prebuild-declared.p1`, since `tools/govkit/step_gate.py` reds a unit
that vanishes with no row naming it. The kits' own rendered files move with `update`'s
render; what an update cannot move is the adopter's own code. So `witness` exits 0 when no tracked file
of the target outside its installed kit files passes the retired key to `unattended-unit.js` or, for
`checklist`, spells the per-pass command; `up` runs the same scan, writes nothing, and exits 1 listing
each hit and its remedy, so the walk stops with the adopter's work named; `down` writes nothing and
exits 0.

### Inventory

Minted: `render_slot`, `ORDER_SLOTS`, `SLOT_STATES`, `read_bug_class_names`, `cmd_for_names`, the
`--for-names` mode, the `### Bug classes` sub-head and `### bug-classes` block, the instruction unit
`unit.checklist.named`, the constant `RETIRED_KEY`, the two step ids and `retired_dispatch_args.py`. `python tools/lexicon/lexicon.py --suggest <name> --as py.function`
answered OK for `render_slot` and `read_bug_class_names`; the pass asks it of `cmd_for_names`.

### Migration

Specs landed before this unit carry no `### Bug classes`, so their orders render `searched-empty`,
which is true. A caller still passing `checklist` or `prebuild` is refused by name, and the upgrade
step names it at update. The rendered guides and Skill change through the kits' renders.

### Rollout

Live at landing. M6's edit changes the slice `gov-builder` carries (TOOL-dFurnishedOrders-8), so the
pass re-renders the agent files with `render_agents.py --write`.

### Files touched (estimate)

- `tools/roles/roles_lib.py`
- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `tools/roles/instructions.toml`
- `tools/roles/workflows.toml`
- `tools/roles/README.md`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/agents/gov-builder.agent.md`
- `tools/memory-tree/gotchas.py`
- `tools/memory-tree/SPEC-TEMPLATE.template.md`
- `tools/memory-tree/BUILD-METHOD.template.md`
- `tools/memory-tree/kit.toml`
- `tools/memory-tree/README.md`
- `tools/workflows/unattended-unit.js`
- `tools/workflows/unit-harness-probe.js`
- `tools/workflows/instructions.toml`
- `tools/playbook/templates/harness-prompt.template.md`
- `tools/workflows/unattended-build.template.js`
- `tools/workflows/unattended-build.js` (its render)
- `tools/workflows/unattended-build.test.sh`
- `tools/workflows/kit.toml`
- `tools/workflows/README.md`
- `tools/unattended/SKILL.template.md`
- `tools/unattended/VERBS.template.md`
- `tools/unattended/kit.toml`
- `tools/unattended/README.md`
- `tools/unattended/adopt-unattended.sh`
- `tools/unattended/adopt-unattended.test.sh`
- `tools/govkit/steps/retired_dispatch_args.py`
- `memory/TEMPLATE-SPEC.md`, `memory/guides/BUILD-METHOD.md`, `memory/guides/UNATTENDED-VERBS.md`,
  `.claude/skills/unattended/SKILL.md` (renders)
- `memory/guides/SESSION-KICKOFF.md` (its `last-audit` stamp)
- `.claude/agents/` (renders, by `render_agents.py --write`)
- `help/roles.md`

### Alternatives rejected

- **Keep `prebuild`, default off, beside the field.** A dark switch for a selection the owner retired
  (NT-24) is scaffolding the charter's YAGNI rule deletes.
- **Serve classes from a hook on the edited path.** Measured and rejected by night-pass-two point 6
  item 2: it inherits the 18%.
- **The slot line typed at each site.** Six units render slots; one renderer is one spelling, the
  grammar PLAY-dOrderedCharter-17 S9 fixed.

## 5. Production-readiness checklist

- security — no new write path in the repository; the step program reads the target and writes
  nothing; the lookup runs a tracked script with argv.
- perf / scale — one `--for-names` subprocess per order rendered for a unit, in place of a per-pass
  `--for-diff`.
- error / empty / loading states — `searched-empty` and `not-installed` say why; an unknown class, or
  a class bullet with no backticked name, refuses the render; a retired key refuses the dispatch.
- observability — each state line names its slot; each refusal names the key, the class or the spec.
- risks — a spec that names no class hands its builder none; that is the owner's NT-24 trade, and
  review keeps its range checklist.
- testing — AC1 to AC11 by a pass over scratch fixtures and `node -e` stubs; the arms of §7 at the close.
- migration — as §4 says.
- user docs — `help/roles.md`, by S8.

## 6. Acceptance criteria

- **AC1** — When `python -c` calls `roles_lib.render_slot("map", "not-installed", "no renderer")` it
  returns `### map` then `slot map · not-installed: no renderer`; `render_slot("bug-classes", "filled",
  "x")` returns the state line, a blank line and `x`; and `render_slot("maps", "filled", "x")` and
  `render_slot("map", "empty", "")` each raise `RolesError` naming the value.
  Red when: an unknown point renders, so a sibling's typo is a silent new slot.
- **AC2** — When `python tools/memory-tree/gotchas.py --for-names fold-text-is-unreviewed-surface`
  runs over gov, it prints `- [ ] fold-text-is-unreviewed-surface (named)` and every `universal: true`
  record, and no other class; `--for-names no-such-class` exits 1 with a `HYGIENE gotchas:` line
  naming it.
  Red when: the mode falls back to anchors, or an unknown name prints an empty checklist at exit 0.
- **AC3** — When `python handoff.py render --role gov-builder` runs in a scratch adopter with an
  `input:spec` whose `### Bug classes` names one class, the task's `boundaries` part holds
  `### bug-classes`, `slot bug-classes · filled` and that class's item; with a spec carrying no such
  sub-head it holds `slot bug-classes · searched-empty`; with the memory-tree kit removed it holds
  `slot bug-classes · not-installed:`.
  Red when: an order for a unit renders no `### bug-classes` block at all.
  fixture: a scratch clone with the roles and memory-tree kits installed and a fixture build.
- **AC4** — When the AC3 spec names `no-such-class`, the render exits 1, its stderr names the spec
  and `no-such-class`, and it writes no file.
  Red when: an unknown class renders as `searched-empty`.
- **AC5** — When `grep -c "prebuild"` runs over `tools/workflows/unattended-unit.js` it prints 0, and
  a `node -e` fixture running the script over a stub `agent` with `args` carrying `checklist` throws
  before any spawn, naming `checklist` and the unattended kit's retire-pass-checklist step; without it, the
  builder's prompt names `### bug-classes`.
  Red when: a retired key is ignored, so a caller believes a checklist still runs.
- **AC6** — When `grep -n "^const CHECKLIST\|checklist: CHECKLIST"` runs over
  `tools/workflows/unattended-build.template.js` it prints nothing, and `grep -n "SPEC_COMMIT_CHECKLIST ="
  -A2` there shows its no-base branch as a `--for-diff HEAD~1..HEAD` literal.
  Red when: the spec commit's checklist loses its fallback and the audit-off hand-out carries none.
- **AC7** — When `grep -c "for-diff HEAD~1..HEAD"` runs over `memory/guides/BUILD-METHOD.md`,
  `.claude/skills/unattended/SKILL.md` and `memory/guides/UNATTENDED-VERBS.md`, each prints 0;
  `grep -c "for-diff <BASE>..HEAD"` over `memory/guides/BUILD-METHOD.md` prints at least 1; and
  `wc -c` of it is at most 30720.
  Red when: M8 still points at the retired M6 checklist, or a render keeps the per-pass line.
- **AC8** — When `grep -n "### Bug classes"` runs over `memory/TEMPLATE-SPEC.md` and over its kit
  template, each prints the recurring sub-head line.
  Red when: the template and its render disagree.
- **AC9** — When `python upgrade_steps.py list` runs in TOOL-dSafePassage-1's govkit directory, it
  names both step ids; and when `retired_dispatch_args.py witness` runs over a scratch target whose
  own script passes `"prebuild"` to `unattended-unit.js`, it exits 1 naming that file, and exits 0 once the key is removed.
  Red when: the witness passes a target that still hands a retired key.
  fixture: TOOL-dSafePassage-1's reader, absent at base.
- **AC10** — When `grep -c "checklist M6"` runs over `tools/roles/agents/gov-builder.agent.md` and
  its render it prints 0, and `grep -n "unattended:SKILL.template.md" tools/memory-tree/kit.toml`
  prints no `consumer` line of the gotchas contract.
  Red when: a contract still names a consumer that no longer runs the lookup.
- **AC11** — When `grep -n "for-names"` runs over `tools/memory-tree/README.md`, and
  `grep -n "bug-classes"` over `tools/roles/README.md` and `help/roles.md`, each prints a line.
  Red when: the docs still say the build hands the per-pass checklist.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `policy fixtures` · `gotchas selftest` · `kit/dogfood doc parity` · `build-method size` · `unattended skill size` · `unattended kit gate` · `unattended skill wiring` · `unattended-build self-test` · `tier2-review self-test` · `verifier fan-out self-test` · `review-join self-test` · `workflow script syntax` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `check-wiring self-test` · `lexicon naming predicates` · `spawn-guard self-test` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/gotchas.py · covers AC2 · `--selftest` gains a named hit, a universal, an unnamed anchored miss and an unknown name, staged by selecting by anchor · none
New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC3 AC4 · a fixture spec naming one class, none, and an unknown one, staged by rendering no block for a spec without the sub-head · `FLOOR_ASSERTIONS` from 309 to 314, PINNED 2026-12-22 at `8d07fb0a5f`, for the assertions the new arm adds
New arm: tools/workflows/unattended-build.test.sh · covers AC5 AC6 · the `prebuild` arms at `:1115-1134` replaced by a dispatch passing each retired key, staged by ignoring the key; `check_layout`'s fourth verdict reads the spec commit's checklist out of the rendered script, and the arms comparing the harness's command with the Skill's are removed · `FLOOR_ASSERTIONS` from 1144 to 1135, PINNED 2026-12-22 at `8d07fb0a5f`, the retired `prebuild` arms leaving with their assertions

## 8. Open questions

- **F1 — What does `SPEC_COMMIT_CHECKLIST` fall back to once `CHECKLIST` is gone (D3)?** Options:
  (a) its own `--for-diff HEAD~1..HEAD` literal, the spec commit's checklist kept as the audit's
  review-side input; (b) `AUDIT_CHECKLIST` over the spec commit's paths with no base, read from the
  working tree; (c) no spec-commit checklist without an audit base. The spec commit's diff holds the
  specs, never a unit's write set, and its checklist joins the audit (`:1610-1622`) or the audit-off
  hand-out (`:2460`), both review. (b) moves the by-design block's read from the parent to the working
  tree; (c) drops a review input. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the only
  option keeping every review input as it stands. widens: none · relaxes: none
- **F2 — Do the universal classes ride the core field (D3)?** Options: (a) yes, printed first as
  `--for-diff` prints them; (b) only the named classes; (c) only when a spec names them. A universal is
  selected by no write set, so the retirement does not reach it. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3, the most feature-rich survivor. widens: none · relaxes: none
- **F3 — Which frame slot carries `### bug-classes`?** Options: (a) `boundaries`, beside `### allowance`;
  (b) `material`, beside the inputs. A class is a constraint on the change, not
  an input to it. As built at `7c685cecc` the slot holds `### allowance` alone: no work order carries a
  charter block, since `tools/roles/roles_lib.py#derive_harness_kind` derives `static` for every route
  and the charter rides once, in the agent file (TOOL-dBoundRoles-23 §4 "The slots"). `### bug-classes`
  joins the slot through a `tools/roles/handoff.py#FRAME_BLOCK_SLOTS` entry, sorted by
  `tools/roles/roles_lib.py#derive_frame`. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, tie-broken by TOOL-dBoundRoles-23
  §4's slot meanings. widens: none · relaxes: none
- **F4 — Is a retired dispatch key refused or ignored?** Options: (a) refused before any spawn, naming
  the key and the step; (b) ignored. (b) lets a caller believe a checklist runs, the failure the
  charter's deny-by-default rule closes. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3. widens:
  none · relaxes: none
- **FACT-QUESTION · F5 — Is `workflows/retire-prebuild` (the brief's J21) a legal step id?** Probe:
  `grep -n '^id = ' tools/workflows/kit.toml`. Observation: the descriptor's id is `review-harness`,
  and TOOL-dSafePassage-1 §4 "Data model" requires `<entry>` to equal it; the liveness assertion is that
  the same probe over `tools/unattended/kit.toml` prints `unattended`, which matches. RESOLVED (agent,
  2026-10-26, delegated): `review-harness/retire-prebuild`, rung 2. widens: none · relaxes: none
- **F6 — Does "every call of the lookup by a write set's paths" reach the review side (D3)?** Options:
  (a) build side only: M5's spec-writer lookup, the per-pass checklist and `prebuild` retire, the
  audit's Files-touched lookup and every range checklist stay; (b) every `--for-paths` caller.
  Night-pass-two point 6 items 1 and 4 (`night-pass-two.md:473-492`) retire writing-time serving and keep
  classes on review (NT-25). RESOLVED (agent, 2026-10-26, delegated): (a), rung 1, v2's own source for
  the clause. widens: none · relaxes: none
- **F7 — May this unit edit the build method, the unattended Skill, the verbs file and the spec
  format?** The clause names the build method's and the unattended Skill's text, "among them", and
  the field it adds lives in the spec format. RESOLVED (agent, 2026-10-26, delegated): yes, rung 3
  with veto 2 lifted by the grant. grants: PLAY-dClosedLoop-3 BUILD-METHOD M5, M6 and M8, the
  unattended Skill and verbs file, and TEMPLATE-SPEC's recurring sub-heads. widens: none · relaxes: none
- **F8 — The parents this unit calls were specced and unbuilt at base `2193e25d`.** As built at
  `7c685cecc` TOOL-dBoundRoles-3's work order, TOOL-dBoundRoles-23's frame
  (`tools/roles/roles_lib.py#FRAME_SLOTS`, `tools/roles/roles_lib.py#derive_frame`),
  PLAY-dOrderedCharter-17 S9's grammar and TOOL-dSafePassage-1's rows and reader
  (`tools/govkit/upgrade_steps.py`) are in the tree and their units CLOSED, so the stop below fires
  for none of them; the re-derivation of S5's and S6's readers stands. RESOLVED (agent, 2026-10-26, delegated): the build run
  re-grounds on each at the pass, re-derives S5's and S6's readers with `git grep -n -e prebuild -e
  CHECKLIST -e "for-diff HEAD~1"`, and stops the unit if a called section is still absent then, rung 1
  (the brief's rule for DEFERRED parents). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 4, the brief's J4, J5, J21 and D3,
  scout B's row 4, and the source at `1a3ce03d`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the **hands-off** bullets mirroring TOOL-dFurnishedOrders-25, TOOL-dFurnishedOrders-29, TOOL-dFurnishedOrders-30, promoted from the round-1 spec audit (`memory/builds/dFurnishedOrders/reviews/2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-12-03 · §2 S4, §3 Edges, §7, §8 F3 F8 · `render_handoff` is cited by symbol; F3 states that `boundaries` holds `### allowance` alone, with no charter block, and that the block joins through `FRAME_BLOCK_SLOTS` and `derive_frame`; F8 and the Edges line state the parents as built; the leg line gains `spawn-guard self-test`, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-1-reground-brief and the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck, rows 8, 9, 10.
- rev-4 · 2026-12-22 · §2 S4 S5 S6, §4 What retires and what stays, The upgrade steps, Inventory and Files touched, §5, §7 · folds the deviation records of the built unit: `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-637` (the harness's prompt text is changed in its instruction units and template, and re-rendered), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-638` (`RETIRED_KEY` joins the second key from its halves), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-639` (the `build` workflow row names `unit.checklist.named`), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-640` (`FRAME_ORDER` lists the block), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-641` (the unattended adopter's arms read the `migrate_backlog.py` line), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-642` (the unit harness's probe drops the retired argument), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-643` (the layout check's fourth verdict and the removed command comparison), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-644` (the retire-prebuild step's surfaces name the retired units), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-645` (the harness's sentence falls back to the spec's named classes), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-646` (a bullet with no backticked name refuses the render), `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-647` (the method's trims) and `2026-12-22-build-TOOL-dFurnishedOrders-4-deviation-648` (the kickoff manifest's re-stamp).
- rev-5 · 2026-12-24 · §7 the `unattended-build.test.sh` New arm line · folds the deviation record of the built unit `2026-12-23-build-TOOL-dFurnishedOrders-4-deviation-865`: the floor falls with the retired `prebuild` arms, by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-57-closing-folds.
- rev-6 · 2026-12-24 · §7 the `adopt-roles.test.sh` New arm line · folds the deviation record of the built unit `2026-12-24-build-TOOL-dFurnishedOrders-4-deviation-871`: the floor rises with the new arm's assertions, by the brief 2026-12-24-prompt-TOOL-dFurnishedOrders-60-last-folds.

## 10. Reuse audit

The seams extended: `records` and `build_record` (`tools/memory-tree/gotchas.py:289`, `:271`), which
key each record by its `name`, and the checklist print (`:734-748`), which `--for-names` reuses; the
dispatch in `main` (`:1327`, `:1366-1381`); `render_handoff`'s `Not supplied, optional:` line
(`tools/roles/handoff.py:412-414`), the one absent-input rendering today, which the slot renderer
generalises; `resolve_kit_dir` (`tools/roles/roles_lib.py:97`) for the memory-tree kit. `python
tools/codebase-map/reuse_lookup.py "render an optional work order field in its filled, searched-empty
or not-installed state"` returned name-stem candidates (`search`, `note`, `render_line`), none a slot
renderer; `python tools/codebase-map/reuse_lookup.py "print the checklist items of bug class records
named by the spec"` ranked `records` in `gotchas.py` first, the seam S3 extends. The recall probe
returned scout B's row, the fates record's `RESHAPED` row for `gotchas.py` (`fates.md:66`), the
night-pass-two review's M11, TOOL-aMendedFleet-74, which made `prebuild`, and TOOL-dFairHearing-15,
which owns the review checklist and the charter line. Where scout B and source disagree: scout B
read `MEMORY_TREE_DIR` as existing only for the Skill's checklist line, and source shows
`SKILL.template.md:67` and the conf stamp read it too, so S6 re-words the adopter and keeps the key;
scout B did not list the `[[contract]]` consumer at `tools/memory-tree/kit.toml:439` or M8's pointer
at `BUILD-METHOD.template.md:253`, both readers S6 now names.

Recall terms used: `python tools/memory-recall/query.py "why does the bug-class checklist selected by
a write set retire and what replaces it in the work order" --terms "gotchas for-paths for-diff
prebuild per-pass checklist NT-24 NT-25 bug-classes slot not-installed searched-empty"`

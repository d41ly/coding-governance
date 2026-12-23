# TOOL-dSteadyHold-10 — the instruction units selftest green: the fixture declares its families and holds its work order's reuse slot fixed

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-aTetheredBrood-26 TOOL-dBoundRoles-103

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 |
| [2026-12-23-build-TOOL-dSteadyHold-10-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-10-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-10-deviation-42.md](../build/2026-12-23-build-TOOL-dSteadyHold-10-deviation-42.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-10-deviation-43.md](../build/2026-12-23-build-TOOL-dSteadyHold-10-deviation-43.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-10-deviation-44.md](../build/2026-12-23-build-TOOL-dSteadyHold-10-deviation-44.md) | deviation | — |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 reds three checks of the instruction units selftest at dcfa9270. One
fixture repository declares no id families, so the row-grammar read it reaches refuses. Two work-order
pins break because the render gained a `task:reuse` block whose text names the fixture's absolute temp
path. This unit fixes the fixture's two states it inherits by omission, so each pin reads fixed bytes.

## 2. Scope (IN)

The held-step log is `held_instruction_units_selftest.txt` under the build's scratch `jobs/` folder,
read at writing time. It ends `fixture · FAILED · 3 expectation(s) failed`.

- **S1** — `arm_two_kits` in `tools/playbook/instruction_units.py` writes a `.memory-tree.conf` that
  declares `FAMILIES` beside `MEMORY_ROOT`, so `read_tree_edges` reaches `row_grammar.py --decisions
  --json` with a family to recognise. The check `read_tree_edges reads the two kits and the overlay
  alone` goes green. Today its refusal reads `row-grammar: FAMILIES is empty, so no row could be
  recognised and this check would pass by finding nothing`. Observed by AC1.
- **S2** — `arm_work_order` writes a fixture `.governance/policy.toml` setting `reuse.delivery =
  "on-demand"` and commits it in the fixture's default-branch commit, since the roles kit's policy read
  answers the landed revision (`roles_lib.read_policy_setting`). So the render hands no `task:reuse` block to a role whose reads name no `task:` key.
  The checks `every slot` and `two slots with nothing to fill` then read the `ORDER_CASES` bytes as
  pinned, and their `task-sha` values return to the pinned `a2ca469e5fe5` and `7536efaad77e`.
  Observed by AC2.
- **S3** — The arm `a template moving a slot moves the bytes` still reads bytes that differ from the
  pin once S2 lands, so S2 leaves that guard live. Observed by AC3.

## 3. Non-goals (OUT)

- The `task:reuse` block's text where no codebase-map kit resolves. It names the absolute paths
  `resolve_kit_dir` looked in, and a work order is committed under `prompts/`. That is a defect of the
  roles kit for its own unit.
- The reuse slot's own render, which the roles and codebase-map kits' suites hold.
- Every instruction-units arm the log prints green.

### Edges

none

## 4. Design

Both reds are the fixture inheriting a default it never chose.

`arm_two_kits` (`tools/playbook/instruction_units.py@3fd0c9734792`, at `def arm_two_kits`) writes
`MEMORY_ROOT=memory` alone. `read_tree_edges` (`tools/playbook/edge_grammar.py@c800ee620753`) runs the
row-grammar checker for decision rows, and that checker refuses an empty `FAMILIES` rather than pass by
finding nothing. That refusal is the checker's own guard against the class
`fixture-passes-by-finding-nothing`, and the fixture must meet it. S1 declares one family, in the
`<stream>:<PREFIX>` form this repository's own conf uses.

`arm_work_order` pins the bytes `handoff.py render` printed before the work-order template, so a
template edit that moves bytes reds. `TOOL-dLinkedLibrary-2` S8 then made every named unit's render
carry a `task:reuse` block, read from the codebase-map kit's `house_index.py --slot`
(`tools/roles/handoff.py@f1dfa650e11f`, at `def read_reuse_slot`). The fixture copies the roles,
memory-tree and policy kits and not that one, so the block reads `not searched — no codebase-map kit
holding house_index.py in this install: looked in <three absolute paths>`. Those paths hold the run's temp
directory, and `task-sha` covers them. So no fixed pin can match the render, and normalizing the path in
the arm would still leave a hash of it.

The catalogue's `reuse.delivery` key, `on-demand`, hands the block only to a role whose reads name
`field.task.reuse`. The fixture role reads none, so S2's one policy line removes the block and its path,
and the pin goes back to the bytes it was written for. The arm then grades what it was written for, the
template's bytes.

### Files touched (estimate)

- `tools/playbook/instruction_units.py`

### Alternatives rejected

- Re-pinning `ORDER_CASES` to today's bytes with the temp root normalized. The `task-sha` hashes the
  absolute path, so the pin moves with every run.
- Copying the codebase-map kit into the fixture. `house_index.py --slot` then reads an index the fixture
  never built, and its output joins the bytes the arm pins.

## 5. Production-readiness checklist

- security — N/A: no write path; the absolute-path text in a committed work order is named out of scope.
- perf / scale — N/A: one conf line and one policy line in two fixtures.
- error / empty / loading states — S1 keeps the row-grammar checker's empty-population refusal.
- observability — N/A: no output of the kit moves.
- risks — a later render change the pinned bytes would hide; S3 keeps the template guard live.
- testing — AC1 to AC3 are direct calls of the fixture's arms.
- migration — N/A: no stored shape changes.
- user docs — N/A: no adopter-facing behaviour changes.

## 6. Acceptance criteria

- **AC1** — When `arm_two_kits` runs in a fresh fixture, its `read_tree_edges` check passes, and the
  `bad` list it reads is empty.
  Red when: the fixture's conf declares no `FAMILIES`.
- **AC2** — When `arm_work_order` runs in a fresh fixture, both `ORDER_CASES` checks pass, and the
  rendered bytes hold no `task:reuse` heading.
  Red when: the fixture's policy file is left out, or left uncommitted.
- **AC3** — When `arm_work_order` swaps the template's two slots, the render differs from the pin.
  Red when: the swap is undone before the render.

## 7. Gates

`instruction units selftest` · `memory hygiene` · `lexicon naming predicates` · `policy fixtures`

The close runs the bar once. The instruction units selftest is a held suite: it runs only on the owner's
typed `slow suites:`, and until then it is named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.

## 10. Reuse audit

The seams are the fixture's own `.memory-tree.conf` write and the catalogue's `reuse.delivery` key, read by
`read_reuse_slot` already. Beyond them, no existing seam fits: no fixture helper writes a policy file for
this suite.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"

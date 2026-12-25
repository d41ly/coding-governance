# TOOL-dMendedMail-11 — retired: the transition `notify-shape` plant already holds

**Status:** WONTDO · rev-1 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 3 · retired: the plant owes exit 1 and prints its owed lines, so there is no defect to fix (section 4)

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-11-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-11-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-11-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-11-2-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

None is left. The unit was opened to repair a red `notify-shape` plant in
`tools/loop/loop_transition.py`, and that premise was wrong: the plant is a negative control, and
its exit 1 is the exit its suite rows owe.

## 2. Scope (IN)

- **S1** — This unit builds nothing. `notify-shape` stays as it is at base. Observed by AC1.

## 3. Non-goals (OUT)

- Making the plant print `held` and exit 0 when run alone. That would change both of its owed rows,
  and `line-drift` owes exit 1 in the same way.
- The failures that do red the suite `loop transition record`. Its other plants belong to sibling
  units.

### Edges

none

## 4. Design

No change. The evidence for retiring the unit was read on 2026-12-23. In it,
`tools/loop/loop_transition.py` is blob `548c1061a17c` at `dcfa9270`, the commit CI ran, and at
`e0f261ed`.

- **The owed rows.** `tools/loop/loop_transition.py#run_selftest` holds two rows for the plant,
  `notify-shape` and `notify-shape check`, from
  `tools/loop/loop_transition.py@548c1061a17c:2387`. Both owe exit 1. The first owes the
  `definition · AGENTS.md reads` line, and the second owes `· 1 finding(s)`. The plant prints both.
- **The local run.** Five rows ran through the real `run_selftest`, filtered by a scratch script:
  `definition`, `default check`, `line-drift` and the plant's two. All five passed.
- **The CI log.** The suite's log in run 51049694464 holds no `notify-` row, passed or failed. The
  suite stopped before them on `KeyError: 'relations'`, which is TOOL-dMendedMail-2's defect.
- **No second literal.** The plant, the check and the owed rows all derive from `PROGRESS_LINE`, and
  the passing `definition` row holds that constant to the real `AGENTS.md`.

### Files touched (estimate)

None.

## 5. Acceptance criteria

- **AC1** — When `python tools/loop/loop_transition.py --fixture --plant notify-shape` runs on the
  unchanged file, it exits 1 and prints the `definition · AGENTS.md reads` line and
  `· 1 finding(s)`.
  Red when: the check stops reporting a progress definition that lacks its detail field, so the
  plant exits 0.

## 6. Gates

`memory hygiene`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft, written as a retired unit.

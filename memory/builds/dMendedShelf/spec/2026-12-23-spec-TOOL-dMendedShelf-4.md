# TOOL-dMendedShelf-4 — the govkit self-test's fragment-wiring fixture creates the directory it copies into

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-aLevelledCopy-14

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-4-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-4-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dMendedShelf-4-deviation-7.md](../build/2026-12-23-build-TOOL-dMendedShelf-4-deviation-7.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-4-deviation-8.md](../build/2026-12-23-build-TOOL-dMendedShelf-4-deviation-8.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-4-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-4-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-4-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-4-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-4-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-4-fold.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The govkit self-test ends on a `FileNotFoundError` in its first fixture, so on held run 51049694464
none of its later arms ran. This unit restores the directory the fixture copies into, so the suite
runs past its first fixture and grades the deployer again.

## 2. Scope (IN)

- **S1** — `tools/govkit/selftest.py#check_fragment_wiring` creates `t / PFX / KIT_NAMES["runtime"]`
  before it copies `settings-merge.py` into `t / PFX`. Observed by AC1.
- **S2** — The arms past `check_fragment_wiring` that the held run never reached are named owed to the
  owner's `slow suites:` and the daily held job, and any red one reveals is classed by the rule this
  build's README states before it is fixed. Observed by AC2.

## 3. Non-goals (OUT)

- Fixing a red the suite reveals past this fixture in this unit. Such a red is its own mechanism, filed
  as an ask or added as a unit by M2's AMEND.
- The suite's other copies of the same fixture shape in `tools/check-wiring.test.sh`, which
  `TOOL-dMendedShelf-3` owns.

### Edges

none

## 4. Design

The copy has had no directory since `49e8d0c5`. That commit dissolved the unattended kit and took out
the line `(t / PFX / KIT_NAMES["unattended"]).mkdir(parents=True)`, which ran before the copy and made
`t / PFX` as a side effect. The `mkdir` of the runtime kit's directory, added by `abdeec3d`, runs
after the copy: the `settings-merge.py` copy is `tools/govkit/selftest.py@654cf89b:3522` and the
`mkdir` is `tools/govkit/selftest.py@654cf89b:3525`. The fix moves the line-3525 `mkdir` ahead of
the line-3522 copy, so one line makes the directory both copies need.

A probe on 2026-12-23 loaded the BASE source with that one line moved and called
`check_fragment_wiring` over a scratch directory. It raised nothing and recorded no failure, where the
BASE source raised `FileNotFoundError`. That reading is PINNED to blob `654cf89b`.

### Files touched (estimate)

- `tools/govkit/selftest.py`
- `tools/govkit/govkit.py` — `KIT_GOVKIT_VERSION`, where the kit epoch leg asks a bump
- `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-4-1-acceptance-ledger.md` —
  names `govkit selftest` owed and the full run not observed, the record S2 and AC2 read

## 5. Production-readiness checklist

- security — N/A: a test fixture's directory order; no write path or surface.
- perf / scale — N/A: one `mkdir` moves.
- error / empty / loading states — N/A: the fixture's inputs are unchanged.
- observability — the suite's arm labels are unchanged.
- risks — the suite runs arms the held job has not reached since `49e8d0c5`; a red among them is
  revealed, not caused, by this unit, and S2 classes it.
- testing — AC1 is a probe of the fixture function alone, seen red at BASE.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour moves.

## 6. Acceptance criteria

- **AC1** — When a probe imports the govkit self-test's module and calls `check_fragment_wiring` over a
  scratch directory, it raises nothing and leaves `FAILURES` empty. At BASE the same call raises
  `FileNotFoundError` naming `settings-merge.py`.
  Red when: the `mkdir` runs after the copy, or the copy targets a directory nothing creates.
- **AC2** — When the unit's acceptance ledger is read, it names `govkit selftest` as owed to the
  owner's `slow suites:` and to the daily held job, and names each red the full run revealed with its
  class, or says the full run has not been observed.
  Red when: the ledger claims the suite green without a full run.
  permission: the full suite is a slow suite, run only on the owner's typed opt-in.

## 7. Gates

`govkit selftest` · `recall floor` · `recall floor arms` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/govkit/selftest.py · covers AC1 · the BASE order, the runtime kit's mkdir after the copy · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 · §4 Files touched · §7 · folds `2026-12-23-build-TOOL-dMendedShelf-4-deviation-7`
  and `2026-12-23-build-TOOL-dMendedShelf-4-deviation-8`; §4 cites the copy and the `mkdir` by their
  own lines, Files touched gains the acceptance ledger AC2 reads, and §7 gains the `recall floor` leg
  whose `memory/` guard the ledger path trips.

## 10. Reuse audit

No existing seam fits beyond the fixture's own `mkdir` line, which moves; nothing new is built. The
history read is `git log -L` over the fixture's first lines, which names `49e8d0c5` and `abdeec3d`.
No reuse scout record exists for this build, and the recall probe returned only the held-red ask
filings, which is the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`

# TOOL-dMendedShelf-11 — the foreign-prefix parity suite declares every row that runs whole

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · advances TOOL-aLevelledCopy-11

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-11-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-11-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dMendedShelf-11-deviation-5.md](../build/2026-12-23-build-TOOL-dMendedShelf-11-deviation-5.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-11-deviation-6.md](../build/2026-12-23-build-TOOL-dMendedShelf-11-deviation-6.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-11-widen-3.md](../build/2026-12-23-build-TOOL-dMendedShelf-11-widen-3.md) | widen | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 |
| [2026-12-23-prompt-TOOL-dMendedShelf-11-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-11-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-11-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-11-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-11-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-11-fold.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 |

<!-- /gen:spec-records -->

## 1. Goal

The foreign-prefix parity suite prints 59 red rows at the `scripts` prefix on held run 51049694464,
PINNED to its log. 26 of them are its own arm, `an undeclared whole run: it printed no probe marker`.
The other 33 are reds it inherits from the suites it re-runs. This unit declares each of the 26 as a
whole run with a reason true of its argv, so every red the suite still prints names a suite another
unit or build owns.

## 2. Scope (IN)

- **S1** — `WHOLE_RUN` in `tools/run-gates/foreign-prefix.gov.test.sh` gains one `row|reason` entry
  per row §4's table names, in the array's existing shape. Observed by AC1.
- **S2** — Each reason states what its row's argv is, in one of two classes. A row whose argv is a
  `--selftest` or `--fixture` mode of a shipped module takes the reason the array already gives such a
  row: a probe site would be adopter-facing. A row whose argv is a standalone fixture program takes a
  reason naming the program and the kit a sibling build owns, so no probe site is added from here.
  Observed by AC2.
- **S3** — Each of the 33 inherited reds is named by its suite in the unit's acceptance ledger,
  beside the unit or build that owns it. Observed by AC3.

## 3. Non-goals (OUT)

- Adding a probe site to any of the 26 suites. 21 of them are in `tools/loop/` and `tools/runtime/`,
  which sibling builds own. The rest are modes of a shipped engine the array's own reason covers:
  `ratchet selftest` runs `ratchet.py --fixture`, so its entry reads a `--fixture` mode, and the
  four others read a `--selftest` mode.
- Fixing any inherited red. Each belongs to its own suite, several of them this build's other units.
- Deriving the whole-run kind from argv instead of declaring it. The suite's header records that the
  rows are DECLARED (§8 F4 (b) of the unit that built it).

### Edges

none

## 4. Design

### The undeclared rows

Read from the held log on 2026-12-23, their argv from `tools/gate-legs.json` at BASE.

| Row | Argv | Class |
|---|---|---|
| history-store selftest | `history_store.py --selftest` | mode |
| leg-factory selftest | `leg_factory.py --selftest` | mode |
| loop adapt, breakpoint, claims, composition fixtures | each module's `--selftest` | mode |
| loop computed witness, definition fixtures, parent routes | each module's `--selftest` | mode |
| loop probe, request, upstream fixtures | each module's `--selftest` | mode |
| loop scenario fixtures, loop splice check | `check --selftest` | mode |
| powershell hygiene selftest | `ps-hygiene.py --selftest` | mode |
| ratchet selftest | `ratchet.py --fixture` | mode |
| runtime bindings, session-binding fixtures | each module's `--fixture` | mode |
| runtime hook-cap fixtures | `conformance.py run --replay` | mode |
| runtime graph, lifecycle, limits, owner, progress, waits fixtures | a `*_fixture.py` program | program |
| tags positional selftest | `positional.py --selftest` | mode |

The suite reds in both directions (`tools/run-gates/foreign-prefix.gov.test.sh@f04fd28f:48`). A
declared row that prints the probe marker is a stale declaration, so a suite that later gains a probe
site reds here until its row leaves the array. A declared row runs whole at each prefix, in the same
pool as the probes, so the suite's cost grows by these rows' whole runs.

### Files touched (estimate)

- `tools/run-gates/foreign-prefix.gov.test.sh`
- `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-11-1-acceptance-ledger.md` —
  names each inherited red by its suite and its owner, the record S3 and AC3 read

## 5. Production-readiness checklist

- security — N/A: a declaration array in a test.
- perf / scale — the 26 declared rows, DERIVED from the held log, run whole instead of reading red after a whole run, which they already did;
  the wall time is unchanged, since an undeclared row runs whole today too.
- error / empty / loading states — a row the `--list` population no longer holds is a stale
  declaration the suite already names.
- observability — every declared row is printed on every run, as the header states.
- risks — a reason that misstates its argv passes this suite unread; AC2 checks each against argv.
- testing — AC1 and AC2 read the array against the held log's population and `tools/gate-legs.json`.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour moves.

## 6. Acceptance criteria

- **AC1** — When a probe reads `WHOLE_RUN` out of the foreign-prefix suite's source and the
  `an undeclared whole run` rows out of the held log, every held row is declared. At BASE all 26 are
  absent.
  Red when: a row of §4's table is left undeclared.
  figure: the row count is DERIVED from the held log at the observation.
- **AC2** — When the same probe joins each new entry to its leg's `argv` in `tools/gate-legs.json`, every
  `mode` reason sits on a row whose argv carries `--selftest`, `--fixture` or `--replay`, and every
  `program` reason on a row whose argv carries neither.
  Red when: a reason names a class its argv does not have.
- **AC3** — When the unit's acceptance ledger is read, each of the 33 inherited reds names its suite
  and its owner, and none names this suite's own arm.
  Red when: an inherited red is left unnamed, or an own-arm red remains.
  permission: observing the suite's own reds at the tip runs a slow suite, on the owner's typed
  `slow suites:` only; the held log stands in until then.

## 7. Gates

`foreign-prefix parity (every self-test at three prefixes)` · `memory hygiene` · `writing practice (records and units)` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/foreign-prefix.gov.test.sh · covers AC1 · the BASE array, under which each held row reds as undeclared · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §3 · §4 Files touched · §7 · folds `2026-12-23-build-TOOL-dMendedShelf-11-deviation-5`
  and `2026-12-23-build-TOOL-dMendedShelf-11-deviation-6`; §7 gains the two recall-floor legs whose
  `memory/` guard the ledger path trips.

## 10. Reuse audit

No existing seam fits beyond the suite's own `WHOLE_RUN` array, which this unit extends in its own
shape; no second declaration home is added. No reuse scout record exists for this build, and the
recall probe returned only the held-red ask filings, which is the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`

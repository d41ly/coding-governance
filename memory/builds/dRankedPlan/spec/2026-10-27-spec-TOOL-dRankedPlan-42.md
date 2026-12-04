# TOOL-dRankedPlan-42 — the `~` refusal of `--asks --path` is observed on the literal value, past the shell's tilde expansion

**Status:** DEFERRED · rev-2 · 2026-10-27 · node a · Tier-2 · base 0689e7fa · streams tooling · order 19 · advances TOOL-dRankedPlan-17

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dRankedPlan-42-deviation-421.md](../build/2026-10-27-build-TOOL-dRankedPlan-42-deviation-421.md) | deviation | — |
| [2026-10-28-build-TOOL-dRankedPlan-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dRankedPlan-1-agent-ledger.md) | log | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 TOOL-dRankedPlan-19 TOOL-dRankedPlan-20 TOOL-dRankedPlan-21 TOOL-dRankedPlan-22 TOOL-dRankedPlan-23 TOOL-dRankedPlan-24 TOOL-dRankedPlan-25 TOOL-dRankedPlan-26 TOOL-dRankedPlan-27 TOOL-dRankedPlan-28 TOOL-dRankedPlan-29 TOOL-dRankedPlan-30 TOOL-dRankedPlan-31 TOOL-dRankedPlan-32 TOOL-dRankedPlan-33 TOOL-dRankedPlan-34 TOOL-dRankedPlan-35 TOOL-dRankedPlan-36 TOOL-dRankedPlan-37 TOOL-dRankedPlan-38 TOOL-dRankedPlan-39 TOOL-dRankedPlan-40 TOOL-dRankedPlan-41 TOOL-dRankedPlan-43 TOOL-dRankedPlan-44 TOOL-dRankedPlan-45 TOOL-dRankedPlan-46 TOOL-dRankedPlan-47 TOOL-dRankedPlan-48 TOOL-dRankedPlan-49 TOOL-dRankedPlan-50 TOOL-dRankedPlan-51 TOOL-dRankedPlan-52 TOOL-dRankedPlan-53 TOOL-dRankedPlan-54 TOOL-dRankedPlan-55 TOOL-dRankedPlan-56 TOOL-dRankedPlan-57 TOOL-dRankedPlan-58 TOOL-dRankedPlan-59 TOOL-dRankedPlan-60 TOOL-dRankedPlan-61 TOOL-dRankedPlan-62 TOOL-dRankedPlan-63 TOOL-dRankedPlan-64 TOOL-dRankedPlan-65 TOOL-dRankedPlan-66 TOOL-dRankedPlan-67 TOOL-dRankedPlan-68 TOOL-dRankedPlan-69 TOOL-dRankedPlan-70 TOOL-dRankedPlan-71 TOOL-dRankedPlan-72 TOOL-dRankedPlan-73 TOOL-dRankedPlan-74 TOOL-dRankedPlan-75 TOOL-dRankedPlan-76 TOOL-dRankedPlan-77 TOOL-dRankedPlan-78 TOOL-dRankedPlan-79 TOOL-dRankedPlan-80 TOOL-dRankedPlan-81 TOOL-dRankedPlan-82 TOOL-dRankedPlan-83 |
| [2026-10-28-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 TOOL-dRankedPlan-19 TOOL-dRankedPlan-21 TOOL-dRankedPlan-22 TOOL-dRankedPlan-23 TOOL-dRankedPlan-24 TOOL-dRankedPlan-25 TOOL-dRankedPlan-26 TOOL-dRankedPlan-27 TOOL-dRankedPlan-28 TOOL-dRankedPlan-29 TOOL-dRankedPlan-30 TOOL-dRankedPlan-31 TOOL-dRankedPlan-32 TOOL-dRankedPlan-33 TOOL-dRankedPlan-37 TOOL-dRankedPlan-38 TOOL-dRankedPlan-45 TOOL-dRankedPlan-48 TOOL-dRankedPlan-51 TOOL-dRankedPlan-52 TOOL-dRankedPlan-57 TOOL-dRankedPlan-60 TOOL-dRankedPlan-61 TOOL-dRankedPlan-62 TOOL-dRankedPlan-64 TOOL-dRankedPlan-67 TOOL-dRankedPlan-74 TOOL-dRankedPlan-77 TOOL-dRankedPlan-81 |
| [2026-10-27-review-TOOL-dRankedPlan-38-spec-audit.md](../reviews/2026-10-27-review-TOOL-dRankedPlan-38-spec-audit.md) | spec-audit | TOOL-dRankedPlan-43 TOOL-dRankedPlan-38 TOOL-dRankedPlan-39 TOOL-dRankedPlan-40 TOOL-dRankedPlan-41 TOOL-dRankedPlan-44 TOOL-dRankedPlan-45 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 30 to 37
(`memory/builds/dRankedPlan/reviews/2026-10-27-review-TOOL-dRankedPlan-30-spec-audit.md`) confirmed
**finding 10 at HIGH**, item **H4**. `TOOL-dRankedPlan-37` AC19 runs `gen_build_index.py --asks --path
~/x` unquoted. Bash expands the tilde, MSYS rewrites it to `C:/Users/<user>/x`, and the program refuses
it by the drive-letter rule it already has. So that half of AC19 is green before unit 37 S23 is built,
and it would stay green if `read_asks_args` were never routed through `check_repo_relative_path`. This
unit observes the refusal on the literal value: a selftest case hands `read_asks_args` the string
`~/x` with no shell in between, and AC19's command line is respelled quoted, with its red case
recorded at base. It repairs `TOOL-dRankedPlan-37`, so it sits one order above it.

## 2. Scope (IN)

- **S1** — The selftest case. `gen_build_index.py --selftest` gains a case that calls
  `_read_asks_run` (`tools/memory-tree/gen_build_index.py:4382`) with `["--path", "~/x"]` and with
  `["--path", "~"]`, and asserts each returns 2 with a stderr line naming the value and `~`. The argv
  list reaches `read_asks_args` as written, so no shell can expand it. Observed by AC1.
- **S2** — AC19's CLI half respelled. `TOOL-dRankedPlan-37` AC19's command becomes
  `gen_build_index.py --asks --path '~/x'`, quoted, which exits 2 naming `~`. Its red case is the base
  reading: at 0689e7fa the quoted value exits 0 and prints the backlog summary. This supersedes the
  unquoted spelling in unit 37 AC19. Observed by AC2.

## 3. Non-goals (OUT)

- The helper itself, `check_repo_relative_path`, and its other two callers: `TOOL-dRankedPlan-37` S23.
- The backslash forms of the same helper (finding 40): `TOOL-dRankedPlan-45`'s item.
- A tilde in `ROUTED_PATHS`. `routed_commits.py` already refuses a leading `~` at base
  (`tools/memory-tree/routed_commits.py:159`), and the conf value reaches it with no shell.

### Edges

- **consumes-from** `TOOL-dRankedPlan-37` — S23's routing of `read_asks_args` through `check_repo_relative_path` and AC19, whose CLI half S2 respells; without S23 the literal `~/x` is admitted and S1's case reds

## 4. Design

### Evidence

- Measured 2026-10-27 at base 0689e7fa in this worktree's Git Bash: `python
  tools/memory-tree/gen_build_index.py --asks --path ~/x` exits 2 with "`C:/Users/daily-agent/x` is
  absolute or climbs out with `..`", and the same command with `'~/x'` quoted exits 0. Both are PINNED.
- `read_asks_args` (`tools/memory-tree/gen_build_index.py:3282`) folds `\` to `/` and refuses `/`, a
  drive letter and `..` (:3339-3342), but not `~`.
- `_read_asks_run(root, conf, argv)` (:4382) is the selftest's own route into `read_asks_args`, already
  used for `--path` cases at :7262-7272.

### Why both halves

S1 is the arm: it reds on any build that leaves `~` admitted, on every shell and on Linux CI, because no
shell sits between the case and the reader. S2 keeps AC19's command honest for a builder who runs it by
hand, and its recorded red case proves the quoted form moves.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| the `--path '~'` selftest case | `gen_build_index.py --selftest` case | none |

### Rollout

Live at landing, at order 19, after unit 37 S23 has routed the reader through the helper.

### Files touched (estimate)

- `tools/memory-tree/gen_build_index.py`: S1

### Alternatives rejected

- **Respell AC19 quoted and add nothing else.** The criterion would then rest on a builder's shell
  quoting, and a later edit that unquotes it would turn it vacuous again with nothing red.

## 5. Production-readiness checklist

- security — no new surface; the case pins a refusal the shared helper adds.
- perf / scale — two in-process calls in the selftest.
- error / empty / loading states — bare `~` is covered beside `~/x`.
- observability — the selftest names the case and the value it refused.
- risks — none.
- testing — S1's case, red at base and green after unit 37 S23.
- migration — none.
- user docs — N/A — no user-facing surface moves.

## 6. Acceptance criteria

- **AC1** — When a probe imports the memory-tree kit's `gen_build_index.py` at this unit's tip and
  calls `_read_asks_run` with `["--path", "~/x"]` and with `["--path", "~"]`, the calls S1's case
  makes, each returns 2 with a stderr line naming the value and `~`; with
  `check_repo_relative_path` made to admit `~`, the `~/x` call no longer returns 2.
  Red when: the reader admits a literal `~/x`.
- **AC2** — When `python tools/memory-tree/gen_build_index.py --asks --path '~/x'` runs at this unit's
  tip, it exits 2 and its message names `~`.
  Red when: the quoted value exits 0, as it does at base.
  figure: the base exit 0 is PINNED, measured 2026-10-27 at 0689e7fa.

## 7. Gates

`build-index selftest` · `tier2-review self-test` · `policy fixtures` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 · the `--path '~'` selftest case, staged by a `check_repo_relative_path` that admits a leading `~` · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 30 to 37, finding 10 (HIGH,
  item H4), repairing `TOOL-dRankedPlan-37`.
- rev-2 · 2026-12-03 · AC1 · AC1 observes the refusal by a direct probe of `_read_asks_run` on the literal value, the suite staying on the `New arm:` line, by the brief 2026-12-03-prompt-TOOL-dRankedPlan-15-reground-brief and the record 2026-12-03-build-TOOL-dRankedPlan-1-asbuilt-crosscheck, no row.

## 10. Reuse audit

The seam extended is the selftest's own `_read_asks_run` (`tools/memory-tree/gen_build_index.py:4382`),
which already drives `--path` cases without a shell. `python tools/codebase-map/reuse_lookup.py "refuse a
path that is absolute, has a drive letter, a tilde or climbs with dot dot"` was run by
`TOOL-dRankedPlan-37` and ranked name stems only, and no seam beyond that helper is needed here. The
recall query returned this audit's H4 item, which agrees with the measurement, beside this spec itself
and an unrelated dDeclaredLoop ask.

Recall terms used: `python tools/memory-recall/query.py "how is a tilde path refusal observed past shell expansion" --terms "tilde expansion quoted argument asks path refusal check_repo_relative_path selftest literal value MSYS drive letter"`

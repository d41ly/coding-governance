# TOOL-dIndexedDesign-10 — the playbook record kind: its row, its one resolver, the `repeat` route resolving through it, and `check-playbook` as Design's pack

**Status:** CLOSED · rev-8 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams tooling · order 13 · closes TOOL-dIndexedDesign-19 · advances TOOL-dIndexedDesign-17

**Carries:** cl-dClosedLoop-0392@c9f3c2f0 whole
**Carries:** node:record-kind.playbook

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-d.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-d.md) | research | TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-1 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-10-deviation-101.md](../build/2026-11-05-build-TOOL-dIndexedDesign-10-deviation-101.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-26-build-TOOL-dIndexedDesign-10-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-deviation-582.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-deviation-582.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-deviation-583.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-deviation-583.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-deviation-584.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-deviation-584.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-deviation-585.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-deviation-585.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-deviation-586.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-deviation-586.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-deviation-587.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-deviation-587.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-deviation-588.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-deviation-588.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-red-fix-3.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-red-fix-3.md) | red-fix | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-widen-19.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-widen-19.md) | widen | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-widen-20.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-widen-20.md) | widen | — |
| [2026-12-26-build-TOOL-dIndexedDesign-10-widen-21.md](../build/2026-12-26-build-TOOL-dIndexedDesign-10-widen-21.md) | widen | — |
| [2026-12-27-build-TOOL-dIndexedDesign-10-deviation-655.md](../build/2026-12-27-build-TOOL-dIndexedDesign-10-deviation-655.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-10-deviation-708.md](../build/2026-12-27-build-TOOL-dIndexedDesign-10-deviation-708.md) | deviation | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-10-1-spec-writer.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-10-1-spec-writer.md) | journal | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-10-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-10-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-10-2-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-10-2-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-10-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-10-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-10-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-10-fold.md) | research | — |
| [2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-3 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

A playbook is "a design record kind carrying dScriptedRepeat's canon, which an ordinary build authors
and the `repeat` disposition follows" (night pass, point 6; layer-memory.md:419), yet no registry row
names it and no reader answers "is this path a playbook". The unattended kit already holds every part
of the kind's behaviour: the canon `tools/unattended/check-playbook.sh` derives from the template's
section table, the declaration block and its two readers
(`tools/unattended/check-playbook.sh#declared_list`, `tools/unattended/check-playbook.sh#declared_scalar`),
pieces identified by hash (`tools/unattended/unattended.sh#record_piece`), sets identified by the ordered
piece hashes (`tools/unattended/unattended.sh#verb_record_set`), and amendment by proposal
(`tools/unattended/unattended.sh#verb_propose`). This unit registers
the kind, gives it one resolver, routes the `repeat` placement check and the recipe preflight through
that resolver, and tags `check-playbook` as Design's pack, so a `repeat` request names a record of a
kind rather than a path that merely exists (ask TOOL-dIndexedDesign-19, gap-flow-17's seat).

## 2. Scope (IN)

- **S1** — The kind's row. `playbook` appended by hand to `tools/memory-tree/record-kinds.toml`, because
  the factory, `tools/memory-tree/record_kinds.py#add_record_kind`, writes the forms `fields`, `fence` and
  `generated` alone and refuses `header`; `python record_kinds.py --write` then re-renders the kind region
  of `tools/memory-tree/HYGIENE.template.md`, and `memory/HYGIENE.md` follows from it. Its columns: tag
  `record.playbook`, layer `layer.memory`, home `**/*.md` (§8 F1), id-rule `""` (keyed by its
  repo-relative path), schema `{ form = "header", fields = [] }` (§8 F2), writer `hand`, `readers = []`
  with `readers-none = "no work-order read key hands a playbook; recipe mode and the repeat check read it
  by the path a README or a placement names"`, lifecycle `current-state`, check `playbook validity gate`,
  the purpose text "a playbook: dScriptedRepeat's twelve-section canon and declaration block, followed by
  recipe-mode runs and repeats", within `PURPOSE_BYTES`, its source `owner` as the factory writes one, and
  S7's `member`. Its node is `record-kind.playbook`. Observed by AC6.
- **S2** — The one resolver. The population predicate of `tools/unattended/check-playbook.sh`, its two
  `grep` tests and its `case` over the tracked paths
  (a tracked `*.md`, not a `*.template.md` and not a `PLAYBOOK-TEMPLATE.md`, in a folder or at the
  repository root, carrying a
  `^step_selector[[:space:]]*=` line and a `^```toml` line) becomes one function,
  `check_is_playbook <path> <text>`, which returns 0 or prints one reason and returns 1. The population
  loop calls it for each candidate the batched grep selects, its population unchanged but for a
  `PLAYBOOK-TEMPLATE.md` at the repository root, which the inline `case` let through. A new mode,
  `bash check-playbook.sh --resolve <path> [--at <sha>]`, reads the path's tracked bytes at `<sha>`
  (default `HEAD`) through the file's pinned reader `GITSHOW`, whose definition moves above the mode, and
  prints `playbook: <path>` with exit
  0, or `not a playbook: <path> — <reason>` with exit 1, the reason one of `not tracked at <sha8>`,
  `a template is the canon, never a playbook`, `not a Markdown file`, `no step_selector line` and
  `no toml declaration block`. `not a Markdown file` answers a path outside the predicate's own
  population, even one whose text carries both lines. A path carrying a newline, a leading `-` or a
  `..` segment is refused with exit 2 before any read. Observed by AC1, AC2, AC3 and AC4.
- **S3** — The recipe preflight through the resolver. The recipe arm of
  `tools/unattended/unattended.sh#check_authorization` keeps its `GIT show` read and that read's
  refusal, "does not resolve at the pinned BASE", then calls `bash "$KIT_DIR/check-playbook.sh" --resolve
  "$AUTH_PLAYBOOK" --at "$base"` before it reads the block, and a non-zero exit is `fail 46` carrying
  the resolver's reason line. The arm's own `fail 46` for a text with no `toml` fence, today after the
  `outputs` read, is folded into that call, so the preflight and the leg answer one predicate and the
  driver gains no refusal site. The block reads that follow, `outputs`, `grain` and `records`, are
  unchanged. A playbook with a `toml` fence and no `step_selector` line passes this preflight today and
  is refused after S3; the leg already reads such a file as no playbook. Observed by AC5.
- **S4** — The `repeat` route resolving a record (ask TOOL-dIndexedDesign-19). The `repeat` fact of
  TOOL-dPlacedRequest-4 §4's facts table, as `tools/loop/placement.py#check_disposition_fact` evaluates
  it with one `git cat-file -e`, moves from
  "the path exists in the tree at HEAD" to "the path resolves as a `record-kind.playbook` record at
  HEAD": it runs S2's `--resolve <path> --at HEAD` through
  `tools/loop/placement.py#run_unattended_verb`, whose `driver` argument takes the script and which
  resolves the bash that runs it, the unattended kit's directory found by `resolve_kit_dir`. The fact,
  `tools/loop/placement.py#check_playbook_record`, passes on an exit of 0 beside the resolver's own line
  `playbook: <path>` and nothing else, never on the exit alone: a playbook leg older than `--resolve`
  ignores the flag, grades the whole tree and exits 0. A non-zero exit fails it as `repeat · <the
  resolver's reason line>`. Each of these fails it by a reason of its own: a block naming no path,
  `repeat · names no playbook`; a run past its bound, `repeat · the playbook resolver passed its bound`;
  and an unattended kit that is absent or holds no such leg,
  `repeat · no unattended kit, so no playbook record can resolve`. The path stand-in
  KICK-dKeptSession-18 S5 declared is pruned in this landing: the module docstring's `repeat` fact, the
  sentence of `help/loop.md` that says a `repeat` request names its playbook by path until the playbook
  record kind lands, the same sentence of `tools/loop/README.md`, and the help page's "The check" list,
  "the playbook is in the tree for `repeat`", now say it names a
  `record-kind.playbook` record by its path. `PLANTS` gains `repeat-playbook` and
  `repeat-not-playbook`, and the `refusals` plant's `repeat` case, which reads "not in the tree at HEAD"
  today, reads the resolver's `not tracked at`. Observed by AC7 and AC8.
- **S5** — `check-playbook` as Design's pack. The `[[gate_leg]]` row `playbook validity gate` in
  `tools/unattended/kit.toml` carries `pack = "design"`, and `tools/gate-legs.json` is
  rendered from it by `python tools/run-gates/leg_factory.py --write`, landed as
  `tools/run-gates/leg_factory.py#run_write`, the manifest key `pack` being PLAY-dOrderedCharter-19
  S12's and a member of that file's `KEY_ORDER`; no declared leg carries a `pack` today. Observed by AC9.
- **S6** — The docs. `tools/unattended/PLAYBOOK-TEMPLATE.template.md` gains one paragraph under "The
  declaration block": a playbook is the registry's `record-kind.playbook`, keyed by its repo-relative
  path, and `check-playbook.sh --resolve <path>` is the one answer to whether a path is one; rendered
  into `memory/guides/PLAYBOOK-TEMPLATE.md` by the kit's adopter render. No kit version line
  moves in this unit, neither `KIT_UNATTENDED_VERSION` nor `KIT_LOOP_VERSION` nor
  `KIT_MEMORY_TREE_VERSION`: each is the lander's to mint. NOT OBSERVED by a criterion: prose, graded by
  the `kit/dogfood doc parity` and `unattended skill wiring` legs at the close.
- **S7** — A kind without a Serves line, by a predicate its row declares. A registry row may carry
  `member`, a table `{ lines = [<regex>, ...], not = [<glob>, ...] }`: a record is the row's when the
  row's `home` admits its path through `tools/memory-tree/record_kinds.py#check_glob_path`, no glob of
  `not` admits it, and each regex of `lines`, read by Python's `re`, matches a line of its text.
  `tools/memory-tree/record_kinds.py#derive_record_kind` takes `text=None`; where `written_kind` is None
  and `text` is
  given, it returns the first `member` row the record satisfies, and None where none does; a Serves kind
  decides as today, ahead of every `member`. `check_row` reds a `member` that is no such table or a regex
  that does not compile, and `member` joins `LATER_COLUMNS` with its sentence in the module docstring's
  and `tools/memory-tree/README.md`'s admitted-columns paragraphs, which
  `tools/memory-tree/record_kinds.py#check_column_docs` holds to that tuple, and in the registry's own
  head comment. `tools/memory-tree/record_kinds.py#check_homeless_records`, which counts a file homed
  where any row's home glob admits it, counts a `member` row's home only for a file that row's `member`
  admits, its text read from the tree: S1's `**/*.md` would otherwise home every Markdown file under the
  memory root and disarm that arm. `tools/playbook/record_extract.py#extract_record` passes the text it
  holds; it reads Markdown under the memory root alone, so a playbook outside it, the kit's fixture among
  them, is classified by `derive_record_kind` and gets no `record` row. S1's row declares `member =
  { lines = ['^step_selector\s*=', '^```toml'], not = ["**/*.template.md", "**/PLAYBOOK-TEMPLATE.md"] }`,
  S2's predicate as data, its `[[:space:]]` spelled `\s` because Python reads no POSIX class, held equal
  to `check_is_playbook`'s population by AC10.
  TOOL-dIndexedDesign-11 S5's row declares its own. Observed by AC10, and its terms and
  refusals by the `record_kinds.py` arms of §7.

## 3. Non-goals (OUT)

- The playbook set record's kind and the set check that reds at the bar: TOOL-dIndexedDesign-11.
- A third reader of the declaration block. `declared_list` and `declared_scalar` exist twice, in the
  driver and the leg, byte-compared by check 28 of `tools/unattended/check-unattended.sh`;
  the kind's row names the leg as its grader and adds no Python reader (§8 F2).
- Moving any playbook, or a home every new playbook must live under (§8 F1).
- Running recipe mode end to end. gap-flow-17's "run 0 times" is the recipe half: no
  `memory/builds/*/README.md` declares `playbook:` today, while the leg runs on every bar over the
  kit's fixture (scout D, disagreement 1). The pieces built as units are dScopedBuild's.
- The `STAND_INS` row for `repeat` in `tools/loop/placement.py` (TOOL-dPlacedRequest-4 S8): it holds
  the Design-entry owner-item stand-in, which Design's entry item arms, not the path stand-in.
- A writer door for the kind. Its writer stays `hand`, an authoring build: TOOL-dTotalRecall-1 §4
  "Data model" makes `hand` legal on any row TOOL-dTotalRecall-2 S9 does not move, and S9 moves only
  `fields`-form rows, so this `header` row keeps it. Any door is the unattended kit's own or an ask of
  the build that would own it, named by that owner; this unit adds none.

### Edges

- **hands-off** `TOOL-dIndexedDesign-11` — `record.playbook`, the kind whose declared `records` root homes the set record that unit registers and grades
- **consumes-from** external — the registry `tools/memory-tree/record-kinds.toml` and its gate `tools/memory-tree/record_kinds.py#check_record_kinds`; `tools/loop/placement.py#check_disposition_fact` and its fixture; the leg factory `tools/run-gates/leg_factory.py#run_write` with its `pack` key; `help/loop.md`; each landed
- **hands-off** `TOOL-dIndexedDesign-11` — S7's `member` column and `derive_record_kind`'s `text`, the predicate that unit's `playbook-set` row declares so a set record is tagged with no Serves line
- **hands-off** external — dScopedBuild builds a playbook's pieces as units, the recipe half gap-flow-17 names
- **hands-off** `TOOL-dIndexedDesign-38` — the round-1 spec audit's minors that land on this spec, report ids 16, each a scope item of that batch unit

## 4. Design

### Evidence

- The population at `04fefcde5c`, by the predicate of S2 over `git ls-files '*.md'`: four files carry
  both lines, the canon template, its render and the fixture's template are excluded, and one playbook
  remains, `tools/unattended/playbook.fixture.md` (PINNED, measured 2026-12-26).
- No build README declares `playbook:` at `04fefcde5c` (`git grep -l '^playbook:' --
  'memory/builds/*/README.md'` prints nothing; PINNED).
- The recipe preflight and the leg disagree today. The preflight admits any text holding a `toml`
  fence, so a README naming `memory/guides/PLAYBOOK-TEMPLATE.md` passes
  that test, while the leg's population loop calls the template the canon and never a playbook. S3 closes
  the disagreement by one predicate.
- `check-playbook.sh` reads a declared glob, `PLAYBOOK_GLOB`, and only prints it in its population line;
  the comment over its population block says a playbook is also any file matching it. Nothing applies the
  glob, so the resolver does not either; that gap is recorded, not widened here.
- The unattended suite's recipe fixtures `content/pb-nograin.md`, `content/pb-outempty.md`,
  `content/pb-outmulti.md` and `content/pb-noout.md`, and `content/pb-own.md`, which the suite's
  `own_pb` writes, held a `toml` fence and no `step_selector` line, so S3 would refuse each before its
  arm's own observation: a later refusal, or for `content/pb-own.md` a run that authors both halves
  passing the preflight. Each gains the line.

### The resolver

```
bash check-playbook.sh --resolve tools/unattended/playbook.fixture.md
playbook: tools/unattended/playbook.fixture.md                              (exit 0)

bash check-playbook.sh --resolve memory/guides/PLAYBOOK-TEMPLATE.md
not a playbook: memory/guides/PLAYBOOK-TEMPLATE.md — a template is the canon, never a playbook   (exit 1)
```

`--resolve` runs right after the file resolves its repository root, before the canon, the conf and the
population blocks, prints nothing else and exits; it does not source the
project conf, so a conf that fails to source cannot change its answer. `--at` resolves its argument
with `git rev-parse --verify <sha>^{commit}` and refuses with exit 2 when it names nothing; one
opening with a dash is refused with exit 2 before any read. The mode
and `--counts` are mutually exclusive, refused with exit 2 when both are given.

### The callers

| Caller | Today | After |
|---|---|---|
| the population loop of `check-playbook.sh` | the predicate inline | `check_is_playbook` per candidate |
| the recipe arm of `check_authorization` | `GIT show` resolves, a `toml` fence test | `GIT show`, then `--resolve` at BASE, then the block reads |
| `placement.py`'s `check_disposition_fact`, the `repeat` fact | the path exists at HEAD (TOOL-dPlacedRequest-4 §4) | `--resolve` at HEAD, passed by exit 0 beside the line `playbook: <path>` |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_is_playbook` | shell function, `check-playbook.sh` | `sh.function`, asked at the pass |
| `--resolve`, `--at` | flags of `check-playbook.sh` | none |
| `playbook` | registry row, node `record-kind.playbook` | none |
| `repeat-playbook`, `repeat-not-playbook` | fixture plants of `placement.py` | none |
| `design` | value of the manifest key `pack` | none |
| `member` | registry column, `{ lines, not }`, S7 | none |

### Files touched (estimate)

- `tools/unattended/check-playbook.sh`: S2
- `tools/unattended/unattended.sh`: S3
- `tools/loop/placement.py`: S4's fact, docstring and plants
- `help/loop.md`: S4's two sentences
- `tools/loop/README.md`: the path stand-in S4 prunes, spelled there too
- `tools/memory-tree/record-kinds.toml`: S1's row and S7's head comment
- `tools/memory-tree/HYGIENE.template.md`: S1's region, rendered by `record_kinds.py --write`; `memory/HYGIENE.md` its render
- `tools/unattended/kit.toml`: S5's `pack`
- `tools/gate-legs.json`: the render of S5, never the edit
- `tools/unattended/PLAYBOOK-TEMPLATE.template.md` and its render `memory/guides/PLAYBOOK-TEMPLATE.md`: S6
- `tools/unattended/check-playbook.test.sh` and `tools/unattended/unattended.test.sh`: the arms of §7, a `step_selector` line in each recipe fixture §4 "Evidence" names, and the `tRecipeNoBlock` arm's text
- `tools/memory-tree/record_kinds.py`: S7's `derive_record_kind`, `check_row`, `check_homeless_records`, `LATER_COLUMNS` and docstring, and the arms of §7
- `tools/memory-tree/README.md`: S7's column sentence
- `tools/playbook/record_extract.py`: S7's `text` at its `derive_record_kind` call
- `memory/project/untouched-long-blocks.txt`: the row of `GITSHOW`'s comment leaves, the moved comment being trimmed
- `memory/project/shell-role.txt`: the shell files this unit grows, widened

### Alternatives rejected

- **A Python resolver in the memory-tree kit or the loop kit.** It is a third reader of the block, the
  class check 28 exists for; the leg already owns the predicate, and a subprocess call keeps one.
- **Resolve by path existence plus a `toml` fence, as the preflight does.** It admits the canon
  template, the disagreement S3 closes.
- **Key the kind by a minted id.** The README `playbook:` key, which `check_authorization` reads, and
  TOOL-dPlacedRequest-4 S4's `playbook:` line already carry a repo-relative path; an id would change
  both grammars for no reader that needs one.
- **Teach the factory the `header` form.** TOOL-dIndexedDesign-2 S7 appends its `rows` row by hand for
  the same refusal, and `record_kinds.py --check` grades a hand-written row as it grades a factory one.

## 5. Production-readiness checklist

- security — `--resolve` takes a caller-supplied path: it refuses a newline, a leading `-` and a `..`
  segment before any read, and an `--at` opening with a dash likewise. The path reaches git as the tail
  of one revision argument, `<sha>:<path>`, which `GITSHOW` reads and which opens with a resolved
  commit's hex, so no path can be read as an option. It reads only tracked bytes at that commit.
- perf / scale — one `git show` per resolve; the population loop keeps its two batched greps.
- error / empty / loading states — each refusal names its reason; an unresolvable `--at` is exit 2,
  never a `not a playbook` answer.
- observability — the resolver's reason line is the text `fail 46` carries, and the `repeat` refusal
  carries it wherever the resolver refuses, else the fact's own reason (S4).
- risks — a playbook that passed the old preflight and fails the predicate now refuses at
  authorization; none exists in gov's tree, since no README declares `playbook:`.
- testing — AC1 to AC9 by the pass; the arms of §7 at the close.
- migration — none: the population of gov's tree is unchanged, and no record moves.
- user docs — `help/loop.md`'s `repeat` sentence (S4) and the playbook template (S6); no `help/` page
  covers recipe mode (`help/README.md`).

## 6. Acceptance criteria

- **AC1** — When `bash tools/unattended/check-playbook.sh --resolve tools/unattended/playbook.fixture.md`
  runs at the repo root, it prints `playbook: tools/unattended/playbook.fixture.md` and exits 0.
  Red when: the kit's own fixture does not resolve.
- **AC2** — When `check-playbook.sh --resolve` runs on `memory/guides/PLAYBOOK-TEMPLATE.md`, on
  `tools/unattended/playbook.fixture.template.md` and on `README.md`, each exits 1 printing
  `not a playbook:` with the template reason twice and `no step_selector line` once.
  Red when: a template or a file with no declaration block resolves as a playbook.
- **AC3** — When `check-playbook.sh --resolve tools/unattended/playbook.fixture.md --at 741904ee8~1`
  runs, it exits 1 printing `not tracked at`, the fixture being absent at that commit's parent; with `--at no-such-ref` it exits 2; with a path
  holding a `..` segment it exits 2 before any git call.
  Red when: a path absent at the named commit resolves, or a bad ref or a traversal reads as an answer.
- **AC4** — When `bash tools/unattended/check-playbook.sh` runs at the repo root, its population line
  prints `population 1 playbook(s)`, the count before the function's extraction.
  Red when: the extracted predicate selects another population than the inline one did.
  figure: PINNED at `04fefcde5c` by the measurement in §4 "Evidence".
- **AC5** — When `awk '/^check_authorization\(\)/,/^}/' tools/unattended/unattended.sh | grep -c -- '--resolve'`
  runs, it prints at least 1, where it prints 0 today; and in a scratch clone whose fixture build README declares
  `authorized-by: recipe` and `playbook: memory/guides/PLAYBOOK-TEMPLATE.md`, `bash tools/unattended/unattended.sh
  --authorization <slug>` refuses with `UNATTENDED check 46 FAILED` carrying `a template is the canon`.
  Red when: the preflight authorizes a recipe run over the canon template.
  fixture: a scratch clone under `%TEMP%`, its build README and run-state written by the pass.
- **AC6** — When `python record_kinds.py --check` runs at the pass tip, its count line holds `playbook
  header`, its `homeless records` line counts the shares it counted before the row, and it exits 0; and
  `grep -A14 'name = "playbook"' record-kinds.toml` prints tag
  `record.playbook`, home `**/*.md`, form `header`, check `playbook validity gate` and its purpose.
  Red when: the row lacks a column `check_row` requires, names no leg, or homes a file under the memory
  root that is no playbook.
  fixture: the registry `tools/memory-tree/record-kinds.toml`.
- **AC7** — When `python placement.py --fixture --plant repeat-not-playbook` places a `repeat` whose
  `playbook:` names `README.md` and runs `check`, it exits 1 printing `placement: refused — repeat ·`
  and `no step_selector line`; `--plant repeat-playbook`, naming a playbook the plant commits to its
  throwaway repository, passes.
  Red when: a `repeat` naming a path no playbook record holds passes the check.
  fixture: the plants of `tools/loop/placement.py`, which build their own repository.
- **AC8** — When `grep -c 'record-kind.playbook' loop.md` runs in `help/`, it prints at least 1, where it prints 0 today.
  Red when: the page still says a `repeat` routes by a bare path until the kind lands.
- **AC9** — When `python -c "import json, sys; print(sorted(l['name'] for l in json.load(open(sys.argv[1], encoding='utf-8')) if l.get('pack') == 'design'))" tools/gate-legs.json`
  runs at the pass tip, it prints a list holding `playbook validity gate`.
  Red when: the pack is spelled through `chunk` or the leg carries no `pack`.
- **AC10** — When `python -c` calls `derive_record_kind` from `tools/memory-tree/record_kinds.py` with
  the written kind None, the registry's rows and each tracked `*.md` path with its text, it returns the
  `playbook` row for exactly the paths `bash tools/unattended/check-playbook.sh` counts, among them
  `tools/unattended/playbook.fixture.md`, and None for `memory/guides/PLAYBOOK-TEMPLATE.md`,
  `tools/unattended/playbook.fixture.template.md` and `README.md`; a record carrying a Serves line keeps
  its Serves kind's row. With the row's `member` staged to `lines = ["^no-such-line"]`, the fixture
  returns None. `python tools/memory-tree/record_kinds.py --check` exits 0.
  Red when: a playbook with no Serves line is tagged no kind, a template is tagged `playbook`, or the
  declared predicate and `check_is_playbook` select different populations.

## 7. Gates

`playbook validity gate` · `unattended kit gate` · `unattended skill wiring` · `memory hygiene` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `measure-legs selftest` · `policy fixtures` · `run-gates canary` · `run-gates gov canary` · `spec tokens (a spec's own names resolve)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `record-kinds` · `tags (the resolver's checks)` · `kit version markers` · `branch-guard self-test` · `govkit selftest` · `loop placement fixtures`

New arm: tools/unattended/check-playbook.test.sh · covers AC1 AC2 AC3 AC4 · the `--resolve` cases over the suite's scratch tree, its failing case staged by `check_is_playbook` admitting a `*.template.md` · its `FLOOR_ASSERTIONS`
New arm: tools/unattended/unattended.test.sh · covers AC5 · the recipe preflight case with a README naming the canon template, staged by the preflight testing only for a `toml` fence · its `FLOOR_ASSERTIONS` and `FLOOR_SHARD_3`
New arm: tools/loop/placement.py · covers AC7 · the plants `repeat-playbook` and `repeat-not-playbook`, staged by the fact testing the path's existence alone · none
New arm: tools/memory-tree/record_kinds.py · covers none · the plant `homeless-member-home`, a wide home told by its `member` alone beside a homeless record, staged by `check_homeless_records` counting that row's home by its glob alone · none
New arm: tools/memory-tree/record_kinds.py · covers none · the selftest's table over what a `member` admits, each term alone turning the answer, and over its malformed shapes, staged by `derive_record_kind` answering None · none

## 8. Open questions

- **F1 — What is the kind's `home`, when a playbook may live at any tracked path?** Options: (a)
  `**/*.md`, membership decided by the declaration block, the home only admitting; (b) a fixed home
  for new playbooks, `memory/builds/*/build/*-playbook-*.md`, the fixture and any adopter's playbook
  left outside the kind; (c) the conf's `PLAYBOOK_GLOB` as the home. RESOLVED (agent, 2026-10-28,
  delegated): (a), rung 3, the most feature-rich survivor: S2's resolver decides membership and the
  home only admits, so a home matching many paths misgrades nothing, since the registry grades no
  `header` row's fields (TOOL-dTotalRecall-1 §4 "Data model"), and every path recipe mode and the
  `repeat` route already follow, each resolved through S2, stays a record of the kind. The registry's
  classifier does not decide it at HEAD: `tools/memory-tree/record_kinds.py#derive_record_kind`
  returns None where the written kind is None, and a playbook carries no Serves line, so it is
  registered but not tagged `record.playbook`. The ask this fork once named for dTotalRecall, never
  filed, is withdrawn: this unit builds the row-declared predicate itself as S7, and
  TOOL-dIndexedDesign-11's `playbook-set` row consumes it. (b) fails AC1, the kit's own
  fixture sitting outside it, and breaks every adopter's README `playbook:` value; (c) puts a per-repo
  conf value where the registry holds a literal glob (TOOL-dTotalRecall-18 §4 "Columns"), and nothing
  applies that glob today. widens: none · relaxes: none
- **F2 — Which schema form does the row take, when TOOL-dTotalRecall-25 S4's `fence` form requires a
  memory-tree validator and the block's grader is bash in the unattended kit?** Options: (a) `fence`
  with a thin Python validator of the block's key set (scout D, disagreement 7); (b) `fields`; (c) a
  deviation from the clause; (d) `header`, naming the leg as `check`. RESOLVED (agent, 2026-10-28,
  delegated): (d), rung 3: TOOL-dTotalRecall-1 §4 admits `header` for "a grammar its owner grades" and
  names that owner's arm in `check`, which is what `check-playbook.sh` already is; (a) adds the third
  reader of the block that check 28 forbids, and over a `**/*.md` home a `fence` validator would run
  on every Markdown file; (b) is a grammar of `**Key:**` lines, which a playbook does not carry; (c)
  departs from a clause no option fails. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, from the packet's Items 10, ask TOOL-dIndexedDesign-19, scout D's
  rows 10 and 19 and disagreements 1, 7, 8 and 10, and the sources read at `4bf0f400d`.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullet mirroring the consumes-from edge of TOOL-dIndexedDesign-38,
  promoted by the round-1 spec audit of this build; nothing else moved.
- rev-3 · 2026-11-05 · §3 · §8 F1 · the writer non-goal restated on TOOL-dTotalRecall-1 §4: `hand`
  stays on this `header` row, which TOOL-dTotalRecall-2 S9 never moves, and no door is promised; F1's
  ground no longer says TOOL-dTotalRecall-42 S5 decides the kind, which it does by the Serves kind
  alone, and names the ask for a classifier of a kind without a Serves line, its pick untouched, by
  the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md; S1 · S1's `--purpose`
  falls from 198 bytes to 114, under TOOL-dTotalRecall-16 S1's 120-byte cap, keeping the canon, its
  declaration block and its two followers, no AC quoting it, and by the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md
- rev-4 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test`, `tier2-review self-test`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-5 · 2026-12-04 · §2 S1, S4, S5, S7 · §3 Edges · §4 Inventory, Files touched · §6 AC6 to AC8, AC10 · §7 · §8 F1 · the landed preconditions re-cite `tools/memory-tree/record_kinds.py#add_record_kind`, `tools/loop/placement.py`, `help/loop.md` and `tools/run-gates/leg_factory.py#run_write` and drop the wait, and F1's ask is withdrawn as S7 adds the row-declared `member` predicate to `tools/memory-tree/record_kinds.py#derive_record_kind`, consumed by TOOL-dIndexedDesign-11, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 15, 16, 18.
- rev-6 · 2026-12-26 · §1 · §2 S1 to S5, S7 · §3, its Edges · §4 Evidence, The resolver, The callers, Files touched, Alternatives rejected · §6 AC3 to AC8 · §7 · §8 F1 · §10 · code re-cited by symbol; the record-kind factory refuses the `header` form, so S1's row is appended by hand and the view re-rendered; S7's regexes are Python's, and its `**/*.md` home would disarm `check_homeless_records`, which now asks `member`; S3 keeps the BASE read's refusal and names the fixtures its predicate reaches; S4 runs through `tools/loop/placement.py#run_unattended_verb`; the README key is `authorized-by`; the leg line gains `govkit selftest` and `loop placement fixtures`, by `2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief`.
- rev-7 · 2026-12-26 · §2 S2, S4, S6, S7 · §4 Evidence, The resolver, The callers, Files touched · §5 · §7 · folds `2026-12-26-build-TOOL-dIndexedDesign-10-deviation-582`, `2026-12-26-build-TOOL-dIndexedDesign-10-deviation-583`, `2026-12-26-build-TOOL-dIndexedDesign-10-deviation-584`, `2026-12-26-build-TOOL-dIndexedDesign-10-deviation-585`, `2026-12-26-build-TOOL-dIndexedDesign-10-deviation-586`, `2026-12-26-build-TOOL-dIndexedDesign-10-deviation-587`, `2026-12-26-build-TOOL-dIndexedDesign-10-deviation-588`
- rev-8 · 2026-12-27 · §7 New arm · folds `2026-12-27-build-TOOL-dIndexedDesign-10-deviation-655` against the pass commit 192c9db481: the arms of the playbook suite and the driver suite moved the floors their lines now name, by `2026-12-27-prompt-TOOL-dIndexedDesign-46-fold`.

## 10. Reuse audit

The seams extended are the population predicate of `tools/unattended/check-playbook.sh`,
made one function both the loop and the new `--resolve` mode call, and the file's pinned reader
`GITSHOW`; the recipe arm of `tools/unattended/unattended.sh#check_authorization` and
`tools/loop/placement.py#check_disposition_fact` become its callers, the second through
`tools/loop/placement.py#run_unattended_verb`; TOOL-dWitnessedBar-11's
factory renders the pack key. `python tools/codebase-map/reuse_lookup.py "register a playbook as a
record kind resolved by its repo-relative path"` ranked name stems (`resolve` in `policy.py`,
`records` in `gotchas.py`, `resolve_kit_dir`), none of which decides whether a path is a playbook;
`resolve_kit_dir` is the seam S4 uses to find the unattended kit. Scout D's product list named
`tools/loop/placement.py`'s `STAND_INS` row as pruned,
which this spec keeps (§3), since that row holds the owner-item stand-in, not the path one; and its
shared interface 6 said TOOL-dWitnessedBar-12 must list `design` as a pack, where that unit's `pack`
namespace is derived from each distinct `pack` value of the manifest (its §4 table), so no ask is
owed.

Recall terms used: `python tools/memory-recall/query.py "how is a playbook validated and resolved for a repeat request" --terms "playbook record-kind check-playbook declaration block step_selector recipe repeat placement stand-in pieces hash"`

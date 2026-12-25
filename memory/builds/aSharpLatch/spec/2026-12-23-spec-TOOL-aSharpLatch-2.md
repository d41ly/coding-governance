# TOOL-aSharpLatch-2 — two renders at one moment write two prompt files

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446 · streams tooling · order 2 · closes TOOL-aCountedHours-34

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aSharpLatch-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-agent-ledger.md) | log | TOOL-aSharpLatch-1 TOOL-aSharpLatch-3 |
| [2026-12-23-build-TOOL-aSharpLatch-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aSharpLatch-2-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aSharpLatch-2-deviation-2.md](../build/2026-12-23-build-TOOL-aSharpLatch-2-deviation-2.md) | deviation | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-brief.md) | research | TOOL-aSharpLatch-1 TOOL-aSharpLatch-3 |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-fold.md) | research | TOOL-aSharpLatch-1 TOOL-aSharpLatch-3 |
| [2026-12-23-prompt-TOOL-aSharpLatch-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-2-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-2-2-builder.md) | log | — |
| [2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md) | diff-review | TOOL-aSharpLatch-1 TOOL-aSharpLatch-3 |
| [2026-12-24-review-TOOL-aSharpLatch-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aSharpLatch-1-diff-review-round2.md) | diff-review | TOOL-aSharpLatch-1 TOOL-aSharpLatch-3 |

<!-- /gen:spec-records -->

## 1. Goal

Two prompt renders started together take the same free number, and the second overwrites the first, so one prompt is lost.
This unit creates a derived file only where none stands, and renders again where one does.

## 2. Scope (IN)

- **S1** — A file under a derived name is created exclusively. Where the name is taken, the render runs again and derives
  the next number. Observed by AC1 and AC2.
- **S2** — Both callers do so through one function: the `render` verb and the `frame` verb. Observed by AC2.
- **S3** — `--out` keeps today's overwrite, and `--stdout` writes no file. Observed by AC3.
- **S4** — A render that is refused leaves no file, as today. Observed by AC4.
- **S5** — The notes and the description print once, for the render that was written. Observed by AC2.

## 3. Non-goals (OUT)

- A lock, a reservation file or a rename.
- One number per file across roles. Two renders for two roles may still share a number, since their names differ.
- The other files `tools/roles/handoff.py` writes.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The number is one above the highest on disk | `tools/roles/handoff.py#derive_prompt_name` |
| The path is derived inside the render and stands in the marker and in the hashed task | `tools/roles/handoff.py#render_handoff` |
| The file is opened with `w` | `tools/roles/handoff.py#write_prompt_file` |
| `frame` always derives its path | `tools/roles/handoff.py#print_framed_spawn` |
| `render` derives it unless `--out` names one | `tools/roles/handoff.py#main` |

### The write

`write_prompt_file(render, name, mode)` takes the render as a callable, and returns what it returned:
`(path, text, task)`.

1. It makes a new `notes` list and calls `render(notes)`.
2. With `mode` None it writes no file. Otherwise it makes the folder and opens the path with `mode`.
3. Where the open raises `FileExistsError`, it starts again at step 1.
4. It writes the text, then prints the notes and the description.

| Caller | `mode` |
|---|---|
| `render` with `--stdout` | None |
| `render` with `--out` | `w` |
| `render` otherwise, `--stand-in` included | `x` |
| `frame` | `x` |

Each caller passes a lambda over the `render_handoff` call it makes today.

- **The catch holds the open alone.** `mkdir` also raises `FileExistsError` where `prompts` is a file, and a catch
  around both would then loop for ever.
- **The loop ends.** Each pass finds one more file on disk and counts its name in any letter case, so each derives a
  higher number. A render that loses writes nothing, and another render has won.
- **`derive_prompt_name` counts a name in any letter case.** Its number pattern ignores the case, by one flag. It lists the
  folder whole in place of a glob, which minds the case on macOS. A Windows folder matches a name in any case, so a taken
  name left uncounted would be derived again for ever. Arm 24 holds this in its row `rival-case`.
- The docstring of `derive_prompt_name` stops claiming that the path never overwrites a file, and names the exclusive open
  as what holds that.

A draft on a clone in the scratchpad was run on 2026-12-23. Before it, six renders started together printed one path and
left one file. With it, two renders started together left two files, each with its own question, and each passed
`handoff.py check`.

### Inventory

No new name. `write_prompt_file` keeps its name and changes its parameters. Its two callers are the only ones.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `tools/roles/README.md`
- `memory/map/generated/symbols.json`

The pass commit also carries the unit's own records and the indexes the pre-commit hook asks for.

### Alternatives rejected

- **Reserve the name with an empty file before the render.** A refused render would leave the empty file.
- **Rename the loser's file.** The path stands inside the marker and inside the hashed task, so the file would fail its
  own check.
- **A retry in each caller.** It is one rule, and the second copy would drift.
- **A cap on the retries.** The loop already ends, and a cap adds a refusal nobody needs.

## 5. Production-readiness checklist

- security — N/A: the path, the folder rule and the content are as today.
- perf / scale — No cost without a collision. A render that loses pays one more whole render, so the last of N started
  together may pay N.
- error / empty / loading states — A refusal of the render leaves the loop and writes nothing. Any other error of the
  open is raised, as today.
- observability — The path that `render` prints on stdout, and the one in `frame`'s two lines, is the path written.
- risks — A reader of the folder can meet a file that is still being written, as today.
- testing — The arm plants the rival file between the derivation and the open, so it needs no timing.
- migration — N/A: no stored shape changes.
- user docs — `tools/roles/README.md`. `help/roles.md` says nothing of the number.

## 6. Acceptance criteria

- **AC1** — When two `python tools/roles/handoff.py render` calls for one role and unit, each with its own `question`, are
  started together, they print two paths. Each file holds its own question, and `python tools/roles/handoff.py check`
  passes each.
  Red when: the derived name is opened with `w`; both then print one path.
  fixture: a clone or a throwaway build folder, so no stray prompt is left in a live build.
- **AC2** — When a probe wraps `derive_prompt_name` so that a rival file appears at the first path it answers, `render` and
  `frame` each exit 0. The rival's bytes are unchanged, the new file has the next number and passes `check`, and stderr
  holds one `handoff: description` line.
  Red when: either caller opens with `w`, or the notes print before the open.
- **AC3** — When `render --out <path>` runs twice, the second run exits 0 and the file holds the second task.
  `render --stdout` leaves the folder as it was.
  Red when: every mode is made `x`, which never ends for `--out`.
- **AC4** — When `render` is given an input that it refuses, it exits 1 and the `prompts/` folder is unchanged.
  Red when: the file is made before the render.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `roles render selftest` · `roles catalogue` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

New arm: tools/roles/render_agents.py · covers AC2 AC3 · in arm 24, over the fixture of `check_framing_arm`: the wrapped `derive_prompt_name` for `render` and for `frame`, and `--out` twice; staged by `w` in place of `x` at each caller · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 The write · folds one deviation record:
  `2026-12-23-build-TOOL-aSharpLatch-2-deviation-2` (a prompt name counts in any letter case, and arm 24 has `rival-case`).

## 10. Reuse audit

The seam is `write_prompt_file` in `tools/roles/handoff.py`, the one end that `render` and `frame` already share. This
build has no scout record. No existing seam fits a repeated render, and Python's own `x` mode is the exclusive create, so
no helper is added. The arm reuses `run_handoff_verb` and the fixture of `check_framing_arm`.

`gotchas.py --for-paths` over the touched files selects `invariant-held-on-one-admission-path`, answered by S2, and
`fixture-passes-by-finding-nothing`, answered by the planted rival.

Recall terms used: handoff.py derive_prompt_name write_prompt_file exclusive-create concurrent-render frame print_framed_spawn overwrite race

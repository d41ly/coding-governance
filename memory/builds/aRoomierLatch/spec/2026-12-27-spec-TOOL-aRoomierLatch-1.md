# TOOL-aRoomierLatch-1 — the `intake` and `annotations-read` packs get a budget of 30000 ms

**Status:** CLOSED · rev-1 · 2026-12-27 · node a · Tier-1 · base 7a43f147 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aRoomierLatch-1-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-aRoomierLatch-1-1-acceptance-ledger.md) | log | — |
| [2026-12-27-prompt-TOOL-aRoomierLatch-1-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aRoomierLatch-1-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aRoomierLatch-1-2-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aRoomierLatch-1-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aRoomierLatch-1-3-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aRoomierLatch-1-3-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aRoomierLatch-1-4-builder.md](../prompts/2026-12-27-prompt-TOOL-aRoomierLatch-1-4-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-aRoomierLatch-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aRoomierLatch-1-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

On a loaded machine the `intake` and `annotations-read` packs overrun their `budget-ms`, and under `runtime.hook-failure`
`closed` an overrun of `intake` refuses the owner's prompt. This unit gives both packs the budget their sibling
`scratch-guard-prompt` already has, and raises the one bound that sits inside the first budget.

## 2. Scope (IN)

- **S1** — `budget-ms` reads 30000 in `tools/runtime/intake.fragment.json` and in
  `tools/hooks/annotations-read.fragment.json`. No other key of either file moves. Observed by AC1 and AC3.
- **S2** — `KEY_TIMEOUT_S` in `tools/runtime/intake.py` is 25, and its comment names no figure of the budget. Observed by
  AC1.
- **S3** — The case `key-bound` of `intake.py fixture`, which reads the shipped fragment and fails where `KEY_TIMEOUT_S`
  does not fit under its `budget-ms`. Observed by AC2.
- **S4** — The docstring of `tools/runtime/selftest.py` stops counting the fixture's cases. Observed by AC5.
- **S5** — Gov's own `.claude/hook-packs.json` and `.claude/settings.json`, re-rendered by `tools/settings-merge.py`.
  Observed by AC4.

## 3. Non-goals (OUT)

- No change to `runtime.hook-failure`, to a pack's `failure` or `class`, or to `tools/runtime/dispatch.js`.
- No other pack's budget moves, and no work on how fast either hook runs. `ANNOTATIONS_READ_BOUND_MS` stays.
- No edit of `tools/settings-merge.py`. The entry's `timeout` follows from the budgets.
- No wiring of `intake` into gov's own settings. Gov's pack table holds no row for it, and this unit adds none.
- No hand edit under `.claude/`, and no kit version edit: `govkit.py mint` writes the versions at the landing.
- No new `--plant` for the case. AC2 stages its break in a scratch copy.

## 4. Design

**The bound.** `derive_intake_key` runs `request.py key -` under `KEY_TIMEOUT_S`. The constant and its comment become:

```python
#: The bound on `request.py key -`, inside the pack's `budget-ms`: the fixture's `key-bound` case holds it there.
KEY_TIMEOUT_S = 25
```

**The case.** `run_case_key_bound(_plant)` stands beside the other cases and joins `CASE_RUNS` under `key-bound`. It needs
no scratch repository. It reads `budget-ms` from `HERE / "intake.fragment.json"`, the file the kit ships, and returns one
check, `KEY_TIMEOUT_S * 1000 < budget`, with both values as what it got. A missing file or key raises, and `run_fixture`
reports a case that raised as failed. `selftest.py#test_intake` runs every case, so it needs no new call.

Its docstring states what it does not check: whether the hook's other work fits in the time left beside the bound.

**The docstring.** In `tools/runtime/selftest.py`, "the intake record's twelve cases" becomes "the intake record's cases".
The count was already behind `CASE_RUNS`, and this unit adds a case. The rest of the entry stays.

**The render.** After the fragment edit, from the repository root:

```bash
python tools/settings-merge.py .claude/settings.json --fragment tools/hooks/annotations-read.fragment.json
```

It rewrites the `annotations-read` row, and it gives the `PostToolUse` dispatcher entry a `timeout` of 73. That figure is
DERIVED by `render_dispatch_entries`: the event's budgets summed in seconds, plus 10, written where the result passes 60.
The entry carries no `timeout` today. The run leaves `.claude/settings.json.bak`, which git does not ignore: delete it.
Do not run it over `intake.fragment.json`, because that would wire the pack.

**The render probe.** `settings-merge.py` writes the pack table of the directory it runs in, so AC3 renders in memory.
Run from the repository root, this writes nothing:

```bash
python -B - <<'PY'
import importlib.util, pathlib
spec = importlib.util.spec_from_file_location("sm", "tools/settings-merge.py")
sm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sm)
table, rows = {"events": {}}, []
for f in ("tools/hooks/scratch-guard-prompt.fragment.json", "tools/runtime/intake.fragment.json"):
    frag = sm.load_fragment(pathlib.Path(f))
    rows.append((frag["event"], sm.build_pack_row(frag, frag["hook_path"], f)))
sm.set_pack_rows(table, rows)
hooks = sm.render_dispatch_entries({}, table, "tools/runtime/dispatch.js", True, "")["hooks"]
print(hooks["UserPromptSubmit"][0]["hooks"][0].get("timeout"))
PY
```

**Pages.** No page under `help/` names either budget. `help/runtime.md` states the timeout rule, which does not move.

### Inventory

- `run_case_key_bound`, cell `py.function`. `lexicon.py --suggest` reads OK for it.
- `key-bound`, a key of `CASE_RUNS`.

### Files touched (estimate)

- S1: `tools/runtime/intake.fragment.json`, `tools/hooks/annotations-read.fragment.json`
- S2, S3: `tools/runtime/intake.py`
- S4: `tools/runtime/selftest.py`
- S5: `.claude/hook-packs.json`, `.claude/settings.json`
- `memory/map/generated/symbols.json`, re-rendered from the changed source.

### Bug classes

- `two-answers-to-one-question` — the old comment restated the budget. The case compares the two owners instead.
- `staged-break-substitutes-a-synthetic-value` — the case reads the shipped fragment, never a planted figure.

## 5. Acceptance criteria

- **AC1** — When `grep -n '"budget-ms"' tools/runtime/intake.fragment.json tools/hooks/annotations-read.fragment.json`
  runs, both lines read 30000. When `grep -n -B1 '^KEY_TIMEOUT_S' tools/runtime/intake.py` runs, it prints the value 25
  under a comment that holds no number.
  Red when: either budget keeps its old value, or the comment restates the budget.
- **AC2** — When `python -B tools/runtime/intake.py fixture --case key-bound` runs, it prints one `intake: ok · key-bound`
  line and exits 0. When the same command runs over a scratch copy of `tools/runtime` whose `intake.fragment.json` has
  `budget-ms` put back to 5000, it prints `intake: FAIL · key-bound` and exits 1.
  Red when: the bound does not fit under the shipped budget, or the case reads a figure other than the fragment's.
- **AC3** — When the render probe of §4 runs, it prints `70`.
  Red when: the `intake` budget is still 5000, where the probe prints `None`.
- **AC4** — When `python tools/settings-merge.py .claude/settings.json --fragment
  tools/hooks/annotations-read.fragment.json --check` runs, it prints `already wired` and exits 0. The `annotations-read`
  row of `.claude/hook-packs.json` reads 30000, the `PostToolUse` dispatcher entry of `.claude/settings.json` reads
  `"timeout": 73`, and `grep -c intake.fragment.json .claude/hook-packs.json` prints 0.
  Red when: the fragment moved and the render did not follow, or the render wired `intake`.
- **AC5** — When `grep -n "the intake record's" tools/runtime/selftest.py` runs, its line names no count of all the cases.
  Red when: the docstring still says twelve.

## 6. Gates

`runtime selftest` · `check-wiring self-test` · `hook destinations self-test` · `scratch-guard self-test` · `verifier fan-out self-test` · `review-join self-test` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

The main loop runs the pass legs after the commit. Every suite named above is held, and runs only on the owner's typed
opt-in.

New arm: `tools/runtime/intake.py` · covers AC2 · the case `key-bound` of `fixture`, RED over a scratch copy whose fragment reads 5000 beside the bound of 25 · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-27 · initial draft, from the brief.

## 9. Reuse audit

- The seams are `tools/runtime/intake.py#CASE_RUNS` with `run_fixture`, which already runs and reports each case, and
  `tools/settings-merge.py#render_dispatch_entries`, which already derives the entry's `timeout`. No reuse scout record
  names this unit.
- Recall terms used: `--terms "budget-ms hook-failure overran dispatcher pack fragment intake annotations-read timeout
  KEY_TIMEOUT_S UserPromptSubmit record"`. It returned TOOL-dWellOiledMachine-4, which set the budget of `intake`, and
  TOOL-dWellOiledMachine-10, which counts an overrun as a failed pack. It returned no earlier raise of a budget.

# TOOL-aMutedBox-2 — the runlog classifier classes a wrap_up that asks the owner as ask

**Status:** CLOSED · rev-1 · 2026-12-15 · node a · Tier-1 · base cbfe5ed8 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-16-build-TOOL-aMutedBox-2-override-1.md](../build/2026-12-16-build-TOOL-aMutedBox-2-override-1.md) | override | — |
| [2026-12-15-prompt-TOOL-aMutedBox-2-1-prompt-writer.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-2-1-prompt-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-aMutedBox-2-2-spec-writer.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-2-2-spec-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-aMutedBox-2-3-prompt-writer.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-2-3-prompt-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-aMutedBox-2-4-builder.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-2-4-builder.md) | log | — |
| [2026-12-15-prompt-TOOL-aMutedBox-2-brief.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-2-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`tools/runlog/extract.py#derive_tool_class` classes a `mcp__ccd_turn__wrap_up` call that asks the
owner as `ask`, as it already classes `AskUserQuestion`, so a run record counts a wrap_up question
with the other questions. A recap-only wrap_up stays `other`.

## 2. Scope (IN)

- **S1** — `derive_tool_class` returns `ask` for a wrap_up whose input holds an `ask` string that is
  non-empty after trimming, or holds `blocked` equal to the boolean `true`, and `other` for every
  other wrap_up, a non-dict input included. The rule is the one TOOL-aMutedBox-1 gave the
  gate-guard. Observed by AC1.
- **S2** — `tools/runlog/fixtures/tool-classes.json` gains four wrap_up rows, which the selftest's
  existing AC10 arm reads. Observed by AC2.
- **S3** — The selftest's `ASSERTION_FLOOR` rises by the four per-row checks those rows add, under a
  `RAISED` comment naming this unit. Observed by AC3.

## 3. Non-goals (OUT)

- No change to the gate-guard, its suite, its fragment or its matcher.
- No change to the record's rendering, to the model, or to the closed `CLASSES` list: `ask` and
  `other` are both members already (`tools/runlog/extract.py#CLASSES`).
- No change to any other tool's class, and no other `mcp__ccd_` tool.
- No shared predicate module across the two kits, and no cross-kit parity arm. §4 states the ceiling.

## 4. Design

### The classifier today

`derive_tool_class` answers every tool outside `SHELL_TOOLS` with
`TOOL_CLASSES.get(name, "other")` (`tools/runlog/extract.py@603ebe7d:610`). `TOOL_CLASSES` maps
`AskUserQuestion` to `ask` and does not name the wrap_up tool (`tools/runlog/extract.py#TOOL_CLASSES`),
so every wrap_up reads `other`, asking or not. A table lookup cannot see the input, and the wrap_up's
class depends on it. Two callers reach the function: `_scan_assistant` passes a dict input, and
`scan_preflights` passes the transcript block's `input` unchecked
(`tools/runlog/extract.py@603ebe7d:1094`), so the input may be any JSON value.

### The change

A constant `WRAP_UP_TOOL = "mcp__ccd_turn__wrap_up"` sits beside `SHELL_TOOLS`. `derive_tool_class`
tests it before the `SHELL_TOOLS` test:

```python
    # ponytail: restates ASK_TOOLS.mcp__ccd_turn__wrap_up of tools/unattended/gate-guard.js; two
    # kits, no shared runtime. A third reader of the rule moves it to one fixture both suites read.
    if name == WRAP_UP_TOOL:
        asks = isinstance(tool_input, dict) and (
            (isinstance(tool_input.get("ask"), str) and tool_input["ask"].strip() != "")
            or tool_input.get("blocked") is True)
        return ("ask" if asks else "other"), (), None, None
```

`is True` is the Python spelling of the guard's `=== true`: a JSON `true` reads as `True`, while the
string `"true"` and the number `1` do not ask. A non-dict input reads `other` and never raises.

### The fixture rows and the guard's arms

The four rows go before the `WebFetch` row, which stays the last row as "a tool no class names"
(`tools/runlog/fixtures/tool-classes.json@5d3b035c:37`). Each row carries `"flags": []` and a `why`.
The first three mirror the payloads of arms Q13 to Q15 of
`tools/unattended/gate-guard.test.sh` (`tools/unattended/gate-guard.test.sh@c53bfe43:810`, lines
814 and 815). The fourth mirrors the near miss of TOOL-aMutedBox-1's AC1, which no Q arm carries.

| Row | `input` | `cls` | Mirrors |
|---|---|---|---|
| W1 | `{"ask": "Ship it?", "recap": "r"}` | `ask` | Q13, deny |
| W2 | `{"blocked": true, "recap": "r"}` | `ask` | Q14, deny |
| W3 | `{"recap": "r"}` | `other` | Q15, allow |
| W4 | `{"ask": "  ", "blocked": "true", "recap": "r"}` | `other` | the AC1 near miss |

W1 drops Q13's `blocked: true`, so the `ask` branch is seen alone: with it, W1 stays green when the
`ask` branch is deleted. W4 holds both near misses in one row, and either break reds it, since the
predicate is a disjunction. Q16 has no row: it tests the lease, which the classifier never reads.

The AC10 arm checks each row once through `derive_tool_class`
(`tools/runlog/selftest.py@a14540c6:2805`), then once more as a whole transcript through
`extract_session`, and holds the rows' class set equal to `CLASSES`. The four rows add four checks
and leave the transcript check and both set checks one check each.

### The floor

`ASSERTION_FLOOR` (`tools/runlog/selftest.py@a14540c6:560`) rises 1746 to 1750 under the comment
`# RAISED 1746 -> 1750 by TOOL-aMutedBox-2: ...` with an arithmetic line `# 4 + 0 = 4`, the four row
checks and no decoy checks, since no arm is added. That is the shape `parse_floor_raise` reads, and
its arm needs two terms in the sum. The four is DERIVED from the rows; the builder recounts the
suite's printed total and writes that figure.

### The ceiling: two predicates, two kits

The rule now lives twice: in JavaScript in `tools/unattended/gate-guard.js#ASK_TOOLS` and in Python
here. The unattended kit is a node hook and the runlog kit is a python kit installed on its own, and
neither imports the other, so neither can read the other's predicate at runtime. Nothing holds the
two equal. The fixture rows and arms Q13 to Q15 pin the same payloads to the same verdicts, but each
suite reads only its own kit, so a change to one predicate leaves the other green. The comment above
the code names the twin. The upgrade path is one shared case fixture both suites read, taken when a
third reader of the rule appears.

### What it does not check

The rows prove the classifier's verdict on a payload, not that the desktop app writes `ask`,
`blocked` and `recap` into a transcript's `tool_use` input under that tool name. That is UNVERIFIED,
as TOOL-aMutedBox-1's §4 says of the hook's payload: no tracked transcript fixture carries a wrap_up.

### Files touched (estimate)

- `tools/runlog/extract.py`
- `tools/runlog/fixtures/tool-classes.json`
- `tools/runlog/selftest.py`

## 5. Acceptance criteria

- **AC1** — When `python -c` imports `tools/runlog/extract.py` and prints the class
  `derive_tool_class('mcp__ccd_turn__wrap_up', i)` returns for the inputs of rows W1, W2, W3 and W4,
  then for `None`, it prints `ask ask other other other`; the same probe over the file at base
  prints `other other other other other`.
  Red when: the predicate is absent, reads `recap`, takes a blank `ask` or a string `blocked` as a
  question, or raises on a non-dict input.
- **AC2** — When `python -c` loads `tools/runlog/fixtures/tool-classes.json`, keeps the rows whose
  `tool` is `mcp__ccd_turn__wrap_up`, and prints each row's `cls` beside the class
  `derive_tool_class` returns for its `input`, it prints four rows reading `ask ask`, `ask ask`,
  `other other` and `other other`. With the rows staged and `extract.py` at base, the same probe
  prints `ask other` for W1 and W2.
  Red when: a row is missing, or the classifier disagrees with a row.
- **AC3** — When `grep -n 'ASSERTION_FLOOR = \|RAISED 1746' tools/runlog/selftest.py` runs, it prints
  `ASSERTION_FLOOR = 1750` and the `RAISED 1746 -> 1750 by TOOL-aMutedBox-2` line.
  Red when: the floor stays at 1746, so a lost row lowers the count unseen.
  figure: the 4 is DERIVED from the rows, re-derived by the suite's printed assertion total.

## 6. Gates

`runlog selftest` · `format-guard self-test` · `policy fixtures` · `line length` · `memory hygiene`

New arm: tools/runlog/selftest.py · covers AC2 · four tool-classes.json rows read by the AC10 arm; W1 and W2 red on the base classifier at other · ASSERTION_FLOOR 1746 to 1750

The `runlog selftest` leg is a bar leg guarded by the kit's directory, with a 720-second ceiling
(`tools/gate-legs.json`), so the bar runs it once the build is complete. AC1 and AC2 are the direct
observations a pass makes before then.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-15 · initial draft.

## 9. Reuse audit

The seam is `tools/runlog/extract.py#derive_tool_class`, extended in place: it is the one function
both extractor paths call for a tool's class, and the fixture and its AC10 arm are reused whole.
`reuse_lookup.py` surfaced no classifier of tool calls outside it; its candidates named `ask` are the
policy kit's and the backlog's asks, which are other concepts. No existing seam fits a shared
predicate across the two kits, because no runtime is shared (§4, the ceiling).

Recall terms used: `reuse_lookup.py "class a tool call that asks the owner in the runlog extractor"`

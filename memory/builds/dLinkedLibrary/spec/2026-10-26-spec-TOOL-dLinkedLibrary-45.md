# TOOL-dLinkedLibrary-45 — govkit's `find_block` and `write_block` re-pointed to the factory, and a census arm that sees a parser with no marker constant

**Status:** CLOSED · rev-3 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 3 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-45-deviation-451.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-45-deviation-451.md) | deviation | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-45-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-45-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-45-deviation-452.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-45-deviation-452.md) | deviation | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-45-red-fix-59.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-45-red-fix-59.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-45-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-45-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-45-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-45-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-45-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-45-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-45-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-45-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the dLinkedLibrary unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 30 at HIGH**, report item **R9**. No other id shares the item; id 20 (item R7, the census's
constant and awk arms) is `TOOL-dLinkedLibrary-43`'s.

`tools/govkit/govkit.py#find_block` reproduces the region contract by hand, its docstring says so
("REPRODUCES the shipped splice's refusal table, deliberately"), and `tools/govkit/govkit.py#write_block`
splices between the indexes it returns. Their markers come from `tools/govkit/govkit.py#marker_pair`,
never from module constants, so `tools/lib/region.py#scan_census` cannot see them: its Python arm,
`tools/lib/region.py#scan_python_sites`, reads only a module-level marker constant. The census prints `0
site(s) outside the factory` while govkit reads adopter files with its own parser.

This unit re-points `find_block` to `scan_pair`, keeps govkit's one divergence as a caller-side test,
and adds a census arm keyed on behaviour, so a parser that takes its markers as arguments is seen. It
repairs `TOOL-dLinkedLibrary-18` and builds after it and after `TOOL-dLinkedLibrary-43`, whose exclusion
rules the new arm's hits pass through.

## 2. Scope (IN)

- **S1** — The re-point. `tools/govkit/govkit.py` carries the `region_py` block inline once, below its
  module imports, under `TOOL-dLinkedLibrary-18` S6's rule for a kit module that reads a region; govkit
  cannot import the copy `tools/govkit/shims.py` carries, since `shims.py` imports `govkit`.
  `find_block` returns `None` when no line of the text is the open or the close mark by
  `check_marker_line`, the first-apply case govkit supports and the shipped splice does not. Otherwise it
  returns `scan_pair`'s two indexes, and on a `RegionError` raises `Refusal(str(exc)) from exc` (§8 F3).
  Its nested `_is` is deleted. `write_block` keeps its splice over the indexes `find_block` returns (§8
  F2), so it reads no marker itself. Their names and signatures stay. The `[-17]` check in
  `tools/govkit/selftest.py#main` that reads `"expected exactly one marker pair"` reads the factory's
  count wording, `where a pair is exactly one of each`, instead. Observed by AC1 and AC2.
  **Readers:** by name: `tools/govkit/govkit.py`, the only file that spells the nested `_is`, in
  `find_block`'s own two calls. by value: NO VALUE READERS — `_is` is a nested predicate, and nothing
  outside `find_block` compares or counts what it returns.
- **S2** — The behavioural arm. `tools/lib/region.py` gains `scan_param_sites(text)`, called by
  `scan_census` beside `scan_python_sites` for each tracked `.py` file. It reads the text with `ast` and
  returns `(line, why, None, False)` for each `==` comparison inside a `def` that calls `.split(...)` or
  `.splitlines()`, one of whose operands is a parameter of that `def`, or of a `def` nested in it, whose
  name contains `mark`, `open` or `close`. Its hits join the census's existing path unchanged: a hit in a
  factory file or inside a factory block is skipped, and every other hit passes through
  `check_exclusion`. With `value` None and `test` False, X2 and X5 never take one. X3 cannot, since an
  `ast` comparison's line is code. X4 takes one whose line reads `>>> ` and no `<<< `, and X6 one whose
  `>>> ` stems are all parity stems. The module docstring's census paragraph names the arm. Observed by
  AC3 and AC4.
- **S3** — The planted parser. Part `2s` of `tools/lib/resolve-python.test.sh` gains a plant module in
  the scratch census tree, beside its other plants, whose `read_thing(text, open_m, close_m)` slices with
  `if line == open_m:` and `if line == close_m:` and holds no marker constant. The census names both
  lines; with both comparisons rewritten as `check_marker_line` calls it names neither. Observed by AC4.

## 3. Non-goals (OUT)

- `tools/govkit/govkit.py#marker_pair` and the marker styles it synthesizes: unchanged, read as before.
- The constant and awk arms of the census and their exclusions X2 to X6: `TOOL-dLinkedLibrary-43`'s (id
  20), consumed here unchanged.
- `tools/govkit/selftest.py#scan_hold_region`: `TOOL-dLinkedLibrary-18` re-pointed it to `scan_pair`.
- `find_block`'s first-apply test reading a malformed-only text as `None`: `TOOL-dLinkedLibrary-64` S12
  corrects it.
- `KIT_GOVKIT_VERSION`: not bumped on the branch. Kit versions are minted at landing by
  `tools/govkit/govkit.py#cmd_mint`, per the head comment of `tools/push-main.sh` (TOOL-aMendedFleet-65).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-18` — `scan_pair`, `check_marker_line`, the `region_py` block and `region.py --census`, which S1 calls and S2 widens (id 30)
- **hands-off** `TOOL-dLinkedLibrary-64` — `find_block` and the behavioural arm, which unit 64 corrects (ids 32, 10 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `tools/govkit/govkit.py#find_block`: column 0, one trailing CR stripped by its nested `_is`, exactly
  one open and one close, close after open, and zero opens and zero closes returning `None`.
  `tools/govkit/govkit.py#write_block` replaces the lines from the open through the close with `block`,
  which every caller builds with both marker lines: `tools/govkit/govkit.py#lf_pin_block` and the merged
  rule's slice of its source in `tools/govkit/govkit.py#_cmd_apply`.
- `tools/lib/region.py#set_region` keeps both of the target's marker lines and writes a body between
  them, so a `write_block` through it would keep a target's CR-ended marker line that the base
  replaces (§8 F2).
- `tools/lib/region.py#scan_census` at HEAD `369d032d9` exits 0, printing `0 site(s) outside the
  factory · excluded X2 4 · X3 1 · X4 22 · X5 4 · X6 21` (DERIVED by `python tools/lib/region.py
  --census`).
- S2's predicate, run as a read-only `ast` probe over every tracked Python file under `tools/` and
  `skills/` at HEAD `369d032d9`, finds one site: the comparison in `find_block`'s nested `_is`, in
  `tools/govkit/govkit.py#find_block` (PINNED at `369d032d9`). Only `.split("\n")` and `.splitlines()`
  give the same one site. With `in` also read it adds `tools/policy/check_policy.py#render_said`, one
  marker found in output lines with no region, which is why S2 reads `==` alone. No hit falls inside a
  `region_py` block, so the factory skip removes nothing at HEAD.
- After S1, `find_block` compares no parameter with `==`, so the arm's tree-wide population is empty
  and part `2s`'s tree-wide `0 site(s) outside the factory` assertion stays green at the pass's tip. The
  `2s` plants hold no parameter named with `mark`, `open` or `close`, so their counts do not move.
- `tools/govkit/refusal_join.py#enumerate_branches` counts `find_block`'s two `raise Refusal` sites as
  one after S1. A read-only probe of that matcher's shapes over govkit's tracked modules reads 535 at
  HEAD `369d032d9` (PINNED), above the floor `tools/govkit/refusal_join.py#BRANCH_PIN`, so the floor
  holds without a move.

### `find_block` after S1

```python
def find_block(text, open_m, close_m):
    lines = text.split("\n")
    if not any(check_marker_line(l, open_m) or check_marker_line(l, close_m) for l in lines):
        return None                                   # first apply: govkit's one divergence
    try:
        return scan_pair(lines, open_m, close_m)
    except RegionError as exc:
        raise Refusal(str(exc)) from exc
```

### Files touched (estimate)

- `tools/govkit/govkit.py`: S1
- `tools/govkit/selftest.py`: S1, the `[-17]` message string
- `tools/lib/region.py`: S2
- `tools/lib/resolve-python.test.sh`: S3's plant

### Alternatives rejected

- **Catching every `RegionError` as `None`.** It turns a doubled or reversed pair into "no block", and
  `write_block` would then append a second pair, the truncation class the factory exists to refuse.
- **Adding govkit's two names to the census by path.** It sees these two and no third; S2 sees the shape.
- **Importing the factory from `tools/govkit/shims.py`.** `shims.py` imports `govkit` at module load,
  so the import is a cycle.

## 5. Production-readiness checklist

- security — `write_block` writes adopter files; after S1 it refuses every malformed pair the factory
  refuses, before writing, and keeps its no-join append.
- perf / scale — one pass per call, as before; the census arm adds one `ast` parse per Python file.
- error / empty / loading states — no marker: `None`, as before; a malformed pair: `Refusal` carrying
  the factory's message, its `RegionError` the cause.
- observability — the census names each behavioural site with its parameter.
- risks — an apply that accepted a line beginning with a marker, such as `# x` beside `# xy`, now
  refuses it as malformed; AC1 stages it and AC2 runs the well-formed cases.
- testing — AC1 to AC4.
- migration — none.
- user docs — none under `help/`.

## 6. Acceptance criteria

- **AC1** — When `python -c` run from `tools/govkit` imports `govkit` and calls `find_block` with marks
  `# x` and `# /x`, it returns `None` over `a\nb` and over `# x extra\nb`, and `(0, 2)` over
  `# x\nbody\n# /x`. Over `# x\n# x\n# /x`, `# /x\n# x` and `# x\n# xy\n# /x` it raises `Refusal`
  whose `__cause__.rule` is `count`, `order` and `malformed`, its text that cause's text.
  Red when: a malformed pair returns indexes, a text with no marker raises, or the cause is not the
  factory's `RegionError`.
- **AC2** — When the same `python -c` calls `write_block` with block `# x\nnew\n# /x` and insert
  `append`, it returns `('a\n# x\nnew\n# /x\nb\n', 'spliced')` over `a\n# x\nold\n# /x\nb\n`,
  `('a\r\n# x\nnew\n# /x\nb', 'spliced')` over `a\r\n# x\r\nold\r\n# /x\r\nb`,
  `('a\n# x\nnew\n# /x\n', 'appended')` over `a`, and `('# x\nnew\n# /x\n', 'created')` over `None`.
  Red when: a well-formed adopter block is refused, or spliced into other bytes than the base wrote.
  figure: PINNED, each output read from the base `write_block` at `369d032d9`.
- **AC3** — When `python tools/lib/region.py --census` runs from the repository root with S2 built and
  S1 not, it exits 1 and prints a site in `tools/govkit/govkit.py` naming the parameter `mark`; at the
  pass's tip it exits 0 printing `0 site(s) outside the factory`.
  Red when: a constant-free parser is outside the census's sight, or the re-pointed `find_block` is
  still named.
- **AC4** — When `region.py --census` runs over a scratch git tree holding a copy of `region.py` under
  `tools/lib` and S3's `read_thing` under `tools/kit`, it exits 1 naming both comparison lines of the
  plant; with both rewritten as `check_marker_line` calls, it names no line of the plant.
  Red when: the planted parser passes, X5 takes its `if` comparisons, or a factory call is read as a
  site.

## 7. Gates

`govkit acceptance matrix` · `govkit selftest` · `govkit refusal join` · `recall floor arms` · `policy fixtures` · `python resolver (behaviour + inline parity + idiom ban)` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/lib/resolve-python.test.sh · covers AC4 · the planted constant-free `read_thing`, the failing case staged by a census without the behavioural arm · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 18 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Does `write_block` splice through `set_region`, or keep its slice over `find_block`'s
  indexes?** Moved by R1 and R4: `set_region` keeps the target's marker lines, while `write_block`'s
  `block` carries its own. Options: (a) keep the slice over the indexes `scan_pair` returns through
  `find_block`, so the region contract lives once and the bytes stay the base's; (b) strip the block's
  marker lines and call `set_region`, which keeps a target's CR-ended marker line the base replaces and
  parses the text twice. Veto 1 discards (b): it fails AC2's CR case. RESOLVED (agent, 2026-12-05,
  delegated): (a).
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — Which text does `find_block`'s `Refusal` carry?** Moved by R4: rev-2 said its messages stay and
  AC1 asked for the factory's rule. Options: (a) the `RegionError`'s own text, the error chained as the
  cause, and the `[-17]` selftest string re-pointed to the factory's count wording; (b) govkit's two old
  texts kept, which rebuilds the open and close counts by a second marker scan beside `scan_pair`'s.
  (a) also covers the malformed rule, which govkit had no text for, and (b) re-spells the count this
  unit removes. RESOLVED (agent, 2026-12-05, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the dLinkedLibrary unit
  specs, id 30 (HIGH, item R9).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-12-05 · §1 §2 S1 S2 S3 §3 §4 §5 AC1 AC2 AC3 AC4 §7 §8 §10 · folded the revision brief
  `2026-12-05-prompt-TOOL-dLinkedLibrary-45-revision-brief`. R1: the factory names unit 18 rev-6 renamed,
  `scan_pair`, `set_region` and `check_marker_line`, replace the old ones in S1, the Edges block and
  the sketch, and the plant is `read_thing`, the name `lexicon.py --suggest` gives. R2: S2 joins
  `scan_census` beside `scan_python_sites`, its hits pass `check_exclusion` with X2 and X5 never taking
  one, and its predicate re-run over HEAD finds `find_block` alone. R3: S4, the kit-version bump, is
  dropped into §3 and `kit version markers` leaves §7. R4: every code claim re-read at `369d032d9` and
  cited by `path#symbol`; `write_block` keeps its slice (F2), the `Refusal` carries the factory's text
  (F3) and `tools/govkit/selftest.py` joins the files touched.

## 10. Reuse audit

The seams extended are `TOOL-dLinkedLibrary-18`'s factory (`scan_pair`, `check_marker_line` and the
`region_py` block) and its census in `tools/lib/region.py`, with `TOOL-dLinkedLibrary-43`'s
`check_exclusion` taking the new arm's hits unchanged; `find_block` becomes a thin caller, as
`tools/govkit/shims.py#extract_shim_block` already is, and `write_block` keeps calling `find_block`.
`python tools/codebase-map/reuse_lookup.py "census of region parsers outside a factory"` ranked `parse`,
`parse_args`, `census` and `parse_conf`, none a region reader, so no existing seam fits beyond the
factory.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`

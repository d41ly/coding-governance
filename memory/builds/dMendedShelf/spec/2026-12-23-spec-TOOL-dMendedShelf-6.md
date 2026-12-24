# TOOL-dMendedShelf-6 — the map's JS comment strip reads strings, and the remedy arm reads the README rule as built

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-aLevelledCopy-10

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-6-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-6-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dMendedShelf-6-deviation-10.md](../build/2026-12-23-build-TOOL-dMendedShelf-6-deviation-10.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-6-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-6-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-6-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-6-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-6-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-6-fold.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The codebase-map self-test reds two arms, and both red on this node as on the runner. The map's JS
probe strips a `/*` inside a string as a comment, so it misses two harness functions. The remedy arm
expects an edited map README to read stale, where `TOOL-dLinkedLibrary-52` S38 made it read authored.
This unit fixes the first in the kit and re-grounds the second on the rule as built.

## 2. Scope (IN)

- **S1** — One string-aware comment strip in `tools/codebase-map/map_lib.py` serves both
  `scan_js_definitions` and `enumerate_exports`, which each strip comments today with
  `_BLOCK_COMMENT_RE` and a split on `//`. Outside a `'`, `"` or backtick string it blanks a `/* */`
  span to its own newline count and a `//` comment to the end of its line. Inside a string it blanks
  nothing. Observed by AC1.
- **S2** — The remedy arm of `tools/codebase-map/selftest.py#test_remedy_paths_are_real` holds S38 in
  two halves. A map README edited to an old kit spelling prints `README.md is authored — not rendered`
  under `--check` and survives `--write` byte for byte. A map README holding a past render of the
  kit's template prints `STALE:` naming the README, and `--write` restores today's render byte for
  byte. Observed by AC2.
- **S3** — `scan_js_definitions`' docstring names the string-aware strip and the ceiling it keeps: a
  regular-expression literal holding a quote. Observed by AC3.

## 3. Non-goals (OUT)

- Unifying the map's JS probe with the lexicon's. `test_js_probe_against_the_lexicon` states why the
  two stay independent.
- A JS parser. The strip reads only what decides whether a `/*` or `//` stands inside a string.
- Changing S38's rule in `tools/codebase-map/gen_map.py`, which a recorded unit chose.

### Edges

none

## 4. Design

### The swallowed functions

`tools/workflows/unattended-build.template.js` holds a prompt string whose text carries `/*` at its
line 207, and the next `*/` stands at line 694. `_BLOCK_COMMENT_RE` reads that span as one comment, so
`renderSlots` and `renderHarnessPrompt` at lines 679 and 685 vanish
(`tools/workflows/unattended-build.template.js@f7f90795:679`). Both the template and its render
`tools/workflows/unattended-build.js` hold the span, which is the held log's four missing symbols.
The span was measured on 2026-12-23, PINNED to blob `f7f90795`.

The strip walks the text once. A quote character outside a comment opens a string that a backslash
escapes inside and the same character closes; a backtick string closes at the next unescaped
backtick, its `${ }` read as part of the string. Every character a comment held becomes a space,
except a newline, so line numbers hold.

### The remedy arm

S38 renders `memory/map/README.md` only where its bytes equal a past render of `_README` under
today's values (`tools/codebase-map/gen_map.py#_read_past_readmes`). The arm's fixture writes a README
whose kit path is spelled the old way, and that README is a past render of nothing, so `--check`
prints the authored line and exits 0 (`tools/codebase-map/selftest.py@e1adbb9b:533`). Both readings
were observed on this node on 2026-12-23.

The past-render half needs a history. The fixture repository commits `gen_map.py` with one extra line
in `_README`, renders the README from it, then commits the shipped `gen_map.py`. Its README is then
a past render, so `--check` reads it stale.

### Files touched (estimate)

- `tools/codebase-map/map_lib.py` — the strip, its two callers, and `KIT_CODEBASE_MAP_VERSION`
- `tools/codebase-map/selftest.py` — S2's two halves
- `memory/map/generated/symbols.json` — the render the next `gen_map.py --write` moves
- `memory/map/generated/CARDS.md`, `memory/map/generated/MAP.md` and
  `memory/map/generated/inventories.json` — the renders whose `codebase-map@` stamp the
  `KIT_CODEBASE_MAP_VERSION` bump to 1.45 moves, since every generated map artifact carries the
  engine version in its header (`tools/codebase-map/map_lib.py#KIT_CODEBASE_MAP_VERSION`)

## 5. Production-readiness checklist

- security — N/A: a read-only extractor over tracked files.
- perf / scale — one linear walk per file replaces one regex pass and one split per line.
- error / empty / loading states — a file whose strip leaves no definition still raises `MapError`
  naming it, as today.
- observability — the map's symbol rows gain the definitions a string's `/*` hid; the dossier
  ratchet reads the new count at the next `--write`.
- risks — the map gains rows wherever a string held a comment opener; the next `gen_map.py --write`
  moves `memory/map/generated/symbols.json`, and the unit commits that render.
- testing — AC1 and AC2 are the two failing arms, run alone and seen red at BASE.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour moves.

## 6. Acceptance criteria

- **AC1** — When a probe imports the codebase-map self-test's module and calls
  `test_js_probe_against_the_lexicon`, it raises nothing. At BASE it raises naming `renderHarnessPrompt`
  and `renderSlots` in both harness files.
  Red when: a `/*` inside a string still opens a comment.
- **AC2** — When the same probe calls `test_remedy_paths_are_real` over a scratch directory, it raises
  nothing, and its authored half reads `README.md is authored — not rendered` under `--check`. At BASE
  it raises `--check did not read the old-spelled map README as stale`.
  Red when: the arm still expects an edited README to read stale, or `--write` overwrites it.
- **AC3** — When `grep -n "regular-expression literal" tools/codebase-map/map_lib.py` runs, the docstring
  of `scan_js_definitions` names the ceiling.
  Red when: the docstring still says comments are stripped as `enumerate_exports` strips them by regex.

## 7. Gates

`codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `recall floor` · `recall floor arms` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/codebase-map/selftest.py · covers AC1 AC2 · the BASE strip, and the BASE arm's single stale-only half · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 Files touched · folds `2026-12-23-build-TOOL-dMendedShelf-6-deviation-10`

## 10. Reuse audit

No existing seam fits for the strip: both comment strips in `tools/codebase-map/map_lib.py` share the
same regex, and S1 replaces it with one helper both call, which is the seam. The remedy arm extends
its own fixture repository. No reuse scout record exists for this build, and the recall probe
returned only the held-red ask filings, which is the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`

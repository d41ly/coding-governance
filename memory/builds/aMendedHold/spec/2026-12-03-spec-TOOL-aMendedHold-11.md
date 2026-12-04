# TOOL-aMendedHold-11 — the probe tool reads a record's unit id through the id pattern's text

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 12

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `loop probe fixtures` fails ten of its eighteen cases, because `tools/loop/probe.py`
refuses every build-folder record it is handed by path. It formats the record factory's unit-id
pattern into a regex as if the pattern were a string, and the pattern is an object now. The tool
reads the pattern's text, so `pin`, `design`, `run`, `judge` and `return` resolve a build-folder
record again.

## 2. Scope (IN)

- **S1** — `tools/loop/probe.py#resolve_probe_path` builds its unit-id match from `br.ID.pattern`
  where it formats `br.ID` today. Observed by AC1 and AC2.
- **S2** — Nothing else of the tool or its fixture moves: no plant, no row of `PLANTS`, no owed
  exit and no needle of `probe.py#check_probe_plant`. Observed by AC2.
- **S3** — The leg, run alone, reads eighteen cases and none failed. Observed by AC3.

## 3. Non-goals (OUT)

- No edit under `tools/memory-tree/`. `build_records.py#ID` and `id_grammar.py#SlugPattern` are as
  TOOL-dTotalRecall-5 left them, and section 4 says why the reader is the side that moves.
- No `__str__` on `SlugPattern`. It would bind the slug grammar at any string formatting of the
  object, and the class exists so that nothing binds before first use.
- No change to the fixture's unit id `TOOL-dExample-2` or its build `dExample`. The slug grammar
  admits both.
- No speed-up of the leg. It read 156.5 s alone on a quiet node against a ceiling of 300 s (PINNED), and was
  killed at that ceiling beside a sibling session's bar.

## 4. Design

### The reading, diagnosed

The base run of this leg was killed at its ceiling on a loaded node and printed nothing. Read alone
on 2026-12-03 at `8b0f2bda6`, it exits 1 in 156.5 s and ends `probe: selftest · FAIL · 18 case(s) ·
10 failed: pin run-judge run-refuted visual judge-claimed experiment verdict-cross design refusals
record-malformed`.

Each of the ten opens a probe with `trigger`, which exits 0, and then hands the trigger record's
path to `pin`, which exits 2:

```text
probe — refused · memory\builds\dExample\build\2026-12-03-build-TOOL-dExample-2-probe-trigger-1.md is neither a probe-trigger record of a build folder nor <key>.probe-trigger.md in C:/Temp/pb-m5mzuz2q/.git/requests
```

The later lines of each case, `names no probe record`, follow from it: with no pinned record the
plant hands the fixture's root to the next verb. The eight cases that hold never pin a build-folder
record.

`resolve_probe_path` finds the record's build by the factory's name grammar and then reads its unit
with `re.match(r"\d{4}-\d{2}-\d{2}-build-(%s)-" % br.ID, path.name)`
(`tools/loop/probe.py@56fc61ab7a07:322`). `br.ID` is a `SlugPattern`
(`tools/memory-tree/build_records.py@588abac68a35:191`), a compiled pattern bound from the slug
grammar at first use, which defines no string form (`tools/memory-tree/id_grammar.py#SlugPattern`).
The `%s` therefore renders the object's default text, `<id_grammar.SlugPattern object at 0x…>`, and
the match is always `None`. This was read directly on 2026-12-03: the formatted pattern does not
match the fixture's record name, and the same expression over `br.ID.pattern` does.

`br.ID` was a plain string when commit 09732d80b, TOOL-dPlacedRequest-7, wrote the line. Commit
202a354a4, TOOL-dTotalRecall-5, made it a `SlugPattern` and moved the factory's own use to
`ID.pattern` (`tools/memory-tree/build_records.py@588abac68a35:335`). The probe tool's line is the
one reader it left: a search of every Python file under `tools/` and `skills/` on 2026-12-03 for a
string formatting or a concatenation of `br.ID` or `br.SLUG` found this site and no other.

### Product or suite

The defect is in the product code. `probe.py pin --trigger <a build-folder record>` refuses in any
repository, gov's own included, so the probe program cannot pin a build's probe at all. The suite's
ten cases read that refusal correctly, and no fixture is stale.

### The fix

One line changes:

```python
unit = re.match(r"\d{4}-\d{2}-\d{2}-build-(%s)-" % br.ID.pattern, path.name) if name else None
```

The fix was probed on 2026-12-03 on an exported copy of `tools/` at HEAD, made a repository of its
own under the system temp directory, with that one line replaced and no edit to this tree. Each of
the ten cases was run there as `python tools/loop/probe.py --fixture --plant <case>`, and each
printed its `probe: <case> · …` line ending `held` and exited 0. PINNED, measured 2026-12-03 on
node `a`. The `Permission denied` tails of the red log did not recur in that probe; their cause
is UNVERIFIED.

The copy had to be a repository because the slug grammar binds from the repository holding the
factory, which is this tree when the leg runs. No help page moves: the tool returns to what its own
docstring states.

### Alternatives rejected

- Giving `SlugPattern` a string form. Section 3 states the cost, and the factory already reads
  `.pattern` at its own site.
- Compiling the unit match once at import. It binds the grammar at import, which
  TOOL-dTotalRecall-5 S7 forbids.

### Files touched (estimate)

- `tools/loop/probe.py`

## 5. Acceptance criteria

- **AC1** — When `python tools/loop/probe.py --fixture --plant pin` runs, it exits 0 and prints one
  line opening `probe: pin · trigger exit 0 · bad sha exit 2 · pin exit 0` and ending `held`. The
  same holds, each with its own line ending `held`, for the plants `run-judge`, `run-refuted`,
  `visual`, `judge-claimed`, `experiment`, `verdict-cross`, `design`, `refusals` and
  `record-malformed`.
  Red when: the unit match formats the pattern object, where each prints `MISSED pin: exit 2`, the
  base reading.
  - `cost:` about two minutes for the ten; each plant builds a throwaway repository.
- **AC2** — When `git diff --numstat 41554698f -- tools/loop/probe.py` runs, it prints `1`, `1` and
  the path.
  Red when: the diff touches a plant, an owed exit or a second reader.
  - `figure:` PINNED. The one line is `tools/loop/probe.py@56fc61ab7a07:322`, read 2026-12-03.
- **AC3** — When the leg `loop probe fixtures` runs alone at the fix commit, it exits 0 and its
  last line reads `probe: selftest · PASS · 18 case(s) · 0 failed`.
  Red when: any case line reads `FAIL`.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `figure:` DERIVED. 18 is the length of `PLANTS`, and both summary lines are read from the two
    runs' own logs.

## 6. Gates

The main loop observes the first leg below alone at the close, by its argv in `tools/gate-legs.json`
with `{prefix}` as `tools`, red at `8b0f2bda6` and green at the fix commit, and records both
readings under `build/`. It owes eighteen held cases against eight. The unit adds and moves no arm:
the ten cases are red at the base and are the regression arms.

`loop probe fixtures` · `memory hygiene` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is `tools/memory-tree/build_records.py#ID` itself, read through the `.pattern` attribute
the factory's own `derive_stem` already reads; the unit points one reader at it and builds nothing.
`tools/codebase-map/reuse_lookup.py "a probe verb resolves a build-folder record path to its build
and unit"` ranked `resolve` of `tools/memory-tree/id_grammar.py`, the module that owns the pattern
class. Recall returned the TOOL-dTotalRecall-5 reground briefs, which name `SlugPattern` as bound at
first use.

Recall terms used: SlugPattern slug grammar tests enforces dossier gate-legs claim portability pack
canary SLUG_CLASS render recall fixture hits naive_terms

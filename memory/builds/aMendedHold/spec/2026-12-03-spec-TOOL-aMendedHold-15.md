# TOOL-aMendedHold-15 — the opt-in arms' scratch render fills the slug class from the live harness

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 14

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aMendedHold-15-widen-7.md](../build/2026-12-03-build-TOOL-aMendedHold-15-widen-7.md) | widen | — |
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `tier2-review self-test` fails eight arms of 650, all of them arms that run a scratch render
of the review harness template. The suite's render fills two of the template's tokens and leaves
`{{SLUG_CLASS}}` as written, so the render's unit-id pattern admits no id and refuses the fixture's
subject. The render fills that token from the live harness, as it already fills the fan-out cap, and
the eight arms reach what they assert.

## 2. Scope (IN)

- **S1** — `renderOptIns` in `runOptInArms` of `tools/workflows/tier2-review.test.sh` replaces every
  `{{SLUG_CLASS}}` of its render with the slug class read from the live harness's `PIN_ID` line.
  Observed by AC1 and AC2.
- **S2** — Where the live harness holds no such line, `renderOptIns` returns a `why` naming the
  token, as it does for the cap, so the arms red by name. Observed by AC1.
- **S3** — No arm, no `ck` site and no expectation of the suite moves, and `FLOOR_ASSERTIONS`
  stays 640. Observed by AC3.
- **S4** — The leg, run alone, reads no failed arm and no fewer assertions than at the base.
  Observed by AC4.

## 3. Non-goals (OUT)

- No edit to `tools/workflows/tier2-review.template.js` or `tools/workflows/tier2-review.js`. The
  harness's refusal of an id outside its pattern is correct.
- No change to the fixture's subject id `TOOL-xFix-1`. The live harness's pattern admits it, and
  the 642 arms that pass run it through the live harness.
- No fill of `{{TOOL_ROOT}}`, which the same render also leaves as written. It reaches a default
  path and two prompt lines, and no failing arm reads them. A red on it after this fix is a new
  reading, recorded and returned to the main loop.
- No call to the kit's renderer, `check-protocol-parity.test.sh --render`, from this suite. It
  writes the live copies, and the arms need a render over a scratch catalogue.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The leg carries the slow-suite block and refused at the base. Read alone on 2026-12-03 under the
owner's typed `slow suites: all`, it exits 1 in 12.5 s and ends `---- 642 passed, 8 failed ----`.
Six of the eight print one refusal:

```text
tier2-review: spec-audit subject 0's `id` must be the unit id its spec defines, matching /^[A-Z]+-({{SLUG_CLASS}})-[0-9]+$/. Got "TOOL-xFix-1".
```

The other two, `optIn: AC2 the return carries the swap` and `optIn: AC5 a swap moves the review
key`, read the result of a run that threw that refusal, and print `null / null`.

All eight sit in `runOptInArms`. Its helper `renderOptIns` pipes the template through
`render_lenses.py`, which fills the lens slots, and then fills `{{FANOUT_CAP}}` itself with the cap
it reads from the live harness (`tools/workflows/tier2-review.test.sh@187f7584e664:2599` and
`:2615`). It fills nothing else. The template's unit-id pattern is written over the token
(`tools/workflows/tier2-review.template.js@08895b7b6d83:813`), which the kit's renderer answers
from the memory-tree kit (`tools/workflows/check-protocol-parity.test.sh#SLUG_CLASS`). The live
harness carries the rendered class (`tools/workflows/tier2-review.js@80e14161ebce:813`).

The suite's render was reproduced on 2026-12-03 by running `render_lenses.py` over the shipped
catalogue and the template. Its output holds four `{{SLUG_CLASS}}`, four `{{TOOL_ROOT}}` and four
`{{FANOUT_CAP}}`, and its `PIN_ID` does not match `TOOL-xFix-1`.

The helper is commit 9ce7710ab, TOOL-dFairHearing-3. The token arrived later, in commit 202a354a4,
TOOL-dTotalRecall-5, which taught the kit's renderer to fill it and left this second, in-suite
render as it was.

### Product or suite

The defect is in the suite. The shipped harness is rendered whole and refuses and admits ids as its
pattern says. Only the suite's own scratch render is short of a token, so the eight arms never reach
the opt-in behaviour they assert. That behaviour is ungraded while they are red.

### The fix

Two edits inside `runOptInArms`, beside the lines that read and fill the cap:

```js
const slug = (/^const PIN_ID = \/\^\[A-Z\]\+-\((.+)\)-\[0-9\]\+\$\/\r?$/m.exec(src) || [])[1]
// in renderOptIns, beside the cap's refusal
if (!slug) return { why: 'no `PIN_ID` in the live harness to fill {{SLUG_CLASS}} with' }
// on the return, beside the cap's fill
.split('{{SLUG_CLASS}}').join(slug)
```

`src` is the live harness's text, the value the cap is already read from. Reading the class from it
keeps one source: the scratch render carries the class the live harness was rendered with, and the
suite asks the memory-tree kit nothing.

The fix was probed on 2026-12-03 from a scratch script, with no edit to the tree. It read the class
from the live harness with the expression above, filled the reproduced render, and compared. The
filled render's `PIN_ID` line equals the live harness's, no `{{SLUG_CLASS}}` is left, and the
pattern matches `TOOL-xFix-1` where the unfilled one does not. PINNED, measured 2026-12-03 on
node `a`.

The fix adds no `ck` site and removes none, so the suite's count stays 650 against its floor of
640. No help page moves: the suite is no user surface.

### Alternatives rejected

- Renaming the fixture's subject id. No id matches a pattern holding the unfilled token.
- Filling the token with a literal class written in the suite. It is a second copy of the slug
  grammar, which TOOL-dTotalRecall-5 derived once.
- Asking `check-memory-hygiene.sh --print-slug-class` from the suite, as the kit's renderer does. It
  adds a process and a dependency on the memory-tree kit's path to arms that already hold the
  rendered answer.

### Files touched (estimate)

- `tools/workflows/tier2-review.test.sh`

## 5. Acceptance criteria

- **AC1** — When `grep -c "{{SLUG_CLASS}}" tools/workflows/tier2-review.test.sh` runs, it prints
  `2`: the refusal's `why` and the fill.
  Red when: the render fills no slug class, where it prints `0`, the base reading.
  - `figure:` PINNED. The base count of 0 was read 2026-12-03.
- **AC2** — When the probe below runs from the repository root under `bash`, it prints `true 0
  true`.
  Red when: the expression reads no class from the live harness, or the filled render's `PIN_ID`
  differs from the live harness's.

  ```bash
  python -B tools/workflows/render_lenses.py tools/workflows/lenses.toml \
    < tools/workflows/tier2-review.template.js | node -e '
  const fs = require("fs")
  const src = fs.readFileSync("tools/workflows/tier2-review.js", "utf8")
  const slug = (/^const PIN_ID = \/\^\[A-Z\]\+-\((.+)\)-\[0-9\]\+\$\/\r?$/m.exec(src) || [])[1]
  const out = fs.readFileSync(0, "utf8").split("{{SLUG_CLASS}}").join(slug)
  const line = (t) => t.split(/\r?\n/).find((l) => l.startsWith("const PIN_ID = "))
  const re = new Function("return " + line(out).slice("const PIN_ID = ".length))()
  console.log(line(out) === line(src), out.split("{{SLUG_CLASS}}").length - 1, re.test("TOOL-xFix-1"))'
  ```
- **AC3** — When `git diff --numstat 41554698f -- tools/workflows/tier2-review.test.sh` runs, it
  prints no more than `3` added and `1` deleted lines, and `grep -c "FLOOR_ASSERTIONS=640"` over the
  file prints `1`.
  Red when: the diff touches an arm, an expectation or the floor.
  - `figure:` PINNED. Three added lines and one changed line is the fix as section 4 writes it.
- **AC4** — When the leg `tier2-review self-test` runs alone at the fix commit, it exits 0 and its
  summary line reads `650 passed, 0 failed`, or a higher passed figure.
  Red when: any line opens `FAIL`.
  - `permission:` the main loop runs the leg, on the owner's typed opt-in for slow suites; a role
    agent runs no suite.
  - `figure:` DERIVED. 650 is 642 and 8, read from the red run's own summary line.

## 6. Gates

The main loop observes the first leg below alone at the close, by its argv in `tools/gate-legs.json`
with `{prefix}` as `tools`, and records the reading under `build/` beside the red one of 2026-12-03.
The leg carries the slow-suite block, so it runs only on the owner's typed opt-in. The unit adds and
moves no arm: the eight arms are red at the base and are the regression arms.

The legs after the first on the line below are those whose guards this unit's files trip. They are
named as the leg join requires, and the close's one bar reads them; no pass runs them.

`tier2-review self-test` · `spawn-guard self-test` · `verifier fan-out self-test` · `unattended-build self-test` · `review-join self-test` · `memory hygiene` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is `renderOptIns` itself, which already reads one rendered value, the cap, from the live
harness and fills its token; the unit fills a second token the same way and builds nothing.
`tools/codebase-map/reuse_lookup.py "a suite's scratch render of a harness template fills its
placeholder tokens"` ranked `resolve_prefix_token`, a path-prefix resolver that reads no slug class.
Recall returned the TOOL-dTotalRecall-5 reground briefs, which name the slug grammar's one
derivation.

Recall terms used: SlugPattern slug grammar tests enforces dossier gate-legs claim portability pack
canary SLUG_CLASS render recall fixture hits naive_terms

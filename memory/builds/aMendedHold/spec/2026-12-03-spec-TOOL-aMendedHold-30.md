# TOOL-aMendedHold-30 — the orient fixture names its build by a slug the slug grammar admits

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 29

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `runlog selftest` fails sixteen arms because the orientation fixture names its build
`fx`, a two-letter slug the slug grammar does not admit, so the extractor attributes none of the
planted sessions to it. The fixture takes a slug the grammar admits, and the sixteen arms read
the rows they were written to read.

## 2. Scope (IN)

- **S1** — `tools/runlog/selftest.py` sets `ORIENT_SLUG` to `tOrient`, a slug the kit's `SLUG_RE`
  matches whole. Observed by AC1.
- **S2** — Over a session planted by the suite's own builders, `runlog.py extract --orient` reports
  the session's row and exits 0. Observed by AC2.
- **S3** — Nothing else of the suite moves: no expected value, no arm, and not `ASSERTION_FLOOR`.
  Observed by AC3.
- **S4** — The leg exits 0 alone, with an assertion count not under 1771. Observed by AC4.

## 3. Non-goals (OUT)

- No edit to `tools/runlog/runlog_lib.py`, `tools/runlog/extract.py` or the slug grammar. Reading
  a driver call's slug through the one grammar is a landed, deliberate change, and widening it to
  admit `fx` is the grader edited so its own red goes away.
- No change to what any orient arm expects. No expected value in the suite spells the slug.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 under the owner's slow-suite opt-in: exit 1 in 491.6 s, and
`runlog: 1755 passed, 16 failed (1771 assertions, floor 1746)`. The counts are PINNED from that
run's log. Fifteen failing arms are `selftest.py#test_extract_orient`'s and one is
`selftest.py#test_extract_context_fill_root`'s first. Each reads exit 2 and no row where it owes
exit 0 or 1 and the fixture's rows.

Both tests plant sessions whose first tool call is `bash unattended.sh --preflight fx`
(`tools/runlog/selftest.py@723fc3b33d87:2629`), then run `extract --orient --slug fx`. The
extractor attributes a session to a build through `extract.py#scan_preflights`, which accepts the
word after `--preflight` only when the kit's `SLUG_RE` matches it whole
(`tools/runlog/extract.py@603ebe7d9a2c:589`). `SLUG_RE` is the slug grammar's class
(`tools/runlog/runlog_lib.py@635331cdffe4:124`), which on this tree is a lower-case letter and at
least two more letters. `fx` has two. No session is attributed, `runlog.py#print_orient` prints
`orient DEAD PROBE` and returns 2, and every arm reads an empty report.

The fixture and the grammar landed on the same day from two branches. Commit 6ddc3ba97,
KICK-dKeptSession-9, wrote `ORIENT_SLUG = "fx"` over a `SLUG_RE` that admitted any name opening
with a letter. Commit 202a354a4, TOOL-dTotalRecall-5 S7, re-pointed `SLUG_RE` at the slug grammar.
Neither is an ancestor of the other, so each was green alone and the merge was not.

### Product or suite

The defect is in the suite. The extractor refuses a name no build folder can carry, which is what
TOOL-dTotalRecall-5 built, and the suite's own grammar arm holds `SLUG_RE` to the driver's slug
check. The fixture's slug is a free choice the suite made before that grammar reached it.

### The fix

One line changes:

```python
ORIENT_SLUG = "tOrient"
```

Every other use reads the constant: the planted preflight, the transition records and their
commits in `selftest.py#build_orient_repo`, and the `--slug` argument of each run. `tOrient`
follows the suite's other fixture slug, `tFixture`, and differs from it so no arm's population
can borrow another's sessions.

The fix was probed on 2026-12-03 from a scratch script that imported the suite as a module, set
the constant, planted one three-call session and the fixture repository through the suite's own
builders, and ran the kit's verb. PINNED, measured on node `a`.

| `ORIENT_SLUG` | `SLUG_RE` matches | `scan_preflights` finds the session | `extract --orient` |
|---|---|---|---|
| `fx` | no | no | exit 2, `orient DEAD PROBE` |
| `tOrient` | yes | yes | exit 0, one row |

The row under `tOrient` reads `stage=step.design action=edit calls=3 tokens=180033 context=30%`,
the values the suite's second orient arm owes for a three-call session. So the transition records
and trailers read under the new slug as well.

The arms check as much as they did. One arm passes at the base for a reason it shares with the
defect: the empty-directory arm owes `DEAD PROBE` and exit 2, and at the base every run answers
that. After the fix it is again the only run that does.

No help page moves. No page under `help/` names the fixture.

### Alternatives rejected

- Admitting two-letter slugs in the grammar or in the extractor. It reverses a landed rule so a
  fixture can stay as typed.
- Reusing `tFixture`. It is admitted, but it is the slug of the suite's journal fixtures, and a
  shared name is how one arm comes to count another's sessions.

### Files touched (estimate)

- `tools/runlog/selftest.py`

## 5. Acceptance criteria

- **AC1** — When `python -c "import runlog_lib as rl, selftest as st; print(bool(rl.SLUG_RE.fullmatch(st.ORIENT_SLUG)))"`
  runs in `tools/runlog/`, it prints `True`.
  Red when: the constant is `fx`, the base reading, where it prints `False`.
- **AC2** — When a probe script imports the suite file section 4 names as a module, plants one session
  with `build_orient_transcript` and the repository with `build_orient_repo`, commits a policy
  file, and runs `extract --orient` through `run_runlog`, the run exits 0 and prints one line
  opening `runlog: orient row` that carries `action=edit` and `calls=3`.
  Red when: the planted preflight names a slug `SLUG_RE` refuses, where the run exits 2 and prints
  `orient DEAD PROBE`.
  - `fixture:` the builders make their own scratch tree; the probe removes it.
- **AC3** — When `git diff --numstat 41554698f -- tools/runlog/selftest.py` runs, it prints `1`,
  `1` and the path.
  Red when: the diff touches an expected value, an arm or `ASSERTION_FLOOR`.
  - `figure:` PINNED. The one line is `tools/runlog/selftest.py@723fc3b33d87:2604`, read
    2026-12-03.
- **AC4** — When the leg `runlog selftest` runs alone at the fix commit, it exits 0 and its last
  line reads `0 failed` and an assertion count not under 1771.
  Red when: any line opens `FAIL`.
  - `permission:` the main loop runs the leg, under the owner's typed slow-suite opt-in; a role
    agent runs no suite.
  - `cost:` about 490 s (PINNED) alone, measured 2026-12-03.
  - `figure:` PINNED. 1771 is the base run's own count, read from its log on 2026-12-03.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json`
with `{prefix}` as `tools`: exit 1 with sixteen failing arms before the fix, exit 0 at the fix
commit, and both readings land under `build/`. The leg carries the slow-suite block, so it runs
only on the owner's typed opt-in. The unit adds and moves no arm: the sixteen arms red at the base
are the regression arms.

`runlog selftest`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the suite's own constant, `ORIENT_SLUG`, which every orient builder and run already
reads; the unit changes its value and builds nothing. `tools/codebase-map/reuse_lookup.py "a
fixture build slug the slug grammar admits"` returned no candidate, and no existing seam fits
beyond the constant: the suite holds no shared fixture-slug helper, and one value does not earn
one. Recall returned the TOOL-dTotalRecall-5 spec and its reader census, and TOOL-aMendedHold-13,
a sibling fixture slug the same grammar change left stale.

Recall terms used: SLUG_CLASS slug grammar fixture layout protocol-parity render print-slug-class
sabotage census plane orient preflight DISPOSAL_SCHEMA

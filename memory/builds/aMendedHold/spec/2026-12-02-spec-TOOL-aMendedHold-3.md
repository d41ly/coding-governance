# TOOL-aMendedHold-3 — the review-join suite's empty fixtures are empty again

**Status:** CLOSED · rev-2 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aMendedHold-3-widen-6.md](../build/2026-12-03-build-TOOL-aMendedHold-3-widen-6.md) | widen | — |
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-02-prompt-TOOL-aMendedHold-3-1-spec-writer.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-3-1-spec-writer.md) | log | — |
| [2026-12-02-prompt-TOOL-aMendedHold-3-2-prompt-writer.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-3-2-prompt-writer.md) | log | — |
| [2026-12-02-prompt-TOOL-aMendedHold-3-revision-1.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-3-revision-1.md) | research | — |
| [2026-12-03-prompt-TOOL-aMendedHold-3-1-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-aMendedHold-3-1-spec-writer.md) | log | — |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

Two fixture trees of `tools/workflows/check-review-join.test.sh` are meant to hold no JavaScript in
the gate's population, and since TOOL-dBoundRoles-25 each holds one file. The fixtures are repaired
so both empty-refusal arms observe the refusal again, with every assertion unchanged.

## 2. Scope (IN)

- **S1** — The `$E` fixture of `tools/workflows/check-review-join.test.sh` no longer receives
  `script-views.js`, so its population is empty when the arm
  `discovery: an empty population is still not a pass` runs. Observed by AC1 and AC2.
- **S2** — The `$H4` fixture receives `script-views.js` only after the arm
  `an empty refusal names both directories` has run, and before the two arms that need the
  predicate. Observed by AC1 and AC2.
- **S3** — No assertion of the suite moves: the diff holds fixture-copy lines and comments only.
  Observed by AC3.

## 3. Non-goals (OUT)

- `tools/workflows/check-review-join.sh` and `tools/workflows/check-review-join.js`. The gate is
  right and is not edited; `SELF_EXCLUDE` in particular does not grow.
- Whether the empty refusal can still fire in a complete install, where the kit's own
  `script-views.js` is always in the population. That is a question about the gate's design, it is
  not this leg's red, and this unit does not answer it.
- The `$D` and `$N` fixtures, whose arms hold at the base.
- A new arm, and any change to an arm's label, expected substring or exit reading.

## 4. Design

### The cause, and where the defect sits

The defect is in the suite: two fixtures went stale against a deliberate product change.

The gate's population is every `*.js` git can see under the kit's prefix or `.claude/workflows/`,
less `SELF_EXCLUDE`, which names the three `check-review-join` files by basename
(`tools/workflows/check-review-join.sh@36a91f7a:38` and `:120`). An empty population prints
`the population is empty, which is not a pass` and exits 1 before the predicate is loaded
(`tools/workflows/check-review-join.sh@36a91f7a:125`).

Until commit `00a96bb43` (TOOL-dBoundRoles-25) the predicate read its views from a hook, which each
fixture carried under `.claude/hooks/`, outside the population. That commit moved the views to
`script-views.js` beside the predicate and changed both fixture copies to bring it along:

| Fixture | Line at the base | What it now holds in the population |
|---|---|---|
| `$E` | `tools/workflows/check-review-join.test.sh@f7a6fea1:470` | `<prefix>/workflows/script-views.js`, untracked |
| `$H4` | `tools/workflows/check-review-join.test.sh@f7a6fea1:507` | `scripts/<kit>/script-views.js`, committed by the fixture's `git add -A` |

`script-views.js` is not in `SELF_EXCLUDE`, so each population holds one file, the gate judges it
clean and exits 0, and both arms fail. That matches the base reading: the first arm did not see its
substring, and the second printed `rc=0`.

A read-only probe on 2026-12-02 built both fixture shapes in a throwaway repository and ran the
gate copy in each, with and without the views module:

| Fixture shape | Without `script-views.js` | With it |
|---|---|---|
| `$E`: one committed README, gate and predicate copied in | the empty refusal naming `tools/ or .claude/workflows/`, exit 1 | `clean`, exit 0 |
| `$H4`: gate and predicate under `scripts/workflows/`, a hook under `.claude/hooks/` | the empty refusal naming `scripts/ or .claude/workflows/`, exit 1 | `clean`, exit 0 |

The product is right. The views module is ordinary kit JavaScript and the gate should judge it;
excluding it would make the gate check less. The fixtures are wrong: they stopped being empty.

### The fix

- `$E` is used by one arm only, and that arm's refusal fires before the predicate loads. Its copy
  line drops `"$KIT_REL/script-views.js"` and keeps the gate and `check-review-join.js`.
- `$H4` is used by three arms. The first needs an empty population; the second and third need the
  predicate to run, so they need the views. The copy of `script-views.js` into
  `$H4/scripts/$WFK/` moves from the fixture's setup line to directly after the first arm's `case`,
  beside the two `bracket.js` copies. It is then untracked, which the population's `--others` read
  admits, and it is judged clean, so the second arm still sees only `.claude/workflows/review.js`.
- A comment at each site says why the views module is absent or late, naming TOOL-aMendedHold-3.

The arm labels, expected substrings and `rc` readings are untouched. The suite prints one `arm ok`
or `arm FAIL` line per arm, and the arm population does not change: 35 `arm '` call sites, PINNED
and measured 2026-12-02 at blob `f7a6fea1`, plus the `case` arms and the rule-5 pair.

### Files touched (estimate)

- `tools/workflows/check-review-join.test.sh`

### Alternatives rejected

- Adding `script-views.js` to `SELF_EXCLUDE` in the gate: it removes a file from the gate's
  population so the suite's red goes away, which this build forbids.
- A `.gitignore` line in each fixture hiding `script-views.js`: it does not hide the file in `$H4`,
  where `git add -A` has already tracked it, and it spends the escape hatch another arm of the same
  suite exists to test.
- Rewording the two arms to expect `clean`: it deletes the empty-population assertion.

## 5. Acceptance criteria

- **AC1** — When a throwaway repository under `%TEMP%/amh3` is built in the two shapes the fixed
  suite builds at the moment each empty arm runs, and `bash` runs each fixture's own copy of
  `tools/workflows/check-review-join.sh` from that fixture's root, the first prints
  `no JavaScript under tools/ or .claude/workflows/`, the second prints
  `no JavaScript under scripts/ or .claude/workflows/`, and each exits 1.
  Red when: `script-views.js` is still copied before the arm, so each prints `clean` and exits 0,
  observed 2026-12-02 at `41554698`.
  fixture: the probe builds both repositories and removes them; the tree holds none. The gate file
  is run as a copy inside the fixture, never over this repository.
- **AC2** — When `grep -n 'script-views.js" "\$E/' tools/workflows/check-review-join.test.sh` runs,
  it prints nothing. When `grep -n 'script-views.js\|an empty refusal names both directories' tools/workflows/check-review-join.test.sh`
  runs, the one line that copies `script-views.js` into `$H4/scripts/$WFK/` has a higher line
  number than the `arm ok` line carrying `an empty refusal names both directories`, and a lower one
  than the line assigning `out` for the second `$H4` run.
  Red when: either copy is left where it is at the base, so the first grep prints line 470 or the
  `$H4` copy sits on the setup line above the arm.
- **AC3** — When `git diff 41554698 -- tools/workflows/check-review-join.test.sh | grep -E '^[-+][^-+]' | grep -vcE '^[-+] *(mkdir|cp|#)'`
  runs, it prints 0, and `grep -c "^arm '" tools/workflows/check-review-join.test.sh` prints 35.
  Red when: an arm, a `case` reading or an expected substring is added, removed or reworded, so the
  first count is above 0 or the second is not 35.
  figure: 35 is PINNED, measured 2026-12-02 at blob `f7a6fea1`.

## 6. Gates

The main loop, not a pass, runs the leg alone: `review-join self-test` exits 1 at `41554698` with
two `arm FAIL` lines and 0 at the fix commit, and the count of `arm ok` lines it prints at the fix
commit is the base's count plus two. Both readings land in a record under `build/`. The legs named
below are the ones the path's guards trip; each is a suite, and none is run inside a pass.

`review-join self-test` · `tier2-review self-test` · `unattended-build self-test` · `spawn-guard self-test` · `verifier fan-out self-test`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.
- rev-2 · 2026-12-03 · §4 · AC3 · TOOL-aMendedHold-3 revision, from the record
  2026-12-02-prompt-TOOL-aMendedHold-3-revision-1: the gate citations name blob `36a91f7a` at lines
  38, 120 and 125, and the suite citations and the pinned 35 name blob `f7a6fea1`. No design line
  moved.

## 9. Reuse audit

`tools/codebase-map/reuse_lookup.py "self-test fixture repo whose gate population is empty refuses rather than passes"`
ranked name-token neighbours only and named no seam for this. The seam is the suite's own two
fixture blocks, `$E` and `$H4`, and its `arm` helper, all in
`tools/workflows/check-review-join.test.sh`; the fix reorders two copies inside them. No existing
seam fits a wider change, and none is made.

Recall terms used: record-kinds pocket witness row common-dir suite-grants review-join script-views empty population fixture

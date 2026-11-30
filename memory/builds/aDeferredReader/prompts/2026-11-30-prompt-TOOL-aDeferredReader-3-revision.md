# Revision — aDeferredReader: TOOL-aDeferredReader-3, the round-3 closing review's items 2 to 5

**Serves:** research TOOL-aDeferredReader-3
**Caused-by:** TOOL-aDeferredReader-3

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Extend the scan (Recommended)

> Fix pass now (Recommended)

## The brief

### Goal
Revise `memory/builds/aDeferredReader/spec/2026-11-29-spec-TOOL-aDeferredReader-3.md` (rev-1 to rev-2), then build it. Close items 2 to 5 (ids 2, 4, 5, 3 and 6) of `memory/builds/aDeferredReader/reviews/2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3.md`, CLEAN WITH FIXES. Each item is closed with the fix its skeptic judged sound, or the corrected one where the skeptic rejected the finder's. Every clause the docs state for a reader shape then has a check that fails without it, and AC7 states greps that can go red.

### Items
1. **Item 2, the by-name row's opening (spec, then builder).**
   - The lookbehind pair `(?<![\w$])(?<![\w$]\.)` (`tools/policy/check_policy.py@03bc4c0d:702`) opens a call after ANY non-word character followed by `.`. So `"%s".format(KEY)`, `", ".join(KEY)` and `a[0].get(KEY)` each read KEY as a reader.
   - The comment (`:697-701`) and `tools/policy/README.md:656-658` say the opening comes after no word character, `$` or `.`, or right after `).`.
   - Narrow the row to what the docs state, for example `(?:(?<![\w$.])|(?<=\)\.))`.
   - Add a `constant-unread` plant, `msg = "%s".format(KEY)`. It is seen red under the current regex and green after the fix.
   - `reader-js-constant` (`require(helper).readPolicy(KEY, …)`) stays green, and AC5's old-lookbehind break still reds it.
2. **Item 3, MODULE_CONSTANT's `;?` and `//` clauses (spec, then builder).**
   - Add a green sub-case, or extend `reader-js-constant`'s plant, so that the key's only binding is `const KEY = 'fixture.planted'; // the key`.
   - Add two AC5 break rows, each staged alone: drop `;?` from MODULE_CONSTANT, and drop the `//` alternative from its comment clause.
   - Each break prints its sub-case WRONG and `has no reader` with `(1, 1)`, then `(1, 0)` once reverted.
3. **Item 4, LOCAL_BINDING's literal prefix and trailing comment (spec, then builder).**
   - Add a green sub-case whose only read binds the key through a prefixed, commented local, for example `    key = r"fixture.planted"  # the key`.
   - Add two AC5 break rows, each staged alone: drop `(?:[fFrRbB]{1,2})?` from LOCAL_BINDING, and drop `(?:#.*)?`.
   - Each break is seen red alone and green once reverted.
4. **Item 5, AC7's wrapped absence greps (spec; gotcha by the builder).**
   - Restate both absence checks over whitespace-collapsed text, for example `tr -s ' \n' ' ' < help/policy.md | grep -c "one of three shapes"`, and the same for the README phrase.
   - Each prints 1 at `915b31f13` and 0 at `2c12297b8`. The unit-3 acceptance ledger already measured these values.
   - Add a `Symptom` bullet to `memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md`: a phrase-absence grep over a file whose phrase wraps across a line prints 0 at the base too. Its fix rule is that a phrase-absence grep runs over whitespace-collapsed joined lines. Cite this unit's AC7 as where it bit, then re-render the gotcha index.
5. **The docs.** The README's and `help/policy.md`'s text for the bound-name opening, MODULE_CONSTANT and LOCAL_BINDING match the regexes after the fix, and the README's fixture paragraph names any new sub-case.

### Acceptance
- `python tools/policy/check_policy.py --fixture reader-coverage` exits 0 with 0 WRONG. It prints each new sub-case `green`, and `constant-unread` `red`.
- Each new AC5 break row, and the item-2 regex restored alone, prints its named sub-case WRONG with `has no reader`. The eight existing breaks still red their sub-cases.
- `python tools/policy/check_policy.py` exits 0 on the tree with `arm_reader_coverage · 0 finding(s)`, and none of the four dBoundRoles keys prints `has no reader`.
- The five other reader fixtures each still exit 0, run alone.
- The rev-2 AC7 greps print the values item 4 names. `python tools/memory-tree/gotchas.py --check` exits 0.

### Gates
The `policy check` leg, `policy fixtures` (the reader fixtures run alone), and the full bar (`bash tools/run-gates/run-gates.sh`).

### Non-goals
- Item 1 of the same review, which is TOOL-aDeferredReader-1's revision-6.
- Any new reader shape, or following a name across files.
- Editing `tools/roles/roles_lib.py`, `tools/roles/spawn-guard.js` or any other reader's code.
- Editing `tools/policy/catalogue.toml`, `presets.toml`, `unsummarised-keys.txt` or `unscanned-readers.txt`.
- `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`.
- The `kit-root-threaded` bypass.

### Limitations
The AC5 breaks run from the main loop's scratch driver, one detached worktree per break. The bar runs only the `policy check` leg's real-tree reading, and `policy fixtures` is a held kit self-test.

### Reuse
The review record names each fix and its file:line. The unit-3 acceptance ledger's AC5 and AC7 bullets record the observed text. The existing `RC_CASES` plants (`reader-js-constant`, `reader-local`, `reader-local-joined`, `constant-unread`).

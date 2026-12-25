**Serves:** diff-review TOOL-dBridgedDrive-1
**Caused-by:** TOOL-dBridgedDrive-1

# dBridgedDrive — Tier-2 diff review, round 1

*2026-12-25. Subject: one unit, TOOL-dBridgedDrive-1. On Windows `os.path.relpath` raises ValueError when its two paths sit on different drives. The diff adds one block, `derive_rel_path`, which seven kits carry inline. It answers the relative path, or the absolute one where no relative path exists. A new repo leg, `rel_path.py --census`, reds a bare call. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `0561beeb0b4496b55b97662859e754a6f701c355...f8b48c97478b715baf87ce32fdf1c369ecdd03e6`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
One item is HIGH and three are MEDIUM.

**H1 should be fixed before this lands.** One tag command run through a junction on another drive leaves an incomplete index that every worktree then reads as complete.

The three MEDIUM items are contained:

- M1: the new census leg trusts two marker comments and never reads the block between them.
- M2: the census itself misreads an absolute answer, and gives a false red when run through a junction.
- M3: half of each new outside-the-root test has no check that can fail. The shipped code is right today.

No confirmed finding names a false `gov:one-root` reason, or a bare call in today's tree that the census misses.

## Review shape

Intensity full, raw 7, confirmed 6, refuted 1, merged 0, unverified 0 (0 uncertain), precision 0.86.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |

Adjudicated tally by item: 4 items, 0 BLOCKER, 1 HIGH, 3 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 6 findings, 0 BLOCKER, 1 HIGH, 4 MEDIUM, 1 LOW.
The tallies differ because M1 holds two findings (1, 6) and M2 holds two (2, 7).
Every finding keeps its binding grade.

Run integrity:

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- 0 contradictory verdicts and 0 orphaned duplicate refutations were demoted to unverified.
- 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates.
- Fixes on confirmed findings: 4 judged sound, 1 judged UNSOUND, 1 judged INSTANCE-ONLY (curing the cited instance and leaving its class standing), 0 with none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.

Intent: 1 spec document was supplied as `specs`.
Checklist: 58 items, acquired by the harness from `--for-diff 0561beeb0b4496b55b97662859e754a6f701c355..f8b48c97478b715baf87ce32fdf1c369ecdd03e6`, each assigned to exactly one of 5 lenses: security 12, correctness 12, seams 12, verification 11, intent 11.
By design: the caller's byDesign.
Dispositions: unclassed refuse, with 58 class slugs and 260 leg names from `tools/gate-legs.json` handed over.

Each citation below is pinned to the file's blob at `f8b48c97`.

## Items

### H1 — HIGH — a tag command run from another drive leaves an incomplete index that every worktree is then served (finding 3)

**This item should be fixed before landing.**

**Where:** `tools/playbook/tag_index.py@f9be9b6f:977`, in `derive_context`. The key that leaves the kit path out is built by `derive_conf_key`, `tools/playbook/tag_index.py@f9be9b6f:238`.

**What is wrong:** `derive_context` now returns an absolute kit path when the kit and the repository sit on two drives. Before the diff it raised. The kit path decides which kit files the extractors read, and an absolute one matches no path of the tree. The index's freshness key does not include it: the key covers the extractor versions and the conf's MEMORY_ROOT and CHARTER only. So a build made through a junction on another drive is stored as `tree_built` under the same key as a normal build. The diff made `--gc` refuse such a kit. The commands that build the index (`show`, `where`, `refs`, `check`, `--rebuild`) got no such protection.

**Consequence:** The index lives in the git common directory, and every worktree shares it. A later normal command on the same HEAD tree finds it built, parses nothing and serves the short rows. A skeptic reproduced it on an in-memory index:

| build | blobs parsed | `path_row` rows |
|---|---|---|
| absolute kit first | 23435 | 822736 |
| normal kit, same index | 0 | 822736 |
| normal kit, clean index | 23435 | 824217 |

A normal caller is 1481 rows short (PINNED 2026-12-25). A valid tag such as `practice.portable` then resolves to no row. This lasts until HEAD's tree or an extractor changes. It needs one command started through a junction on another drive, hence HIGH and not BLOCKER. A junction on the same drive, whose path starts with `..`, already had this flaw before the diff.

**Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):**

- Fold the kit path, root-relative or absolute, into the conf key that `derive_conf_key` returns. `ctx['conf']`, `ctx['digest']`, the `conf` column of `path_row` and the `tree_built` key then all carry it.
- Pass `kit_rel` to the same function in `read_live_versions` (`tools/playbook/tag_index.py@f9be9b6f:1249`), so `--gc` derives the same keys.
- Add no refusal to `build_index`, `build_overlay` or `load_view`. A refusal there breaks a real caller: `tools/runtime/selftest.py` builds a clone's index from a registry outside that clone.
- Add an arm that builds with an absolute kit, then with the relative kit on the same index, and asserts that a tag of `practices.toml` resolves.

The key change also reaches the callers that do not go through `gov_tag.py`: `memory-recall/query.py`, `memory-tree/record_find.py` and `instruction_units.py`.

**Left-shift gate:** that arm, as a case of `gov_tag.py --fixture`, seen red on the present code. Add to the bug class `content-key-omits-a-supplied-input` that a shared cache's key must name every input that decides what a build reads, a path that used to raise included.

### M1 — MEDIUM — the census clears any call between two marker comments, whatever the block holds (findings 1, 6)

**Where:** `tools/lib/rel_path.py@3ded0b91:115`, in `scan_bare_calls`.

**What is wrong:** The census clears a call because it sits between `# >>> derive_rel_path` and `# <<< derive_rel_path`. It never compares the text between them with the canonical block, or checks that the `try` is still there. Two probes came back clean, each counted as one call `in the block`:

- a copy of `tools/loop/loop_lib.py` whose block had lost its `try`/`except`;
- an arbitrary function with a bare `os.path.relpath` between the two comments.

The suite's own plant at `tools/lib/resolve-python.test.sh@efa0aecb:2911` asserts that such a bare call is clean.

**Consequence:** The new leg can pass on the defect it exists to red. If one kit's copy loses its `try`, every caller in that kit raises across drives again, and the leg prints `clean`. The only check of the copies' text is the parity table in `tools/lib/resolve-python.test.sh`. That suite is a held `subject: kit` leg, which no ordinary bar runs. The module's `WHAT IT DOES NOT CHECK` list does not name this limit. All eight copies are correct today, so the harm needs a later edit, hence MEDIUM.

**Fix (both proposals were judged SOUND by the skeptic):**

- In `scan_bare_calls`, clear a block's calls only where the region's text, with CR stripped, equals the canonical region read from `rel_path.py` itself (`__file__`).
- Report any other block's call as a hit, or as `block drifted from the canonical`. This covers the shell carrier too, whose copy is byte-identical now.
- In part 3e of the suite, change the plant that expects ` · 1 in the block` to hold the real block.
- Add a plant holding the block with its `try` removed. It must exit 1, and must be seen red on the present code.

**Left-shift gate:** the leg `portability (a relative path across drives)` itself, once it compares the text. It then reds a drifted copy on every bar.

### M2 — MEDIUM — the census misreads an absolute path of its own and gives a false red through a junction (findings 2, 7)

**Where:** `tools/lib/rel_path.py@3ded0b91:93`, in `scan_bare_calls`.

**What is wrong:** The tree census leaves out `resolve-python*`, the suite that plants the banned line. It derives that prefix, `own`, with `derive_rel_path` and never tests whether the answer is absolute or starts with `..`. The block's own docstring says a caller must test both. When the script is started through a junction, its directory keeps the junction's spelling, while git answers the physical path. `own` then matches no tracked path, and the exclusion drops out in silence. The sibling census in `tools/lib/region.py@f5e5c155:390` got this test in the same diff.

**Consequence:** The census exits 1 on a clean tree. It names two planted lines, `tools/lib/resolve-python.test.sh@efa0aecb:2786` and `:2901`, as bare calls, and tells the author to rewrite or mark them. A skeptic reproduced it through a real `D:` junction onto this `C:` worktree. The spec says a kit reached this way answers or refuses by name, and this does neither. No bare call is missed. No arm covers it, since part 3e runs the census over named files only.

**Grades:** finding 2 is MEDIUM and finding 7 is LOW, each its binding grade. Finding 7's skeptic noted that the bar changes to git's top level first, so the leg run by the bar should not meet this. It takes a direct run from a native shell or through an absolute junction path. The item takes the higher grade.

**Fix (both proposals were judged SOUND by the skeptic):**

- After deriving `own`, apply the test `region.py`'s `scan_census` uses: if `os.path.isabs(own) or own.split("/")[0] == ".."`, raise OSError naming the module's directory and the root. `main` already turns OSError into exit 2, `refused, nothing graded`.
- Add an arm beside the `region` row of part 2u that calls `rel_path.scan_bare_calls(str(root))` under the raising `relpath` and expects that OSError. It is red on the present code, which returns two hits.

**Left-shift gate:** that arm. Add to the bug class `path-identity-compared-by-its-spelling` that a junction gives one directory two spellings, so a prefix derived from `__file__` must be tested before it filters git's paths.

### M3 — MEDIUM — the `..` half of every new outside-the-root test has no check that can fail (finding 5)

**Where:** `tools/lib/resolve-python.test.sh@efa0aecb:2642`, in part 2u.

**What is wrong:** Each caller that refuses or skips an outside path tests two things: that the path is absolute, or that its first segment is `..`. Part 2u runs every caller under a `relpath` that always raises, so each one only ever sees an absolute path. A skeptic removed the `..` test from `annotations.py`, `convert_registry.py`, `edge_grammar.py`, `gov_tag.py` and `region.py` in memory. All five still gave the answers the suite wants. Under a `relpath` that answers `../x`, the same five broke. The test in `next.py` (`tools/runtime/next.py@f677f12d:163`) and the adopter's `.. | ../*` patterns (`tools/drift-audit/adopt-drift-audit.sh@9d59a30e:285`) are not reached either. No other test in the tree feeds these callers an outside path.

**Consequence:** The `..` half is where behaviour changed on one drive. Before the diff, `convert --home ../x` could write a home outside the tree, `--parse` could print green over an unmatched file, and `--gc` opened the index. A later edit can drop that half in any caller, and the suite stays green. The ledger's AC6 observation covers `convert` alone and ran once. The unmutated code refuses in every case, hence MEDIUM.

**Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**

- Run the whole outside-the-root row table of part 2u a second time, under a stub `relpath` that returns `os.path.join('..', 'x')`. Then command, convert, edge, next, region and gc (handed `../x/playbook`) each meet a `..` answer and owe the same refusal, with convert's stderr matched.
- Run the adopter's `KIT_REL` lines under a `sitecustomize` with the same stub, expecting exit 2.
- Keep `cat README.md` under the real `relpath`, expecting `['README.md']`, as the positive control.
- Observe each row red with its `..` test removed.

The finder's proposal, extra rows for convert, command, gc and the adopter only, cures the cited instance alone. It leaves the tests in `edge_grammar.py`, `region.py` and `next.py` unexercised.

**Left-shift gate:** those rows, in the leg `python resolver (behaviour + inline parity + idiom ban)`. That leg is held, so they run only when self-tests are asked for. This is an instance of the bug class `filter-term-no-fixture-reaches`: for each term of a test, name the input only that term catches, and find the arm that feeds it.

## Unverified findings

None.

## Refuted findings and twins

One finding was refuted: finding 4, on the suite's unchanged budget row. It describes no defect that a confirmed finding describes, so there is no twin. It is in no count of confirmed findings and no grade above.

review-shape kind=diff-review round=1 intensity=full at=synth raw=7 confirmed=6 refuted=1 merged=0 unverified=0 blocker=0 high=1 medium=4 low=1 agents=10 out-tokens=90005 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/lib/rel_path.py@3ded0b91:115 | medium | medium | confirmed | Re-ran the evidence. scan_bare_calls on a scratch copy of loop_lib.py with the block's try/except removed returned ([], block 1, guarded 0). A three-line arbitrary function with a bare relpath between the two marker comments returned the same. Lines 109-116 clear a call on marker position alone, and block is tested before guarded, so the missing try is never noticed. The only byte check of the copies is the PARITY_ROWS row in resolve-python.test.sh, a `subject: kit` leg that the spec says no ordinary or GATE_FULL bar runs. The docstring's WHAT IT DOES NOT CHECK list omits this limit, so the accepted-limits clause does not cover it. All current copies are intact, so it takes a later edit to a copy, and the effect is contained. Fix: comparing the region with the canonical region in __file__ reds both a drifted copy and an arbitrary wrapped call. The shell carrier's text is the same as the Python copies', so it still clears. The existing 3e plant that would break is named and replaced. An identical edit to the canonical and every copy would still pass, but that is not the drift claimed. | sound | - | gate:portability (a relative path across drives) |
| 2 | correctness | tools/lib/rel_path.py@3ded0b91:93 | medium | medium | confirmed | Reproduced for real, not only with a patched relpath. I made a D: junction onto this C: worktree and ran `rel_path.py --census` from its tools/lib. git rev-parse --show-toplevel answered the C: path, and the census exited 1 naming tools/lib/resolve-python.test.sh@efa0aecb:2786 and :2901. The same tree run directly gives no hits over 505 files; with relpath raising it reads 507 files and returns those two hits. Line 93 yields an absolute `own`, which no tracked path starts with, so the exclusion drops out. tools/lib/region.py@f5e5c155:390 has the outside-root guard for the same derivation and rel_path.py does not. The spec says a kit reached through such a junction answers or refuses by name, and this does neither: it gives a false red with a misleading remedy. No bare call is missed, so the effect is contained. Fix: raising OSError on an absolute or `..`-led answer reaches main's existing handler, exit 2 `refused, nothing graded`, as region.py does. Runs over named files never reach that branch, and main is the only caller of the tree scan. The proposed arm beside the `region` row would be red at the reviewed sha. | sound | - | class:path-identity-compared-by-its-spelling |
| 3 | seams | tools/playbook/tag_index.py@f9be9b6f:977 | high | high | confirmed | Reproduced at HEAD. `derive_versions_digest` hashes only the extractor versions and the conf key, and `derive_conf_key` only MEMORY_ROOT and CHARTER, so `ctx['kit']` is in neither key. I built two contexts, one under an `os.path.relpath` that raises, and ran `build_index` on an in-memory index with `ti.SCHEMA`. The digests were equal. Absolute kit first: parsed 23435, path_row 822736. The normal kit on the same index: parsed 0, path_row 822736. The normal kit on a clean index: parsed 23435, path_row 824217, with one more `practice.portable` row. So a normal caller is served 1481 rows short (PINNED 2026-12-25) until HEAD's tree or an extractor version changes. It is reachable: `gov_tag.KIT_DIR` is `os.path.abspath(__file__)`, which keeps a junction's spelling, and the root is git's physical top level. The spec's own probe records `gov_tag.py show` through such a junction ending in the mount error at the base. The diff turns that raise into a build of the shared index and gives only `run_gc` an outside-root refusal. The spec accepts that no kit file matches for that caller, but not that other callers are served the result. The same-drive `..` form is pre-existing; the two-drive form is new here. The path is narrow, hence high. On the fix: its refusal branch, extended to `build_index` and `build_overlay`, breaks a real caller. `tools/runtime/selftest.py@ee2cf226:1567-1570` builds a clone's index from a registry outside that clone. Refusing in `run_kit_verb` alone leaves `tools/memory-recall/query.py@bdc47226:501`, `tools/memory-tree/record_find.py@45e25822:299` and `tools/playbook/instruction_units.py@1f401b48:761`, which call `derive_context` with `KIT_DIR` and then `load_view`. The keying branch cures every writer. | unsound | - | class:content-key-omits-a-supplied-input |
| 4 | seams | tools/lib/resolve-python.test.sh@efa0aecb:2603 | low | - | refuted | The facts hold: the diff adds the arms and leaves the 154 s row unchanged. The claimed consequence does not. I timed the added work directly: twelve `rel_path.py --census` runs over a planted file took 0.54 s in all, and one process importing the seven kit modules took 0.49 s. That is one to two seconds against a row with 55 s of slack over its worst reading of 99 s, a margin the x1.5 factor exists to absorb. The file's header calls a budget a cost verdict and not a hang bound, and says a breach is to be read again on a quiet box. I found no rule in the budget file's header or the guides that requires a row to be re-priced for each added arm, and the spec already names the suite's whole run as owed. No check gives a wrong result and no timeout becomes materially likelier. | sound | budget-row-not-remeasured-after-added-arms | - |
| 5 | verification | tools/lib/resolve-python.test.sh@efa0aecb:2642 | medium | medium | confirmed | Re-ran the probe in memory. With the `..` test removed from annotations, convert_registry, edge_grammar, gov_tag and region, all five answer exactly as part 2u wants under its raising relpath ([], 1 with 'sits outside the repository', EdgeError, OSError, TagError). Under a relpath answering `../x` the same mutants break: command returns ['../x'], convert goes past the refusal to its grammar lookup, edge returns '../x' as a site, region reaches git ls-files, and gc opens the index. Unmutated code refuses in every one of those cases. git grep finds no other test that feeds these callers an outside path: gov_tag's own run_gc fixtures pass an in-tree kit path. The adopter's lines run only with a raising relpath and with the in-tree path, so `.. \| ../*` is never fed. The shipped code is right today and only a standing check is missing, so medium. The fix adds rows for convert, command, gc and the adopter only; the edge and region `..` tests, which the claim itself names, and the one in next.py's run_check_commands stay unexercised. | instance | rule-stated-with-no-check-that-fails | class:filter-term-no-fixture-reaches |
| 6 | verification | tools/lib/rel_path.py@3ded0b91:115 | medium | medium | confirmed | Reproduced: scan_bare_calls over a file whose marked block holds an unguarded `return os.path.relpath(p, r)` returns no hits and block: 1. In the code, a call between the marker lines is cleared by position alone and the block's text is never read. The plant at resolve-python.test.sh 'the block is not exempt' asserts exit 0 for a bare call between two markers. The docstring's WHAT IT DOES NOT CHECK list omits this limit; its opening only says the parity table reds a drifted copy, not that the table is held, so the accepted-limits clause does not cover it. The PARITY_ROWS row is the only text check, and its leg is subject `kit`, which run-gates.sh holds unless self-tests are asked for. The spec made the census its own leg because the held suite never runs at a landing. All eight copies are correct today, so the effect needs a later bad edit: medium. The fix is sound: comparing each cleared block with the canonical one reds a drifted carrier on every bar, every current copy is byte-identical at column zero, and the one plant it would break is changed by the fix itself. | sound | - | gate:portability (a relative path across drives) |
| 7 | verification | tools/lib/rel_path.py@3ded0b91:93 | low | low | confirmed | Reproduced. Calling scan_bare_calls on the repo root gives 0 hits. With rel_path.__file__ set to a junction path on D: or on C:, it gives 2 hits, tools/lib/resolve-python.test.sh@efa0aecb:2786 and :2901, both plants. Lines 93-94 use `own` as a prefix with no test for an absolute or `..`-led answer, against the block's own docstring. The sibling region.py scan_census makes that test (lines 389-391) and raises OSError. The state is reachable: a script of mine started by a native Windows process with its cwd in a junction kept the junction spelling in abspath(__file__), while git's top level answered the physical path. The file is new in this diff, and the spec's non-goal says such callers answer or refuse by name; this one gives a false red. The impact is overstated for the bar: run-gates.sh does `cd` to git's top level (lines 120-121) and Git Bash resolved the junction in my probe, so the leg run by the bar should not meet it. It takes a direct run from a native shell or by an absolute junction path. The result is a loud false red, never a false pass, in a gov-internal tool, hence low. I did not run the leg itself, since the role hook bars it. No suite line calls scan_bare_calls, so the missing arm is also true. The fix is sound: main already turns OSError into exit 2, the only caller is main, and the named-files branch does not compute `own`. | sound | - | class:path-identity-compared-by-its-spelling |

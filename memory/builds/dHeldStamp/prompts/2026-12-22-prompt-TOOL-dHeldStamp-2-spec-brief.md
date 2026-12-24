# Spec brief — TOOL-dHeldStamp-2: the held plant tells the base's carry from the fallback, and the README states the merge limit

**Serves:** research TOOL-dHeldStamp-2
**Caused-by:** TOOL-dHeldStamp-1

The unit's `order` verb is 2, after TOOL-dHeldStamp-1, which is CLOSED. The build's brief is `memory/builds/dHeldStamp/prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-brief.md`. The unit exists because the closing diff review's round 1, `memory/builds/dHeldStamp/reviews/2026-12-22-review-TOOL-dHeldStamp-1-closing-diff-round1.md`, confirmed one MEDIUM and two LOWs, and `doc.build-method#m8-closing-the-build` batches a closing review's MEDIUMs and LOWs into one promoted unit. Tier-2: it changes a shipped kit's test and user-facing text.

## The brief

### Goal
The `held` plant fails when `write_list` keeps the base row's sha but loses its count or its disposition. It also exercises the unparsable-base fallback. The kit README states the limit TOOL-dHeldStamp-1's spec records: a render while a merge is still in progress reads the fork point as its base.

### Items
- Finding 2, MEDIUM, in `tools/playbook/code_enrich.py#check_held`. Every base row the plant stages is count 1 and `seeded`, the same values the HEAD fallback writes. So a mutant `base[k][:2]` → `(1, (base[k][1][0], "seeded"))` passes all five arms. The plant must stage a base row whose count is not 1 and whose disposition is not `seeded`, and assert the carried row keeps all three values. Dispositions are `seeded`, `carried:<unit>`, `deferred:<ask>`, `keep:<ask>` or `widened:<record>`, as `tools/memory-tree/legacy_ledger.py` names them; the count is the row's second field.
- Finding 3, LOW: S2 of TOOL-dHeldStamp-1 claims AC4 observes four fallbacks, and the plant stages two. Add an arm that stages a base home that does not parse and asserts the new key takes HEAD's sha and `seeded` and nothing is refused. The rename-read failure may stay unstaged, stated under the spec's "What this does not check".
- Finding 1, LOW, in `tools/playbook/README.md`, the `code_enrich.py` paragraph. "a merge or `push-main.sh --prepare` re-dates no row nobody changed" holds only once the merge is committed. Narrow the sentence to a committed merge, and to `--prepare`, which commits its merge before it renders. State that a render during an uncommitted merge still stamps HEAD's sha on a row main added after the fork point.
- The left-shift of finding 2: a new bug class `fixture-value-equals-the-fallback-it-must-tell-apart` under `memory/gotchas/`, written through its kit's door (`gotchas.py` names it), with the codebase-map claim a new class owes in a dossier's frontmatter. The two LOWs' classes already exist: `a-merge-of-the-default-branch-read-as-additions` and `observed-by-claim-no-arm-discharges`.

### Acceptance
- With `write_list`'s carry mutated to keep only the base's sha, at least one arm of `code_enrich.py --fixture --plant held` fails; on the shipped `write_list` every arm passes.
- The new unparsable-base arm passes on the shipped code, and fails when `read_base_list` raises on that base instead of returning `{}`.
- `git grep` on the README paragraph shows the committed-merge wording and the in-progress-merge limit.
- The new gotchas class is listed by `python tools/memory-tree/gotchas.py --for-paths tools/playbook/code_enrich.py`.

### Non-goals
- No change to `tools/playbook/positional.py#write_list` or `#read_base_list` behaviour: the review found the shipped code correct.
- No edit to TOOL-dHeldStamp-1's spec, which is CLOSED.
- No change to `tools/memory-tree/ratchet.py`, `tools/memory-tree/legacy_ledger.py` or any merge attribute.
- No new closing-review round: M8 builds the promoted unit and goes to the close.

### Notes
- No slow suite runs and `GATE_SELFTESTS=1` is never set: the owner typed no opt-in. A unit runs no gate; it runs the plant it changes, directly.
- Run `python tools/check-spec-tokens.py --list`, `python tools/playbook/writing_practice.py check pinned-facts` and `python tools/playbook/positional.py check` on the spec before it returns, so no leg reds on its figures or citations.
- The plant's commit messages must not put `update` and "re-render" in one sentence: govkit selfcheck reads that as an `update` re-render claim (red-fix 1 of this build).

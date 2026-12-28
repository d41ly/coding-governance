**Serves:** diff-review TOOL-aFaithfulMirror-1
**Caused-by:** TOOL-aFaithfulMirror-1

# aFaithfulMirror — Tier-2 closing diff review, round 1

*2026-12-27. Subject: the cumulative diff landing on main, one unit. Roles: finders gov-reviewer, skeptic batches
gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `7a43f14791bff407b431e5b94272416488d4b413...c72b02d7b9707594e0a07e479a2bf25fd6522f59`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH. Two MEDIUM findings were confirmed. Both are missing checks: neither shows a wrong
result in the code as shipped. This was a light review and not a full one: the security and intent lenses did not run.

## Review shape

Intensity light, raw 2, confirmed 2, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally, the same both ways:

| counted by | BLOCKER | HIGH | MEDIUM | LOW |
|---|---|---|---|---|
| item | 0 | 0 | 2 | 0 |
| raw confirmed finding | 0 | 0 | 2 | 0 |

## Run integrity

- Lenses: 3/3 returned, 0 died. Skeptic batches: 2/2 returned, 0 died.
- Verdicts: 0 contradictory demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate
  refutations counted as merged confirmations, 0 spurious discarded, 0 duplicates.
- Fixes on confirmed findings: 1 judged sound, 0 judged unsound, 1 judged instance-only, 0 none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain by a skeptic, 0 with no usable verdict.
- Refuted findings: 0, so there is no twin to flag.
- The security and intent lenses were not run. Their classes were swept only through the checklist shares.
- Intent: neither `specs` nor `context` was supplied to the run.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Checklist: 36 items for this range, each assigned to exactly one lens: correctness 12, seams 12, verification 12.
- By design: none supplied.

## Findings

### M1 — MEDIUM — nothing fails when the parse-once rule is broken (id 1)

**Where:** `tools/memory-tree/import_walk.py@c72b02d7:89`

**What is wrong.** `derive_module_closure` hands `scan_static_names` the constant `"<module>"` in place of the module's
path. That constant is what makes one text parse once per process, however many worktrees hold it (spec S3). No standing
check reads the parse count, so none can fail when the constant goes. Step 4 of the new `neighbour-version` plant
checks only that the refusal names `tree_lib.py`, which holds with S3 reverted. Steps 1 to 3 compare versions, which S3
does not change. The skeptic reproduced it over three equal modules: `hits=2, misses=1` as shipped, `hits=0, misses=3`
with `mod` handed instead, and the module named in the `SyntaxError` both times. The only evidence for S3 is the one-off
timing of AC8 in the ledger.

**Consequence.** Putting the real path back looks like a harmless tidy-up of the `try`/`except`, and it would pass every
plant and suite. Every closure module would then be parsed again for each live worktree, on every collecting build. The
build's ledger measured `read_live_versions` at 109.6 s with S3 out, against 24.8 s with it. The effect is a slowdown and
never a wrong result, hence MEDIUM.

**Fix** (the finder's, judged SOUND by the skeptic). Add a count to step 1 of `neighbour-version`, where both worktrees
still hold equal bytes:

1. Call `import_walk.scan_static_names.cache_clear()` before the four pairings.
2. Afterwards require `cache_info().misses` to equal the number of distinct module texts in the closure.
3. Observe it red by passing `mod` instead of `"<module>"`.

The skeptic ran this count over copies of both kits: 53 misses for 53 distinct texts as shipped, and 106 with S3
reverted.

**Left-shift gate.** The new count is the gate. The plant already has its row in `SELFTEST_ROWS` of
`tools/playbook/tag_bundle.py`, so the leg `tags bundle selftest` would run it and no new leg is needed.

**Disposition:** `class:rule-stated-with-no-check-that-fails`. The docstring states that a text is parsed once per
process, and no check can fail on a breach.

### M2 — MEDIUM — the rule that a changed derivation moves `INDEX_SCHEMA` is unchecked, and the reason given is wrong (id 2)

**Where:** `tools/playbook/tag_index.py@c72b02d7:165`

**What is wrong.** This diff adds a rule at lines 162 to 166: a change to how a version, a conf key or a versions digest
is derived must move `INDEX_SCHEMA`. The comment says "No check holds this". `tools/playbook/README.md` and the docstring
of `derive_closure_version` repeat the rule. The spec, at line 142, gives the reason: "nothing can tell a change of
derivation from another edit". That is false. The derivations are functions of their inputs, so a known-answer test over
fixed inputs moves only when the rule moves. The skeptic showed it over three fixed modules: `derive_closure_version` gave
`e173a4801027`, and the reversed order gave `ffb97c4b4012`.

No existing check does this work. The schema arms in `tools/playbook/gov_tag.py`, at lines 1281, 1321, 1696 and 1765,
compare the stamp with `ti.INDEX_SCHEMA` itself. `neighbour-version` runs one rule in both of its worktrees.

**Consequence.** An edit to a derivation that forgets the bump lands green. Worktrees on the old and the new rule then
share `index-s5.db` and collect each other's live rows, which is the defect this unit repairs. Half of the rule lives in
the memory-tree kit, where an editor is least likely to see the constant. The lost rows are parsed again and no wrong row
is served, hence MEDIUM.

**Fix** (the skeptic's class-level fix). Pin the derivation from its outer entry point, `derive_extractor_versions`:

1. In a scratch directory, write these with fixed bytes: a kit directory holding a small stub `tag_index.py`, an extractor
   module and a registry, and a memory-tree directory that `resolve_kit_dir` finds from it, holding a stub `tree_lib.py`
   and one helper the extractor imports.
2. Compute three things: the full map from `derive_extractor_versions(read_namespaces(registry), registry.parent)`,
   `derive_conf_key` over fixed literals, and `derive_versions_digest` over that map and key.
3. Compare them with typed 12-hex values held beside the schema number they belong to. The failure message says to move
   `INDEX_SCHEMA` and re-pin.
4. Observe it red twice: with the sort in `derive_closure_version` reversed, and with `derive_extractor_versions` reading
   the running kit's memory-tree instead of the registry's.
5. Replace "No check holds this" in the comment with the name of the check, and correct the spec's sentence.

The finder's proposal cures the cited instance alone. It pins `derive_closure_version`, `derive_conf_key` and
`derive_versions_digest`, and leaves out `derive_extractor_versions`, which chooses the directories and the memory-tree
copy they are fed. S1 of this unit is a change of exactly that kind. Removing "No check holds this" on that proposal would
overstate the coverage.

**Left-shift gate.** The known-answer check is the gate. As a plant with a row in `SELFTEST_ROWS` it would run in the leg
`tags bundle selftest`.

**Disposition:** `class:rule-stated-with-no-check-that-fails`.

review-shape kind=diff-review round=1 intensity=light at=synth raw=2 confirmed=2 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=2 low=0 agents=6 out-tokens=30675 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | verification | tools/memory-tree/import_walk.py@46269bfb:89 | medium | medium | confirmed | Introduced by this diff: it adds the "<module>" constant at tools/memory-tree/import_walk.py@46269bfb:89 and the four-step neighbour-version plant that omits any parse count. Grep of the reviewed commit outside memory/ finds no cache_info at all, and no scan_static_names.cache_clear; the only other caller of scan_static_names is the tools/memory-tree/gen_build_index.py@ef6db074:6265 arm, which calls it directly and never reaches line 89. I re-ran the probe on a scratch copy: shipped code gave hits=2 misses=1 over three equal modules, with `mod` hits=0 misses=3, and both named q.py in the SyntaxError. So plant step 4 stays green with S3 reverted, and versions are identical, so steps 1-3 do too. Spec S3 cites AC4 and AC8 only; AC8 is a one-off timing, and the ledger does record 109.6 s against 24.8 s with S3 out. The consequence is contained: a future silent slowdown of collecting builds, never a wrong result, and a docstring warns of the constant. Fix probed over scratch copies of both kits with the four pairings: shipped code gives misses=53 for 53 distinct texts, the reverted form gives 106, so the proposed count is deterministic and goes red. Clearing the cache only costs a re-parse in the plant's process. | sound | - | class:rule-stated-with-no-check-that-fails |
| 2 | verification | tools/playbook/tag_index.py@5c0cea5a:165 | medium | medium | confirmed | The claim holds. This diff adds the rule at tools/playbook/tag_index.py@5c0cea5a:162-166 and states 'No check holds this'; at the base the constant (then 4) carried no such rule. Spec line 142 gives the reason 'nothing can tell a change of derivation from another edit'. That reason is false. I hashed three fixed scratch modules with derive_closure_version and got e173a4801027, equal to a separately computed name-ordered hash; reversing the order gives ffb97c4b4012. A known-answer check therefore does detect a rule change. No existing check does: tools/playbook/gov_tag.py@b9a6393d:1281, 1321, 1696 and 1765 compare the stamp with ti.INDEX_SCHEMA itself. The neighbour-version plant copies the running kits into both worktrees, so both sides use one rule. A grep found no expected version, conf key or digest typed anywhere in the playbook, memory-tree or memory-recall Python. read_live_versions (tools/playbook/tag_index.py@5c0cea5a:1291) derives all three values for each neighbour by the running rule, so an unbumped change would collect live neighbour rows. The effect is contained: rows are lost and parsed again, and each worktree is still served by its own derivation, so no wrong row is served. The fix works for the three functions it names, but it leaves derive_extractor_versions unpinned. That function chooses the directories and memory-tree copy handed to derive_closure_version and passes no key. A change there also changes how a version is derived, and this unit's own S1 is such a change. Pinning only the three inner functions, then deleting 'No check holds this', would overstate the coverage. | instance | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |

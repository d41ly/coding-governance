**Serves:** diff-review TOOL-aFaithfulMirror-1
**Caused-by:** TOOL-aFaithfulMirror-1

# aFaithfulMirror — Tier-2 closing diff review, round 2

*2026-12-27. Subject: the cumulative diff landing on main, one unit. Roles: finders gov-reviewer, skeptic batches
gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `c72b02d7b9707594e0a07e479a2bf25fd6522f59...7f02c2161aa47c6156cbfcbb1072fd559db53670`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH. One MEDIUM finding was confirmed. It is a gap in the new known-answer check: the code
as shipped gives no wrong result. This was a light review and not a full one: the security and intent lenses did not run.

## Review shape

Intensity light, raw 1, confirmed 1, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally, the same both ways:

| counted by | BLOCKER | HIGH | MEDIUM | LOW |
|---|---|---|---|---|
| item | 0 | 0 | 1 | 0 |
| raw confirmed finding | 0 | 0 | 1 | 0 |

## Run integrity

- Lenses: 3/3 returned, 0 died. Skeptic batches: 1/1 returned, 0 died.
- Verdicts: 0 contradictory demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate
  refutations counted as merged confirmations, 0 spurious discarded, 0 duplicates.
- Fixes on confirmed findings: 0 judged sound, 0 judged unsound, 1 judged instance-only, 0 none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain by a skeptic, 0 with no usable verdict.
- Refuted findings: 0, so there is no twin to flag.
- The security and intent lenses were not run. Their classes were swept only through the checklist shares.
- Intent: neither `specs` nor `context` was supplied to the run.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Checklist: 30 items for this range, each assigned to exactly one lens: correctness 10, seams 10, verification 10.
- By design: none supplied.

## Findings

### M1 — MEDIUM — the known-answer check stays green on most changes to the import walk (id 1)

**Where:** `tools/playbook/gov_tag.py@7f02c216:951`

**What is wrong.** Step 5 of the `neighbour-version` plant derives extractor versions over the fixed files of
`KNOWN_KITS` and compares them with `KNOWN_ANSWER`. It exists to go red when a derivation rule changes and
`INDEX_SCHEMA` does not. The fixture is too shallow for that. Each of its closures is one top-level `import x` deep, and
no module name is in both kit directories. Most rules of `scan_static_names` and `derive_module_closure`, in
`tools/memory-tree/import_walk.py`, therefore never affect the answer.

The finder and the skeptic each ran four variants of the walk in memory. All four gave the two pinned versions,
`8c251e32a645` and `496c5c9b3840`, and each moved 30 of 30 real extractor versions of `tools/playbook/namespaces.toml`:

| variant of the walk | step 5 | real extractor versions moved |
|---|---|---|
| direct imports only, nothing transitive | held | 30 of 30 |
| `from x import y` ignored | held | 30 of 30 |
| imports nested in a function or a `try` unread | held | 30 of 30 |
| the last directory wins a shared name, not the first | held | 30 of 30 |

The skeptic's control, a walk that follows no import at all, does turn the pin red.

The comment at `tools/playbook/tag_index.py@7f02c216:165` says the check "pins the three" derivations. It allows for "a
rule those inputs never reach", but its list of examples names none of these four.

**Consequence.** An edit to the walk can change every extractor version with `INDEX_SCHEMA` left at 5, and step 5 still
reports the known answer as held. Worktrees on the old and the new rule then share `index-s5.db` and collect each other's
live rows, which is the defect the check was added to prevent. The lost rows are parsed again and no wrong row is served,
and it takes a future edit to reach this, hence MEDIUM.

**Fix** (the skeptic's class-level fix). Extend `KNOWN_KITS` so every branch of `scan_static_names` and
`derive_module_closure` affects the answer:

1. Add a second-level module, reached only through another module.
2. Add one module reached only by `from known_x import y`.
3. Add one module reached only by a dotted `import known_y.sub`.
4. Add a relative `from .known_z import w` whose `known_z.py` exists and must stay out of the closure.
5. Add a separate module reached only through each walked field: `body` (a function), `handlers`, `orelse`, `finalbody`
   and `cases`.
6. Put one imported module name in both `playbook/` and `memory-tree/`, with different bytes.
7. Re-pin `KNOWN_ANSWER` with `INDEX_SCHEMA` unchanged. The skeptic judged that legitimate, since no rule changes.
8. Observe step 5 red under a mutation of each branch, staged one at a time in a scratch clone.
9. Name any branch left uncovered in the `tools/playbook/tag_index.py` comment's list of what the check does not see.

The finder's proposal cures the cited instance alone. It covers the four variants above, but it asks for an import inside
a function or a `try`/`except`, so `handlers`, `orelse`, `finalbody` and `cases` can stay unexercised. It also leaves the
dotted-name reduction and the skipping of relative imports neither covered nor named.

**Left-shift gate.** The deeper fixture is the gate, and no new leg is needed. `neighbour-version` already has its row in
`tools/playbook/tag_bundle.py@7f02c216:392`, which the leg `tags bundle selftest` runs.

**Disposition:** `class:filter-term-no-fixture-reaches`. The walk selects which modules count toward a version, and each
of these rules can be dropped with the check green because no fixture row depends on it.

review-shape kind=diff-review round=2 intensity=light at=synth raw=1 confirmed=1 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=0 agents=5 out-tokens=26193 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | verification | tools/playbook/gov_tag.py@59b96fa9:951 | medium | medium | confirmed | I re-ran the evidence in memory, writing no file: import_walk.py variants over the KNOWN_KITS bytes and over the real extractors of tools/playbook/namespaces.toml. The unmodified walk gives 8c251e32a645 and 496c5c9b3840, the pinned versions. Four variants (direct imports only, ImportFrom ignored, nested statements unread, last directory wins) all still give those two values, while each moves 30 of 30 real extractor versions. As a control, following no import at all does turn the pin red. The conf key and versions digest do not depend on the walk beyond those versions, so step 5 would report 'held' for all four. The cause is visible in tools/playbook/gov_tag.py@59b96fa9:951-957: each fixture closure is one top-level `import x` deep and no module name is in both directories. The comment at tools/playbook/tag_index.py@5c454e1d:165-168 has a general clause, 'a rule those inputs never reach', but its parenthesised list names none of these four. In scope: at the base there was no KNOWN_ANSWER and the comment said 'No check holds this', so this diff introduced both the check and its claim. Contained: it needs a future edit to the walk with INDEX_SCHEMA left alone, and the documented result is worktrees collecting each other's rows, not serving a wrong one. Fix: it covers the four mutations, and re-pinning at schema 5 is legitimate since no rule changes. It leaves others of the class standing. It asks for an import inside a function OR a try/except, so scan_static_names' other fields (handlers, orelse, finalbody, cases) can stay unexercised. The dotted-name reduction (`a.b` to `a`) and the skipping of relative imports are also neither covered nor named as blind spots. | instance | - | class:filter-term-no-fixture-reaches |

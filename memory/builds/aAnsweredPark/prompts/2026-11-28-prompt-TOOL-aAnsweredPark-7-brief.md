# Brief — aAnsweredPark: the lander's build fence reads a unit-id scope as its build

**Serves:** research TOOL-aAnsweredPark-7
**Caused-by:** TOOL-aAnsweredPark-1

## The prompt

> Fix the fence

## The brief

### Goal
`push-main.sh`'s `resolve_commit_build` reads a subject whose head is `<verb>(<FAMILY>-<slug>-<n>):` as a claim
by `<slug>`, so `--carry` and `--land --slug <slug>` accept a build's own unit-scoped commits.

### Items
1. The subject-head claim of `resolve_commit_build` in `tools/push-main.sh` reads a parenthesised scope that is a
   whole unit id, `[A-Z][A-Z]+-(<slug class>)-[0-9]+`, as the slug it names; a scope that is no unit id reads as
   today, the scope itself. The slug class is the one `load_slug_class` already sets.
2. The rest of the rule stands: the build folders a commit touches decide first, a head claim naming another
   build is foreign even when every folder is this build's, an id after the head is a citation, and a commit
   with no claim and no folder is `unknown`, which is foreign.
3. Arms in `tools/push-main.test.sh`, beside F7a to F7d and reusing `build_carry`: a carry whose subject is
   `feat(<unit id of this build>): …` touching only this build's folder lands; one whose scope is another
   build's unit id refuses, naming that build; one whose scope is no unit id keeps today's reading.

### Acceptance
The new arms are red on the lander as it stands on `origin/main` 9dcc07a99, where `feat(TOOL-tFix-1): …` reads
as build `TOOL-tFix-1`, and green after. `push-main.sh --carry --slug aAnsweredPark` names no aAnsweredPark
commit FOREIGN.

### Gates
`push-main self-test` and every leg the spec's files trip.

### Non-goals
The carry set itself, the folder rule, the F7 citation rule, the `record-kinds` red on `push-main-active` (an
attended landing's own marker; a follow-up), the primary tree's local `main`, every hook, `actions.free`,
`.governance/policy.toml`, `tools/memory-tree/routed_commits.py` and any dBoundRoles file.

### Limitations
A scope that only looks like a unit id, such as one whose middle is no slug, reads as today. The arm drives the
lander in a scratch repository, as the F7 arms do.

### Reuse
`resolve_commit_build`, `load_slug_class` and its `SLUG_CLASS`, the second expression of the claim's `sed`,
which already reads a bare `<unit id>:` head; `build_carry` and `run_wt` in `tools/push-main.test.sh`.

## Owner confirmation

Asked: may I fix the lander's build fence as a new aAnsweredPark unit, so `--land` stops refusing a build's own unit-scoped commits?
Answer: Fix the fence

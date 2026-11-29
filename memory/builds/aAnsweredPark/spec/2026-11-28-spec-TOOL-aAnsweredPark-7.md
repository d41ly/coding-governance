# TOOL-aAnsweredPark-7 — the lander's build fence reads a unit-id scope as the build it names

**Status:** CLOSED · rev-1 · 2026-11-28 · node a · Tier-1 · base 9dcc07a9 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-28-build-TOOL-aAnsweredPark-7-1-acceptance-ledger.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-1-acceptance-ledger.md) | journal | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-1.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-1.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-10.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-10.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-11.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-11.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-12.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-12.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-13.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-13.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-14.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-14.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-15.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-15.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-16.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-16.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-2.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-2.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-3.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-3.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-4.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-4.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-5.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-5.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-6.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-6.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-7.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-7.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-8.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-8.md) | widen | — |
| [2026-11-28-build-TOOL-aAnsweredPark-7-widen-9.md](../build/2026-11-28-build-TOOL-aAnsweredPark-7-widen-9.md) | widen | — |
| [2026-11-29-build-TOOL-aAnsweredPark-7-override-1.md](../build/2026-11-29-build-TOOL-aAnsweredPark-7-override-1.md) | override | — |
| [2026-11-28-prompt-TOOL-aAnsweredPark-7-brief.md](../prompts/2026-11-28-prompt-TOOL-aAnsweredPark-7-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

A commit whose subject head is `<verb>(<unit id>):` claims the build that unit id names. Then
`push-main.sh --carry` and `--land --slug <slug>` stop refusing a build's own unit-scoped commits as
FOREIGN.

## 2. Scope (IN)

- **S1** — The claim reader. `tools/push-main.sh#resolve_commit_build` gains one `sed` expression
  ahead of the scope expression. It reads a scope that is a whole unit id,
  `[A-Z][A-Z]+-(<slug class>)-[0-9]+`, as the slug it names. A scope that is no unit id reads as
  today, the scope itself. Observed by AC1, AC2, AC3 and AC4.
- **S2** — The arms. `tools/push-main.test.sh` gains F7e, F7f and F7g after F7d, each built by
  `build_carry` and driven by `run_wt --carry --slug tFix`. Observed by AC1, AC2 and AC3.
- **S3** — The rule's comment. The comment over `resolve_commit_build` names the `<verb>(<unit id>):`
  head beside the three heads it names today. Observed by AC5.
- **S4** — The cost. The `push-main self-test` row of `tools/run-gates/selftest-budgets.txt` is
  re-priced for the three arms and names this unit. Observed by AC6.

## 3. Non-goals (OUT)

- The carry set, `derive_carry_set`, and the folder rule: the build folders a commit touches still
  decide first.
- The F7 citation rule. An id after the head is still a citation, a head claim naming another build is
  still foreign when every folder is this build's, and a commit with no claim and no folder is still
  `unknown`.
- A scope that only looks like a unit id, such as `TOOL-x-1`, whose middle is no slug. It reads as
  today.
- The `record-kinds` red on `push-main-active`, an attended landing's own marker. It is a follow-up.
- The primary tree's local `main`, every hook, `actions.free`, `.governance/policy.toml`,
  `tools/memory-tree/routed_commits.py` and any dBoundRoles file.
- A `help/` page. No page states the claim rule: `grep -rn "head claim" help/` and
  `grep -rn "rode in" help/` print nothing at 9dcc07a9, so no page goes stale.
- The CLOSED spec of TOOL-dDerivedDocket-2, which first stated the head rule. It stays frozen.

## 4. Design

### What stands today

`tools/push-main.sh#resolve_commit_build` reads the claim with one `sed -nE` over the subject, in
three expressions each followed by `t`. The first,
`s/^[a-z][a-z-]*\(([A-Za-z0-9_.-]+)\):.*/\1/p`, takes any parenthesised scope whole
(`tools/push-main.sh@4e6124cf:1296`). The second reads a bare `<unit id>:` head as its slug through
`($SLUG_CLASS)` (`tools/push-main.sh@4e6124cf:1297`). The third reads `merge: <unit id>`.
`SLUG_CLASS` is set by `tools/push-main.sh#load_slug_class`, which the function calls first.

So `feat(TOOL-tFix-1): …` claims the build `TOOL-tFix-1`. That claim is never this build's slug, and
the folder branch answers it as foreign even when every folder the commit touches is this build's.

Probed read-only at c231319b on node a, PINNED 2026-11-28:
`bash tools/push-main.sh --carry --slug aAnsweredPark` exited 1 after 76 s, PINNED 2026-11-28. It named four of this
build's own commits FOREIGN, `28f150c8`, `3ca2cdb0`, `8277fed4` and `ace7f1ee`, each as build
`TOOL-aAnsweredPark-1` or `TOOL-aAnsweredPark-5`.

### The change

One expression goes in FIRST, before the scope expression, followed by its own `t`:

```bash
    -e "s/^[a-z][a-z-]*\\([A-Z][A-Z]+-($SLUG_CLASS)-[0-9]+\\):.*/\\1/p" -e 't' \
```

It must precede the scope expression. That expression matches every unit id too, and its `t` ends the
script, so an expression placed after it never runs. `\\(` reaches `sed` as `\(`, a literal
parenthesis in ERE, and `\\1` is the outer group even where `SLUG_CLASS` carries groups of its own,
because the outer group opens first. The family is `[A-Z][A-Z]+`, as in the second expression.

The rest of the function does not move. A scope the new expression refuses falls through to the scope
expression and reads as today.

The expression was probed from a scratch shell over both slug classes, the legacy
`[a-z][A-Za-z]{2,}` and the policy class `--print-slug-re` prints at c231319b. Both gave
`feat(TOOL-tFix-1):` as `tFix`, `feat(TOOL-zOther-2):` as `zOther`,
`spec(TOOL-aAnsweredPark-1):` as `aAnsweredPark`, `feat(TOOL-x-1):` as `TOOL-x-1`,
`fix(unattended):` as `unattended` and `TOOL-tFix-1:` as `tFix`.

### The comment

The second sentence of the block over `resolve_commit_build` reads, after the edit:

> A SUBJECT CLAIMS OWNERSHIP ONLY AT ITS HEAD: a `<verb>(<slug>):` prefix, a `<verb>(<unit id>):`
> prefix, which claims the build the id names, a unit id followed by a colon, or `merge: <unit id>`.

### The arms

Three arms go directly after F7d in `tools/push-main.test.sh`, in its shape
(`tools/push-main.test.sh@8a9f637b:699`). Each calls `build_carry <subject> <folder>`, then
`run_wt --carry --slug tFix`, and matches the carry line's `<sha8> · <build> ·` shape. `--carry` is
enough: `check_carry_set` is the one spelling both `--carry` and `--land` call.

| Arm | Subject | Folder | Owed after | At 9dcc07a9 |
|---|---|---|---|---|
| F7e | `feat(TOOL-tFix-1): unit-scoped work of this build` | `tFix` | rc 0, `· tFix ·`, no `FOREIGN` | rc 1, `· TOOL-tFix-1 ·` FOREIGN |
| F7f | `feat(TOOL-zOther-2): another build's unit scope` | `tFix` | rc 1, `· zOther ·` FOREIGN | rc 1, `· TOOL-zOther-2 ·` FOREIGN |
| F7g | `feat(TOOL-x-1): a scope that only looks like a unit id` | `tFix` | rc 1, `· TOOL-x-1 ·` FOREIGN | the same |

F7e and F7f are red at the base. F7g is their control: it is green at the base and after, and it
turns red when the new expression's middle is widened past the slug class, to `[A-Za-z]+` say, which
reads `x`. Without it, F7e and F7f pass on a rule that strips every `FAMILY-…-n` scope.

The fixture copies the lander alone, so its slug class may be the legacy one rather than the policy
class. Both admit `tFix` and `zOther` and refuse `x`. AC4 observes the shipped class on the real tree,
because an arm over the legacy class alone proves the rule for a simpler class.

### The cost

Each arm makes one fixture and calls the lander twice, `--prepare` inside `build_carry` and then
`--carry`. The row prices those at its own PINNED figures, 14.7 s a fixture and 65.0 s a lander call.
A `--carry` writes nothing and runs no gate, so 65.0 s is an upper bound. That is 434.1 s for the
three arms, a proxy of 2011.2 s and a budget of 3017 s, DERIVED, at x1.5, the arithmetic written into the row
beside the figures it adds, and this unit's id appended to the ids the row names.

### Files touched (estimate)

`tools/push-main.sh`
`tools/push-main.test.sh`
`tools/run-gates/selftest-budgets.txt`
`memory/builds/aAnsweredPark/build/2026-11-28-build-TOOL-aAnsweredPark-7-1-acceptance-ledger.md`
`memory/builds/aAnsweredPark/spec/2026-11-28-spec-TOOL-aAnsweredPark-7.md`
`memory/LIVE.md`
`memory/builds/aAnsweredPark/README.md`

The ledger is this unit's journal record, one line per criterion. This spec's header moves to its
terminal status with the build. The pre-commit hook renders `memory/LIVE.md`, the build README and
this spec's records block; none is hand-edited.

### Alternatives rejected

- A bash `[[ $claim =~ ^[A-Z][A-Z]+-($SLUG_CLASS)-[0-9]+$ ]]` after the `sed`: a second reader of one
  claim, beside the `sed` whose second expression already reads a unit id.
- Widening the scope expression to strip any `X-…-n`: it reads a scope that only looks like a unit id
  as a slug, which the brief keeps as today.
- Driving the arms with `--land`: each would run the fixture's landing for the same predicate that
  `--carry` prints.

## 5. Acceptance criteria

- **AC1** — When `push-main.sh --carry --slug tFix` runs in a scratch repository whose local main
  carries one commit, `feat(TOOL-tFix-1): unit-scoped work of this build`, touching only
  the fixture's `tFix` build folder, it exits 0 and prints that commit's carry line as
  `<sha8> · tFix ·` with no `FOREIGN`.
  Red when: the lander stands as at 9dcc07a9, which reads `TOOL-tFix-1` and refuses, or the new
  expression sits after the scope expression's `t`.
  fixture: the scratch repository arm F7e builds through `build_carry`, under a short `%TEMP%` path;
  the tree holds none today.
- **AC2** — When the same `--carry --slug tFix` runs over a carry whose subject is
  `feat(TOOL-zOther-2): another build's unit scope`, touching only that folder, it exits 1 and
  prints `<sha8> · zOther ·` and `FOREIGN`.
  Red when: the lander stands as at 9dcc07a9, which names `TOOL-zOther-2`, or the head claim's
  compare against `$SLUG` is dropped from the folder branch.
  fixture: arm F7f's, built the same way.
- **AC3** — When the same `--carry --slug tFix` runs over a carry whose subject is
  `feat(TOOL-x-1): a scope that only looks like a unit id`, touching only that folder, it exits 1 and
  prints `<sha8> · TOOL-x-1 ·` and `FOREIGN`.
  Red when: the new expression's middle is widened from `($SLUG_CLASS)` to `[A-Za-z]+`, which names
  `x`.
  fixture: arm F7g's, built the same way.
- **AC4** — When `bash tools/push-main.sh --carry --slug aAnsweredPark | grep aAnsweredPark | grep -c 'FOREIGN$'`
  runs in this worktree, it prints 0.
  Red when: the lander stands as at 9dcc07a9, where it printed 4.
  cost: about 76 s, PINNED 2026-11-28 on node a.
  permission: it reads the remote's tip with `ls-remote`, and writes nothing.
- **AC5** — When `grep -c '<verb>(<unit id>):' tools/push-main.sh` runs, it prints 1.
  Red when: the comment over `resolve_commit_build` still names three heads only.
- **AC6** — When `grep -c 'TOOL-aAnsweredPark-7' tools/run-gates/selftest-budgets.txt` runs, it
  prints 1, on the `push-main self-test` row, whose seconds column reads 3017.
  Red when: the row is not re-priced for the three arms.
  figure: 3017 is DERIVED from the row's PINNED per-call figures by the arithmetic of §4 "The cost".

## 6. Gates

`push-main self-test` · `recall floor` · `recall floor arms` · `every held leg is budgeted, every budget row resolves` · `memory hygiene` · `line length` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

New arm: tools/push-main.test.sh · covers AC1 AC2 · F7e and F7f, red on the lander at 9dcc07a9 restored over the fix, where the unit-id scope reads as a build named `TOOL-tFix-1` and `TOOL-zOther-2` · none
New arm: tools/push-main.test.sh · covers AC3 · F7g, red with the new expression's middle widened to `[A-Za-z]+` · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-28 · initial draft.

## 9. Reuse audit

`tools/codebase-map/reuse_lookup.py` with "which build a commit subject claims at its head" ranked
`build_commit` of `tools/unattended/lib-unattended.sh` and generic `build`, `claims` and commit
readers, none of which reads a subject's head claim for the lander. The seam is
`tools/push-main.sh#resolve_commit_build`, extended in place: one expression in its claim `sed`,
reusing `SLUG_CLASS` from `load_slug_class` and the shape of its second expression. The arms reuse
`build_carry` and `run_wt` of `tools/push-main.test.sh`. `tools/memory-recall/query.py` answered the
brief, the rule's first statement in the spec of TOOL-dDerivedDocket-2 and the closing review of
TOOL-dDerivedDocket-1 that asked for the F7 arms; none states the unit-id scope. The recall and the
code disagreed nowhere.

Recall terms used: push-main carry FOREIGN resolve_commit_build subject head claim unit id slug fence
land.

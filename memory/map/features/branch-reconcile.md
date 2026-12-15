# branch-reconcile — which branches and worktrees landed, and which still hold work

```toml
feature = "branch-reconcile"
title = "One read-only report giving every worktree, branch and stash entry a verdict with its evidence, so a cleanup removes only what landed"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-dSweptBranches-1", "TOOL-dSweptBranches-2", "TOOL-dSweptBranches-3",
             "TOOL-dSweptBranches-4", "TOOL-dSweptBranches-5"]

stage = ["step.test"]

[claims]
gate-legs = ["branch-reconcile selftest", "cleanup skill wiring"]
kits = ["branch-reconcile"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = ["cleanup"]
gotcha-classes = ["a-merge-of-the-default-branch-read-as-additions.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = ["tools/branch-reconcile/*", ".claude/skills/cleanup/SKILL.md"]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-branch-reconcile.md

## Reuse affordance

seam: `branch_reconcile.read_inventory` — reuse for any tool that must list a repository's worktrees,
refs and stash with each worktree's dirty state; extend via a new field on the worktree record, never
a second worktree parser.

seam: `branch_reconcile.derive_verdict` — reuse for any question of whether a ref's work landed;
extend via one predicate function in `PREDICATES`, at the rung its verdict belongs.

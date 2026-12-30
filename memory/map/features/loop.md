# loop — the loop's definition: the gov steps, and where each workflow sits in them

```toml
feature = "loop"
title = "The loop definition: the five gov steps as data, each roles workflow's build order, step and reach word, and the one reader every other kit takes them from"
status = "building"
streams = ["tooling"]
decisions = ["TOOL-dDeclaredLoop-1"]

stage = ["step.test"]

[claims]
gate-legs = ["loop definition", "loop definition fixtures", "loop computed witness", "loop checklist tags", "loop transition tables", "loop item kind", "loop splice check", "loop parent routes", "loop transition record", "loop guard fixtures", "loop claims fixtures", "loop request fixtures", "loop probe fixtures", "loop placement fixtures", "loop claim fixtures", "loop position fixtures", "loop upstream fixtures", "loop review bounds fixtures", "loop composition fixtures", "loop adapt fixtures", "loop budget fixtures", "loop breakpoint fixtures", "loop scenario fixtures", "loop termination", "loop stage coverage", "loop command conformance", "loop factories fixtures", "deploy items", "deploy items selftest"]
kits = ["loop"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["write-path-from-an-unvalidated-input.md", "second-step-guarded-by-what-the-first-changed.md", "caller-exit-list-omits-an-exit-its-callee-returns.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = ["tools/loop/**", "help/loop.md"]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-loop.md

## Reuse affordance

seam: `loop_lib.read_steps` — reuse for any tool that needs the gov steps, their order, state or exit
item; extend via a new key on the `[[step]]` row graded in `check_loop`, never a second step list.

seam: `loop_lib.read_workflow_order` — reuse for anything that sorts or numbers work by workflow;
extend via a new key on the `[[workflow]]` row and a reader beside this one.

seam: `loop_lib.read_workflow_reach` — reuse for picking what a role's work order loads at its step.

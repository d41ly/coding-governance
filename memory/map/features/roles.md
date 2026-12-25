# roles — the role catalogue: agent definitions, the workflow table, and the checker that keeps them agreeing

```toml
feature = "roles"
title = "The role catalogue: one owner-editable agent definition per role with an empty house overlay beside it, the table of the workflows a governed session runs its LLM work through, the library every consumer reads them by, and the leg that holds the three and the governing doc to one another"
status = "building"
streams = ["tooling"]
decisions = ["TOOL-aOrientedCast-1", "TOOL-aOrientedCast-2", "TOOL-aOrientedCast-3", "KICK-aOrientedCast-2", "TOOL-aOrientedCast-8", "TOOL-aOrientedCast-10", "TOOL-aOrientedCast-11", "TOOL-aOrientedCast-16", "TOOL-aOrientedCast-17", "TOOL-aOrientedCast-20", "TOOL-aOrientedCast-27", "TOOL-dRenderedAnchor-1", "TOOL-dRenderedAnchor-2"]

stage = ["step.test"]

[claims]
gate-legs = ["answered-calls self-test", "roles adopter self-test", "roles catalogue", "roles render selftest", "roles render wiring", "spawn-guard self-test"]
kits = ["roles"]
git-hooks = []
harness-hooks = ["PreToolUse tools/roles/answered-calls.js", "PreToolUse tools/roles/spawn-guard.js", "SubagentStop tools/roles/return-check.sh"]
workflow-scripts = []
skill-engines = []
rendered-skills = ["build"]
gotcha-classes = ["consumer-armed-against-a-stub-of-its-producer.md", "front-matter-key-matched-over-the-whole-file.md", "own-commit-read-as-drift.md", "printed-command-fails-as-spelled.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/roles/**",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-roles.md

## Reuse affordance

seam: `roles_lib.render_role` — reuse for any route that hands a role to an agent or a prompt file;
extend via the house overlay, never a second composition.
seam: `roles_lib.load_workflows` + `workflows.toml` — reuse for any consumer that needs which roles
drive a workflow or which stage key spawns as which role; extend via a new key graded by the checker.
seam: `roles_lib.read_workflow_order` — reuse for a consumer inside this kit that needs a workflow's
build order; it reads the loop kit's `loop.toml` through that kit's reader, never a key of this table.
seam: `handoff.py render` / `harness-args` — reuse for any route that hands an agent its prompt or a
harness its roles; extend via a new `reads` source in the renderer, never a hand-written prompt.

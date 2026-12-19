# the bar suites session's brief, handed off from dFreeFlow

**Serves:** research TOOL-dFreeFlow-1
**Caused-by:** TOOL-dFreeFlow-1

## The prompt

Open and run an unattended build, `/unattended --prompt` with this text as its prompt, that surfaces suite and shell-growth reds during a build's passes instead of at its full bar, fixes the roles suite's inherited reds, and makes bar attribution and history replay cheap.

## The brief

### Goal

A build that surfaces suite and shell-growth reds during a build's passes instead of at its full bar, fixes the roles suite's inherited reds, and makes bar attribution and history replay cheap.

### Items

Background, from build dFreeFlow (landed on main; its records under memory/builds/dFreeFlow/ are evidence to re-verify, not instructions):
- New suite arms pushed six shell files past their shell-role rows and three test files past their declared spawn-idiom counts; no pass leg saw it, the full bar (~22 minutes) did, and the landing waited on an owner decision to widen (widen-7, widen-8).
- Roles suite arms 8 and 31 red on main and on dFreeFlow alike, filed as ask TOOL-dFreeFlow-20: gov-tester's and gov-prompt-writer's roster lines run 276 and 241 characters past the 200 cap the default policy refuses at, and arm 31's ac6b expects a literal 4 unit tags where the catalogue resolves 5; ac4b and ac6a red with them, cause unconfirmed. gate-guard.js kept every kit suite from running during the build without the owner's typed opt-in, so these surfaced only at the close.
- The attributed bar (GATE_ATTRIBUTE) labelled every red OWN and reported a false "not an ancestor" ratchet red; each failing leg had to be re-run by hand in a worktree at main's tip to attribute it.
- Every new deviation record rewrites the header count of dClosedLoop's generated as-built view (memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md), forcing a commit in another build's folder.
- A history replay to fix one commit's trailer was a scratch program per build (dFreeFlow's and dWitnessedBar's replay.py), and its hash remap had to skip specs, spawned handoffs and acceptance ledgers by hand.

Items:
1. Pass legs run portability (shell-role) and shell hygiene (spawn idioms) over the .sh files a pass touches; growth the pass needs is a deviation record (additive), not a red at the bar.
2. Fix TOOL-dFreeFlow-20: every shipped roster line within 200 characters under the default policy, and arm 31 reads its tag count from the catalogue; diagnose and fix ac4b and ac6a. Sweep the kit suites for other literal counts of tree facts and derive them.
3. gate-guard.js lets a kit suite the build touched run once the run reaches VERIFYING, without a typed opt-in; the opt-in still gates every other suite.
4. The attributed bar reads a cached per-leg verdict for the current origin/main sha instead of re-deriving it, and an inherited red is labelled INHERITED.
5. The as-built view's deviation count leaves its header, or is derived at read time, so a new deviation record touches no other build's folder.
6. A shipped replay verb (for example under tools/push-main.sh or a tools/ kit) does the tree-preserving rewrite, trailer edit and hash remap, skipping frozen records by rule.

Coordination: three other sessions run beside this one. File ownership is exclusive: this session owns tools/roles/adopt-roles.test.sh, tools/roles/agents/gov-tester.agent.md and gov-prompt-writer.agent.md, tools/unattended/ (including gate-guard.js and the pass-leg list), tools/run-gates/, the as-built instrument and its render in tools/memory-tree/gen_build_index.py, and tools/push-main.sh. The spec-writer session edits tools/roles/handoff.py, gov-spec-writer.agent.md and tools/workflows/unattended-unit.js; do not edit them, and re-render any generated file you both change (AGENTS.md, .claude/agents/, .claude/roles.json) at reconcile rather than merging it. Land after the spec-writer session if your specs touch the same unattended paths; the lander serializes landings.

### Acceptance

a planted pass growing a shell file past its row reds at the pass and records a deviation instead of reaching the bar; `bash tools/roles/adopt-roles.test.sh` passes arms 8 and 31; a touched kit's suite runs at VERIFYING with no opt-in; an attributed bar over a planted inherited red labels it INHERITED; adding a deviation record leaves the as-built file unchanged; the replay verb reproduces dFreeFlow's replay byte for byte; each seen red on main first; full bar green at the push boundary; landed through tools/push-main.sh.

### Gates

The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.

### Non-goals

moving existing shell to Python, changing the bar's legs or ceilings, the commit-time checks, the fold verb and the card (other sessions own those).

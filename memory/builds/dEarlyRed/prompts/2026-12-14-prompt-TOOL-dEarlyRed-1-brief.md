# Brief — dEarlyRed: suite and shell-growth reds seen at the pass, the roles suite green, attribution and replay cheap

**Serves:** research TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7
**Caused-by:** TOOL-dEarlyRed-1

## The prompt

> Open and run an unattended build, `/unattended --prompt` with this text as its prompt, that surfaces suite and shell-growth reds during a build's passes instead of at its full bar, fixes the roles suite's inherited reds, and makes bar attribution and history replay cheap.

The prompt arrived as the `--prompt` value of `/unattended`, relayed by the dFreeFlow session that handed this build off; it is the `## The prompt` section of that session's brief, `memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-session-bar-suites.md` on branch `branch/silly-heisenberg-a9d159`.

## Placement

request: dd5773bc2c90
placed-utc: 2026-12-14T13:59:55Z
disposition: new
build: dEarlyRed
playbook: none
reason: dEarlyRed is an untracked OPEN draft no claim names; the words are held as requests/dd5773bc2c90.md (the brief's ## The prompt keys 7851bf10536f, its relay line included); dFreeFlow landed and handed TOOL-dFreeFlow-20 on
evidence: .git/requests/dd5773bc2c90.md:1-1; memory/builds/dEarlyRed/README.md:1-9; memory/builds/dEarlyRed/prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-2-orienter.md:1-1; memory/builds/dEarlyRed/prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md:8-34
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
A build that surfaces suite and shell-growth reds during a build's passes instead of at its full bar, fixes the roles suite's inherited reds, and makes bar attribution and history replay cheap.

### Items
1. Pass legs run the shell-role and spawn-idiom checks over the `.sh` files a pass touches; growth the pass needs is a deviation record, not a red at the bar [planned TOOL-dEarlyRed-1]
2. The roles suite's inherited reds: every shipped roster line within 200 characters under the default policy, arm 31 reads its tag count from the catalogue, ac4b and ac6a diagnosed and fixed [planned TOOL-dEarlyRed-2]
3. Kit suites swept for other literal counts of tree facts, each derived [planned TOOL-dEarlyRed-3]
4. gate-guard.js lets a kit suite the build touched run once the run reaches VERIFYING, without a typed opt-in; the opt-in still gates every other suite [planned TOOL-dEarlyRed-4]
5. The attributed bar reads a cached per-leg verdict for the current origin/main sha instead of re-deriving it, and labels an inherited red INHERITED [planned TOOL-dEarlyRed-5]
6. The as-built view's deviation count leaves its header, or is derived at read time, so a new deviation record touches no other build's folder [planned TOOL-dEarlyRed-6]
7. A shipped replay verb does the tree-preserving rewrite, trailer edit and hash remap, skipping frozen records by rule [planned TOOL-dEarlyRed-7]

### Acceptance
- A planted pass growing a shell file past its row reds at the pass and records a deviation instead of reaching the bar.
- `bash tools/roles/adopt-roles.test.sh` passes arms 8 and 31, and every roster line is within 200 characters under the default policy.
- No kit suite the sweep reaches holds a literal count of a tree fact it can derive.
- A touched kit's suite runs at VERIFYING with no opt-in, and an untouched one is still refused.
- An attributed bar over a planted inherited red labels it INHERITED from the cached verdict.
- Adding a deviation record leaves the as-built file unchanged.
- The replay verb reproduces dFreeFlow's replay byte for byte.
- Each of the above is seen red on main first, then green; the full bar is green at the push boundary; the build lands through `tools/push-main.sh`.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.

### Non-goals
- Moving existing shell to Python.
- Changing the bar's legs or ceilings.
- The commit-time checks, the spec-writer fold verb, the card and the kickoff, which three sibling sessions own.
- Any file a sibling session owns exclusively; a need there is filed as an ask naming the file.

### Limitations
- Four sessions build beside each other with exclusive file ownership, and land one at a time through the lander; this build lands after the spec-writer session where its specs touch the same unattended paths.
- Generated files a sibling also changes (`AGENTS.md`, `.claude/agents/`, `.claude/roles.json`) are re-rendered at reconcile, never merged.
- A slow suite runs only on the owner's typed `slow suites:` opt-in; without it the run warns that it is owed.
- Every unit editing a shipped kit is Tier-2.

### Reuse
- The seams: `tools/run-gates/pass-legs.sh` and `pass_legs.py` (the pass-leg runner and its derived list), `tools/gate-lint/sh_hygiene.py` (`--shell-role`, `--spawn-idioms`), `tools/unattended/gate-guard.js` (the suite opt-in), `tools/run-gates/run-gates.sh` (`GATE_ATTRIBUTE`, `derive_attribution`, the inherited-green stamp), `tools/memory-tree/gen_build_index.py` (the as-built render), `tools/roles/adopt-roles.test.sh` and `check_roles.py`, `tools/push-main.sh`.
- Records: `TOOL-dFreeFlow-20`, `TOOL-dWitnessedBar-3`, `TOOL-aPrimedIndex-16`, `TOOL-dDerivedDocket-24`, `TOOL-dUnstuckLanding-6`, `TOOL-aNimbleMend-2`, `TOOL-aNimbleMend-5`.
- Recall terms used: `GATE_ATTRIBUTE attributed bar inherited red OWN origin main leg verdict cache comparator`.

## Drawn from the session

> 1. Pass legs run portability (shell-role) and shell hygiene (spawn idioms) over the .sh files a pass touches; growth the pass needs is a deviation record (additive), not a red at the bar.
> 2. Fix TOOL-dFreeFlow-20: every shipped roster line within 200 characters under the default policy, and arm 31 reads its tag count from the catalogue; diagnose and fix ac4b and ac6a. Sweep the kit suites for other literal counts of tree facts and derive them.
> 3. gate-guard.js lets a kit suite the build touched run once the run reaches VERIFYING, without a typed opt-in; the opt-in still gates every other suite.
> 4. The attributed bar reads a cached per-leg verdict for the current origin/main sha instead of re-deriving it, and an inherited red is labelled INHERITED.
> 5. The as-built view's deviation count leaves its header, or is derived at read time, so a new deviation record touches no other build's folder.
> 6. A shipped replay verb (for example under tools/push-main.sh or a tools/ kit) does the tree-preserving rewrite, trailer edit and hash remap, skipping frozen records by rule.
— agent, 2026-12-14, the dFreeFlow session's handoff brief for the bar-and-suites build, its `### Items`

> a planted pass growing a shell file past its row reds at the pass and records a deviation instead of reaching the bar; `bash tools/roles/adopt-roles.test.sh` passes arms 8 and 31; a touched kit's suite runs at VERIFYING with no opt-in; an attributed bar over a planted inherited red labels it INHERITED; adding a deviation record leaves the as-built file unchanged; the replay verb reproduces dFreeFlow's replay byte for byte; each seen red on main first; full bar green at the push boundary; landed through tools/push-main.sh.
— agent, 2026-12-14, the same brief, its `### Acceptance`

> moving existing shell to Python, changing the bar's legs or ceilings, the commit-time checks, the fold verb and the card (other sessions own those).
— agent, 2026-12-14, the same brief, its `### Non-goals`

## Owner confirmation

Asked: Request dd5773bc2c90 (the bar-and-suites prompt dFreeFlow handed off) is placed as a NEW build, dEarlyRed. Once released, the run merges and pushes to main without asking again. Release it?
Answer: Release it: new

Asked: dEarlyRed's brief has 7 units (DERIVED from the README roster): (1) pass legs run shell-role and spawn-idiom checks on the .sh files a pass touches, and growth it needs becomes a deviation record; (2) roles suite arms 8 and 31 fixed (roster lines within 200 characters, arm 31's tag count read from the catalogue, ac4b and ac6a fixed); (3) kit suites swept for literal counts of tree facts; (4) gate-guard runs a touched kit's suite at VERIFYING with no opt-in; (5) the attributed bar caches each leg's verdict per origin/main sha and labels inherited reds INHERITED; (6) the deviation count leaves the as-built header; (7) a shipped replay verb. Sibling-owned files are never edited, only filed as asks. Accept this brief?
Answer: Accept the brief

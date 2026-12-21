# Brief — dGradedGrowth: the twelve findings of dFreeFlow's owed follow-up review, fixed at their class

**Serves:** research TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5
**Caused-by:** TOOL-dGradedGrowth-1

The prompt arrived as the first message of this session, sent by the session that ran dFreeFlow's follow-up review, as the `--prompt` value of `/unattended`.

## The prompt

Background (from the session that started this one):
gov is the coding-governance repository: it ships governance kits to other projects (adopters) and runs them on itself. Its charter is `AGENTS.md`. Build dFreeFlow landed at `cbfe5ed8` without the follow-up review its policy required after a high finding. The owner had that review run on 2026-12-20; it confirmed 13 of 13 findings (12 items) with no blocker, all in code already on main. Asked whether to fix all 12 in a follow-up build, the owner answered "Yes, fix all". dQuickFold, dBlankedReceipt, dReboundCard and dEarlyRed have landed since, so some of the reviewed files have moved; main is at `4ee3c011`. dEarlyVerdict is the only other build still to land.

Task:
Run this as an unattended gov build, `/unattended --prompt` with this text as its prompt. It fixes all 12 findings of dFreeFlow's follow-up review: 1 high, 8 medium, 3 low.

**The source.** The report is commit `31e9098a4d` on the local branch `branch/silly-heisenberg-a9d159`: `memory/builds/dFreeFlow/reviews/2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md`. It is not on main. Read it whole with `git show`; each finding has its place, evidence, fix and left-shift gate. Cherry-pick that one commit into your branch so the report lands with its fixes, and re-render the generated indexes rather than merging them. dFreeFlow is landed and its specs are CLOSED, so the work goes in units of your own.

**What to fix.** The report is the detail; this is the list:
- H1: under `budgets.enforce = warn`, R5's growth rule in `tools/roles/check_roles.py` fails an adopter's roles-kit install or update, because a missing or kit-owned source reads as growth from 0. I confirmed this code is unchanged on main at `5470e28d52`.
- M1, M2: R17 blames gov's files for a policy key cited in an adopter's overlay, and misses a key cited after a wrapped code span. Give the checker and the render one shared citation test.
- M3: `read_positional` in `tools/playbook/gov_tag.py` crashes on a Unicode line break in a cited line.
- M4 to M7: suite arms that cannot fail or are missing (roles arms 54 and 55, `positional-handed`).
- M8: units 13, 14 and 15 closed with red-first observations owed and nothing tracking them.
- L1: the growth rule ignores any body line opening `budget:`.
- L2: `tools/playbook/positional.py` says a still-present reference is gone from the tree after an update.
- L3: the fork scanner in `tools/gate-lint/sh_hygiene.py` counts `$(` inside single quotes, and dFreeFlow's widen record 8 gives a wrong reason.

Where the report calls a proposed fix INSTANCE-ONLY (ids 6, 7 and 13), use the skeptic's class-level fix. Build each left-shift gate that fits inside these files, and file an ask for any you don't. Re-verify each finding against current main first, and drop one only with evidence that it no longer holds.

**Done when:**
- Every finding is fixed, or dropped with evidence, and the arms it adds were seen red on main first.
- An install-branch fixture and a kit-update fixture, each with an over-budget role, print `BUDGET WARN` and exit 0, while gov's own over-budget growth still fails.
- M8's named observations are made and recorded, or one ask lists each one still owed.
- The build has its own adversarial closing review, and the follow-up round that policy `review.follow-up = after-high` requires if that review confirms a high. That missed round is why this build exists.
- It is on `origin/main` through `tools/push-main.sh`, with the pre-push hook on.

**Files.** Work in `tools/roles/`, `tools/playbook/positional.py`, `gov_tag.py` and `tag_index.py`, `tools/gate-lint/sh_hygiene.py`, their tests, their help pages and READMEs, and the spawn-idiom registry. Another build, dEarlyVerdict (branch `branch/awesome-bouman-d3ec49`), is about to land. Leave its files alone: `.githooks/`, `tools/drift-audit/`, `tools/govkit/`, `tools/lexicon/`, `tools/memory-tree/`, `tools/workflows/`, `tools/gate-legs.json`, `tools/gate-lint/kit.toml` and `tools/playbook/edges.toml`. File an ask if you need one of them.

**Running bars on this machine.** One full bar at a time: dEarlyVerdict lands first, so message the session that started you before your first full bar and wait for its answer. Export `GATE_JOBS=1` for the close and the push, since leak shapes fails in parallel bars here. Before a bar, run `routed_commits.py`, brief-recorded, shell hygiene, portability, writing practice, hygiene check 21, `positional.py check` and both `chain-packet.py --check` runs directly. The close also wants a reuse scout's record for one of your units.

Never use `--no-verify` or bypass a hook. Held self-test suites need the owner's typed `slow suites:` line, except the suites the VERIFYING grant in `help/slow-suites.md` gives a run for the kits it touched.

## Placement

request: 2f9a9a24d1a5
placed-utc: 2026-12-20T14:15:37Z
disposition: new
build: dGradedGrowth
playbook: none
reason: The request opens its own unattended build with new units to fix 12 review findings. dFreeFlow is CLOSED and the request keeps its specs shut, so patch and amend do not fit. No live build holds this work.
evidence: .git/requests/2f9a9a24d1a5.md:5-7 — entry=feature, a new build with units of its own; .git/requests/2f9a9a24d1a5.md:21-28 — design-only=false, code fixes landed on origin/main; memory/builds/dGradedGrowth/prompts/2026-12-20-prompt-TOOL-
observations: 8
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
Fix all 12 findings of dFreeFlow's follow-up review of units 13 to 15, at the class the skeptics named, so that installing or updating the roles kit never fails an adopter's bar on a size warning, and every check the review found vacuous can fail.

### Items
1. H1: R5's growth rule grades growth only in a role source the repository owns and the base holds; a kit install, a kit update and every failed read keep the `BUDGET WARN` line with its reason [planned TOOL-dGradedGrowth-1]
2. M1: a policy key cited in an adopter's overlay unit is noted against that unit's tag, never as a defect in gov's vendored files [planned TOOL-dGradedGrowth-2]
3. M2: the checker and the render find citations through one shared test, so a key cited after a wrapped code span is found [planned TOOL-dGradedGrowth-2]
4. M3: the positional reader splits git's records on newline alone, so a Unicode line break in a cited line never crashes it [planned TOOL-dGradedGrowth-3]
5. M4: the arm that says a budget edit is not growth makes an edit the rule would otherwise catch, and a second covers the carriage-return removal [planned TOOL-dGradedGrowth-1]
6. M5: each `growth not graded` reason has an arm that asserts its text [planned TOOL-dGradedGrowth-1]
7. M6: R17's unknown-key and unarmed outcomes each have an arm [planned TOOL-dGradedGrowth-2]
8. M7: the refusal for a handoff with no roles kit installed has an arm, with a twin that needs no kit [planned TOOL-dGradedGrowth-3]
9. M8: the observations dFreeFlow's units 13, 14 and 15 owed are made and recorded, or one ask names each one still owed [planned TOOL-dGradedGrowth-5]
10. L1: the growth rule drops only the front matter's `budget:` key, so a body line opening `budget:` counts as growth [planned TOOL-dGradedGrowth-1]
11. L2: a listed row that became a handed copy is reported as that, never as gone from the tree [planned TOOL-dGradedGrowth-3]
12. L3: the fork scanner ignores a `$(` inside single quotes and still counts one inside double quotes, the registry shrinks to the new counts, and widen record 8's reason is corrected [planned TOOL-dGradedGrowth-4]
13. The review report's commit `31e9098a4d` is cherry-picked into this branch, with the generated indexes re-rendered [planned TOOL-dGradedGrowth-5]
14. Each left-shift gate the report names is built where it fits inside this build's files, and filed as an ask where it does not [planned TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5]

### Acceptance
- An install-branch fixture and a kit-update fixture, each with an over-budget role, print `BUDGET WARN` and exit 0; both exit 1 on main's code first.
- Gov's own over-budget role, grown since the base, still exits 1 with the `grew from` defect.
- An overlay unit citing an unhanded catalogue key prints a note naming the unit's tag and no defect; a gov role citing one after a wrapped code span prints one R17 defect.
- `gov_tag.py check` over a cited line holding U+2028 answers with the row, where main's code dies with `ValueError`.
- Every arm the units add or change is seen red on its staged break, recorded as a seen-red line, then green.
- The fork scanner's count for `tools/unattended/check-unattended.test.sh` reads 1 for `pure-fn-subst`, and no registry row is above its measure.
- One record holds each of dFreeFlow's owed observations with what it printed, or one open ask names each still owed.
- The closing diff review is run, with a follow-up round where it confirms a high, and the build is on `origin/main` through `tools/push-main.sh` with the pre-push hook on.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, green at the push boundary with `GATE_JOBS=1`, and at VERIFYING the suites `help/slow-suites.md` grants a run for the kits it touched.

### Non-goals
- A change to the budgets' figures, the `budgets.enforce` modes, or what R5 measures as a role's static block.
- A rewrite of any CLOSED dFreeFlow spec.
- Converting test-suite fork sites to the no-fork form.
- Any file dEarlyVerdict lands: `.githooks/`, `tools/drift-audit/`, `tools/govkit/`, `tools/lexicon/`, `tools/memory-tree/`, `tools/workflows/`, `tools/gate-legs.json`, `tools/gate-lint/kit.toml`, `tools/playbook/edges.toml`.

### Limitations
- The full bar waits for dEarlyVerdict's landing and for the answer of the session that started this one; one bar at a time on this machine.
- `tools/unattended/` suites are not granted to this run, since it touches no file of that kit; their arms are observed by a direct check or named in the ask.
- The roles kit ships to adopters, so a message names no path an adopter cannot edit as the fix.

### Reuse
- Seams: `tools/roles/check_roles.py` (`measure_source_bytes`, R5, R17), `tools/roles/handoff.py` (`render_policy_blocks`), `tools/roles/roles_lib.py` (`HANDED_POLICY_KEYS`, `render_role`), the install receipt reader, `tools/playbook/positional.py` (`read_git_grep`), `tools/playbook/tag_index.py` (`load_roles_lib`), `tools/gate-lint/sh_hygiene.py` (`build_blanked`, `scan_spawn_file`).
- Records: the review report of 2026-12-20 over TOOL-dFreeFlow-13, TOOL-dFreeFlow-14 and TOOL-dFreeFlow-15, with the three acceptance ledgers it cites; TOOL-dFreeFlow-18.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt

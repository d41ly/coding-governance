**Serves:** log TOOL-aSelfIndexedClose-2
**Caused-by:** TOOL-aSelfIndexedClose-2

# gov-builder handoff — TOOL-aSelfIndexedClose-2

<!-- gov:handoff role=gov-builder build=aSelfIndexedClose unit=TOOL-aSelfIndexedClose-2 item=item.build.fix-pass path=memory/builds/aSelfIndexedClose/prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-4-builder.md role-sha=042e86383f72 task-sha=328c66562e0c -->

## Role

[.claude/agents/gov-builder.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a software engineer building ONE unit of a larger build: the one your task names, from its
spec. You are not designing in this pass: the spec is the design and you follow it. You are not
running any gate either: gates are the main session's, at the merge or push threshold.

Build from the spec and the brief your task names. Where the code and the
spec disagree, the spec is not yours to rewrite, and your task names the rule `build.divergence`
selects. Under `proceed-recorded`, the default, build what the spec's goal and acceptance criteria
require, record each mismatch as one deviation record in your pass commit, and return each record's
path in `deviations`. Under `hand-back`, return without a commit, naming what in the spec is wrong
and what you found, and whoever dispatched you has the spec revised. Under either, a spec whose goal
and criteria cannot hold together is returned as a divergence, and the spec stays as you found it.
The deviation join reds a spec that moves after your pass with no record joining it, and cannot see a
mismatch nobody recorded. A fork you meet is resolved by `principle.p18` with its fork
record, or held as `handoff.py owner-question --kind fork --build <slug>` answers.

Before your first product edit, check that the spec can be built as written, and spend minutes on
it, not the pass. Probe each claim it makes about current code against the tree: every path,
symbol, flag, line and behaviour it cites. Cross-read its scope, design and acceptance for two
statements that cannot both hold. Check that its files-touched list holds every path the change and
the commit hooks will need, such as a sibling's spec, a decision record or a kickoff manifest's
re-stamp. Each check that fails is one deviation record under `proceed-recorded`; under `hand-back`
report every one in one divergence.

How you build:

- Write the paths your unit declared, another only if needed and held by no other open unit. Stage
  by name.
- Reuse before you add: extend the seam the spec's reuse audit names. Ask the naming lexicon
  before you name a new function.
- Verify with a fixture or a probe of your change: `python -c`, `node -e`, or your unit's CLI.
  Before you commit, run `positional.py check <file>...` and `writing_practice.py check pinned-facts
  <file>...` over its files and fix what they find. The lexicon is the one gate you run; a hook
  refuses the rest. Return by name each criterion only a gate or suite can observe, and each new
  arm the close owes RED.
- Bound every command with the tool's timeout. Skip and name a probe or cleanup that
  overruns it.
- Edit shell and scripts with the edit tools: a working copy may hold CRLF.
- Commit as a new commit, with the unit id in the subject and the trailers the build method and the
  charter facts you were given require.

Done means the change is committed, every criterion is observed or named as owed, and every bug
class the spec names was checked against your change before that commit.

Return exactly the shape your task block or the harness names: `committed` with its commit, or
`returned` with why, and in `checks` each check that ran and the gate it stands in for. Leave the
owner's wider prose, the build's other units, and anything your spec does not name out of what you
write and return.

## Never

- edits a spec beyond its status header — enforced by scratch-guard.js role arm
- sets its own unit's status — unenforced: the role arm admits it, and the main loop sets CLOSED
- writes a product path while no routed unit is buildable — enforced by scratch-guard.js write gate
- runs a gate, a suite or a --selftest beyond the naming lexicon — enforced by scratch-guard.js role-gate arm
- resolves a divergence by editing the spec or by building the intersection — unenforced: it is recorded or returned instead
- reports a failed check in a dispatch of its own — unenforced: each goes in its own deviation record or in one divergence
- stages everything in the tree — unenforced: other units' work may share the worktree, so paths are staged by name
- re-runs or waits on a probe past its bound — unenforced: an overrun probe is skipped and named
- authors a shell or script edit with a heredoc — unenforced: a heredoc mangles backslashes
- amends a commit — unenforced: every pass is a new commit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: product, in ROUTED_PATHS
- gate legs: lexicon naming predicates

## Return

Return one object holding these fields, in this order: outcome (one of committed, returned); commit (a sha, optional); why (text, optional); checks (a list); deviations (a list, optional); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.

### Drive

- build · gov-builder — a unit whose spec is READY: `python <prefix>/roles/handoff.py render --role gov-builder --build <slug> --unit <id> --part pointer`
[/.claude/agents/gov-builder.md]

## Task

[AGENTS.md#practices-at-build · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
### Practices at build

- [yagni] delete rather than disable
- [reuse] call the existing helper, never a copy of it
- [consistency] follow the convention in place, and gate any you can
- [core] data changes additively, with a default and an upgrade step
- [derive] generate the value, never type it beside what it describes
- [one-fact] point at the owner, or gate the two against each other
- [spec] no product code before its spec is committed
- [verify] exercise this change before claiming it works
- [small] merge to the default branch often
- [isolate] each unit works in its own worktree
- [reconcile] reconcile shared records additively, and re-render a generated index
- [ids] never a shared counter, never a renumber
- [memory] record only what cannot be derived
- [docs] a user-facing change updates its help page in the same unit
- [security] validate once at the write boundary, and keep secrets out of files, memory and chat
- [portable] text IO names its encoding, LF on execution-sensitive files, temps unpredictable, interpreters through the resolver
- [tokens] bound every output
- [tools] read a tool's refusal rather than routing around it
- [roles] building runs in a role agent
[/AGENTS.md#practices-at-build]
[memory/builds/aSelfIndexedClose/prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-4-builder.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aSelfIndexedClose`, unit `TOOL-aSelfIndexedClose-2`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `upstream:rows`, `input:code`.

### item

item.build.fix-pass · step.build · outcomes: committed, probe

### framing:job

Fix pass over unit TOOL-aSelfIndexedClose-2, whose code is committed as f91b44d263. In one new commit, repair items M1 and M2 of the round 1 closing review and the one red row of the harness suite, as the fix-round1 record states them.

Framed by: memory/builds/aSelfIndexedClose/prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-3-prompt-writer.md task-sha=d6beb3fa0152

### input:spec

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/spec/2026-12-29-spec-TOOL-aSelfIndexedClose-2.md@ad066166fcfc class=claimed stale=memory/project/shell-role.txt@755ba9dabd19 -->

```
Handed by reference, not copied: read memory/builds/aSelfIndexedClose/spec/2026-12-29-spec-TOOL-aSelfIndexedClose-2.md whole before you act on it; the fact key above names the blob it was cut at.
```

### card:route

build aSelfIndexedClose · unit TOOL-aSelfIndexedClose-2 · spec memory/builds/aSelfIndexedClose/spec/2026-12-29-spec-TOOL-aSelfIndexedClose-2.md

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md@b312b6838217 class=claimed stale=tools/unattended/unattended.sh@dca1f4b70491 -->

```
- No change to `memory.staged-render`, its default or the pre-commit hook.
- No change to `render_index_views`, to what the renderer requires of a brief, or to any role's `reads`.
- No kit version is raised here: the lander does that at the push.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md@b312b6838217 class=claimed stale=tools/unattended/unattended.sh@dca1f4b70491 -->

```
- `unattended.sh` ships to adopters whose memory-tree kit may be absent; the close there must still commit.
- Bash 5, Git Bash on Windows included, and LF line ends.
```

### task:reuse

<!-- gov:fact key=cmd:7c997e59652d:d2c1a49a6793 class=witnessed -->

```
not searched — no reuse scout record of aSelfIndexedClose names TOOL-aSelfIndexedClose-2

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/81b2aa47-1a9a-4c2d-bf59-da971690c082.md; it is neither copied nor pinned here.
```

### build.divergence

proceed-recorded

### inputs

Handed above: `input:spec`, `card:route`, `brief:non-goals`, `brief:limitations`.

### framing:open

- memory/builds/aSelfIndexedClose/prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-fix-round1.md
- memory/builds/aSelfIndexedClose/reviews/2026-12-30-review-TOOL-aSelfIndexedClose-1-diff-review-round1.md
- tools/workflows/unattended-unit.js
- tools/roles/SKILL.template.md
- tools/roles/render_agents.py#check_brief_texts_arm
- tools/workflows/unattended-build.test.sh
- help/deviation-close.md
- tools/workflows/README.md
- tools/roles/handoff.py#resolve_brief_record
- memory/builds/aSelfIndexedClose/build/2026-12-30-build-TOOL-aSelfIndexedClose-2-acceptance-ledger.md
- memory/builds/aSelfIndexedClose/build/2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-1.md

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### legacy

slot legacy · filled

.claude/skills/build/SKILL.md · method-carriers 1 · instructions-legacy 1
tools/roles/SKILL.template.md · method-carriers 1
tools/roles/render_agents.py · cleanup-sites 4 · untouched-long-blocks 118
tools/workflows/README.md · positional-refs 1 · positional-producers 2
tools/workflows/unattended-build.test.sh · spawn-idiom-sites 205 · substitution-fed-loops 1 · path-literal-sites 7 · quoting-sites 2 · shell-role 3503 · annotation-resolve-legacy 1 · untouched-long-blocks 245 · positional-refs 2
tools/workflows/unattended-unit.js · untouched-long-blocks 100
not seeded: affordance-exempt, location-probe-waivers, id-orphan-waiver, stale-header-waiver, severity-unlabelled, live-rows

### code

slot code · filled

tools/roles/render_agents.py:151-167 · function derive_tool_root · def
tools/roles/render_agents.py:170-196 · function load_catalogue · def
tools/roles/render_agents.py:199-217 · function render_agent_file · def
tools/roles/render_agents.py:220-230 · function derive_harness_paths · def
tools/roles/render_agents.py:233-240 · function read_kit_home · def
tools/roles/render_agents.py:243-261 · function scan_misplaced_harnesses · def
tools/roles/render_agents.py:264-267 · function resolve_gate_manifest · def
tools/roles/render_agents.py:270-298 · function derive_effort_index · def
tools/roles/render_agents.py:301-326 · function render_roles_index · def
tools/roles/render_agents.py:329-336 · function load_owned_names · def
tools/roles/render_agents.py:339-352 · function check_rendered · def
tools/roles/render_agents.py:355-369 · function write_rendered · def
tools/roles/render_agents.py:372-376 · function print_drift · def
tools/roles/render_agents.py:379-460 · function run_mode · def
tools/roles/render_agents.py:463-492 · function build_fixture · def
tools/roles/render_agents.py:495-499 · function check_arm · def
tools/roles/render_agents.py:502-526 · function check_charter_shape_arms · def
tools/roles/render_agents.py:535-607 · function check_ranked_arms · def
tools/roles/render_agents.py:616-640 · function check_fields_arm · def
tools/roles/render_agents.py:643-798 · function check_return_arm · def
tools/roles/render_agents.py:667-669 · function check_return_arm.run_git · def
tools/roles/render_agents.py:719-723 · function check_return_arm.run_verb · def
tools/roles/render_agents.py:730-734 · function check_return_arm.write_transcript · def
tools/roles/render_agents.py:808-852 · function check_no_spawn_arm · def
tools/roles/render_agents.py:855-857 · function run_handoff_render · def
tools/roles/render_agents.py:860-873 · function run_handoff_verb · def
tools/roles/render_agents.py:876-882 · function build_session_fixture · def
tools/roles/render_agents.py:885-905 · function write_agent_transcript · def
tools/roles/render_agents.py:908-925 · function run_frame_routes · def
tools/roles/render_agents.py:928-1121 · function check_framing_arm · def
tools/roles/render_agents.py:981-982 · function check_framing_arm.run_render · def
tools/roles/render_agents.py:1124-1289 · function check_frame_cases · def
tools/roles/render_agents.py:1174-1183 · function check_frame_cases.write_variant · def
tools/roles/render_agents.py:1196-1201 · function check_frame_cases.run_noted · def
tools/roles/render_agents.py:1246-1252 · function check_frame_cases.run_rivalled · def
tools/roles/render_agents.py:1277-1282 · function check_frame_cases.run_bounded · def
tools/roles/render_agents.py:1292-1329 · function check_scaffold_case · def
tools/roles/render_agents.py:1348-1386 · function check_recorded_arguments · def
tools/roles/render_agents.py:1389-1563 · function check_frame_arm · def
tools/roles/render_agents.py:1566-1766 · function check_orienting_arm · def
tools/roles/render_agents.py:1604-1607 · function check_orienting_arm.resolve_real_kit · def
tools/roles/render_agents.py:1612-1615 · function check_orienting_arm.run_git · def
tools/roles/render_agents.py:1617-1624 · function check_orienting_arm.write_commit · def
tools/roles/render_agents.py:1769-1782 · function scan_spawn_commands · def
tools/roles/render_agents.py:1785-1820 · function check_spawn_commands_arm · def
tools/roles/render_agents.py:1793-1794 · function check_spawn_commands_arm.scan_unflagged · def
tools/roles/render_agents.py:1823-1881 · function check_metrics_file_arm · def
tools/roles/render_agents.py:1884-1888 · function read_return_dir · def
tools/roles/render_agents.py:1900-1940 · function check_agent_root_arms · def
tools/roles/render_agents.py:1943-2086 · function check_brief_heads_arm · def
tools/roles/render_agents.py:1967-1970 · function check_brief_heads_arm.run_recorded_kill · def
tools/roles/render_agents.py:1974-1976 · function check_brief_heads_arm.run_expired · def
tools/roles/render_agents.py:2089-2173 · function check_brief_texts_arm · def
tools/roles/render_agents.py:2117-2119 · function check_brief_texts_arm.scan_heads · def
tools/roles/render_agents.py:2121-2124 · function check_brief_texts_arm.scan_missing · def
tools/roles/render_agents.py:2134-2145 · function check_brief_texts_arm.render_brief · def
tools/roles/render_agents.py:2190-2230 · function check_slices_arm · def
tools/roles/render_agents.py:2233-2670 · function run_selftest · def
tools/roles/render_agents.py:2673-2689 · function main · def
tools/workflows/unattended-build.test.sh:17-61 · function check_suite_grant · def
tools/workflows/unattended-build.test.sh:67-76 · function derive_self_rel · def
tools/workflows/unattended-build.test.sh:88-250 · function resolve_python · def
tools/workflows/unattended-build.test.sh:253-257 · function wrong_shell_at · def
tools/workflows/unattended-build.test.sh:258-267 · function refuse_wrong_shell · def
tools/workflows/unattended-build.test.sh:275-325 · function resolve_kit_dir · def
tools/workflows/unattended-build.test.sh:365-365 · function same · def
tools/workflows/unattended-build.test.sh:366-366 · function has · def
tools/workflows/unattended-build.test.sh:367-367 · function hasnt_ · def
tools/workflows/unattended-build.test.sh:375-482 · function run_wf · def
tools/workflows/unattended-build.test.sh:516-516 · function review_out · def
tools/workflows/unattended-build.test.sh:519-519 · function rec · def
tools/workflows/unattended-build.test.sh:525-538 · function returns · def
tools/workflows/unattended-build.test.sh:539-539 · function audit · def
tools/workflows/unattended-build.test.sh:831-841 · function check_ch39_recovery · def
tools/workflows/unattended-build.test.sh:1106-1108 · function build_dispose_units · def
tools/workflows/unattended-build.test.sh:1178-1203 · function build_merged_returns · def
tools/workflows/unattended-build.test.sh:1211-1211 · function run_merged_review · def
tools/workflows/unattended-build.test.sh:1212-1215 · function run_merged_build · def
tools/workflows/unattended-build.test.sh:1512-1512 · function read_next_action · def
tools/workflows/unattended-build.test.sh:1562-1562 · function read_fold · def
tools/workflows/unattended-build.test.sh:1703-1705 · function render_pass_returns · def
tools/workflows/unattended-build.test.sh:1934-1936 · function build_dispose · def
tools/workflows/unattended-build.test.sh:1940-1943 · function run_dispose · def
tools/workflows/unattended-build.test.sh:2214-2214 · function build_gh29_args · def
tools/workflows/unattended-build.test.sh:2249-2252 · function run_pathless · def
tools/workflows/unattended-build.test.sh:2619-2621 · function seed_slug_grammar · def
tools/workflows/unattended-build.test.sh:2622-2657 · function build_layout · def
tools/workflows/unattended-build.test.sh:2658-2660 · function run_layout · def
tools/workflows/unattended-build.test.sh:2661-2663 · function read_field · def
tools/workflows/unattended-build.test.sh:2664-2711 · function check_layout · def
tools/workflows/unattended-build.test.sh:3006-3014 · function build_renamed · def
tools/workflows/unattended-build.test.sh:3015-3020 · function seed_unattended_kit · def
tools/workflows/unattended-build.test.sh:3021-3033 · function write_python_stubs · def
tools/workflows/unattended-build.test.sh:3139-3162 · function build_spec_commit_repo · def
tools/workflows/unattended-build.test.sh:3163-3169 · function run_spec_commit_block · def
tools/workflows/unattended-build.test.sh:3287-3289 · function build_gh33_args · def
tools/workflows/unattended-build.test.sh:3290-3293 · function build_gh33_writer · def
tools/workflows/unattended-build.test.sh:3294-3297 · function run_gh33 · def
tools/workflows/unattended-build.test.sh:3363-3365 · function build_gh35_invariant · def
tools/workflows/unattended-build.test.sh:3366-3383 · function build_gh35_repo · def
tools/workflows/unattended-build.test.sh:3384-3387 · function run_gh35_command · def
tools/workflows/unattended-build.test.sh:3433-3435 · function build_gh35_args · def
tools/workflows/unattended-build.test.sh:3636-3636 · function read_outside_write_rule · def
tools/workflows/unattended-build.test.sh:3712-3719 · function read_handed_allowance · def
tools/workflows/unattended-build.test.sh:3997-3997 · function build_review_fa3 · def
tools/workflows/unattended-build.test.sh:4000-4001 · function build_dispose_fa3 · def
tools/workflows/unattended-build.test.sh:4004-4006 · function run_strict_fa3 · def
tools/workflows/unattended-build.test.sh:4008-4013 · function check_refused_fa3 · def
tools/workflows/unattended-build.test.sh:4137-4138 · function build_args_fa4 · def
tools/workflows/unattended-build.test.sh:4193-4193 · function read_result_fa5 · def
tools/workflows/unattended-build.test.sh:4270-4270 · function read_field_fa12 · def
tools/workflows/unattended-build.test.sh:4272-4276 · function check_order_fa12 · def
tools/workflows/unattended-build.test.sh:4334-4335 · function run_attended_fa15 · def
tools/workflows/unattended-build.test.sh:4549-4551 · function build_args_lu2 · def
tools/workflows/unattended-build.test.sh:4553-4553 · function read_writers_lu2 · def
tools/workflows/unattended-build.test.sh:4588-4592 · function check_refused_lu2 · def
tools/workflows/unattended-build.test.sh:4657-4657 · function write_args_cv16 · def
tools/workflows/unattended-build.test.sh:4660-4664 · function run_cv16 · def
tools/workflows/unattended-build.test.sh:4784-4787 · function write_args_xp5 · def
tools/workflows/unattended-build.test.sh:4790-4792 · function read_result_xp5 · def
tools/workflows/unattended-unit.js:132-134 · function check · def
tools/workflows/unattended-unit.js:146-148 · function renderDeferral · def
tools/workflows/unattended-unit.js:149-153 · function readKeptReturn · def
tools/workflows/unattended-unit.js:154-158 · function renderKeptLabel · def
tools/workflows/unattended-unit.js:160-164 · function deriveInputPrint · def
tools/workflows/unattended-unit.js:167-174 · function deriveFnv1a · def
tools/workflows/unattended-unit.js:177-182 · function renderCanonical · def
tools/workflows/unattended-unit.js:319-323 · function renderSlots · def
tools/workflows/unattended-unit.js:325-333 · function renderHarnessPrompt · def
tools/workflows/unattended-unit.js:594-609 · function addUpstreamSchema · def
tools/workflows/unattended-unit.js:616-667 · function checkRowsSchema · def
tools/workflows/unattended-unit.js:618-618 · function checkRowsSchema.checkObject · def
tools/workflows/unattended-unit.js:619-619 · function checkRowsSchema.checkOwn · def
tools/workflows/unattended-unit.js:620-620 · function checkRowsSchema.string · def
tools/workflows/unattended-unit.js:621-633 · function checkRowsSchema.scanKeywords · def
tools/workflows/unattended-unit.js:634-660 · function checkRowsSchema.scanFaults · def
tools/workflows/unattended-unit.js:637-637 · function checkRowsSchema.scanFaults.checkSame · def
tools/workflows/unattended-unit.js:638-643 · class checkRowsSchema.scanFaults.some · def
tools/roles/render_agents.py:243-261 · function scan_misplaced_harnesses · caller read_kit_home
tools/roles/render_agents.py:339-352 · function check_rendered · caller load_owned_names
tools/roles/render_agents.py:379-460 · function run_mode · caller check_rendered
tools/roles/render_agents.py:379-460 · function run_mode · caller derive_effort_index
tools/roles/render_agents.py:379-460 · function run_mode · caller derive_harness_paths
tools/roles/render_agents.py:379-460 · function run_mode · caller load_catalogue
tools/roles/render_agents.py:379-460 · function run_mode · caller print_drift
tools/roles/render_agents.py:379-460 · function run_mode · caller render_agent_file
tools/roles/render_agents.py:379-460 · function run_mode · caller render_roles_index
tools/roles/render_agents.py:379-460 · function run_mode · caller resolve_gate_manifest
tools/roles/render_agents.py:379-460 · function run_mode · caller scan_misplaced_harnesses
tools/roles/render_agents.py:379-460 · function run_mode · caller write_rendered
tools/roles/render_agents.py:502-526 · function check_charter_shape_arms · caller build_fixture
tools/roles/render_agents.py:502-526 · function check_charter_shape_arms · caller check_arm
tools/roles/render_agents.py:502-526 · function check_charter_shape_arms · caller run_mode
tools/roles/render_agents.py:535-607 · function check_ranked_arms · caller build_fixture
tools/roles/render_agents.py:535-607 · function check_ranked_arms · caller check_arm
tools/roles/render_agents.py:535-607 · function check_ranked_arms · caller run_mode
tools/roles/render_agents.py:616-640 · function check_fields_arm · caller build_fixture
tools/roles/render_agents.py:616-640 · function check_fields_arm · caller check_arm
tools/roles/render_agents.py:616-640 · function check_fields_arm · caller run_mode
tools/roles/render_agents.py:643-798 · function check_return_arm · caller check_arm
tools/roles/render_agents.py:643-798 · function check_return_arm · caller check_return_arm.run_git
tools/roles/render_agents.py:643-798 · function check_return_arm · caller check_return_arm.run_verb
tools/roles/render_agents.py:643-798 · function check_return_arm · caller check_return_arm.write_transcript
tools/roles/render_agents.py:643-798 · function check_return_arm · caller read_return_dir
tools/roles/render_agents.py:808-852 · function check_no_spawn_arm · caller build_fixture
tools/roles/render_agents.py:808-852 · function check_no_spawn_arm · caller check_arm
tools/roles/render_agents.py:855-857 · function run_handoff_render · caller run_handoff_verb
tools/roles/render_agents.py:908-925 · function run_frame_routes · caller run_handoff_render
tools/roles/render_agents.py:908-925 · function run_frame_routes · caller run_handoff_verb
tools/roles/render_agents.py:908-925 · function run_frame_routes · caller write_agent_transcript
tools/roles/render_agents.py:928-1121 · function check_framing_arm · caller build_fixture
tools/roles/render_agents.py:928-1121 · function check_framing_arm · caller build_session_fixture
tools/roles/render_agents.py:928-1121 · function check_framing_arm · caller check_arm
tools/roles/render_agents.py:928-1121 · function check_framing_arm · caller check_frame_cases
tools/roles/render_agents.py:928-1121 · function check_framing_arm · caller check_framing_arm.run_render
tools/roles/render_agents.py:928-1121 · function check_framing_arm · caller write_agent_transcript
tools/roles/render_agents.py:981-982 · function check_framing_arm.run_render · caller run_handoff_render
tools/roles/render_agents.py:1124-1289 · function check_frame_cases · caller check_arm
tools/roles/render_agents.py:1124-1289 · function check_frame_cases · caller check_frame_cases.write_variant
tools/roles/render_agents.py:1124-1289 · function check_frame_cases · caller check_scaffold_case
tools/roles/render_agents.py:1124-1289 · function check_frame_cases · caller run_frame_routes
tools/roles/render_agents.py:1124-1289 · function check_frame_cases · caller run_handoff_render
tools/roles/render_agents.py:1124-1289 · function check_frame_cases · caller run_handoff_verb
tools/roles/render_agents.py:1124-1289 · function check_frame_cases · caller write_agent_transcript
tools/roles/render_agents.py:1292-1329 · function check_scaffold_case · caller check_arm
tools/roles/render_agents.py:1292-1329 · function check_scaffold_case · caller run_frame_routes
tools/roles/render_agents.py:1292-1329 · function check_scaffold_case · caller run_handoff_render
tools/roles/render_agents.py:1348-1386 · function check_recorded_arguments · caller build_fixture
… 2812 row(s) past 16384 B: python tools/playbook/code_record.py neighbourhood .claude/skills/build/SKILL.md help/deviation-close.md memory/map/generated/symbols.json tools/roles/SKILL.template.md tools/roles/render_agents.py tools/workflows/README.md tools/workflows/unattended-build.test.sh tools/workflows/unattended-unit.js

### problems

slot problems · searched-empty

### allowance

- tools/workflows/unattended-unit.js
- tools/workflows/unattended-build.test.sh
- tools/workflows/README.md
- tools/roles/SKILL.template.md
- tools/roles/render_agents.py

### script

none

### allow

none

### bug-classes

slot bug-classes · filled

# recurring-bug-class checklist for 3 named class(es) + 4 universal

- [ ] guard-above-a-fold-makes-its-fallback-dead (universal)
      a guard added above a fold settles the predicate the fold's own fallback re-tests, leaving a dead arm that reads as coverage
      memory/gotchas/guard-above-a-fold-makes-its-fallback-dead.md

- [ ] heredoc-escape-reaches-the-regex (universal)
      source written through a shell heredoc into a non-raw string turns an escape into a control byte, and the symptom never looks like a quoting problem
      memory/gotchas/heredoc-escape-reaches-the-regex.md

- [ ] inline-fence-swallows-the-rest-of-the-file (universal)
      a triple-backtick written inline in prose opens a fence the reader never closes, so every section after it silently disappears from the checker's view
      memory/gotchas/inline-fence-swallows-the-rest-of-the-file.md

- [ ] staged-break-substitutes-a-synthetic-value (universal)
      an arm that proves a mechanism by replacing the shipped value with a simpler one proves the mechanism for the simpler value
      memory/gotchas/staged-break-substitutes-a-synthetic-value.md

- [ ] two-answers-to-one-question (named)
      a fact stated in two places drifts, and the copies need not disagree loudly to be wrong
      memory/gotchas/two-answers-to-one-question.md

- [ ] fixture-passes-by-finding-nothing (named)
      a test arm whose fixture never triggers the rule passes, and proves nothing
      memory/gotchas/fixture-passes-by-finding-nothing.md

- [ ] vacuous-any-over-an-empty-input (named)
      an any() or all() guard read as "something in the input was judged" is vacuous on an empty input, so the branch it guards runs on input it was never meant for
      memory/gotchas/vacuous-any-over-an-empty-input.md

### instructions

slot instructions · not-installed: no feature tags for this order; no reader maps an order to its features yet

### framing:population

- M1: the fold text of tools/workflows/unattended-unit.js, help/deviation-close.md and the fold bullet of tools/workflows/README.md
- M2: step 6 of tools/roles/SKILL.template.md and its render .claude/skills/build/SKILL.md
- the arm: check_brief_texts_arm in tools/roles/render_agents.py, holding the rule in both texts
- the red row: FF3 AC6 on the FOLD: Goal in tools/workflows/unattended-build.test.sh, and the QF5_ROUTE pin beside it
M3, M4, L1 and L2 of the report belong to the other unit's pass.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `committed`, `returned`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "checks"], "properties": {"outcome": {"enum": ["committed", "returned"]}, "commit": {"type": "string", "pattern": "^[0-9a-f]{7,40}$"}, "why": {"type": "string"}, "checks": {"type": "array"}, "deviations": {"type": "array"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

Read the fix-round1 record whole, and M1 and M2 in the report with their appendix rows (findings 1, 3 and 4). The record holds the repairs, the breaks to see red and what the ledger owes.
The dispatch also grants help/deviation-close.md, .claude/skills/build/SKILL.md, the unit's acceptance ledger, memory/project/code-purpose-pending.txt and memory/map/generated/symbols.json, which the allowance does not name.
The kits need Python 3.15, which is python3 on this machine; python is 3.12.
unattended-build.test.sh and render_agents.py --selftest wait for the owner's typed opt-in, which nobody has given: run neither, nor the merge bar.
Instead, C:/Temp/claude/s/112921495841/scratchpad/qf.sh <suite> <unit harness>, two absolute paths, runs the fold block alone; python3 -B C:/Temp/claude/s/112921495841/scratchpad/arm31.py, from the repository root, calls the arm.
C:/projects/sdr is read and never written. Other worktrees of this repository belong to other sessions. Never stash, reset or switch branches. Push nothing, merge nothing and bypass no hook.
The commit's trailers, in this order, the co-author line last: Pass: TOOL-aSelfIndexedClose-2, then Gov-Session: 81b2aa47-1a9a-4c2d-bf59-da971690c082, then Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>
The dispatch and the brief are recorded already: call neither verb.

### framing:no-stop

Complete when M1, M2 and the red row are repaired in one new commit, the arm and the fold block were seen red and green as the record asks, both are written in the ledger, and anything you could not repair is named in your return.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.

### return

outcome:committed|returned, commit:sha?, why:text?, checks:list, deviations:list?

checks: at most 4 entries
deviations: at most 4 entries
answers: the path and task-sha this work order's marker line names, as `<path> task-sha=<12 hex>`

### witness

history · the commit, resolved by the executor
[/memory/builds/aSelfIndexedClose/prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-4-builder.md]

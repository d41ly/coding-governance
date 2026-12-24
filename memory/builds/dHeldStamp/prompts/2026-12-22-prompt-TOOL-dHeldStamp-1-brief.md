# Brief — dHeldStamp: a re-render keeps the base's stamp on a row a merge dropped

**Serves:** research TOOL-dHeldStamp-1
**Caused-by:** TOOL-dHeldStamp-1

The prompt below arrived as the first message of this session, from the session that started it (request 35339bc66717), and is kept verbatim, but for the prepared merge 2ce32855 named on one line as its pin, which writing practice asks of a figure.

## The prompt

Background (from the session that started this one):
This repository, coding-governance, dogfoods its own governance kits. Builds run unattended. Each one lands on main through `tools/push-main.sh`, behind a full merge bar of about 40 minutes run one check at a time (`GATE_JOBS=1`). Three builds in a row (dGradedGrowth, dLeanLanding, dSettledFork) lost a full bar to the same thing: merging main or preparing the landing changed the dates on existing rows in shared registries under `memory/project/`, which the `ratchet (seed laundering)` leg treats as tampering. The owner prefers fixing the cause over repeated hand repairs. No slow self-test suites without the owner's typed `slow suites:` line, and never use --no-verify.

Task:
Find and fix why merging main into a build branch, or `bash tools/push-main.sh --prepare`, re-dates existing rows in shared registry files. The worst case is `memory/project/code-purpose-pending.txt`. The re-dated rows then fail the full bar's `ratchet (seed laundering)` leg, even though their functions didn't change.

Evidence from 2026-12-20/21, all on node d:
- dGradedGrowth's merge of its unit 12 re-dated five rows from 818cebdf to 5d6dbb08. They were set back in commit 23ceb727e0 on `refs/heads/branch/adoring-poincare-531d9e`, now on main.
- dLeanLanding's merge of main kept old row counts and dates in two shared registry files.
- dSettledFork's `--prepare` re-dated 19 rows (merge 2ce32855) in that list on branch `branch/sad-bardeen-c36b89`. Re-stamping the kickoff manifest was needed too.

Each build fixed this by hand, after a full bar of about 40 minutes went red.

Steps:
1. Start with `/session-kickoff` and open a build per the charter.
2. Find the writer: a merge driver in `.gitattributes`, a hook, a regeneration step in push-main `--prepare`, or the code-purpose renderer stamping the current sha.
3. Before changing it, grep open builds' specs and the backlog for an existing ask.

Done means:
- A merge or prepare that doesn't touch a function leaves that function's row date unchanged.
- A test reproduces the re-dating red on the old code and green on the fix.
- The fix lands through `push-main.sh` with the hook on and `GATE_JOBS=1`.

Out of scope: the seed-laundering check's own logic, and any other registry semantics.

## Placement

request: 35339bc66717
placed-utc: 2026-12-21T22:38:02Z
disposition: new
build: dHeldStamp
playbook: none
reason: A new feature build: fix the pending-list writer so a merge or prepare stops re-dating unchanged rows; no open build or backlog ask holds it, and the draft build dHeldStamp holds its brief.
evidence: memory/builds/dHeldStamp/prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-brief.md:7-32; memory/builds/dHeldStamp/README.md:1-7; tools/loop/scenarios.toml@b1d4f7a4:10-48; .git/requests/35339bc66717.md:1-24; TOOL-dHeldStamp-1
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
A merge of main into a build branch, or `push-main.sh --prepare`, that touches no function leaves that function's row in `memory/project/code-purpose-pending.txt` with its sha unchanged, so `ratchet (seed laundering)` stops redding on rows nobody changed.

### Items
1. `tools/playbook/positional.py#write_list` gives a key its working file lacks the count, sha and disposition the rows at `resolve_compare_base`'s sha hold for it, and stamps HEAD's sha and `seeded` only on a key that base lacks; a scratch-repository test reproduces the re-dating red on the old writer and green on the fix [planned TOOL-dHeldStamp-1]

### Acceptance
- A scratch repository where main adds a pending row, a branch merged over it under `merge=ours` keeps its own file, and the population is re-rendered through `write_list`: on the old writer the row carries HEAD's sha and `ratchet.py seed-laundering` prints `re-dated` for it; on the fix the row carries main's sha and the leg prints no `re-dated` line. Observed RED on the base and GREEN on the fix, recorded as a seen-red line.
- A key the base lacks is still stamped HEAD's sha and `seeded`, and a held row keeps its own count, sha and disposition.
- With no compare base (no remote-tracking ref), `write_list` stamps HEAD's sha as before and refuses nothing new.
- The push bar is green under `GATE_JOBS=1` and the build has landed through `tools/push-main.sh` with the hook on.

### Gates
The merge bar `GATE_JOBS=1 bash tools/run-gates/run-gates.sh` green at the push boundary, `ratchet (seed laundering)`, `playbook render selftest` and `policy fixtures` among its legs. No slow suite runs and `GATE_SELFTESTS=1` is never set, since the owner typed no opt-in: an arm in a slow suite is observed by a direct check, and the suite is named OWED.

### Non-goals
- No change to `tools/memory-tree/ratchet.py`'s seed-laundering logic.
- No change to the `merge=ours` attribute of the pending list, or to any other registry's merge driver or count semantics, including the `merge=rows` count rule that kept stale counts in dLeanLanding's merge.
- No repair of rows already re-dated on other branches.
- No change to `tools/playbook/adopt_instructions.py#write_list_counts` or `tools/memory-tree/gen_build_index.py#add_contract_row`, whose homes are `merge=rows` or append-only.

### Limitations
- The pre-push hook is never bypassed, and the landing goes through `tools/push-main.sh`.
- No slow self-test suite without the owner's typed `slow suites:` line.
- The ledger factory `legacy_ledger.py` is inlined byte-identically in three kits under a parity gate; the fix reads through its existing functions and does not edit the inlined block.

### Reuse
- The seams: `tools/playbook/positional.py#write_list`, the one writer the pending list's `[[generated]]` row reaches through `tools/playbook/code_enrich.py#run_population_write`; the base read `tools/memory-tree/legacy_ledger.py#compare_to_base` and `tools/memory-tree/ratchet.py#read_base_rows` already make, through `resolve_compare_base`, `_run_git`, `_parse_rows` and `_derive_rekeyed_rows`.
- Records: TOOL-dWitnessedBar-61 (a seed never re-dates its rows); the leg-tail records of dGradedGrowth, dLeanLanding and dSettledFork that name the re-dated rows; commits 23ceb727e0 and 51b0cfbfce, the hand repairs.
- Recall terms used: `merge=ours generated ledger code-purpose-pending stamp HEAD sha seeded write_list seed laundering re-dated`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt

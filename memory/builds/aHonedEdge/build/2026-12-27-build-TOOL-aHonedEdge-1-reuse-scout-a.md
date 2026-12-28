**Serves:** research TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-1
**Answers:** memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-1-4-reuse-scout.md task-sha=f54de0a13f16

# Reuse scout — the seams of the improve kit, its return

The return of the gov-reuse-scout spawned from `memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-1-4-reuse-scout.md`, extracted from its transcript by script. A claim about what
a gate would do was read from that gate's source and not run.

## Matches

JUDGE is memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py; REPLAY is memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py.

- JUDGE#measure_commit, #derive_verdict, #read_old_side, #measure_reach, #build_bench — unit 1's grading — port; leave derive_subjects' quota, measure_arm and the arms behind
- tools/lib/run_bounded.py#run_bounded and tools/lib/run_tree_kill.py#run_tree_kill — a bounded child — carry both blocks inline, byte-identical, with rows in the parity table of tools/lib/resolve-python.test.sh
- tools/lib/owned_scratch.py#remove_tree, #build_scratch_dir, #init_owned_tempdir — scratch directory and its removal — carry inline the same way
- tools/run-gates/leg_factory.py#read_manifest — read the leg manifest — reach through the inline resolve_kit_dir block
- tools/run-gates/held_halves.py#test_held — which legs are held — carry the inline hold_predicate block, as drift-audit does
- REPLAY#read_manifest and the ranking loop of #build_replay — file to commands, from legs and the file's own --check — port into prove.py, once
- REPLAY#read_passes and its PARAMS (code, not_code, launch, signal_net_lines) — unit 2's git readings and touches — port
- tools/codebase-map/map_lib.py#build_reference_index, #fan_in — definitions nobody refers to — call where the map kit resolves; otherwise report 'not read'
- tools/unattended/unattended.sh#verb_review — refuse the closing review while the unit is owed — one guard, only where subj = slug
- tools/unattended/unattended.sh#run_loop_verb, #resolve_position_engine — ask a sibling kit with no conf key — copy the pattern
- tools/memory-tree/gen_build_index.py#FRONT_MATTER_KEYS — admit improve: — one row, plus one in tools/memory-tree/record-kinds.toml
- tools/policy/policy.py#resolve, called as in tools/loop/claim.py#read_claim_policy — read the two policy keys — call
- tools/unattended/unattended.sh#verb_rescope — add the unit — call --rescope --act add, unchanged
- tools/roles/handoff.py (agents verb) — an improver's minutes and output tokens — read the ledger it writes

**Index:** fcf03b53

**Seam:** `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py`

## Evidence

This is the record's text; the role writes nothing, so the -reuse-scout-a.md file is not written. The seam field names unit 1's seam; the other units' seams are in the rows below.

## Rows

- TOOL-aHonedEdge-1 · judge read through its verbs, not its self-test; tools/lib, the run-gates readers and all audit-hook users searched · seam · JUDGE#measure_commit already does most of the job; the two gaps are in #measure_reach and in the banned step of #measure_commit
- TOOL-aHonedEdge-2 · replay's manifest reader and ranking read; map_lib reference index read · seam · REPLAY#read_passes and #build_replay for git readings and touches; unit 1's run_command for counts
- TOOL-aHonedEdge-3 · verb_review, check_authorization, run_loop_verb, claim.py and the legacy-homes check read · seam · unattended.sh#verb_review is the single gate point; the conf key in the brief is not free
- TOOL-aHonedEdge-4 · judge, replay and the agent ledger read; landed-build readers found · seam · no new code beyond measure.py --order and prove.py; the aKeenWhetstone trial design is the template

## Question 1: shipped code prove.py should call

- Bounded run: run_bounded returns (status, out, err), no timing. Copies already sit in census.py, roles_lib.py and regen.py.
- Counting processes and files: nothing shipped counts them. Use the judge's OBSERVER with run_command.
- Copying a tree: I found no shared git-copy helper in tools/lib. Use the judge's build_bench, remove_changes, scan_copy.
- Leg manifest: leg_factory.read_manifest returns (text, rows), or (None, None) when absent. Leg argv: tools/run-gates/measure_legs.py#derive_leg_argv resolves {prefix} and python.
- tools/run-gates/py_reads.py#render_trace_hook is the nearest shipped observer, but it records distinct reads and spawns, not counts, and tools/run-gates/kit.toml withholds the file from adopters, so a shipped kit cannot import it.
- Unbounded calls in the judge: run_git has no timeout, nor do the git init and taskkill calls. Unit 1 requires every subprocess bounded.
- Reach gap: measure_reach tests added lines only when a hunk has no old code line ('if after and not before'), and one reached line then passes the whole hunk. That is brief item 2.
- Unit 2's third count: the observer totals opens and keeps a set of files, so 'opened more than once' needs a per-path count added in unit 1.
- Interpreter: the judge needs sys.monitoring (3.12); the repository floor is 3.15.

## Question 2: what a new kit owes

The newest kit is tools/runtime, commit 4ec423bfce (2026-12-04). For a small sibling to imitate, use tools/branch-reconcile/kit.toml (77 lines).
- Descriptor: id, home, layer, scope, version_from, requires, a [[files]] engine row, selftest.py as project-owned, [adopt] and [check]. Runtime meets the last two with an adopt-runtime.sh that writes nothing.
- Layer: the value is a named layer; 'expansion' is not one. The closest kits (drift-audit, branch-reconcile, runlog) use layer.observability.
- Registry: an [[entry]] and an [[exempt_leg]] for the self-test in tools/govkit/registry.toml, not a [[gate_leg]], because selfcheck 7j3 reds a descriptor leg that runs a withheld file.
- Self-test leg: chunk selftests or subject kit makes it a HELD leg, off the automatic bar. The brief's 'normal leg' conflicts with the sibling convention, so the spec must pick one.
- Generated or budget rows: tools/gate-legs.json, tools/govkit/subject-pins.tsv, tools/run-gates/selftest-budgets.txt.
- Docs leg: no new leg. The existing docs leg reads tools/govkit/usage.toml; add one [[usage]] row per command shown (id = script:{prefix}/improve/prove.py, shape, entry, flags) and its usage anchor in help/improve.md.
- Also touched by runtime: help/README.md, the dossier memory/map/features/runtime.md and its generated map files, .lexicon.conf.
- Runbook: WIRE-INTO-PROJECT.md carries a 'govkit:entry <id>' section for both kits.
- tools/run-gates/owed_rows.py is described as naming the rows a pass owes when it adds a leg. I did not run it.

## Question 3: where the driver could ask

Function: verb_review, only where subj equals slug, after the check_review_ended refusal and before load_review_bounds. That is ahead of the budget draw and of park, so a refused round spends and records nothing.
Pattern: init_spec_token_check and run_spec_token_check: blank key skips, a named file missing refuses, no python refuses, otherwise run_bounded. Its cache, lock and two-half split are not needed. SPEC_TOKENS_CLI announces its skip when blank; unit 3 wants output unchanged byte for byte, so its blank case must be silent.
Conf schema, if a key is used: optional_keys in tools/unattended/kit.toml; the blank default at unattended.sh line 766; .unattended.conf.example; the key table in PROTOCOL.template.md and its rendered guide.
The conflict: tools/policy/policy.py#check_legacy_homes derives a row for every key in a root .*.conf and grades it against the shrink-only memory/project/legacy-homes.txt. A new key is refused with 'carry it as a key in [the catalogue] instead'. Two routes:
- No conf key (recommended): resolve the sibling kit through resolve_kit_dir, as run_loop_verb does for the loop kit; not resolving means not adopted, silently. Check this against the layer-dependency leg, which I did not run.
- Keep the key: widen the ledger with legacy_ledger.py seed --population legacy-homes --widen <record>, as TOOL-aTetheredBrood-7 did for four keys.

## Question 4: the dated README key

- Read at BASE: check_authorization runs git show "$base:$rel" and scans the front matter once with awk, one line per key. BASE comes from trusted_base, never the working tree. For spec-audit, a present but empty or non-date value is refused (fail 52), not treated as absent.
- Self opt-in: check 89 refuses spec-audit: on a second-anchor or local BASE, because the run could have written it. Prompt mode is admitted only when the owner's quoted prompt asks for the audit. Unit 3 must say whether improve: takes the same rule.
- Simplest reader: the owed command reads the README blob itself, so check_authorization needs no edit. The run-state base fact is a line the run writes, and the driver treats it as evidence rather than input, so have the driver pass its derived BASE.
- Checks that admit the key: FRONT_MATTER_KEYS ("improve": ("authored", "date", False)), since parse_front_matter refuses unknown keys, and the build-readme row of record-kinds.toml, which lists the same fields.

## Question 5: reading a patch.ratify-shaped row

- Row: [[key]] with name, allowed, default, owner in tools/policy/catalogue.toml.
- Read: claim.py holds RATIFY_KEY = "patch.ratify" and calls policy.resolve(key, root).value at the landed revision; policy.Refusal is caught and turned into exit 2.
- Reader coverage: check_policy.py finds readers by pattern, so pass the key as a string literal or a module constant, or it reads as having no reader.
- Do not copy its gap: patch.ratify has no summary or usage and sits in the shrink-only unsummarised-keys.txt. The new rows need both fields.
- Also carries it: the four presets in presets.toml and help/reference/policy.md.

## Basis

- I read the handed house index in full and did not re-run it. I read the four briefs and the code cited above.
- I ran no gate, suite or prove-like command. Statements about what a gate would do come from its source.
- gotchas.py --for-paths selected 33 classes for prove.py, unattended.sh and catalogue.toml. Most relevant: fixture-passes-by-finding-nothing, vacuous-any-over-an-empty-input, advisory-line-no-caller-relays.
- For unit 4's landed builds, check_policy.py#derive_landed_builds is a lead; I read only its docstring.
- The agent ledger shows output tokens only ('3.1k out'). If unit 4 means total tokens it needs another source; tools/runlog/extract.py#derive_spent_tokens is an unread lead.

## Establishes

- seam-unit-1 · seam · JUDGE#measure_commit and its helpers, ported, with run_bounded, run_tree_kill and owned_scratch carried inline
- seam-unit-2 · seam · REPLAY#read_passes and #build_replay for git readings and touches; unit 1's observer for counts; map_lib.py#fan_in for unused definitions
- seam-unit-3 · seam · tools/unattended/unattended.sh#verb_review, guarded where the subject is the slug, before load_review_bounds
- seam-unit-4 · seam · units 1 and 2's commands plus the handoff.py agents ledger; no new kit code
- finding-conf-key · finding · a new root .unattended.conf key is refused by policy.py#check_legacy_homes unless the ledger is widened by a record
- finding-observer · finding · no shipped code counts processes or opens; py_reads.py#render_trace_hook is closest and is withheld from adopters
- finding-judge-unbounded · finding · the judge's run_git, git init and taskkill calls have no timeout
- fork-ask-route · fork · resolve the improve kit through resolve_kit_dir with no conf key, or keep the conf key and widen legacy-homes
- fork-selftest-leg · fork · the self-test as a held selftests leg like its siblings, or a normal leg as the brief says
- fork-self-opt-in · fork · whether improve: is refused on a BASE the run could have written, as check 89 does for spec-audit:

## What the run decided on its three forks

- fork-ask-route — no conf key. The driver finds the kit through `resolve_kit_dir`, and says nothing where there is none.
- fork-selftest-leg — the sibling convention: a withheld suite and a held `selftests` leg, short all the same.
- fork-self-opt-in — `improve:` takes the rule of `spec-audit:`. A run that writes its own README may carry the key
  only where the prompt record quotes the owner asking for it.

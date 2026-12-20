# Reuse scout — TOOL-dEarlyVerdict-2, its return

**Serves:** research TOOL-dEarlyVerdict-2
**Caused-by:** TOOL-dEarlyVerdict-2
**Answers:** memory/builds/dEarlyVerdict/prompts/2026-12-19-prompt-TOOL-dEarlyVerdict-2-2-reuse-scout.md task-sha=077aab64abe1

The return of the gov-reuse-scout dispatched from
`memory/builds/dEarlyVerdict/prompts/2026-12-19-prompt-TOOL-dEarlyVerdict-2-2-reuse-scout.md`, run
direct/a1831e5db709e1c96. It ran at the close, after the unit was built, so it reports duplicates and
informed no design. Its line citations are pinned, its field labels are headings and its rows are
shortened. One citation is corrected by the main loop: the scout put the index-path lines of
`routed_commits.py` seven lines too early. The duplicates are filed as TOOL-dEarlyVerdict-11.

outcome: seam

The behaviour extends the house's seams; no earlier check refuses this edit at commit time. It also
repeats four small pieces, one of them a recorded, deliberate copy.

## Matches

- `tools/memory-tree/deviation_join.py#check_material` — decide whether an edit is material — EXTENDED, called unchanged; the push arm uses it too
- `tools/memory-tree/deviation_join.py#read_header_rev` and `read_header_token` — header revision and status — EXTENDED, called on the base and index texts
- `tools/memory-tree/deviation_join.py#read_join_state` and `read_cutoff_builds` — is the join armed, is this a cutoff build — EXTENDED, called
- `tools/memory-tree/deviation_join.py#read_records` and `derive_joins` — does a record depart from the header revision — EXTENDED; `read_records` gained a `reader` parameter, and `derive_record_address` was factored out
- `tools/memory-tree/routed_commits.py#run_git` and `read_blob_batch` — read the index the hook was handed — EXTENDED, called; the keyword came from TOOL-dEarlyVerdict-1
- `tools/memory-tree/routed_commits.py#read_head_change` — cover an amend — EXTENDED, called; added by TOOL-dEarlyVerdict-10
- `tools/memory-tree/design_lib.py#build_spec_file_re` and `read_design_view` — spec path predicate and chain-build set — EXTENDED, called
- `.githooks/pre-commit`, its `resolve_kit_gate`, `resolve_hook_python`, `with_hook_index`, `read_hook_staged` and `print_kit_miss` — gate lookup, launcher, index, staged names, announced skip — EXTENDED, called by the new block
- `tools/memory-tree/tree_lib.py#parse_spec_h1` — which unit a spec defines — DUPLICATE, deliberate. The verb rebuilds its regex with a looser slug class (tools/memory-tree/deviation_join.py@d2ccfd88:1245), because the slug grammar's policy reads took the verb past its bound (deviation 2). The looser match can disagree with the push on an odd slug. Seam to extend: an optional slug-class argument.
- `tools/memory-tree/routed_commits.py` — make the hook's index path absolute (tools/memory-tree/routed_commits.py@d2ccfd88:2278) — DUPLICATE. The verb repeats the same lines (tools/memory-tree/deviation_join.py@d2ccfd88:2598), so a second instance owes a shared helper.
- `.githooks/pre-commit`, its frozen-spec, cutoff-dates and lexicon-staged blocks — resolve the gate, resolve python, run, pass exit 2 with one line, refuse otherwise — REPEAT. This unit wrote the first and units 4 and 6 copied the shape; one function taking label, kit, file and argv is owed.
- `tools/memory-tree/tree_lib.py`, its `TERMINAL` — the frozen-status pair — DUPLICATE, minor; the verb spells the pair itself.
- `tools/memory-tree/deviation_join.py#read_population` — the same question at the push — SIMILAR, the overlap intended. It walks history and uses a first pass where the verb uses frozen status, so the two can differ where a frozen spec has no pass commit, which the docstring states.
- `tools/memory-tree/gen_build_index.py#read_staged_paths` and `tools/run-gates/precommit.py#read_staged` — list staged paths — SIMILAR; neither filters to modified paths.
- `tools/run-gates/precommit.py` — the house's derived commit-leg list — DOES NOT FIT as built: it runs outside the handed index and triggers on staged paths only.

**Index:** d2ccfd88

seam: tools/memory-tree/deviation_join.py

## Evidence

Rows, per the row contract:
- the `--staged` verb of tools/memory-tree/deviation_join.py · read the verb, the cutoff arm and every sibling `--staged` verb; searched the tool root, skills and the hooks for frozen-spec, rev-bump, index-reader, status-header and H1 readers · seam · it asks the push's question through the push's own predicates, and repeats the H1 regex, the index-path lines and the terminal pair
- its caller in .githooks/pre-commit · read the hook's leg section and its sibling blocks; searched the hooks for the exit-2 pass-through · seam · a thin adapter over the hook's own helpers, its scaffold now written three times in the file

Not done: the scout read code and history only, and ran no gate, suite or the verb itself. The house
index truncates several lists, so it also searched the `seam:` lines under the map root; none covers a
frozen-spec edit.

# TOOL-dLinkedLibrary-22 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-22
**Caused-by:** TOOL-dLinkedLibrary-22

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. Its probes
ran on 2026-12-05 from base `75d27e45d0098687cf48eb2e14cef43c568313c1`, each a run of the criterion's
own command at the worktree root, or a scratch probe that builds the new selftest arms' own fixtures
in a fixture repository under the run's temp directory and calls the changed code. Every line marked
OWED is the main loop's at the close, as are the legs of the spec's Gates section and the RED-first
observation of its two `New arm:` lines, which this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-22
- AC1 — `platform values unchecked` — the probe built the arms' scratch catalogue with `cause: weather`, `language: cobol` and `platform: Amiga OS` and `gotchas.py#cmd_check` returned 1 naming each record, key and value; with `cause: logic`, `language: python`, `platform: amiga` and a `none` from it returned 0 and printed `gotchas: platform values unchecked — policy.py get --allowed is not built` exactly once. OWED: the `gotchas selftest` leg and its new arm's RED-first observation.
- AC2 — `from: none — filed from an incident` — in the same fixture a `from` naming the stem `2026-01-01-review-ARCH-tFix-9-diff-round1`, which no tracked file carries, and one naming finding `H7` of a tracked review that holds only `M3`, each red by name at exit 1, while `#M3` of that review and the `none` form printed nothing. OWED: the same leg.
- AC3 — `GOTCHA_FIELDS is blank` — with the fixture conf's `GOTCHA_FIELDS=""` a class with no field exited 0 printing the blank announcement; with `GOTCHA_FIELDS="cause language platform from"` it exited 1 printing `c-bare.md lacks cause, language, platform, from`, and a typo in the key was refused by name. OWED: the same leg.
- AC4 — `grep -L '^cause:' memory/gotchas/*.md` — at the pass's tree `python tools/memory-tree/gotchas.py --check` exited 0, and the grep listed `INDEX.md` and the `kind: invariant` records alone; the backfill gave all 186 class records (DERIVED by `grep -l '^kind: class' memory/gotchas/*.md`) the keys of `tools/memory-tree/gotchas.py#CLASS_FIELDS`. Where a record carries no `## Cause` section its values were judged from its `## Where it bit` section, its description and its symptom; a `from` names a review stem and finding only where the record cites both, each checked against that review's text by the check itself, else `none — <why>` taken from what the record says of its source.
- AC5 — `record.gotcha` — the `gotcha` row was appended by hand in the registry's column order with form `header` and no `fields`, the `not-records` entry narrowed to `memory/gotchas/INDEX.md`, and `python tools/memory-tree/record_kinds.py --write` rendered the view, copied into `memory/HYGIENE.md`; `node:record-kind.gotcha` is a node the `DESIGN_NODES` deriver already derives, owner dLinkedLibrary. OWED: `record_kinds.py --check`, a gate leg the builder role may not run.
- AC6 — `0 with no decides target` — `python tools/memory-tree/row_grammar.py --decisions` exited 0 printing `decisions — 337 log row(s), 4975 trailer row(s), 0 with no decides target` (DERIVED at the pre-commit tree), and `git cat-file --batch-check` read every distinct log-row target as a commit. A merge's own diff is read against its first parent in topological order, so a row a conflict resolution wrote decides that merge: without it the same command counted five rows with no target (DERIVED before the change).
- AC7 — `Decided: a — why` — the probe committed `Decided: a — why` and `Decided: b — why` in a scratch repository, and `row_grammar.py#derive_decision_rows` returned the `trailer` rows keyed `<sha12>:1` and `<sha12>:2`, each deciding that commit; with `commit_trailers.read_commits` stubbed to empty every `Decided` list it returned none. OWED: the `row-grammar selftest` leg and its new arm's RED-first observation.
- AC8 — `decides=not a target` — the probe's scratch log gained `· decides=feature.roles` and `· decides=not a target` rows, and `--decisions` printed `decides=feature.roles,<sha12>` for the first and exited 1 naming the second with the edge grammar's reason; with the kit resolver made to find nothing it exited 2 naming the row. OWED: the same leg.
- AC9 — `GOTCHA_FIELDS` — `grep -n "GOTCHA_FIELDS\|decides=" tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md` names the switch in "The bug-class catalogue" and the segment in "Record bindings" of each, and the two files' diffs carry identical lines. OWED: the `kit/dogfood doc parity` leg.

No page under `help/` covers bug classes or the decision log, as the spec's checklist says, and neither
`gotchas.py` nor `row_grammar.py` is a `tools/govkit/usage.toml` member, so no usage row is owed.

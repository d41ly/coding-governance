# Brief — aScopedCheck: one fix pass after round 1 of the closing review

**Serves:** research TOOL-aScopedCheck-1
**Caused-by:** TOOL-aScopedCheck-1

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, as the session that started this one relayed it on 2026-12-23. The closing review found no blocker and
no high item, five medium and one low (DERIVED). The owner ruled on 2026-12-22 that a finding below a blocker is a fix
pass with a record and no spec (TOOL-aCountedHours-17).

## The brief

### Goal

Each behaviour the build added goes red when it breaks. Close the items M1 to M5 and L1 of
`memory/builds/aScopedCheck/reviews/2026-12-23-review-TOOL-aScopedCheck-1-closing-diff-round1.md`. Read each item
whole; the fix it names is the design, less what the non-goals cut.

### Items

1. **M1 and M2**, in the `positional-files` plant of `tools/playbook/gov_tag.py`, with their rows in `SELFTEST_ROWS`
   of `tools/playbook/positional.py`. The refusal of the names the item lists, and the narrowing of the producers check.
2. **M3.** `log-fact` of `tools/playbook/writing_practice.py` judges itself, as `named-files` does. Both plants then run
   as two rows of the plant tables in `tools/playbook/adopt-playbook.sh`, through its `run_plant_rows`. Add no leg.
3. **M4.** The `--run-checks` arms of `tools/check-spec-tokens.test.sh`: a clean spec with every verdict `exit 0`, one
   planted fault for hygiene and one for the number arm, each on its own verdict line, and a missing checker's `not run`
   line. Raise the suite's floor by the arms added.
4. **M5, the instance.** The command in `help/tags.md` stands on one line, with its `[[usage]]` row in
   `tools/govkit/usage.toml` and its anchor.
5. **L1.** The `Gated by` paragraph of `memory/gotchas/splitlines-cuts-a-record-at-a-unicode-break.md` says what the
   plants hold now.

### Acceptance

- Each new plant arm was seen red on the staged breaks its item names, then green.
- `python tools/playbook/writing_practice.py --fixture --plant log-fact` exits 0, and exits non-zero with
  `read_prompt_logs` answering the empty set and with it answering the whole `prompts/` folder.
- The docs leg is green.
- No shipped check changes what it prints or how it exits, outside its fixtures.

### Gates

`tags positional selftest` · `spec-tokens self-test` · `docs` · `memory hygiene` · the quick checks at the pass's end.

### Non-goals

- The wrapped-span reader of `tools/govkit/docs_leg.py`, which M5 also names. It surfaces commands on other help
  pages that another session may be editing, so it is an ask of its own.
- A new leg, a `--selftest` verb for `writing_practice.py`, and a gate that every plant is named by a row.
- Any change to the shipped behaviour of the checks.

### Limitations

- No pass runs a held suite. Run one plant, or one arm by itself in a scratch repository.
- `tools/govkit/usage.toml` and `tools/playbook/adopt-playbook.sh` belong to no unit of this build, so each edit stays at
  the rows named above.
- The docs leg does not load under the Python 3.12 that `python` names here. Run it with the interpreter the bar uses.
- The build merges nothing and pushes nothing.

### Reuse

- `run_plant_rows`, the `PLANTS` tables, the `named-files` plant's own judging, and the `scratch` helper of the suite.
- Recall terms used: positional, plant, fixture, selftest, producers, run-checks, usage row, anchor.

## Drawn from the session

> Four of the MEDIUM items are missing tests: the new behaviour can break later while its self-test stays green.
— agent, the synthesis of the closing review, 2026-12-23

## Owner confirmation

Asked: none; the ruling above settles it.
Answer: Start all fixes that can run in parallel, dont wait

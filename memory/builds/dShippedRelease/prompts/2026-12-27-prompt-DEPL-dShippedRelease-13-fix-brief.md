# Fix brief: unit 13's naming pin, unarmed exit, usage row and suite budget

**Serves:** research DEPL-dShippedRelease-13
**Caused-by:** DEPL-dShippedRelease-13

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs over `68a250073b` name items 1 to 3, and the unit's own return names item 4.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-13`, which is built at `c003d5bd88` and merged into the run's branch: repair the four findings below in one commit, and nothing else of the spec.

### Items

1. **`lexicon naming predicates` is red, two names over its pin.** Both are the canonical inline block `refuse_wrong_shell` and its helper `wrong_shell_at`, which `tools/run-gates/post-merge.sh` now carries. They are copies of one gated block, so they are not renamed. Move `VERB_OFFENDER_PIN` in `.lexicon.conf` by exactly those two, with a RE-MEASURED line above it that names the block, the file and this unit, in the form of the line `DEPL-dShippedRelease-10` left there. `5b434710d7` is the same repair, made before. Take the measured figure from the checker's own line, never from this brief.
2. **`harness arms` is red, one exit unarmed.** The exit of `cmd_post_merge` in `tools/push-main.sh` for a commit this repository does not hold needs a positive assertion on its own failure text, and row pm11 of `tools/push-main.test.sh` asserts a shorter piece of it. Assert the text the checker names. Pin nothing in `unarmed-branches.txt`.
3. **`docs` is red, one command unrowed.** `help/deploy.md` tells the owner to run `tools/run-gates/post-merge.sh` with a landed commit, and that entrypoint has no `[[usage]]` row. Give it one in `tools/govkit/usage.toml`, beside the rows of its kit, and the anchor the docs check asks for on the page. The list of undocumented commands takes no new row.
4. **The lander suite's budget omits rows pm10 to pm12.** Price them in the `push-main self-test` row of `tools/run-gates/selftest-budgets.txt` by the row's own proxy method, from direct runs of what each row calls, naming this unit. Do not time the suite.

### Acceptance

- `python tools/lexicon/lexicon.py` over the tree prints the offender count equal to the pin, and names no offender this unit wrote beyond the two.
- The checker behind `harness arms` names no exit of `tools/push-main.sh` when you call it on that file alone, or its verdict is said to be owed.
- The docs check's own reader resolves the new row and the anchor, or its verdict is said to be owed.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`. Where a hook refuses you a checker, say its verdict is owed and do not work around it.

### Non-goals

No other unit, no spec edit, no push, no merge. `.governance/install.json` stays as it is, and so does the `deploy items` ceiling.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-13`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- A record states no bare figure: pin it with a commit sha or the word PINNED on its line.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.

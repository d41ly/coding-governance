# Fix brief: a lost push race read as a refusal

**Serves:** research DEPL-dShippedRelease-56
**Caused-by:** DEPL-dShippedRelease-56

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. DEPL-dShippedRelease-56's builder met the finding below in a full run of the landing fixture at 350a7e0cfe, and it is filed as DEPL-dShippedRelease-156.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-56`, which is built at `350a7e0cfe` and merged into the run's branch: every wording git gives a push that lost its compare-and-swap reads LOST, in the canonical block and in every inlined copy, so the caller's retry runs. One commit, and nothing else of the spec.

### Items

1. **The lost pattern.** `tools/lib/gov-ref.sh#write_gov_ref` reads a `!` status line holding `(stale info)` or `(fetch first)` as lost, exit 1, and any other `!` as refused, exit 2. Two more wordings are a lost race, both from a receiving side whose ref moved between its check and its write:
   - `[remote rejected] (incorrect old value provided)`, met by that builder;
   - `[remote rejected] (cannot lock ref '<ref>': is at <sha> but expected <sha>)`, which this node's card writer printed several times during this run.
   Read both as lost. Match the second on `is at` and `but expected` together: a lock file another process holds is also worded `cannot lock ref`, it names no moved ref, and it stays a refusal. A hook's own refusal, and a remote's policy refusal, stay refusals.
2. **The copies.** The block is inlined by `tools/memory-tree/gov-claim.sh`, `tools/run-gates/post-merge.sh`, `tools/runtime/bindings.sh` and `tools/unattended/unattended.sh`. Write them from the canonical block with the inliner's own `--write`, never by hand, and correct the header comment that lists what reads lost.
3. **Every other reader of a push's answer.** Search `tools/` and `.githooks/` for code that judges a push by its status text or its stderr, `tools/push-main.sh#derive_push_failure` and the kickoff engine's card writer included. Where one of them takes a lost race for a refusal in the same way, repair it if its file is in the write set below, and name it in your return if it is not.
4. **An arm.** Add cases to the suite or fixture that already drives `write_gov_ref`, over a planted runner that prints each status line: the four lost wordings answer 1, and a lock-file line, a hook refusal and a policy refusal answer 2. If none drives it with a planted runner, put the cases where the inlined block's own tests are and say where.

### Acceptance

- Each of the seven planted lines gives the exit item 4 states, on the canonical block and on one inlined copy, and the two new lost ones give 2 on the block as it stands at `cf37f3eca0`.
- The inliner's `--check` answers clean over the four copies.
- `deploy_fixture.py --case landing-field-race` holds.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`.

### Non-goals

No other unit, no spec edit, no push, no merge. No change to how often a caller retries. DEPL-dShippedRelease-157's process counts stay as they are. `.governance/install.json` stays as it is.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-56`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- The repair is outside this unit's spec, so the commit holds the deviation record that says so.
- A record states no bare figure: pin it with a commit sha or the word PINNED on its line.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.

# Fix brief — aUntrackedPacket: the output compare must not call an unproven re-pin the same

**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

## The prompt

> a re-pin that changes content is still caught and recorded

## The brief

### Goal
A re-pin inside a live chain run reads `same` only when every output the moved instrument can change was measured on both
versions and is equal, and a standing suite arm reds when any part of that stops being true.

### Items
1. H1 of the review: a graded command that refused, or printed nothing it was expected to print, reads as unmeasured.
2. H2: a re-pin grades the moved instrument's own outputs and those of every instrument that loads it, directly or not.
3. M2: no packet is deleted, or appears, while another graded command reads that build's folder.
4. M3 and M4: suite arms reach the refusal in `cmd_repin`, the pins write, the record's folding, the command table and each rule of the compare.
5. M1: neither scratch-repository fixture of the packet instrument touches a repository an exported `GIT_DIR` names, nor signs.
6. L1: the spec checker's suite has an arm for a chain registry that is present and names no build.

### Acceptance
- Two equal runs of a command that prints a refusal on stdout and exits 1 read as unmeasured, in the `open.py` and the `schedule.py` wording.
- In a scratch clone with a live run, a change to `read_asks` in `bare-ids.py` that drops an ask makes `--repin bare-ids.py` say different and exit 1.
- In the same clone a comment-only change to an instrument still says same and moves the pin with no `--reason`.
- Each new arm is seen red by a direct probe on the code as it stood at 36c4a2ea80, or on a staged break, and never by running a suite.

### Gates
`spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · the legs guarded by the files the pass touches.

### Non-goals
- Any change to the packet's render, to the departures report, or to the rule that a different or unmeasured output needs `--reason`.
- Any real re-pin in this worktree, any new pin written to the pins file, and any run of a self-test suite.
- A refactor of the instruments beyond what the six items need.

### Limitations
- `tools/chain-packet.py` holds the packet instrument's blob, so its constant follows the edited file.
- `tools/check-spec-tokens.py` belongs to another session of this day and does not change here.
- The spec's table of graded commands is corrected by a deviation record, since the spec is not the builder's to write.

### Reuse
`run_graded`, `check_outcomes` and `derive_graded_commands` in the packet instrument, `tree_lib.GIT_ENV_LEAKS`, and arm CP12 of `tools/chain-packet.test.sh`.

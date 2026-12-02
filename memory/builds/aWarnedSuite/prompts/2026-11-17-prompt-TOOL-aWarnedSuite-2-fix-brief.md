# Fix — aWarnedSuite: the closing review's blocker in TOOL-aWarnedSuite-2

**Serves:** research TOOL-aWarnedSuite-2
**Caused-by:** TOOL-aWarnedSuite-2

## The brief

### Goal
The closing diff review, round 1 (`memory/builds/aWarnedSuite/reviews/2026-11-17-review-TOOL-aWarnedSuite-1-3-closing-diff-round1.md`, id 10), confirmed one blocker. When unit 2 inlined the `check_suite_grant` block at 6076f42ea, the injector also pasted the block's whole body into the quoted sed range pattern of the round-trip fixture in `tools/hooks/scratch-guard.test.sh`. The apostrophe in `gov's` then closes the single-quoted sed script, so `bash -n tools/hooks/scratch-guard.test.sh` exits 2 at line 1749. The held `scratch-guard self-test` leg is red on every owner run and in remote CI, and no agent run can see that, because the suite refuses under an agent before bash reaches the line. This pass fixes the blocker and moves its class left into a gate.

### Items
1. Restore line 1749 of `tools/hooks/scratch-guard.test.sh` to `sed -n '/^# >>> check_suite_grant/,/^# <<< check_suite_grant/p' "$SGG_CANON"`, and delete the pasted body that follows it. The fixture keeps extracting the suite's own inline copy (`SGG_CANON="$HERE/${0##*/}"`). Then check that the range extracts exactly one copy, the suite's own block at column 0: the quoted pattern has to stop matching itself.
2. Left-shift the class (review disposition `new:inline-injector-rewrites-a-quoted-marker`). `tools/check-slow-suites.py` gains an arm that runs `bash -n` over every shell carrier of the block and reds a carrier that does not parse, naming the carrier and bash's first error line. Use one bash process for all carriers when the measured spawn cost on node a calls for it, and state the figure. The arm must be seen red on the broken blob before the fix lands: a direct check with the checker on a staged copy, never a suite run.
3. The checker also reds a block marker (`# >>> check_suite_grant` or `# >>> suite_grant_py`) that a carrier holds anywhere other than at column 0 of its own marker line, as in the pasted case. Observe it red on the same staged copy.
4. Raise the spec's §9 revision log for TOOL-aWarnedSuite-2 with a line naming this record, and add a `deviation` record if the build-method rule for a CLOSED spec requires one (`memory/HYGIENE.md` "Deviation records"). The spec goes CLOSED again in this pass's commit, after every edit.
5. Write the acceptance-ledger rows for the new arms into a new ledger `memory/builds/aWarnedSuite/build/2026-11-17-build-TOOL-aWarnedSuite-2-2-acceptance-ledger.md`.

### Acceptance
- `bash -n tools/hooks/scratch-guard.test.sh` exits 0, and the round-trip fixture's extracted block equals the suite's own inline copy byte for byte.
- `python tools/check-slow-suites.py` exits 0 on the fixed tree. It exits 1 naming the carrier on a staged copy holding the broken line 1749, once for the parse arm and once for the off-column marker arm.
- `python tools/playbook/writing_practice.py check` and `python tools/lexicon/lexicon.py --offenders` list nothing new.

### Gates
The pass legs at the main loop after the commit. The `scratch-guard self-test` leg is owed to the owner's opt-in. No suite runs in this pass.

### Non-goals
- The review's HIGH, MEDIUM and LOW items (ids 1 to 9, 11 and 12). They are disposed at the review's exit, not in this pass.
- Running any real slow suite, slice or shard.

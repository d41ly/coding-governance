# Brief — aProvenMerge: a commit that takes another build's file away is that build's

**Serves:** research TOOL-aProvenMerge-2
**Caused-by:** TOOL-aProvenMerge-1

## The prompt

> Close it here

— the owner, 2026-12-24, answering "Close the related gap for ordinary commits that move another build's file?"

## The brief

### Goal

`push-main.sh --carry` and `--land` see every build folder a commit touches, so a commit that moves a file out of another
build's folder, or edits a file there whose name git quotes, is FOREIGN.

### Items

1. **TOOL-aProvenMerge-2** — the folder read of `resolve_commit_build` lists both places of a moved file, and unquoted names.

### Acceptance

- A commit that moves a file out of another build's folder into this build's is FOREIGN, with and without a claim in its subject.
- A commit that edits a file with a non-ASCII name in another build's folder is FOREIGN.
- A move inside this build's own folder stays this build's.
- Each refusal has an arm in `tools/push-main.test.sh`, seen red on the lander at ba7db1a011.
- The gotcha no longer calls the case open.

### Gates

The pass legs over the range. `push-main self-test` stays owed until the owner's typed `slow suites:` opt-in.

### Non-goals

- No change to the subject claims, to the merge rules, to any flag, printed line or exit code.
- No change to another script that reads `git show --name-only`.

### Limitations

- No merge into main, no push, and `tools/runtime/run.py` never runs.
- The smallest change that closes the gap.

### Reuse

- `tools/push-main.sh#resolve_commit_build`, its folder read, in place.
- `build_carry_branch` and the arms F7a to F7g of `tools/push-main.test.sh`.

## Drawn from the session

> an ordinary commit that moves a file out of another build's folder into this build's folder is still credited to this build
— agent, the closing message of TOOL-aProvenMerge-1

## Owner confirmation

Asked: Close the related gap for ordinary commits that move another build's file?
Answer: "Close it here"

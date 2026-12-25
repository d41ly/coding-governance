# Brief — aProvenMerge: a merge earns its build's name by its content

**Serves:** research TOOL-aProvenMerge-1
**Caused-by:** TOOL-aQueuedLanding-3

## The prompt

> In the coding-governance repository, close a gap in the lander `tools/push-main.sh`. `--carry` decides which build owns each commit through the function `resolve_commit_build`. A merge commit whose subject names a build, or whose changed folder answers, is credited to that build without its content being checked. So a merge with the right subject could carry another build's content.

— the starting session's task message, 2026-12-24.

## The brief

### Goal

A merge is credited to this build only when its content is what git itself makes of its parents, apart from the hand
edits the owner allows. Any other merge is FOREIGN.

### Items

1. **TOOL-aProvenMerge-1** — the content check on a merge that a subject or a folder credits to this build.

### Acceptance

- A scratch merge that names build A but carries build B's content is reported FOREIGN.
- A build's own ordinary merge still passes.
- Both have an arm in `tools/push-main.test.sh`, seen red on the old code.
- `help/landing.md` matches, and names the two known limits.

### Gates

The pass legs over the range. `push-main self-test` stays owed until the owner's typed `slow suites:` opt-in.

### Non-goals

- The rule for merges that name no build stays as it is.
- No new flag, switch or exit code, and no change to which commits are listed.
- No check over every merge of the pushed range. That is the ask `TOOL-dUnstuckLanding-26`, which stays open.

### Limitations

- No merge into main, no push, and `tools/runtime/run.py` never runs.
- The smallest change that closes the gap, reusing the check of TOOL-aQueuedLanding-3.

### Reuse

- The `git merge-tree --write-tree` comparison in `tools/push-main.sh#resolve_commit_build`, from TOOL-aQueuedLanding-3.
- `tools/push-main.sh#check_carry_set`, its one caller, which `--carry` and `--land` share.

## Drawn from the session

> So a merge that names a build may differ from git's own merge in: the build's own folder and generated files; files where git reported a conflict, unless they are in another build's folder.
— agent, the starting session, relaying the owner's choice

> a conflict resolved wrongly in shared code passes unnoticed, and so does a bad edit inside a generated file. Please state both as known limits in the spec and in `help/landing.md`.
— agent, the same message

## Owner confirmation

Asked: When a merge names a build, how much hand-editing may it contain?
Answer: "Conflicted files too"

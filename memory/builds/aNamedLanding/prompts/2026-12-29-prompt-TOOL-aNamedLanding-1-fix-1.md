# Brief — aNamedLanding: the first fix pass after the closing review

**Serves:** research TOOL-aNamedLanding-1
**Caused-by:** TOOL-aNamedLanding-1

## The brief

The closing review of this build confirmed nine items, none a blocker:
`memory/builds/aNamedLanding/reviews/2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round1.md`. D is the remote's default
branch, X the branch its `.governance/landing-branch` names. This pass repairs H1, M1, M2, M4, M6, M7 and M8. M3 and M5 are the
next pass, over the unattended library, and are left alone here.

Each item's **Fix** paragraph in the report is the design: build that form and not a rejected one it names. Its **Left-shift gate**
paragraph is the arm it owes. The points a builder could miss:

- **H1** — the lander fetches the branch `<remote>/HEAD` points at beside `$def`, in the attended loop and beside `read_tip_object`, then
  asks the ladder again. A refusal, or another branch than `$def`, stops before the merge and says to run again. The next pass leans
  on the same fetch. With no declaration nothing printed changes, and where the pointer already names `$def` there is no second fetch.
- **M1** — the narrow key: the landing ref alone joins it. The two AC1 arms on other remote branches stay green.
- **M2** — six readers. Only a refusal that starts with `.governance/landing-branch at ` is acted on; every other refusal keeps
  today's fallback, and an arm shows that for a clone with several remotes.
- **M4** — the block is copied into every inline copy by a script, and the table's row count follows. The block holds no single quote.
- **M6** — git hands the hook its refs in name order, and the guard skips a branch the remote does not hold yet.
- One row more, outside the review: the table of exits in `.githooks/pre-push.runlog.test.sh` lacks the `default-branch` exit unit 1
  added inside a `case`. Its two other unknown exits predate this build and stay.

### Acceptance

- Every arm named above is seen red over `2569c1d0bf`, or over the staged break the report names, and green over the fix.
- With no declaration, the output of each changed command is what it was.
- `bash tools/check-remote-literals.sh` stays clean, and no shell file passes its row of `memory/project/shell-role.txt` unrecorded.

### Non-goals

- M3 and M5. Any change to what a declaration may hold, or a second hop. The hook's ref loop, which splits a spaced local ref.

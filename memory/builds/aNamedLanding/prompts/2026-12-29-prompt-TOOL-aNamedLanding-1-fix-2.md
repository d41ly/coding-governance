# Brief — aNamedLanding: the last fix pass, after round 2 of the closing review

**Serves:** research TOOL-aNamedLanding-1
**Caused-by:** TOOL-aNamedLanding-1

## The brief

Round 2 converged with two items, both a message that loses or misstates a reason:
`memory/builds/aNamedLanding/reviews/2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round2.md`. Each item's **Fix** paragraph is the
design, and its **Left-shift gate** paragraph names the arm.

- **M1** — `session_node.py#resolve_act` refuses with the ladder's reason, `act_binding.py#read_act_facts` carries it, and the denial of
  `act-binding.js` says it. Where there is no such reason every text stays as it is.
- **L1** — the three stop messages of `push-main.sh#check_landing_branch` and the sentence of `help/landing.md` claim only what holds on
  every attempt: nothing was pushed, and a merge an earlier attempt made is still on the checked-out branch.

### Acceptance

- Each arm is seen red over the commit this pass starts from and green over the fix.
- Several remotes, none chosen and no declaration: both callers of M1 answer as today.

### Non-goals

- Dropping the commits of an earlier attempt. Any other message of the lander.

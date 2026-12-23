# The wake's claim, and what main changed: what was tested and what won

**Serves:** research TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-3
**Caused-by:** TOOL-aCountedHours-8

kind: research-return

One researcher answered `2026-12-23-prompt-TOOL-aPunctualDriver-1-question`. The shipped driver and plain git ran in scratch
repositories with bare remotes. No candidate was built. Every figure is PINNED 2026-12-23 on node a, which other sessions kept busy.

## Unit 1: the claim

| Candidate | Test that could reject it | Result |
|---|---|---|
| **Renew as the wake's last act, through `write_claim_beat`, where the due claim is the sole reason** | a due claim still reads FULL after a beat | survives: FULL `claim`, beat `renewed`, HEALTHY |
| Renew where `claim` is asked today, before the stall checks | a stalled task beside a due claim | rejected: the renewal comes before the stall is known |
| Call `write_claim` from the wake | the record lacks the node lines | rejected by reading: `WC_NODE` is set in `write_claim_beat` alone |
| Split the write half out and reuse the claims already read | the saving is worth a second decision | rejected: about 14 s on one tick in three (PINNED 2026-12-23) |
| Ignore a due claim in the wake | the claim is never renewed | rejected by reading: its age only grows |

- `print_wake` asks: phase, abandoned, asks moved, worktree, holder, lease, claims unread, claim, orphans, clock probe, tree idle,
  task probe, task stalled. `check_claim_writable` answers 0 for a claim that is due, 2 for one that is not, and 1 for another's.
- Only a line that starts `unattended: beat — <slug> · renewed ` proves a renewal. The verb exits 0 when it skips.
- With the push refused by the remote the beat skips, and the wake stays FULL `claim`. Another session's claim stays FULL. With
  `RUN_CLAIMS` off nothing is due. A stalled run stays FULL with its own reason, and the wake pushes nothing.
- A resume also empties `prior-session` and takes the claim of the same session under another keepalive. The second still reads FULL. The first
  is settled by `memory/guides/UNATTENDED-STOPS.md`, which says a landed `--beat` leaves it as it is.
- No script parses the wake's line. The Skill, the verbs guide, the protocol and `help/idle-wake.md` describe it. The comment above
  `print_wake` says that it writes nothing. The suite arm `check_wake_full claim` expects FULL for an absent claim, which a beat may now create.

## Unit 3: what main changed

| Candidate | Test that could reject it | Result |
|---|---|---|
| Read the tracking ref with no fetch | main pushed from another clone | rejected: it printed nothing |
| `git log HEAD..<ref> -- <folder>` | a cherry-picked run commit on main | rejected: it listed three landed copies |
| The same with `--cherry-pick --right-only --no-merges` | a squashed copy, and an edit made inside a merge | rejected on both |
| Raw tree diff from the merge base, less paths whose main content the run's history holds | a landed copy beside main's own amendment of the file | rejected: right path, wrong commit named |
| **One bounded fetch, those paths, each named by its newest commit under `git log --topo-order --cherry-pick --right-only -c`, a path with none dropped** | all of the above, a partial landing, and a replay of dWellOiledMachine | survives |

- The replay read run commit `2ebfb69673` against main `1d7a9a1e04`. It named 37 paths, 27 of them specs, and none after the run's merge (PINNED 2026-12-23).
- Known limit: a squash landing after main's own amendment of the same path can still supply the subject shown.
- The fetch goes through `observe_remote` into the tracking ref. `refs/gov/remote/` is not used, because `read_claims` feeds it to the change feed. A
  failed fetch prints that the list is as of the last one.
- The place is `print_resume_orientation`, which every resume row that goes on to drive already calls.
- The driver prints and the run brings the changes in. A merge by the driver conflicted in those same specs, and a checkout would overwrite the
  run's own text there. `memory/guides/UNATTENDED-STOPS.md` allows the run to merge the default branch in mid-build, and the verbs guide asks for
  `--authorization` after it. A merge that changes the README's asks line makes later resumes refuse with check 73.

The two units meet: a due claim forces a full resume about every third tick today, so after unit 1 a healthy run resumes less often and the list
of unit 3 is printed less often.

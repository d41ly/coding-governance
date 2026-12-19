# TOOL-dQuickFold-4 deviation 3 — AC5 cannot fail because of this unit

**Serves:** deviation TOOL-dQuickFold-4

- **Departs from:** `TOOL-dQuickFold-4@rev-1` [§6 AC5 §7]
- **Hand-off:** spec-to-code
- **Before:** AC5 plants an unpinned figure in a tracked spec's Revision log and expects writing_practice.py check to red it, and §7 says AC4 and AC5 are direct probes each observed red at BASE, though the leg reds that plant at dccec423 too
- **After:** AC5 pipes a gov-spec-writer PreToolUse payload for the leg's argv through scratch-guard.js, which exits 0, and in the same clone that leg reds the planted fold; §7 says AC4 and AC5's guard half are each red at BASE, and AC5's leg half was red before the unit
- **Cause:** review finding
- **Reason:** the closing diff review of dQuickFold, round 1, id 15: the pinned-facts arm of writing_practice.py check already existed at BASE and the unit left tools/playbook untouched, so AC5 as written exercises nothing the unit changed; the grant scratch-guard admits is what moved
- **Evidence:** memory/builds/dQuickFold/reviews/2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md@e9d79b567:207
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dQuickFold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dQuickFold-5
- **Made-by:** lease-dQuickFold

# Brief — aHoistedArms: the closing review's four minors, one unit

**Serves:** research TOOL-aHoistedArms-4
**Caused-by:** TOOL-aHoistedArms-4

## The prompt

> Verdict: CLEAN WITH FIXES. 4 items: 3 MEDIUM, 1 LOW. 6 confirmed findings: 5 MEDIUM, 1 LOW. No blocker or HIGH.

The closing review round 1's summary, `reviews/2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1.md`, over `a13fb796f..76d287f9e`. `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`'s DIFF exit promotes every MEDIUM and LOW into one batched unit; this is it. The owner's go for the build stands.

## The brief

### Goal
TOOL-aHoistedArms-4, Tier-1, closes the four items of that review, M1, M2, M3 and L1, each as the review's own Fix paragraph states it, the skeptics' corrected fix for M1.

### Items
1. M1: the checker's two unarmed refusals, the verb-line read and the `PARITY_ROWS` block with no closing line, each get a `check_refusal` arm in `tools/unattended/check-driver-populations.test.sh`, by the edits the review names (`s/^VERBS_SLUG=/VERBS_SLUGX=/` on the driver copy; `/^PARITY_ROWS="/q` on the suite copy); the sibling suite's `FLOOR_ASSERTIONS` rises by their count; the selftest-budgets ESTIMATE basis counts the extra checker runs.
2. M2: the checker's parity read strips the unescaped closing quote of the block's last line before it normalises, so a verb row placed last in `PARITY_ROWS` is found; an arm in the sibling suite seeds a copy whose last block line is a verb row and asserts exit 0, observed red against the current checker first, and the floor rises by its count too.
3. M3: `FLOOR_ASSERTIONS` and `FLOOR_SHARD_2` in `tools/unattended/unattended.test.sh` rise by the executed assertions TOOL-aHoistedArms-3 added in region two, counted from the matrix loop, the exemption loops and the S5 `hit`, each with a RAISED line naming TOOL-aHoistedArms-3.
4. L1: the `rescope)` row of `run_hostile_verb` gets its original padding back.
5. The spec names what each fix does not check, and every new figure is pinned on its line.
6. Write one spec, `memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-4.md`, Tier-1, status SPECCED, rev-1, node a, base `76d287f9e`, streams tooling, order 3, in the shape `memory/TEMPLATE-SPEC.md` states; read the review record whole first. Before returning, stage it and clear `python tools/check-spec-tokens.py --spec` over it and `python tools/playbook/writing_practice.py check pinned-facts`. Do not commit.

### Acceptance
- Each new sibling-suite arm is seen RED against a scratch checker with its refusal or its quote strip removed, then GREEN, by the main loop at the close.
- The driver suite's region two (`--shard 2/8`) on a frozen clone at the unit's commit meets the raised `FLOOR_SHARD_2`, and reds on it when `record-round` and `wake` are dropped from `_rf_matrix`.
- The leg `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` stays green at the tip.

### Gates
The new leg, run directly. The unattended kit's legs that read the files touched. The merge bar once at the close, without the self-test suites.

### Non-goals
- The review's left-shift suggestions that add a new gate or leg (a harness-arms read of `REFUSED —` literals, a floor-raise bar check, a whitespace-hunk check): each is its own mechanism.
- Any other change to the checker's populations or output.
- TOOL-aTrimmedWait-15, -16 and -17.

# TOOL-aWarnedSuite-2 deviation 21 — the slow-suites checker gains a parse arm and a marker-column arm

**Serves:** deviation TOOL-aWarnedSuite-2

- **Departs from:** `TOOL-aWarnedSuite-2@rev-1` [Design]
- **Hand-off:** spec-to-code
- **Before:** S10 and §4 "The checker" give `tools/check-slow-suites.py` four arms: forward, reverse, runners and refusal.
- **After:** the checker has six arms. The two new ones are parse, where every shell carrier of the `check_suite_grant` block passes `bash -n` and a carrier that does not is named with bash's first error line, and column, where an opening `check_suite_grant` or `suite_grant_py` marker anywhere but column 0 of its own line is named with its line and column. The four arms of the spec, its refusal exits and its summary line are unchanged.
- **Cause:** review finding
- **Reason:** finding 10 of the closing diff review, round 1, is the blocker this pass fixes. The inline injector pasted the block into the quoted sed range of the round-trip fixture in `tools/hooks/scratch-guard.test.sh`, so that suite stopped parsing. An agent cannot see this because the suite refuses before bash reaches the line, and the four arms graded the file clean. The review disposed the class as `new:inline-injector-rewrites-a-quoted-marker`, and the build method's M8 left-shift puts it into a gate.
- **Evidence:** a direct probe of the two new functions in this pass's commit. Over a scratch copy of the broken blob and over the broken blob staged in the tree, each arm named `tools/hooks/scratch-guard.test.sh@ee848fd7:1749`. Over the fixed file and the tree's carriers, each arm named nothing. The ledger `2026-11-17-build-TOOL-aWarnedSuite-2-2-acceptance-ledger.md` records both observations.
- **Risk:** stricter
- **Approver:** author, the fix brief `memory/builds/aWarnedSuite/prompts/2026-11-17-prompt-TOOL-aWarnedSuite-2-fix-brief.md` items 2 and 3, under the default `author-recorded` value
- **Follow-through:** ask TOOL-aWarnedSuite-2
- **Caused-by:** 2026-11-17-review-TOOL-aWarnedSuite-1-3-closing-diff-round1

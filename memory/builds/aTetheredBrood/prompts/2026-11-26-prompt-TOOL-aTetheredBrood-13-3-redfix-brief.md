# Red-fix brief — the full bar's two red product legs at 52e98b9e5

**Serves:** research TOOL-aTetheredBrood-13
**Caused-by:** TOOL-aTetheredBrood-13

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this fix serves:

> - D2 The catalogue is a permanent gate leg.

## The brief

### Goal
Make the two product legs the plain bar read red at `52e98b9e5` green again, each as an inline red fix under the
lane: `bar.inline-red-fixes` is on, and both legs are recorded red at this branch's head. No spec changes.

### Items
1. Leg `leak shapes (every leftover ends within its bound)`, fix A, the live shapes. Red lines, verbatim:
   `shape amp-native RED: expected LEFTOVER, and read 39720 python.exe KEPT (7a declared detachment, and its session lives)`
   and the same for `stop-bash-native-grandchild`. A bisect over the three red shapes reads them green at `d7a770f3a`
   and red from `f114306cc` on. That commit is unit 8, which put `trap '' HUP` in `owner.py`'s `MSYS_BODY`. Cygwin
   fabricates `/proc` entries for native Windows processes. Their `SigIgn` evidently echoes the reading shell's own
   mask, and the join in `read_identities` copies `sighup_ignored` from the shell read onto every row, native images
   included. So every native process now reads SIGHUP-ignored, rule 7a, KEPT. Take `sighup_ignored` from the shell
   read for a Git Bash image only, the `is_msys` test that join already makes; a native image's stays as its
   Windows read left it. Keep the trap. Add one `selftest.py` row that pins it: a stub shell read that marks a
   native image HUP-ignored leaves that image's `sighup_ignored` unset.
2. Leg `leak shapes`, fix B, the scan. Red lines, verbatim: `scan RED: refused idiom: tools/hooks/scratch-guard.test.sh@e00ec8c3:2046: R2 tail -f x`,
   the same at `:2048`, `:2061` and `:2220`. Cause: `scanExpansions` takes its spans from `scanHeredocBodies(text)`,
   which is quote-blind. At line 512 of that test file, a `<<EOF` inside single quotes opens a bogus span whose
   terminator never stands alone on a line. That span swallows every later opener, the real `<<'LEAKJS'`
   included, so the walk reads the quoted body as code. The opener filter cannot restore a span the list never
   held. Compute each span only from an opener the walk meets unquoted and outside an arithmetic: at that `<<`,
   and not at a `<<<`, take `sg.scanHeredocBodies(text.slice(i))[0]` when its opener is 0, offset it by `i`, and
   push it. The lookup reads only the spans pushed so far. Remove the quote-blind list and the `openers` set, and
   change nothing in `scratch-guard.js`. In `scratch-guard.test.sh`:
   - Replace unit 13's `the opener filter` twin with one that removes the span push, and re-read every other twin
     text against the new walk.
   - Add a miss row for a single-quoted `<<EOF` followed by a quoted heredoc that holds an idiom, and an R2 row
     for a single-quoted `<<EOF` followed by an unquoted heredoc that holds `$(tail -f y)`.
   - Raise the `check_leak_lines` want and `FLOOR_ASSERTIONS` by exactly what this adds, each with its comment
     line, DERIVED.
3. Leg `shell hygiene (a fork spent on builtin work)`. Red line, verbatim:
   `tools/process-monitor/adopt-process-monitor.test.sh: the registry declares 1 site(s) at printf-subst and the scan measures 4`.
   Turn the three `$(printf FMT ARGS)` sites unit 7 added into `printf -v`, which forks nothing. Do not widen the
   registry.

### Commits
Two commits, one per leg, each carrying the fix alone. Items 1 and 2 go in the first, with trailers
`Red-fix: leak shapes (every leftover ends within its bound)` and `Pass: none`. Item 3 goes in the second, with
`Red-fix: shell hygiene (a fork spent on builtin work)` and `Pass: none`. In each, commit with `git commit --only` on
your own paths: no spec, no `RUN.md`, no index render, no record. The red-fix records are the main loop's, in the
commit after. The trailer `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>` ends each message.

### Acceptance
- `python tools/process-monitor/leak_shapes.py --shape amp-native stop-bash-native-grandchild nohup-native bar-stopped`
  reads ok for each shape. The main loop asks for this live run as the fix's direct check, under the leg's own
  job oracle.
- `node tools/hooks/leak-rows.js --scan` over every tracked `*.sh` file exits 0.
- The lifted LEAKJS driver answers every row and twin right, and the replaced twin reds against a copy without
  the push.
- `python tools/gate-lint/sh_hygiene.py` reports no rise for `adopt-process-monitor.test.sh`.
- `python tools/memory-tree/routed_commits.py --red-fix-limits HEAD` passes on each commit.

### Gates
The full bar at the close; nothing else here.

### Non-goals
Rebuilding unit 13, which is built and CLOSED, or editing its spec: this pass is the red fix that the WHOLE of
`memory/builds/aTetheredBrood/prompts/2026-11-26-prompt-TOOL-aTetheredBrood-13-3-redfix-brief.md` states, and its
builder reads that file first and carries out its Items, Commits and Acceptance exactly, returning the two shas,
each red line's state after the fix and every probe's result. A write the gate refuses stops the pass, returned
verbatim. Any other leg, record or spec. The two render legs' 3 s probe bound is `TOOL-aTetheredBrood-16`. The shell-role (PINNED)
rows are the main loop's to widen after these commits.

### Limitations
C1 to C9 of the build's prompt. Keep the diff to `tools/hooks/scratch-guard.js` at none.

### Reuse
`scratch-guard.js#scanHeredocBodies` for one span from one opener; the join's own `is_msys` test.

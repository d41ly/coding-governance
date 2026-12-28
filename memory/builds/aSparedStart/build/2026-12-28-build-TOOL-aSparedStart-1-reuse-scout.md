**Serves:** research TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3
**Caused-by:** TOOL-aSparedStart-1
**Answers:** memory/builds/aSparedStart/prompts/2026-12-28-prompt-TOOL-aSparedStart-1-4-reuse-scout.md task-sha=f17ee01cefac

# Reuse scout: the seams of the three units, its return

The return of the gov-reuse-scout dispatched from
`memory/builds/aSparedStart/prompts/2026-12-28-prompt-TOOL-aSparedStart-1-4-reuse-scout.md`, run direct/a272059fc7b4199fb,
shortened by the main loop. It ran after the build, when the close asked for it, so it grades the seams the specs chose.

**outcome:** seam
**seam:** `tools/hooks/format-guard.js`
**Index:** 370d3e5a

## Matches

- `tools/settings-merge.py#check_pack_fields` and `tools/runtime/dispatch.js#runPacks` — the environment condition — the right
  seams, extended. No condition on a pack's environment existed.
- `tools/hooks/annotations-read.js#readGrammar` — the kept answer and its started item — the right seam, extended in place.
- `tools/hooks/format-guard.js#readHeadSha` — a node reader of loose and packed refs that starts no process — PARTLY REPEATED by
  `readLandedRefs`. It is in the same kit and exported. It resolves one exact ref, takes 40-hex shas only and turns a read
  error into an empty answer, so it could not be called as it stands. Its file read and its line parse could be shared.
- `tools/hooks/format-guard.js#readHandoffLines` — one deadline over a launcher walk — REPEATED by
  `tools/process-monitor/procmon-hook.js#runPython`. It is in another kit, so the shared home would be a canonical block in
  `tools/lib/`.

## Near-misses

- `tools/runtime/mail-notice.js#runDetachedFetch` holds later callers off with a marker, and guards a detached fetch.
- `tools/runtime/stop-guard.js#readLiveness` keeps a keyed answer and has no started item. Both are in another kit.
- No hook read its own fragment's `budget-ms` before `readBudgetMs`, which repeats the dispatcher's default as a second literal.

## Findings

- Section 10 of the spec of TOOL-aSparedStart-2 says that no seam reads loose and packed refs in node, and section 9 of the
  spec of TOOL-aSparedStart-3 says that none fits the deadline. This record corrects both. The specs are closed and stay.
- The scout found no wrong behaviour from either repeat. The main loop leaves both for a later build: sharing them changes
  `tools/hooks/format-guard.js`, which judges the final message of every session, and that needs a review of its own.

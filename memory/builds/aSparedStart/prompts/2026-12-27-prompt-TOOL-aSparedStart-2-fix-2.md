# Fix 2 — aSparedStart: a call removes only the started item it wrote

**Serves:** research TOOL-aSparedStart-2
**Caused-by:** TOOL-aSparedStart-2

## The brief

### Goal

FIX: finding M1 of `memory/builds/aSparedStart/reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round2.md`. Where a
call's answer was not kept, it removes the kept file only while that file still holds this call's own started item.

### Items

1. **The item is this call's.** The started item gains `pid`, `process.pid`, between `local` and `started`, so that two calls of
   one millisecond differ. `key` stays first and `started` last.
2. **The removal looks first.** In `tools/hooks/annotations-read.js#readGrammar` the item written stays in scope. Before the removal
   the file is read again, and it goes only where its text is that item as `writeGrammarItem` serialises it. Where no started item
   was written, nothing is removed. The function's comment says so.
3. **Two arms**, in the cut-off stage of `tools/hooks/annotations-read.test.sh`, over a policy stub that moves `refs/heads/main`
   during the read and then answers. (a) During that read the stub also runs the hook once more, to its end and under another
   session id. The answer that second call kept is still there after the first call ends, and a third call reads no policy.
   (b) With no second call, no started item is left. The second call's item comes from the hook and is never written by hand.
4. The suite's `NOT CHECKED HERE` line and `FLOOR_ASSERTIONS` with its comment follow.

### Acceptance

- Arm (a) is red over 9d68ba7d95. Arm (b) is red with the removal dropped where the key moved.
- The arms of round 1's M1 and M2 still hold, and a call served from a kept answer still starts no process.

### Gates

`annotations-read self-test`, a held suite, warned as owed. The pass legs run after the commit, by the main loop.

### Non-goals

- No lock, and no change to the file's name, to the key or to the hold.
- No edit of the help page: it states no rule this changes.

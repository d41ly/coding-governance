# Fix — aSparedStart: the started item ends with its read, and one environment never overwrites another's

**Serves:** research TOOL-aSparedStart-2
**Caused-by:** TOOL-aSparedStart-2

## The brief

### Goal

FIX: findings M1, M2, M3, M4 and L1 of
`memory/builds/aSparedStart/reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md`, in one pass over
`tools/hooks/annotations-read.js`, `tools/hooks/annotations-read.test.sh` and `help/annotations.md`.

### Items

1. **M2, one file per environment.** The `id` in the kept file's name comes from the toplevel and from the filtered variables
   `deriveGrammarKey` hashes, read through one helper both call. A call under another `GOV_*` or `GIT_*` value then has its own
   item, and neither the start of its read nor its answer touches another's. Decided over the report's second form, a separate
   started file: it is the smaller change, and it also ends the loss of a kept value to another environment's sound read. The
   cost, accepted: one small file for each environment a worktree is read under.
2. **M1, the item ends with its read.** Once the policy gave a sound value, the started item does not stay. `writeGrammarItem`
   says whether it wrote; where the kept item was not written, because there is no key, the key moved or the rename failed,
   the file is removed. A refused or absent read keeps its started item, as now.
3. **M3** — an arm for `refs/replace`: with the answer kept, `git replace <landed commit> <commit of the other value>` is seen on
   the next call, once loose and once packed before the next call reads it.
4. **L1** — an arm for a refused read: a policy stub that counts and then throws. Two calls inside the hold make one read, and
   one past the hold makes a second.
5. **Arms for 1 and 2.** M1: with a `git` on `PATH` whose `config --list` fails and a policy that answers, two calls in turn both
   push. M2: an answer kept under one environment outlives a killed read under another, the first environment's next call reads
   no policy, and a second call under the other reads none either.
6. **M4, the page, last.** The "What it keeps" item says that where no ref can name the landed revision, or the landed branch is
   a symbolic ref, nothing is kept and each call reads the policy, and names the remedy: `git remote set-head <remote> -a`, or
   `GOV_DEFAULT_BRANCH`. It says that the answer is kept for each worktree and environment. The two `NOT CHECKED HERE` lists stay
   true.
7. `FLOOR_ASSERTIONS` rises by the assertions added, and its comment says so.

### Acceptance

- Each arm of items 1 to 4 is red over a hook with its own rule taken out, and M1's and M2's are red over f15208ab3f.
- The 64 assertions already there hold.
- A call served from a kept answer still starts no process.

### Gates

`annotations-read self-test`, a held suite, warned as owed. The pass legs run after the commit, by the main loop.

### Non-goals

- No change to the hold, to the refs the key holds, or to the pack's fragment.
- No cleanup of old kept files.

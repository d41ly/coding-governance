# TOOL-aSharedAnswer-1 — the policy mirror's reader keeps the landed revision it found for the life of its process

**Status:** CLOSED · rev-2 · 2026-12-24 · node a · Tier-1 · base c98353bda3 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aSharedAnswer-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aSharedAnswer-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aSharedAnswer-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aSharedAnswer-1-agent-ledger.md) | log | — |
| [2026-12-24-build-TOOL-aSharedAnswer-1-deviation-1.md](../build/2026-12-24-build-TOOL-aSharedAnswer-1-deviation-1.md) | deviation | — |
| [2026-12-23-prompt-TOOL-aSharedAnswer-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharedAnswer-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharedAnswer-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharedAnswer-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharedAnswer-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharedAnswer-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharedAnswer-1-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aSharedAnswer-1-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharedAnswer-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aSharedAnswer-1-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-aSharedAnswer-1-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aSharedAnswer-1-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aSharedAnswer-1-2-builder.md](../prompts/2026-12-24-prompt-TOOL-aSharedAnswer-1-2-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-aSharedAnswer-1-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aSharedAnswer-1-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aSharedAnswer-1-4-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aSharedAnswer-1-4-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aSharedAnswer-1-fix-brief.md](../prompts/2026-12-24-prompt-TOOL-aSharedAnswer-1-fix-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-aSharedAnswer-1-fold.md](../prompts/2026-12-24-prompt-TOOL-aSharedAnswer-1-fold.md) | research | — |
| [2026-12-24-review-TOOL-aSharedAnswer-1-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-aSharedAnswer-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

Each call of `readLandedRevision` starts `policy-shim.sh landed`, so one spawn guard run that reads two
policy keys pays twice for one answer. This unit keeps the answer in the process's memory, so a process
asks once per repository.

## 2. Scope (IN)

- **S1** — In `tools/policy/policy-mirror.js`, `readLandedRevision(top)` keeps each answer in a
  module-level `Map` and returns it on the next call for that top. The key is `path.resolve(top)`, so
  git's forward slashes and the guard's native path are one entry. Observed by AC1 and AC4.
- **S2** — Every rule that makes a mirror stale or absent stays as it is. Observed by AC2.
- **S3** — Two repositories read in one process each get their own answer. Observed by AC3.
- **S4** — A refusal is thrown and never kept, so the next call asks again. Observed by AC5.
- **S5** — The reader's header and the README's paragraph "Read from the landed blob only." state the
  rule as built. Observed by AC6.
- **S6** — One outcome case, `mirror-landed-once`, in `tools/policy/check_policy.py`, holds S1 to S4.
  Its README line sits beside its siblings'. Observed by AC1, AC2, AC3, AC5 and AC6.

## 3. Non-goals (OUT)

- Keeping an answer between processes, on disk or in the environment.
- Sharing the mirror's text, the checkout lookup, a `policy-shim.sh get` answer or any other git call.
- Speeding up `policy-shim.sh landed`.
- Raising a hook budget, or changing what a guard refuses.
- A way to clear or refresh the kept answer. No caller needs one.
- A hand edit of `KIT_POLICY_VERSION`. The lander mints kit versions at the landing.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| Every call starts the shim | `tools/policy/policy-mirror.js#readLandedRevision` |
| `readPolicy` passes the top as git prints it, with forward slashes | `tools/policy/policy-mirror.js#readPolicy` |
| The guard reads `prompts.author` and `runtime.agents-in-flight` in one process | `tools/roles/spawn-guard.js#resolvePromptsAuthor`, `tools/roles/spawn-guard.js#checkSettingsInForce` |
| For a harness the guard also calls `readLandedRevision` itself, once per nested harness, with a native path | `tools/roles/spawn-guard.js#readHarnessBlobs`, `tools/roles/spawn-guard.js#resolveCheckoutRoot` |
| `resolveBash` already keeps one answer per process, in the module variable `BASH` | `tools/policy/policy-mirror.js#resolveBash` |

### The rule

```js
const LANDED = new Map();
function readLandedRevision(top) {
  const key = path.resolve(top);
  if (!LANDED.has(key)) LANDED.set(key, runShim(top, ["landed"]).trim());
  return LANDED.get(key);
}
```

`runShim` throws on every outcome but exit 0, before `set` runs, so a refusal is never kept. The shim
still runs in `top` as the caller spelled it.

The key is the checkout's top, not its git common dir. The shim's remote ladder can take the remote from
the current branch's configuration, so two worktrees of one repository may have different answers. The
key needs no environment part, because the reader copies the environment once, when it loads. A top
spelled in another letter case is a second entry, which costs one more lookup and is never wrong.

The rule's comment goes above `LANDED`, as the one for `BASH` does, and not directly above the function.
`memory/project/code-purpose-pending.txt` records the function as having no purpose comment, as it does
`resolveBash`.

### Why a kept answer cannot turn a stale mirror fresh

`readMirrorAt` still runs on every read. It reads the mirror's text and every compared blob id at one
revision L, and a commit's content never changes. The verdict is therefore a fact about L, and keeping L
keeps the question, not the verdict. A mirror that is stale at L reads stale on every read at L.

### What a landing during the process does

The landed revision can move after the first read. The process goes on answering at the first L, as if
all its reads had finished just before the landing. Its fresh reads then agree with each other, where
today two reads may straddle the landing. The next process asks again and sees the new revision.

One gap widens. A fallback read runs `policy-shim.sh get`, which finds the landed revision for itself. A
landing between the two gives a value from the new revision under a reason that opens with the old one.
That can happen today within one read, and it can now happen at any later read of the process. The value
is still a landed one. Every caller found by searching `tools/` for `readPolicy` and
`readLandedRevision` is a hook or a command that answers once and exits.

### The texts

- The header's step 2 says that the answer is found once per process for each top, that a refusal is not
  kept, and that a landing during the process is seen by the next process.
- The header's closing sentence, "Each read spawns git and the shim; only the bash that runs the shim is
  found once per process", is rewritten to what holds now: each read spawns git, and the shim where it
  falls back.
- The README's paragraph says the same in one sentence. Each of the two files cites this unit's id.

### The case

`mirror-landed-once` is one more branch of `run_mirror_landed`, with one row in `CASES` and one sentence
in the function's docstring. Its steps, in order:

1. `set_landed(repo, "last-valid", 2, False)` lands a first revision with no mirror. Clone the bare
   remote into a scratch directory, as `mirror-linked-worktree` does. The clone's landed revision stays
   there.
2. `set_landed(repo, "last-valid", 3, True)` lands a mirror rendered at 2, so the scratch repository's
   mirror is stale at its own, later revision.
3. Run one `node -e` script, given the kit's `policy-mirror.js` and both tops as
   `git rev-parse --show-toplevel` prints them. The script replaces `child_process.spawnSync` with a
   wrapper before it requires the reader, because the reader takes `spawnSync` by destructuring when it
   loads. The wrapper counts, per top, the calls whose second argument is `landed`. It answers the
   clone's first one with exit 2 and the line `policy: refused · planted`, and passes every other call
   through.
4. The script reads `runtime.agents-in-flight` and `budgets.enforce` over the scratch repository, then
   calls `readLandedRevision` with that top in its native spelling. It then calls `readLandedRevision`
   over the clone, catches the refusal, and reads `runtime.agents-in-flight` over the clone.
5. The script prints one JSON object. The case prints one line for the run and one for each of the
   count, the stale side, the two repositories and the refusal. Where the run fails or prints no JSON,
   those four lines are WRONG, never skipped.

The clone joins `scratch`, and the closing `arm_mirror_landed` call must find nothing. The branch defines
no named function, so no symbol list and no purpose list moves.

A scratch copy of BASE ran a draft of this case, PINNED 2026-12-23. The counts were 3 and 2 on the reader
at BASE, and 1 and 2 with the rule above. The reasons, the refusal and the closing call were right in both
runs, so the count is the only side BASE fails.
Under load one run took 94 seconds and the other 264, PINNED 2026-12-23.

### What the case does not check

- A landing during the process. The section above states what happens, and no arm stages it.
- The two spellings on a POSIX host, where they are the same string.

### Files touched (estimate)

- `tools/policy/policy-mirror.js`
- `tools/policy/check_policy.py`
- `tools/policy/README.md`

### Alternatives rejected

- **One module variable, as `BASH` is.** A second repository in the process would get the first one's
  revision.
- **Keeping the answer in the guard.** Each caller would need its own copy, and `readPolicy` would still
  ask for itself.
- **Keying by the real path.** It adds a file-system call and joins no pair of spellings a caller passes
  that `path.resolve` leaves apart.

## 5. Acceptance criteria

Four of these, AC1, AC2, AC3 and AC5, read the lines one command prints, run from the repository's top:
`python tools/policy/check_policy.py --fixture mirror-landed-once`, the one new case and no other.

- **AC1** — When `check_policy.py --fixture mirror-landed-once` runs, the one node process starts
  `policy-shim.sh landed` once for the scratch repository, over two key reads and one call in the native
  spelling. The builder writes the case before S1 and sees this line WRONG on the reader at BASE, with a
  count of 3.
  Red when: the answer is not kept, or the key is `top` as spelled on a Windows host.
- **AC2** — When the same run reads `runtime.agents-in-flight` and `budgets.enforce`, both reasons open
  with `mirror stale at` and the scratch repository's landed revision, first eight characters.
  Red when: a kept revision skips the comparison of the recorded blobs.
- **AC3** — When the same run reads the clone, the reason opens with `mirror absent at` and the clone's
  own landed revision, which differs from the scratch repository's.
  Red when: the kept answer is not keyed by the repository.
- **AC4** — When one `Agent` payload is sent to `node <reader>/tools/runtime/dispatch.js PreToolUse`, the
  trace holds two `policy-shim.sh landed` starts by `spawn-guard.js` at BASE and one with the built
  reader. Both runs exit 0, and the unit's record holds the guard's time in each.
  Red when: the guard's two reads do not share the kept answer.
  cost: one scratch worktree of this repository and about one minute of runs.
  fixture: `<reader>` is a scratch worktree detached at BASE, then the same one with the built
  `policy-mirror.js` copied in, and `CLAUDE_PROJECT_DIR` names it. The payload's `cwd` is this worktree
  and its prompt is that of a handoff already rendered under this build's `prompts/`. The trace is a
  scratch script loaded through `NODE_OPTIONS=--require`, which wraps `spawnSync` and writes each
  call's process, arguments and time.
  figure: the times are DERIVED at observation, and no threshold is set, since the machine's load moves
  them. The brief's trace at 5d1c0909fc shows 5.6 and 4.0 seconds for the two starts and 14.4 for the
  guard, PINNED 2026-12-23.
- **AC5** — When the wrapper of `mirror-landed-once` refuses the clone's first lookup, that call throws
  `policy: refused · planted`, and the next read of the clone starts the shim again and answers.
  Red when: a refusal is kept, or an empty answer is kept in its place.
- **AC6** — When `grep -c "TOOL-aSharedAnswer-1" tools/policy/policy-mirror.js tools/policy/README.md`
  runs, each file prints at least 1, where each prints 0 at BASE.
  `grep -c "mirror-landed-once" tools/policy/README.md` prints at least 1, and
  `grep -c "Each read spawns git and the shim;" tools/policy/policy-mirror.js` prints 0, where BASE
  prints 1.
  Red when: the header or the README still describes a lookup on every read.

## 6. Gates

`policy check` · `policy fixtures` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

New arm: tools/policy/check_policy.py · covers AC1 AC2 AC3 AC5 · the reader at BASE under the new case, its count line WRONG · none

The held suites are named as owed and do not run here. The `policy fixtures` leg is one, and the case is
observed alone.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-24 · folds `2026-12-24-build-TOOL-aSharedAnswer-1-deviation-1`. The fix pass
  `74490a2a3a` wrote S6's two files, `tools/policy/check_policy.py` and `tools/policy/README.md`, with a
  script, and the write gate judged neither write. The owner accepted this with the merge on 2026-12-24.
  The record departs from how the unit was built, so no clause of this spec changes, S6 included.

## 9. Reuse audit

The seam extended is `readLandedRevision` in `tools/policy/policy-mirror.js`, the one function every
caller's lookup passes through. It follows the once-per-process shape of `resolveBash` in the same file.
The case extends `run_mirror_landed` over `build_landed_repo` and `set_landed` in
`tools/policy/check_policy.py`. No reuse scout record exists for this unit. TOOL-dGroundRules-5 and
TOOL-aKindredCheckout-1 each made a cache a non-goal of their own scope, and neither rules one out. The
recall query below was stopped by its time limit with no answer, so those two specs were read directly.

Recall terms used: readLandedRevision landed revision memo once per process cache policy-shim
policy-mirror stale mirror spawn-guard budget readPolicy

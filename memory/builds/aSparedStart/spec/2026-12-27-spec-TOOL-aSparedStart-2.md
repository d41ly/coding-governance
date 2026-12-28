# TOOL-aSparedStart-2 — the annotations hook keeps its answer across refs that cannot change it, and a cut-off read is not retried at once

**Status:** CLOSED · rev-2 · 2026-12-28 · node a · Tier-2 · base 7bc5c93d · streams tooling · order 2 · ratified 2026-12-27

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aSparedStart-2-deviation-2.md](../build/2026-12-27-build-TOOL-aSparedStart-2-deviation-2.md) | deviation | — |
| [2026-12-27-build-TOOL-aSparedStart-2-deviation-5.md](../build/2026-12-27-build-TOOL-aSparedStart-2-deviation-5.md) | deviation | — |
| [2026-12-27-build-TOOL-aSparedStart-2-deviation-6.md](../build/2026-12-27-build-TOOL-aSparedStart-2-deviation-6.md) | deviation | — |
| [2026-12-27-build-TOOL-aSparedStart-2-deviation-7.md](../build/2026-12-27-build-TOOL-aSparedStart-2-deviation-7.md) | deviation | — |
| [2026-12-27-build-TOOL-aSparedStart-2-red-fix-1.md](../build/2026-12-27-build-TOOL-aSparedStart-2-red-fix-1.md) | red-fix | — |
| [2026-12-27-build-TOOL-aSparedStart-2-red-fix-2.md](../build/2026-12-27-build-TOOL-aSparedStart-2-red-fix-2.md) | red-fix | — |
| [2026-12-27-build-TOOL-aSparedStart-2-widen-2.md](../build/2026-12-27-build-TOOL-aSparedStart-2-widen-2.md) | widen | — |
| [2026-12-27-build-TOOL-aSparedStart-2-widen-3.md](../build/2026-12-27-build-TOOL-aSparedStart-2-widen-3.md) | widen | — |
| [2026-12-27-build-TOOL-aSparedStart-2-widen-5.md](../build/2026-12-27-build-TOOL-aSparedStart-2-widen-5.md) | widen | — |
| [2026-12-27-build-TOOL-aSparedStart-2-widen-6.md](../build/2026-12-27-build-TOOL-aSparedStart-2-widen-6.md) | widen | — |
| [2026-12-27-build-TOOL-aSparedStart-2-widen-7.md](../build/2026-12-27-build-TOOL-aSparedStart-2-widen-7.md) | widen | — |
| [2026-12-27-build-TOOL-aSparedStart-2-widen-8.md](../build/2026-12-27-build-TOOL-aSparedStart-2-widen-8.md) | widen | — |
| [2026-12-28-build-TOOL-aSparedStart-1-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aSparedStart-1-acceptance-ledger.md) | log | TOOL-aSparedStart-1 TOOL-aSparedStart-3 |
| [2026-12-28-build-TOOL-aSparedStart-1-agent-ledger.md](../build/2026-12-28-build-TOOL-aSparedStart-1-agent-ledger.md) | log | TOOL-aSparedStart-1 TOOL-aSparedStart-3 |
| [2026-12-28-build-TOOL-aSparedStart-1-reuse-scout.md](../build/2026-12-28-build-TOOL-aSparedStart-1-reuse-scout.md) | research | TOOL-aSparedStart-1 TOOL-aSparedStart-3 |
| [2026-12-28-build-TOOL-aSparedStart-1-role-metrics.tsv](../build/2026-12-28-build-TOOL-aSparedStart-1-role-metrics.tsv) | log | TOOL-aSparedStart-1 TOOL-aSparedStart-3 |
| [2026-12-28-build-TOOL-aSparedStart-1-runlog-7efd9280.md](../build/2026-12-28-build-TOOL-aSparedStart-1-runlog-7efd9280.md) | log | TOOL-aSparedStart-1 TOOL-aSparedStart-3 |
| [2026-12-28-build-TOOL-aSparedStart-2-red-fix-3.md](../build/2026-12-28-build-TOOL-aSparedStart-2-red-fix-3.md) | red-fix | — |
| [2026-12-27-prompt-TOOL-aSparedStart-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-1-brief.md) | research | TOOL-aSparedStart-1 TOOL-aSparedStart-3 |
| [2026-12-27-prompt-TOOL-aSparedStart-1-fold.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-1-fold.md) | research | TOOL-aSparedStart-1 TOOL-aSparedStart-3 |
| [2026-12-27-prompt-TOOL-aSparedStart-2-fix-2.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-2-fix-2.md) | research | — |
| [2026-12-27-prompt-TOOL-aSparedStart-2-fix.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-2-fix.md) | research | — |
| [2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md) | diff-review | TOOL-aSparedStart-1 TOOL-aSparedStart-3 |
| [2026-12-27-review-TOOL-aSparedStart-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round2.md) | diff-review | TOOL-aSparedStart-1 TOOL-aSparedStart-3 |

<!-- /gen:spec-records -->

## 1. Goal

`annotations-read.js` keeps the landed `annotations.grammar`, but any ref that moves throws the answer away, and a run
killed before it has a new one leaves nothing, so every later call pays the full budget again. This unit narrows the
kept answer's key to the refs that can name the landed revision, and leaves a mark before the slow read starts, so one
cut-off read costs one call.

## 2. Scope (IN)

- **S1** — `readLandedRefs(common, local)` in `tools/hooks/annotations-read.js` returns the refs that can name the
  landed revision, loose or packed, and `deriveGrammarKey` hashes those in place of the whole of `packed-refs`, every
  file under `refs/remotes`, and the local branch. Observed by AC1 and AC2.
- **S2** — The local branch is in the key only where git's configuration names no remote. `readConfigFiles` answers that
  from the listing it already runs, and the kept item records it as `local`. Observed by AC1 and AC2.
- **S3** — Where no ref can be named with certainty there is no key, so nothing is kept and the policy is read as today.
  Observed by AC5.
- **S4** — `readGrammar` writes a started item before it starts any process. A call that finds one with a matching key,
  younger than `GRAMMAR_HOLD_MS`, is silent and reads no policy. Observed by AC3 and AC4.
- **S5** — The arms of §7 in `tools/hooks/annotations-read.test.sh`, with `FLOOR_ASSERTIONS` raised by what they add.
  The arms already there stand as they are. Observed by AC1, AC2, AC3, AC4 and AC5, whose probes make the same
  observations directly. The arms of §7 that cover no criterion are observed at the close alone.
- **S6** — The "What it keeps" item of `help/annotations.md` names the refs, the started item, the hold and its cost.
  Observed by AC6.

## 3. Non-goals (OUT)

- No change to the pack's `budget-ms`, `class`, `failure` or matcher, and no edit of its fragment.
- No change to `tools/hooks/scratch-guard.js`, to the policy kit, or to how long a policy read takes.
- No edit of the hook's `resolve_bash_js` block, a gated copy, or of its header comment.
- No change to the other parts of the key. A session with its own `GOV_*` value still has its own key.
- No background refresher, no lock and no wait for another call's read.
- No reading of the working-tree policy mirror.
- No cleanup of old kept files.
- The include-target medium of the ask TOOL-dLightToll-7 stays open. Its symbolic-ref medium gains its arm in §7.

### Edges

- **consumes-from** external — `readPolicyValue` and `resolveKitDir` of `tools/hooks/scratch-guard.js`, and the order in
  which `tools/policy/policy-shim.sh` finds the landed revision, as both stand at the base.

## 4. Design

### Which refs can name the landed revision

The `landed` verb of `tools/policy/policy-shim.sh` reads one ref. With a remote it is `refs/remotes/<remote>/<branch>`,
and with none `refs/heads/<branch>`. The branch is `GOV_DEFAULT_BRANCH`, else what that remote's `HEAD` names, else
`main`. Which remote it is comes from git's configuration, `GOV_REMOTE` and the current branch. All three are in the key
already, so the refs of every remote are taken and the choice is not repeated here.

`readLandedRefs(common, local)`, with `<branch>` being `GOV_DEFAULT_BRANCH` or `main`:

1. List the loose files below `refs/remotes` and `refs/replace`, by name only. Add `refs/heads/<branch>` where `local`.
2. Read each loose `HEAD` below `refs/remotes`. It is held as its bytes. Where `GOV_DEFAULT_BRANCH` is unset or empty, a
   `ref: refs/remotes/...` in it names a target.
3. Hold a ref whose name, with letter case folded, is one of these: any name under `refs/replace/`, a name under
   `refs/remotes/` that ends in `/<branch>`, a target of step 2, or `refs/heads/<branch>` where `local`.
4. Read the held loose files, then `packed-refs`, in that order. A loose value replaces the packed one of the same name.
   A loose file that vanished since the listing is absent, not an error.
5. Throw where a held ref other than a `HEAD` is symbolic. Throw too where the held refs name no branch at all, unless
   the common dir holds `reftable/tables.list`.
6. Return the pairs of name and value, sorted by name.

| Rule | Why |
|---|---|
| a suffix match, not a list of remotes | a remote's name may hold a `/`, and one ref too many costs a miss while one too few serves a stale answer |
| case folded | git opens the loose `refs/remotes/origin/main` for `GOV_DEFAULT_BRANCH=MAIN` on Windows (probed 2026-12-27) |
| loose before packed | `git pack-refs` between the two reads then leaves the value in one of them |
| the value, not the file | packing a ref moves no answer, so it moves no key |
| `refs/replace` whole | a replaced object changes what the commit holds, and the whole of `packed-refs` covered the packed ones |
| no branch held, no key | `GOV_DEFAULT_BRANCH=main~1` resolves in git and names no ref, so its commit could move unseen |

`deriveGrammarKey(hit, common, files, local)` hashes the pairs and `local`. It drops `packed-refs` from the common dir's
files, the `refs/heads` line, and `refs/remotes` and `refs/replace` from the folders. Every other part stays, both
`reftable/tables.list` files among them. The variables come from `readGrammarVars()`: those of `GRAMMAR_KEY_VARS` this
process carries, less git's location ones, as sorted pairs of name and value. In a reftable clone the refs are neither
loose nor packed, and that file moves with every one of them. So step 5 lets such a clone keep its key, and it misses as
often as today.

### Whether there is a remote

`readConfigFiles(top)` returns `{ files, local }`. Its `git config --list --show-origin --name-only -z` already prints
every name. `local` is true where none is `remote.<name>.<variable>`. git lists a remote for any such variable, whatever
it is, and for none of the form `remote.pushDefault` (probed with git 2.56.1 on 2026-12-27).

On node a the local `main` moved 42 times between 2026-12-24 and 2026-12-27 and `origin/main` 17 times (PINNED
2026-12-27, from the reflogs), so holding the local branch in a clone with a remote would undo most of S1.

### Data model

One file per worktree and environment, in the folder where it is today, in one of two shapes. The `<id>` in its name is
cut from the sha1 of the toplevel and of `readGrammarVars()`, the same variables the key hashes. So a call under another
`GOV_*` or `GIT_*` value has a file of its own and never replaces an answer it could not use. The price is one small file
for each environment, an act's own among them.

`writeGrammarItem(file, item)` writes either shape, to `<file>.<pid>` and then by rename. It returns the text it wrote.
Where that fails it removes the temporary file, leaves the kept file as it was and returns an empty string.

```json
{"key": "<40 hex>", "files": ["<absolute path>"], "local": false, "value": "voluntary"}
{"key": "<40 hex>", "files": [], "local": true, "pid": 4242, "started": 1798400000000}
```

`key` stays first and `value` last, because the suite's arms cut the item at its first comma. `started` is
`Date.now()`, in milliseconds. `pid` is the process id of the call that wrote the item, which tells two calls of one
millisecond apart.

### The read

`readGrammar(hit, common)`:

1. Parse the file. Where its `key` equals `deriveGrammarKey(hit, common, kept.files, kept.local)`:
   a sound `value` is the answer; otherwise, where `started` is a number and `Date.now() - started` is at least 0 and
   under `GRAMMAR_HOLD_MS`, return undefined, which `main` reads as silence. Anything else, a throw included, is a miss.
2. Write the started item, its key derived with `files` empty and `local` true, and hold the text it wrote. A throw here
   is swallowed.
3. Go on as today: the config files, the key over them, the policy, the key again, and the kept item where the value is
   sound and the key did not move. It replaces the started item.
4. Where the value is sound and no kept item was written, because there is no key, the key moved or the write failed,
   remove the file, but only while its text is still the text of step 2. A throw here is swallowed too: the file is gone,
   or another process holds it open, and then the item stands until its hold ends.

The started item's key needs no process, so it is written before the first one. The configuration listing is itself
bounded at 4000 ms, and a run killed inside it would otherwise leave nothing. What that key lacks is the config files
only git can name. A change in one of those during a hold is seen when the hold ends. `local` true adds the local
branch, so a move of it ends the hold early, which costs one read.

`GRAMMAR_HOLD_MS` is 300000, pinned (F1). It has to exceed the pack's 10000 ms budget, since the age counts from the
start of a run that may use all of it.

A read that gave a sound value is over, so step 4 lets no started item of its own outlive it. The comparison is there
because another call may have put its answer or its own started item in the file since, and that one has to stand. A
refused or absent read leaves its item for the hold, so a refusal is asked again after five minutes and not on each
call. Both print nothing. Where a ref moved during such a read, the item's key no longer matches, so the next call reads.

### What it costs under `pushed-at-read`

A call made while another of the same worktree and environment reads the policy pushes nothing, and so does every such
call within the hold after a cut-off or refused read. The session's pushed list does not name those files, so a later
read of one pushes its note. If the kept item cannot be written after a read that gave a sound value, the started item
goes, and the next call reads the policy again. The silence follows only where that removal fails as well.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `readLandedRefs` | function in the hook | the lexicon's `js.function` cell (`--suggest`: OK) |
| `writeGrammarItem` | function in the hook | the lexicon's `js.function` cell (`--suggest`: OK) |
| `readGrammarVars` | function in the hook | the lexicon's `js.function` cell |
| `GRAMMAR_HOLD_MS` | constant in the hook | none |
| `local`, `pid`, `started` | fields of the kept item | none |

Each new function carries a doc comment. Each comment block the change touches stays within the line cap that "The
comment budget" of `help/annotations.md` states.

### Files touched (estimate)

- `tools/hooks/annotations-read.js`
- `tools/hooks/annotations-read.test.sh`
- `help/annotations.md`
- `memory/map/generated/symbols.json`, re-rendered because the hook gains functions

The suite's rows in the shell-role, spawn-idiom and self-test budget ledgers may need widening for the new arms. They
are shared files, so the main loop widens them.

### Bug classes

- `content-key-omits-a-supplied-input` — S1 takes inputs out of a key, and one too many serves a stale answer
- `remembered-state-used-past-its-own-expiry` — the started item has to be tested against its age on every use
- `fixture-plants-a-state-no-writer-makes` — the arms must get the started item from a killed run, not write one by hand
- `path-identity-compared-by-its-spelling` — the branch name and the ref on disk can differ in letter case
- `refusal-branch-with-no-arm` — step 5 has two throws, and each needs an arm
- `floor-left-below-the-arms-it-guards` — the suite's floor has to rise with the arms

### Alternatives rejected

- **Writing the started item after the configuration listing,** under the very key the kept item will have, as the brief
  words it. A run killed during the listing then leaves nothing, which is the waste this unit ends.
- **A second file for the started item.** It would need its own reader and cleanup. Within one environment a kept answer
  never has to outlive the start of the read that replaces it, and a call of another environment has its own file.
- **Removing the started item after a refused read, or removing it unread.** After a refusal, every call in a repository
  whose policy is refused would pay the read again. Unread, a call whose key moved would delete the answer or the hold
  another call had written since.
- **Finding the one landed ref in node.** It would be another copy of the remote ladder.
- **Registering the pack only where the policy arms it, or having the dispatcher ask.** The brief records why not.

## 5. Production-readiness checklist

- **security** — No new write path: the same folder, and a name whose one varying part is a hash. The hook removes that
  file only where it holds the text this call wrote. Ref names are matched and never joined into a path, bar the one
  local branch, whose file is only hashed, as today. A forged item can push or omit a note.
- **perf / scale** — A kept call lists the loose remote refs and reads one file per held ref, less than today. A
  machine too slow for the read loses one call per worktree, environment and hold.
- **error / empty / loading states** — An absent, torn or misshapen item is a miss. A clock set back makes the age
  negative, which is a miss too. A failed write of the started item leaves today's behaviour. A failed write of the kept
  item costs the next call a read, and only a failed removal after it leaves the hold.
- **observability** — The file is plain JSON, and `started` in it says that a read is running, was cut off or was refused,
  `pid` naming its process. Deleting it is safe and forces a read.
- **risks** — Under `pushed-at-read` a cut-off or refused read silences the hook in that worktree and environment for up to
  the hold, as the cost section states.
- **testing** — The criteria of §6 and the arms of §7.
- **migration** — None. The file's name changes with its `<id>`, so an old item is never read again. It stays, by the
  non-goal on old kept files.
- **user docs** — `help/annotations.md`, S6.

## 6. Acceptance criteria

The fixture is a repository made with `git init -b main` in a short folder under `%TEMP%`, holding `src/a.py` with one
note and a committed `.governance/policy.toml` that sets `annotations.grammar`. A probe pipes one hand-built
`PostToolUse` Read payload to `node tools/hooks/annotations-read.js`, with a new session id each time. "Pushes" means the
note's row is printed, and "silent" that nothing is. To "flip" a kept item is to rewrite its `value` in place to the
other of `pushed-at-read` and `voluntary`, so the next output shows whether the file or the policy answered. The cut-off
stage is a copy of the hook and `scratch-guard.js` beside a `policy` folder whose `policy-mirror.js` exports a
`readPolicy` that appends a line to a count file outside that folder and then kills its own process with `SIGKILL`.

- **AC1** — When a `pushed-at-read` fixture with a remote `origin`, whose refs are `main` and `topic`, has kept its
  answer and the item is flipped, the next call is silent after each of these in turn: `git update-ref` of
  `refs/remotes/origin/topic`, of a new `refs/remotes/origin/other`, and of `refs/heads/main`, and
  `git pack-refs --all`.
  Red when: the key holds a ref that cannot name the landed revision, as the hook at the base does, which pushes.
- **AC2** — When one of these moves the landed revision to a commit of the other value, the next call answers as the
  base's hook does on the same state: `git update-ref` of `refs/remotes/origin/main` while loose, the same with the new
  value packed by `git pack-refs --all` before the call, while one loose branch of a second remote,
  `refs/remotes/spare/main`, stands beside it and never moves, `git symbolic-ref refs/remotes/origin/HEAD` to
  `refs/remotes/origin/topic`, a move of that `topic` afterwards, `GOV_DEFAULT_BRANCH` naming `topic`, and, in a fixture
  with no remote, a move of `refs/heads/main` both loose and packed.
  Red when: `readLandedRefs` leaves out the target of a `HEAD`, or the packed value while the loose `spare/main` stands
  beside it. Without that loose branch a dropped packed value leaves no branch held, so nothing is kept and the policy
  answers correctly. A dropped local branch stays green here for the same reason, and the suite's kept-file assertion
  of TOOL-dLightToll-6 AC2 is what reds it.
- **AC3** — When the cut-off stage's hook runs twice over one fixture, the count file holds one line after both, the
  second call is silent with exit 0, and a script loaded with `node -r` that logs each `spawnSync` logs none in it.
  Red when: the started item is written after the read, or not at all, as at the base, where the count file holds two.
- **AC4** — When the first call of AC3 has been killed and `started` in the `annotations-grammar-<id>.json` it left is
  moved 300001 ms back, the next call adds a line to the count file. So it does with `started` moved an hour ahead, and
  with `started` untouched after a landed commit. With `started` moved 200000 ms back it adds none.
  Red when: the age is not tested, is tested one way only, or the key is not compared for a started item.
  - figure: the hold is PINNED, F1.
- **AC5** — When the hook runs in a fixture whose only branch is `trunk`, in one whose `refs/heads/main` is a symbolic
  ref to `trunk`, and with `GOV_DEFAULT_BRANCH=main~1`, no `annotations-grammar-` file is in `.git/gov` afterwards, and
  the output is the base's hook's on the same state.
  Red when: either throw of `readLandedRefs` is removed.
- **AC6** — When `grep -n 'five minutes' help/annotations.md` runs, it prints a line of the "What it keeps" item, and that
  item no longer says that a refused read is asked again on the next call or that every ref forces a read.
  Red when: the page still describes the base's hook.
- **AC7** — When `cmp` compares the output of the base's hook and the new one, each with nothing kept, over a Read, a
  Grep, a Bash and a PowerShell payload in a `pushed-at-read` fixture and in a `voluntary` one, each pair is equal.
  Red when: a whole read prints anything other than it does today.

## 7. Gates

`annotations-read self-test` · `scratch-guard self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `memory hygiene` · `docs`

New arm: tools/hooks/annotations-read.test.sh · covers AC1 · a flipped item outlives a move of another remote branch, of the local `main` beside a remote, and a pack; red over 7bc5c93dee · `FLOOR_ASSERTIONS` rises from 43 to 83 by the assertions of all the arms here
New arm: tools/hooks/annotations-read.test.sh · covers AC2 · a remote's `HEAD` pointed at another branch, that branch moved, and a landed ref packed beside one loose branch of a second remote, `spare/main`, whose value never moves; green over the base, which holds every ref, so it is staged by dropping the target rule and then the packed read, which stays green without the loose branch · the same floor
New arm: tools/hooks/annotations-read.test.sh · covers AC3 AC4 · a policy read that kills its own process, then a call inside the hold, one past it and one after a landed commit; red over 7bc5c93dee on the call inside the hold · the same floor
New arm: tools/hooks/annotations-read.test.sh · covers AC5 · a symbolic `refs/heads/main` and a `GOV_DEFAULT_BRANCH` naming no ref keep nothing; staged by removing each throw · the same floor
New arm: tools/hooks/annotations-read.test.sh · covers none · the landed commit replaced under `refs/replace` by one of the other value and that replacement taken away, once loose and once packed before the call; staged by dropping the `refs/replace` rule of `readLandedRefs` · the same floor
New arm: tools/hooks/annotations-read.test.sh · covers none · a policy read that is refused, then a call inside its hold, which reads no policy, and one past it, which does; staged by removing the started item after a refused read too · the same floor
New arm: tools/hooks/annotations-read.test.sh · covers none · an answer kept under one environment outlives a read killed under another `GOV_*` variable, and each environment's next call reads no policy; red over f15208ab3f · the same floor
New arm: tools/hooks/annotations-read.test.sh · covers none · a sound value that could not be kept, the configuration listing made to fail by a preload: two calls in turn both push and no item is left; red over f15208ab3f · the same floor
New arm: tools/hooks/annotations-read.test.sh · covers none · the landed ref moves during a read that answers: a second call that runs whole within that read keeps its answer, red over 9d68ba7d95, and with no second call no started item is left, staged by dropping the removal · the same floor

The suites on the leg line are there because their guards cover the hook's folder, and only the first reads this unit's
code. No pass runs them. The main loop sees each arm red by a direct check and names the held suites as owed. The ask
DEPL-dBlankedReceipt-10 records the first as red on the daily held job on 2026-12-19, so a red there is compared with
the base before it is taken for this unit's.

What the arms do not check: a run killed during the configuration listing, two calls at once but for one that runs whole
within the other's read, a rename that fails, a reftable clone, and the time a kept call takes.

## 8. Open questions

- **F1 — How long does a started item hold?** The brief says "a pinned hold" and gives no figure. (a) 300000 ms. (b)
  60000 ms. Both exceed the budget. On a machine that stays too slow, (a) loses at most one run's budget in five
  minutes and (b) one in each minute. Under `pushed-at-read` (a) can withhold notes for longer after a cut-off read. The brief
  accepts one such wait every five minutes for the unit beside this one, and `voluntary`, the default, has no note to
  withhold, so (a) is recommended.
  RESOLVED (agent, 2026-12-27, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-27 · initial draft, by the brief 2026-12-27-prompt-TOOL-aSparedStart-1-brief.
- rev-2 · 2026-12-28 · §2 S5 · §4 · §5 · §6 AC2 · §7 · folds four records.
  `2026-12-27-build-TOOL-aSparedStart-2-deviation-2`: the packed-ref arm keeps a loose branch of a second remote.
  `2026-12-27-build-TOOL-aSparedStart-2-deviation-5`: one kept file per worktree and environment, through
  `readGrammarVars`. `2026-12-27-build-TOOL-aSparedStart-2-deviation-6`: a sound value that was not kept leaves no
  started item. `2026-12-27-build-TOOL-aSparedStart-2-deviation-7`: a call removes only the started item it wrote, which
  now holds `pid`. §7 gains the arms of the two fix passes, and the floor is 83. No status, criterion label or criterion
  number moves.

## 10. Reuse audit

The seams are `tools/hooks/annotations-read.js#readGrammar`, `tools/hooks/annotations-read.js#deriveGrammarKey` and
`tools/hooks/annotations-read.js#readConfigFiles`, all of TOOL-dLightToll-6, which this unit extends in place. The policy
in a hook is read through the seam the scout record `2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md` names,
`tools/policy/policy-mirror.js#readPolicy`, unchanged. No existing seam fits the reading of loose and packed refs in
node: the hooks ask git, and a kept call may start no process.

Recall terms used: `python tools/memory-recall/query.py "why does annotations-read keep its policy answer and what happens when the policy read overruns the hook budget" --terms "annotations-read readGrammar deriveGrammarKey pushed-at-read landed policy ref packed-refs budget-ms overran hook kept key"`

It answered spec TOOL-dLightToll-6, whose security and risk rows accept that a fetch of any remote ref costs a full
read, and the ask TOOL-dLightToll-7, whose first medium is the missing symbolic-ref arm. Neither considered a read
that is killed. The code agreed with both.

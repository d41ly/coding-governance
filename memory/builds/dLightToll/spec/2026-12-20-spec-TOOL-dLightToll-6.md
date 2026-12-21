# TOOL-dLightToll-6 — the annotations hook keeps the landed grammar answer, keyed on every file it is read from

**Status:** CLOSED · rev-4 · 2026-12-21 · node d · Tier-2 · base 5de5f342 · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md) | log | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 |
| [2026-12-20-build-TOOL-dLightToll-1-baseline.md](../build/2026-12-20-build-TOOL-dLightToll-1-baseline.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 |
| [2026-12-20-build-TOOL-dLightToll-1-timings.md](../build/2026-12-20-build-TOOL-dLightToll-1-timings.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 |
| [2026-12-20-build-TOOL-dLightToll-6-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-6-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dLightToll-6-deviation-1.md](../build/2026-12-20-build-TOOL-dLightToll-6-deviation-1.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-6-deviation-2.md](../build/2026-12-20-build-TOOL-dLightToll-6-deviation-2.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-6-red-fix-1.md](../build/2026-12-20-build-TOOL-dLightToll-6-red-fix-1.md) | red-fix | — |
| [2026-12-20-build-TOOL-dLightToll-6-widen-3.md](../build/2026-12-20-build-TOOL-dLightToll-6-widen-3.md) | widen | — |
| [2026-12-20-build-TOOL-dLightToll-6-widen-6.md](../build/2026-12-20-build-TOOL-dLightToll-6-widen-6.md) | widen | — |
| [2026-12-20-build-TOOL-dLightToll-6-widen-8.md](../build/2026-12-20-build-TOOL-dLightToll-6-widen-8.md) | widen | — |
| [2026-12-21-build-TOOL-dLightToll-6-deviation-3.md](../build/2026-12-21-build-TOOL-dLightToll-6-deviation-3.md) | deviation | — |
| [2026-12-21-build-TOOL-dLightToll-6-deviation-4.md](../build/2026-12-21-build-TOOL-dLightToll-6-deviation-4.md) | deviation | — |
| [2026-12-21-build-TOOL-dLightToll-6-widen-10.md](../build/2026-12-21-build-TOOL-dLightToll-6-widen-10.md) | widen | — |
| [2026-12-21-build-TOOL-dLightToll-6-widen-9.md](../build/2026-12-21-build-TOOL-dLightToll-6-widen-9.md) | widen | — |
| [2026-12-20-prompt-TOOL-dLightToll-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-brief.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 |
| [2026-12-20-prompt-TOOL-dLightToll-1-fold.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-fold.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 |
| [2026-12-21-prompt-TOOL-dLightToll-6-1-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dLightToll-6-1-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLightToll-6-2-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dLightToll-6-2-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLightToll-6-3-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dLightToll-6-3-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLightToll-6-4-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dLightToll-6-4-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLightToll-6-fix.md](../prompts/2026-12-21-prompt-TOOL-dLightToll-6-fix.md) | research | — |
| [2026-12-21-prompt-TOOL-dLightToll-6-fold.md](../prompts/2026-12-21-prompt-TOOL-dLightToll-6-fold.md) | research | — |
| [2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md](../reviews/2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md) | diff-review | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 |

<!-- /gen:spec-records -->

## 1. Goal

`annotations-read.js` runs after every Read, Grep, Bash and PowerShell call. Each time it finds a bash
and asks it for the landed policy, to learn one value that almost never changes and that usually tells
it to do nothing. This unit keeps that value in a file, keyed on the bytes of everything it is read
from, so a call whose inputs have not moved costs little more than starting node.

## 2. Scope (IN)

- **S1** — `readGrammar(hit, common)` in `tools/hooks/annotations-read.js` answers
  `annotations.grammar` for the hook, and `main` calls it where it called `readPolicyValue`. It
  serves the kept answer where the key still matches, and otherwise reads the policy as today. What
  the hook prints does not change. Observed by AC1 and AC2.
- **S2** — The kept file: one per worktree, in the git common dir's `gov/` folder, in the shape §4
  gives. An item that is torn, misshapen or keyed on other inputs is a miss, and the read that follows
  writes a sound one. Observed by AC3, AC6 and AC9.
- **S3** — `deriveGrammarKey(hit, common, files)` hashes every input §4 lists, so a landed change of
  the value, or a change of which revision is the landed one, is seen on the next call. Observed by
  AC4.
- **S4** — Nothing is kept from a read that was refused or absent, from inputs that moved during the
  read, or from a repository whose key cannot be derived. Observed by AC5.
- **S5** — The time of a kept call, measured on node d against a bare node start and against the
  base's hook, and recorded in this build's folder. Observed by AC7.
- **S6** — The arms of §7 in `tools/hooks/annotations-read.test.sh`. Its `build_fixture` names the
  branch it creates `main`, because the arms rest on a landed revision and a fixture on another branch
  has none. Observed by AC2, AC3, AC4 and AC5, whose probes make the same observations directly.
- **S7** — The read hook section of `help/annotations.md` says the answer is kept, where, and when it
  is read again. Observed by AC8.

## 3. Non-goals (OUT)

- `readPolicyValue`, `tools/hooks/scratch-guard.js` and the policy kit stay as they are. A write gate
  reads the policy in full on every call, because a wrong answer there admits a write.
- No edit of the `resolve_bash_js` block in the hook, a gated copy.
- No faster lookup. Under `pushed-at-read` the hook still finds a bash and runs the lookup after the
  kept answer, at today's cost.
- No cleanup of old kept files, in `gov/` or a `grammar-<id>.json` a rev-2 build left in `annotations/`.
  The pushed lists in `annotations/` have none either.
- No descriptor edit. The unit adds no file to the kit, so the rows of `tools/hooks/kit.toml` stand.
- No second key in the file. `annotations.grammar` is the one value this hook reads.

### Edges

- **consumes-from** external — `readPolicyValue` and `resolveKitDir`, which
  `tools/hooks/scratch-guard.js` exports today, and the policy kit's order for finding the landed
  revision.

## 4. Design

### Where the answer comes from today

| Fact | Where |
|---|---|
| The hook asks for the policy before it looks at the session id | `tools/hooks/annotations-read.js@06b16686:169` |
| The answer is `{ value }`, `{ absent }` or `{ refused }`, and never a throw | `tools/hooks/scratch-guard.js#readPolicyValue` |
| The landed revision is found by a shell script run under a bash found by trial | `tools/policy/policy-mirror.js#readLandedRevision`, `tools/policy/policy-mirror.js#resolveBash` |
| The remote is `GOV_REMOTE`, else the current branch's configured remote, else the only one | `tools/policy/policy-shim.sh@46304007:34` |
| The branch is `GOV_DEFAULT_BRANCH`, else what the remote's HEAD names, else `main` | `tools/policy/policy-shim.sh@46304007:66`, `tools/policy/policy-shim.sh@46304007:258` |
| With no remote at all, the landed ref is the local branch | `tools/policy/policy-shim.sh@46304007:258` |
| The mirror and its inputs are read as blobs of that revision | `tools/policy/policy-mirror.js#readMirrorAt` |
| A mirror that is absent, stale or lacks the key sends the read to `policy.py` | `tools/policy/policy-mirror.js#readPolicy` |
| `policy.py` reads its catalogue and presets from the kit folder in the working tree | `tools/policy/policy.py#read_revision`, `tools/policy/policy.py#load_catalogue` |

So the answer is fixed by three things: which commit is the landed one, that commit's content, and the
policy kit's files. The commit's content cannot move under its sha. The key therefore covers what
chooses the commit, the refs that name it, and the kit.

### The file

`<common dir>/gov/annotations-grammar-<id>.json`, where `<id>` is the first 16 hex digits of the SHA-1
of the worktree's toplevel path:

```json
{"key": "<40 hex>", "files": ["<absolute path>", "..."], "value": "voluntary"}
```

The `gov-index` kind homes every entry of `gov/` on every branch
(`tools/memory-tree/record-kinds.toml@5de5f342:708`), so neither the file nor its temporary copy adds a
top-level entry to the common dir that a branch's record-kinds pocket arm could refuse.

There is one file per worktree because the current branch is an input. One shared file would be
replaced by every worktree in turn, and worktrees in use together would each miss on every call.

`files` holds the git config files the read found, as git itself names them. The hook cannot know that
list without asking git, since a config can include others and the system file sits where git was
installed. It asks once, on a miss, and a later call hashes the stored list. The list is part of the
key, so a changed list is a miss.

### The key

A SHA-1 over these parts, in this order. Each file adds its path, its length or the word `absent`, and
its bytes, so a file that appears or vanishes moves the key.

| Part | Why it is an input |
|---|---|
| the toplevel path | the kit's place is taken relative to it |
| each variable named `GOV_*` or `GIT_*`, except those in `GIT_LOCATION_VARS`, and `HOME`, `HOMEDRIVE`, `HOMEPATH`, `USERPROFILE`, `XDG_CONFIG_HOME`, names in upper case, sorted | the remote ladder, git's config and git's search for the repository read them |
| the list `files`, then each of them | remotes, the current branch's remote, and git's own settings |
| `.gitconfig` and `.config/git/config` under `HOME` and `USERPROFILE`, `git/config` under `XDG_CONFIG_HOME`, and the files `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` name | a config file absent at the read and created later |
| the worktree's own `HEAD`, `config.worktree` and `reftable/tables.list` | the current branch |
| the common dir's `config`, `packed-refs` and `reftable/tables.list` | remotes and every packed ref |
| `refs/heads/<branch>`, the branch being `GOV_DEFAULT_BRANCH` or `main` | the landed ref where there is no remote |
| every file under the common dir's `refs/remotes`, `refs/replace`, `remotes` and `branches` | the landed ref, the remote's HEAD, a replaced object, and git's two old homes of a remote |
| every file directly in the policy kit's folder | the reader's code, and the catalogue and presets `policy.py` reads |

A path a variable holds goes through `buildNativePath` first, because a hook started from Git Bash
carries `HOME` as `/c/Users/<name>`.

`resolveKitDir('policy', 'policy-mirror.js', __dirname)` gives the kit's folder. It throws where no
policy kit is installed, and then there is no key.

A ref file other than a `HEAD` whose bytes open with `ref:` also gives no key. Such a ref points at
another ref that the key may not hold.

### The read

`readGrammar(hit, common)`:

1. Parse the kept file. If its `value` is a non-empty string and its `key` equals
   `deriveGrammarKey(hit, common, kept.files)`, return the value. Any throw on the way is a miss.
2. Ask `readConfigFiles(top)` for the config files: one `git config --list --show-origin --name-only -z`
   in the toplevel, without the location variables, keeping each origin that opens with `file:`, made
   absolute, sorted and once. Derive the key over them. A throw leaves the key empty.
3. Read the policy with `readPolicyValue('annotations.grammar', hit.toplevel)`, as today.
4. If the key is empty or the value is not a non-empty string, return the value and keep nothing.
5. Derive the key again. If it moved, return the value and keep nothing, because a fetch during the
   read could otherwise file the new answer under the old inputs.
6. Write the item to `<file>.<pid>` and rename it over the kept file. If that fails, remove the
   temporary file, and the next call reads again.

`main` runs its session id and common dir checks before `readGrammar`, where it ran them after the
policy read. Either failing has always meant silence, so nothing printed moves. A throw anywhere is
still silence and exit 0.

### What the key does not see

- A system config file, or the target of an include, that did not exist at the read and appears later,
  or that existed and held no key at the read. `git config --list` names a file once per key it
  holds, so a file holding none is never in `files`. Either is seen when any other input moves.
- `PATH`. A different git, bash or python on it could be refused where the kept one answered. The push
  itself still needs a bash, so a machine that lost its bash prints nothing, as today.
- An object deleted from the repository while the ref naming it stays.
- A file written by hand with the right key and a wrong value.

Each can only push a note that was not asked for or omit one. No gate and no write guard reads this
file.

### Cost

Measured on node d on 2026-12-20, PINNED, with other sessions loading the machine. The figures come
from a throwaway copy of the hook holding this design.

| What | Time |
|---|---|
| deriving the key over this repository, 29 files and 1.07 MB (PINNED, 2026-12-20), most of it the policy kit | 4.4 to 8.6 ms |
| a kept call under `voluntary`, in a fixture repository | 157 to 177 ms |
| a bare `node -e 0`, run in turn with those calls | 102 to 148 ms |

The baseline record holds the same comparison from a quieter machine, for a prototype that hashed fewer
inputs.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `readConfigFiles` | function in the hook | the lexicon's `js.function` cell (`--suggest`: OK) |
| `deriveGrammarKey` | function in the hook | the lexicon's `js.function` cell (`--suggest`: OK) |
| `readGrammar` | function in the hook | the lexicon's `js.function` cell (`--suggest`: OK) |
| `annotations-grammar-<id>.json` | file in the git common dir's `gov/` folder | none |

### Files touched (estimate)

- `tools/hooks/annotations-read.js`
- `tools/hooks/annotations-read.test.sh`
- `help/annotations.md`
- `memory/map/generated/symbols.json`, re-rendered because the hook gains functions
- this unit's acceptance ledger under `memory/builds/dLightToll/build/`, which holds the AC7 timings

Three shared rows are left to the close: the suite's row in `memory/project/shell-role.txt`, whose
code-line count the new arms pass; its row in `tools/run-gates/selftest-budgets.txt`, whose estimate
predates them; and its `pure-fn-subst` row in `memory/project/spawn-idiom-sites.txt`, whose site
count the AC9 arm's `read_kept_path` command substitution raises. AC8 admits no other file under
`tools/`, and other passes of the build may run beside this one, so a shared ledger is the main loop's
to widen. The figures are in `2026-12-20-build-TOOL-dLightToll-6-deviation-2` and
`2026-12-21-build-TOOL-dLightToll-6-deviation-3`.

### Alternatives rejected

- **Keeping the file in `annotations/`, beside the pushed lists,** as rev-2 did. The common dir is
  shared by every worktree, and a branch whose `record-kinds.toml` registers no `annotations/` home
  reds its record-kinds leg on the folder each call creates.
- **One file for all worktrees,** as the prototype keeps. Its key holds the worktree's path and `HEAD`,
  so two sessions in two worktrees replace each other's answer on every call.
- **Keying on `~/.gitconfig` and the repository's config alone,** as the prototype does. This machine's
  global config includes another file on a condition, and git reads a system file too. A remote set in
  either would go unseen.
- **Keeping nothing where a config has an include.** Simpler, but node d's own global config has one,
  so the hook would stay slow on the machine the unit is for.
- **Hashing only `policy-mirror.js` and `policy-shim.sh`,** as the prototype does. With no fresh mirror
  the answer comes from `policy.py` and the catalogue, so an edit to either would go unseen. Hashing
  the whole folder took about 2 ms.
- **Trusting a file's time and size.** Cheaper to compute, but a checkout can restore both.
- **Finding the landed revision in node.** It would be a second copy of the remote ladder, which the
  shell script and `policy.py` already hold as gated copies.

## 5. Production-readiness checklist

- **security** — The write goes to a fixed folder under the git common dir, under a name made of hex
  digits, so no input reaches the path. The file holds file paths and one policy value, and no
  variable's value, since those enter only the hash. A forged item can at most push a note or omit one.
- **perf / scale** — The cost grows with the loose refs under `refs/remotes` and the size of
  `packed-refs`. A fetch that moves any remote ref costs one full read in each worktree.
- **error / empty / loading states** — An absent, torn or foreign file reads the policy. A failed write
  leaves the old file. A refused read is silent, as today, and is asked again on the next call.
- **observability** — The kept file is plain JSON. Deleting it is always safe and forces a read.
- **risks** — The cases under "What the key does not see".
- **testing** — The arms in §7, each seen red first.
- **migration** — None. The first call in each worktree writes its file.
- **user docs** — The read hook section of `help/annotations.md`, S7.

## 6. Acceptance criteria

The fixture is a repository made with `git init -b main` in a short folder under `%TEMP%`, holding
`src/a.py` with one note and a committed `.governance/policy.toml` that sets `annotations.grammar`. A
probe pipes one hand-built `PostToolUse` payload to `node tools/hooks/annotations-read.js`. Each call
uses a fresh session id, because a path is pushed once per session. The kept file is
`.git/gov/annotations-grammar-<id>.json` in the fixture. "Pushes" means the note row of `src/a.py` is
printed, and "silent" means nothing is. The spy is a script loaded with `node -r` that logs each
`spawnSync` call and passes it on.

- **AC1** — When a Read, a Grep, a Bash and a PowerShell payload each run over a `pushed-at-read`
  fixture and over a `voluntary` one, `cmp` finds the output of three runs equal: the base's hook, its
  bytes at `5de5f342` saved to a scratch folder with the kits it needs beside it, the new hook with no
  kept file, and the new hook with one.
  Red when: the kept path changes what is printed, or the reordered checks in `main` do.
- **AC2** — When a second call runs in the `voluntary` fixture, the spy logs no process, and the first
  call logged at least one. When the `value` in a `pushed-at-read` fixture's
  `annotations-grammar-<id>.json` is rewritten in place to `voluntary`, the next call is silent, which
  shows the file is what answered.
  Red when: the hook asks for the policy although the key matches.
- **AC3** — When a `pushed-at-read` fixture's `annotations-grammar-<id>.json` is replaced in turn by an
  item with another key and the value `voluntary`, by an item with that value and no key, and by the
  first half of a sound item, each next call pushes and leaves a sound item behind.
  Red when: the key comparison is removed, or a parse error escapes `readGrammar`.
- **AC4** — When one input moves between two calls, the second call answers as the base's hook does on
  the same state, and the item's `key` in `annotations-grammar-<id>.json` differs wherever one is kept.
  The moves are: a commit on `main` that changes the value; `git update-ref` back to the commit before
  it; that commit amended; `git pack-refs --all`; `git remote add` with a ref of that remote naming
  another commit; `git symbolic-ref HEAD` to another branch; `GOV_DEFAULT_BRANCH` naming a branch with
  another value; a remote added to a file the global config includes; and a byte appended to
  `catalogue.toml` in a copied policy kit.
  Red when: `deriveGrammarKey` leaves that input out.
  - fixture: the hooks, policy and memory-tree kits copied side by side for the last move, and
    `GIT_CONFIG_GLOBAL` naming a scratch file for the one before it.
- **AC5** — When the hook runs in a fixture whose only branch is `trunk`, in one whose `refs/heads/main`
  is a symbolic ref, and beside a copied kit layout with no policy kit, `ls .git/gov` shows no
  `annotations-grammar-` file, or the folder is absent. The base's hook and the new one print the same
  bytes in all three.
  Red when: a refused or absent read is kept, or the symbolic ref is hashed as if it named a commit.
- **AC6** — When two linked worktrees of one fixture, on two branches, are called in turn twice,
  `.git/gov` holds two `annotations-grammar-` files and the spy logs no process in the second round.
  Red when: the worktrees share one file.
- **AC7** — When a kept call under `voluntary` and a bare `node -e 0` are timed in turn ten times on
  node d, the median of the first is at most 100 ms above the median of the second. Both medians, and
  the base's hook timed the same way, are written to a record under `memory/builds/dLightToll/build/`.
  Red when: a process is started on the kept path.
  - figure: the limit is PINNED; the medians are DERIVED at the observation.
- **AC8** — When `grep -n 'gov/annotations-grammar-' help/annotations.md` runs, it prints a line of the
  read hook section. `git show --stat` of the unit's commit names no file under `tools/` but the hook
  and its suite, and that commit's diff of the hook has no line inside the `resolve_bash_js` markers.
  Red when: the page is not updated, or the unit edits a file or a block it must leave alone.
- **AC9** — When one call runs in a fresh `voluntary` fixture, the kept file exists in `.git/gov` and
  `ls -a .git` lists no `annotations` entry. `git show --stat` of the commit that moves the file names
  no file under `tools/` but the hook and its suite.
  Red when: the hook keeps its answer in `annotations/`, as the hook at `5f8249fcae` does on the same
  call, or the move edits another file under `tools/`.

## 7. Gates

`annotations-read self-test` · `scratch-guard self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `memory hygiene` · `record-kinds`

New arm: tools/hooks/annotations-read.test.sh · covers AC2 AC3 · a kept answer rewritten in place, then a stale item, an item with no key and a cut item; staged by removing the key comparison, then by moving the parse out of its `try` · `FLOOR_ASSERTIONS` rises from 18 by the assertions the arms add
New arm: tools/hooks/annotations-read.test.sh · covers AC4 · a landed commit that changes the value, the ref moved back, a remote added and `GOV_DEFAULT_BRANCH` set; staged by leaving out the matching part of the key · the same floor
New arm: tools/hooks/annotations-read.test.sh · covers AC5 AC6 · a fixture with no landed branch, and two worktrees called in turn; staged by dropping the value check, then by a fixed file name · the same floor
New arm: tools/hooks/annotations-read.test.sh · covers AC9 · one call under `voluntary` keeps its answer in `gov/` and creates no `annotations` entry; staged by the rev-2 path `annotations/grammar-<id>.json` · the same floor

The self-test legs on that line are there because their guards cover the hook's folder, and only the
first reads this unit's code. They are suites, so no pass runs them. The main loop sees each new arm
red and then green by a direct check, and names the suites' runs as owed until the owner types a
`slow suites:` line. `record-kinds` runs over the working tree after a kept call, for AC9.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from `2026-12-20-prompt-TOOL-dLightToll-1-brief` item 6 and the
  prototype in `2026-12-20-build-TOOL-dLightToll-1-baseline`, grounded at `5de5f342`.
- rev-2 · 2026-12-20 · §4 · folds `2026-12-20-build-TOOL-dLightToll-6-deviation-1`, the key also
  does not see a config file that exists and holds no key, and
  `2026-12-20-build-TOOL-dLightToll-6-deviation-2`, Files touched gains the acceptance ledger and
  leaves the suite's shell-role and budget rows to the close.
- rev-3 · 2026-12-21 · §2 §3 §4 §6 §7 §10 · fix pass from `2026-12-21-prompt-TOOL-dLightToll-6-fix`:
  the kept file moves from `annotations/grammar-<id>.json` to `gov/annotations-grammar-<id>.json`,
  because a top-level `annotations/` entry in the shared common dir reds record-kinds on a branch that
  homes none; AC2 to AC6 and AC8 read the new path, AC9 observes the move, and §7 gains its arm and
  `record-kinds`.
- rev-4 · 2026-12-21 · §4 · folds `2026-12-21-build-TOOL-dLightToll-6-deviation-3`: Files touched
  leaves a third shared row to the close, the suite's `pure-fn-subst` row in
  `memory/project/spawn-idiom-sites.txt`, which the AC9 arm's command substitution raises.

## 10. Reuse audit

The seam extended is `main` in `tools/hooks/annotations-read.js`, at its one policy read, with the
readers `tools/hooks/scratch-guard.js` already exports: `readPolicyValue`, `resolveKitDir`,
`resolveCommonDir` and `buildNativePath`. The file joins the common dir's `gov/` folder, whose entries
the `gov-index` kind already homes; the pushed lists stay in `annotations/`. No existing seam fits the
store itself: `tools/memory-tree/history_store.py` is Python and keys an item on a commit, and starting
Python costs more than this unit saves. The nearest precedent is TOOL-aMeasuredDrag-5, where another
hook finds the common dir by reading files so that it starts no process.

A throwaway copy of the hook with this design ran on node d on 2026-12-20 against a fixture. It pushed
on a cold call and on a kept one, went silent after a commit that set `voluntary`, read again past a cut
item and an item with another key, and followed an added remote and `GOV_DEFAULT_BRANCH`.

The same probe found that the suite's `build_fixture` depends on the machine. Where
`init.defaultBranch` is `master`, as node d's system config has it, the fixture has no `main`, the
policy read is refused, and the base's hook pushes nothing. Renaming the branch to `main` made it push.
S6 fixes that for the arms. DEPL-dBlankedReceipt-10 records the suite red on the daily job, and whether
this is the cause there was not checked.

`gen_build_index.py --asks --path` over the hook and its suite lists no open ask for this cost.

Recall terms used: annotations-read hook policy-mirror landed revision readPolicyValue cache key common dir stale mirror packed-refs latency

# TOOL-aKindredCheckout-1 — the policy mirror's reader finds the kit's place across the worktrees of one repository

**Status:** CLOSED · rev-2 · 2026-12-24 · node a · Tier-2 · base ff414327 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aKindredCheckout-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aKindredCheckout-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aKindredCheckout-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aKindredCheckout-1-agent-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aKindredCheckout-1-deviation-1.md](../build/2026-12-23-build-TOOL-aKindredCheckout-1-deviation-1.md) | deviation | — |
| [2026-12-23-prompt-TOOL-aKindredCheckout-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aKindredCheckout-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aKindredCheckout-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aKindredCheckout-1-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aKindredCheckout-1-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aKindredCheckout-1-6-builder.md](../prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-6-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aKindredCheckout-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-brief.md) | research | — |
| [2026-12-23-prompt-TOOL-aKindredCheckout-1-fix-brief.md](../prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-fix-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-aKindredCheckout-1-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aKindredCheckout-1-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aKindredCheckout-1-4-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aKindredCheckout-1-4-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aKindredCheckout-1-fold.md](../prompts/2026-12-24-prompt-TOOL-aKindredCheckout-1-fold.md) | research | — |
| [2026-12-23-review-TOOL-aKindredCheckout-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-aKindredCheckout-1-closing-diff-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

`readPolicy` takes the kit's place as its own directory relative to the repository it reads. Where the
reader runs from another worktree of that repository, no commit holds that path, so a fresh mirror
reads stale and two fallback reads run. This unit takes the place from the reader's own checkout when
both are worktrees of one repository, so the spawn guard finishes inside its budget there.

## 2. Scope (IN)

- **S1** — In `tools/policy/policy-mirror.js`, `readPolicy` derives `kitRel` from the top of the
  checkout that holds `__dirname` when that checkout and `repo` share one git common dir, in both
  directions: the primary checkout over a worktree, and a worktree over the primary checkout.
  Observed by AC1.
- **S2** — Every comparison that makes a mirror stale or absent stays as it is, so a mirror whose
  recorded blob differs at the landed revision still reads stale across worktrees. Observed by AC2.
- **S3** — A reader that shares no common dir with `repo`, or that lies in no repository, keeps the
  relative path of today: a separate clone, a nested clone, a submodule and a plain copy. Observed by
  AC3, whose case is the separate clone. The other three take the same branch of one comparison.
- **S4** — The reader's header, step 1 of its evaluation order, and the README's paragraph
  "Read from the landed blob only." state the rule as built. Observed by AC4.
- **S5** — One outcome case, `mirror-linked-worktree`, in `tools/policy/check_policy.py`, holds the
  fresh side, the stale side, the separate clone, and a link outside the repository to its kit
  directory. Its README line sits beside its siblings'. Observed by AC1, AC2, AC3 and AC4. No
  criterion names the link's read, which the case itself holds.
- **S6** — The builder reports the reader's time and the spawn guard's time before and after, on this
  node, for a reader in one checkout over another worktree. Observed by AC5.

## 3. Non-goals (OUT)

- Raising a hook budget, or changing what any guard refuses.
- Changing the stale rule, the absent rule, or what `policy-file.on-invalid` does.
- Caching a policy read, between processes or within one.
- Speeding up `policy-shim.sh landed`, the largest part of a fresh read.
- Editing the readers §4 "Other readers" names. None has this fault.
- Moving the reader to the kit prefix for every caller. §4 "Alternatives rejected" says why.
- A hand edit of `KIT_POLICY_VERSION`. The lander mints kit versions at the landing.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| `kitRel` is `path.relative` of the real path of `repo`'s top and the real path of `__dirname` | `tools/policy/policy-mirror.js#readPolicy` |
| `kitRel` is used in one place, to spell the catalogue's and the preset store's paths at the landed revision | `tools/policy/policy-mirror.js#readMirrorAt` |
| A path the revision lacks gives a null id, which differs from the recorded id, so the mirror is stale | `tools/policy/policy-mirror.js#readMirrorAt` |
| A stale mirror costs two shim reads, `policy-file.on-invalid` and then the key | `tools/policy/policy-mirror.js#readPolicy` |
| The render that records those paths spells them by the kit's prefix in its own checkout | `tools/policy/policy.py#derive_kit_rel` |
| The spawn guard reads `prompts.author` and `runtime.agents-in-flight` through this reader | `tools/roles/spawn-guard.js#resolvePromptsAuthor`, `tools/roles/spawn-guard.js#checkSettingsInForce` |

So the writer and the reader of the mirror answer one question two ways, and they agree only while the
reader sits in the checkout it reads.

### The rule

One new function, `readCheckout(dir)`, runs `git rev-parse --show-toplevel --git-common-dir` in `dir`
through the file's `runGit`. It returns `{ top, common }`, or null where git exits other than 0.
`common` is the real path of git's second line resolved against the real path of `dir`. Git prints
that line relative to the real directory in a primary checkout, and absolute in a linked worktree.
Where `dir` is a link to a subdirectory, a climb from the link's own place would miss the repository.

`readPolicy` then changes in three places:

1. `readCheckout(repo)` replaces today's `--show-toplevel` call. A null is today's refusal, its text
   unchanged, and `top` stays git's first line.
2. `readCheckout(__dirname)` gives the reader's own checkout. A null means the reader is in no
   repository.
3. The left side of the `path.relative` call is the reader's own `top` where both `common` values are
   equal, and `repo`'s `top` otherwise. The right side, the real paths on both sides and the
   separator fold stay.

`readLandedRevision`, `readMirrorAt` and every fallback read keep `repo`'s `top`, so the revision and
the blobs still come from the repository the caller named. The name `at` is already bound later in
`readPolicy`, so the new local takes another.

A read-only probe ran today's rule and this one over eight layouts of a scratch repository whose kit
sits at `kits/policy`. PINNED 2026-12-23, git 2.56.1.windows.1:

| Reader over repository | Today | This rule |
|---|---|---|
| primary over primary | `kits/policy` | `kits/policy` |
| worktree over itself | `kits/policy` | `kits/policy` |
| primary over worktree | `../../../kits/policy` | `kits/policy` |
| worktree over primary | `.claude/worktrees/w/kits/policy` | `kits/policy` |
| the primary's reader named in the wrong letter case, over worktree | `../../../kits/policy` | `kits/policy` |
| nested clone over primary | `nested/kits/policy` | the same |
| submodule over its superproject | `sub/kits/policy` | the same |
| plain copy outside over primary | `../outside/kits/policy` | the same |

### Why no stale mirror can read fresh

The rule changes which path is looked up at the landed revision, never what is compared. A wrong path
yields a null or another file's id, and either differs from the id the mirror records. Where the
reader's checkout holds the kit at a path the landed revision does not, a branch that moved the kit
for example, the mirror reads stale and the fallback answers, as today.

### Other readers

The brief asks for every other reader that derives a kit path this way. The fault needs a path that is
relative to one checkout, derived from the reader's own directory, and looked up in a commit.
`git grep -n "path.relative("` and `git grep -nE "cat-file|ls-tree"` over the JavaScript under
`tools/` found one file that does all three, `tools/policy/policy-mirror.js`. These derive a relative
path from their own directory or the policy kit's, and are not the fault:

| Reader | What the path is for | Verdict |
|---|---|---|
| `tools/runtime/stop-guard.js#renderBlock` | a command printed for the session | not the fault: `../../../tools/runtime` resolves from the root it is relative to |
| `tools/process-monitor/procmon-hook.js` | the printed `reap.py` command | not the fault, for the same reason |
| `tools/workflows/script-views.js#resolveHarnessName` | the file a deny message names | not the fault, for the same reason |
| `tools/roles/spawn-guard.js#checkSettingsInForce` | the printed `policy.py settings --write` command | not the fault, for the same reason |

### The case

`mirror-linked-worktree` is one more branch of `run_mirror_landed`, with one row in `CASES`. It reuses
the fixture that function builds. Its steps, in order:

1. Land a limit of 2 with its fresh mirror, by the two `set_landed` calls `mirror-worktree-loosened`
   makes.
2. Add a detached worktree at `.claude/worktrees/w`, which carries its own copy of the kit.
3. Read `runtime.agents-in-flight` with `--explain`, the primary's reader over the worktree and the
   worktree's over the primary. Each must print `2` with no `mirror stale at` and no `mirror absent at`.
4. Clone the bare remote into a directory of its own and read from the clone's kit over the scratch
   repository. It must print `2` with `mirror stale at <L8>`, today's answer.
5. Make a link in the clone's scratch directory, outside the scratch repository, to that repository's
   kit directory: a junction on Windows, a symlink elsewhere. The primary's reader over the link must
   print `2` with no `mirror stale at` and no `mirror absent at`. The link is removed right after.
6. Append a comment line to the kit's `presets.toml`, then stage, commit and push that file alone,
   since `git add -A` would stage the worktree. The primary's reader over the worktree must print `2`
   with `mirror stale at <L8>`. The store is reached only through `kitRel`, so this side fails if the
   path stops being compared.

The clone is removed with the other scratch directories. The function's closing `arm_mirror_landed`
call runs as it does for the siblings.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `readCheckout` | function, `tools/policy/policy-mirror.js` | the lexicon's `js.function` cell (`--suggest`: OK) |
| `mirror-linked-worktree` | case name, `tools/policy/check_policy.py` | none |

### What it does not check

- That the two checkouts hold the kit at the same path. A difference reads stale, which is safe.
- That the reader's own code equals the landed one. A reader on an old branch still compares its own
  list of inputs, as today.
- A nested clone, a submodule and a plain copy have no arm. The table above is their one observation.

### Files touched (estimate)

- `tools/policy/policy-mirror.js`
- `tools/policy/check_policy.py`
- `tools/policy/README.md`
- `memory/map/generated/symbols.json`

The last is generated. It is re-rendered because `readCheckout` is a new function.

### Alternatives rejected

- **`git rev-parse --show-prefix` in `__dirname` for every reader.** It is the Python side's rule and
  one call shorter. It would also change the answer of a separate clone, which the brief holds to its
  behaviour at BASE. Its prefix keeps the letter case the reader was named by, so a miscased path
  would read stale, where the real path does not.
- **Reading a `../` prefix as the sign of the fault.** The worktree over the primary checkout yields a
  path with no `..`, and is just as wrong.
- **`--path-format=absolute`.** One `path.resolve` from the real path of `dir` does the same and needs
  no newer git.
- **Asking git once per process for the reader's own checkout.** One call took 239 to 489 ms on this
  loaded node, PINNED 2026-12-23, against 7 seconds or more for a fresh read.

## 5. Production-readiness checklist

- **security** — No new write path and no new input. The two paths passed to git are a working
  directory, never an argument. The landed blobs stay the only policy source.
- **perf / scale** — One more git call per read, and two shim reads fewer where the reader sits in
  another worktree.
- **error / empty / loading states** — `repo` in no repository refuses with today's text. The reader
  in no repository takes today's path.
- **observability** — `--explain` already prints `mirror stale at <L8>`, which tells the two answers
  apart.
- **risks** — A mirror read fresh that should be stale. §4 says why the rule cannot cause it, and AC2
  watches it.
- **testing** — One case, §7, seen red on the reader at BASE. It makes five reads. The four
  other than the link's took 40 seconds in a scratch run, PINNED 2026-12-23, inside the leg's
  declared ceiling. No time is recorded for the five.
- **migration** — None. No stored shape changes, and reverting the commit restores today's reader.
- **user docs** — N/A — no page under `help/` names the reader or its rule. The kit README is S4.

## 6. Acceptance criteria

The first three criteria read the lines one command prints, run from the repository's top:
`python tools/policy/check_policy.py --fixture mirror-linked-worktree`, the one new case and no other.

- **AC1** — When `check_policy.py --fixture mirror-linked-worktree` runs, the primary's reader over the
  worktree and the worktree's reader over the primary each print `2`, and neither reason holds
  `mirror stale at`. The builder writes the case before S1 and sees both lines WRONG on the reader at
  BASE.
  Red when: `kitRel` is taken relative to `repo`'s top for a reader in another worktree.
- **AC2** — When the same run lands a change to `presets.toml` alone, the primary's reader over the
  worktree prints `2` with a reason holding `mirror stale at` and the new landed revision's first eight
  characters.
  Red when: the preset store's id is no longer compared at the path `kitRel` spells.
- **AC3** — When the same run reads from a separate clone over the scratch repository, the clone's
  `policy-mirror.js` prints `2` with a reason holding `mirror stale at`, on the reader at BASE and on
  the built one alike.
  Red when: the common dirs are not compared, so any reader's own prefix is used.
- **AC4** — When `grep -c "common dir" tools/policy/policy-mirror.js tools/policy/README.md` runs, each
  file prints at least 1, where each prints 0 at BASE. `grep -c "mirror-linked-worktree"
  tools/policy/README.md` prints at least 1.
  Red when: the header's step 1 or the README still says only "relative to it".
- **AC5** — When `node <reader>/tools/policy/policy-mirror.js get prompts.author --repo <this worktree>
  --explain` and `node <reader>/tools/roles/spawn-guard.js` are timed, with `<reader>` a scratch
  worktree detached at BASE and then the same worktree with the built `policy-mirror.js` copied in, the
  unit's record holds both times for both programs. The second reader run holds no `mirror stale at`,
  and the guard admits the same payload in both runs.
  Red when: the built reader still falls back, so the two guard times do not differ by its two reads
  per key.
  cost: one scratch worktree of this repository, then about two minutes of reads.
  fixture: the guard's stdin is an `Agent` payload whose `cwd` is this worktree and whose prompt and
  description are those of a handoff already rendered under this build's `prompts/`.
  figure: the times are DERIVED at observation. At BASE the primary checkout's guard took 35.9 and
  38.5 seconds over this worktree against a budget of 30, and this worktree's own guard 19.8 seconds,
  PINNED 2026-12-23 under load. No threshold is set, since the machine's load moves every figure.

## 7. Gates

`policy check` · `policy fixtures` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

New arm: tools/policy/check_policy.py · covers AC1 AC2 AC3 · the reader at BASE under the new case, both cross-worktree lines WRONG · none

The held suites are named as owed and do not run here. The `policy fixtures` leg is one, and the case
is observed alone.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-24 · §2 S5 · §4 The rule, The case, Alternatives rejected · §5 testing · folds
  `2026-12-23-build-TOOL-aKindredCheckout-1-deviation-1`: `common` is resolved against the real path of
  `dir`, and the case makes a fifth read, over a link outside the scratch repository to its kit
  directory, which must be fresh. No status, criterion label or criterion number moves.

## 10. Reuse audit

The seam extended is `readPolicy`'s own git call through `runGit`, in `tools/policy/policy-mirror.js`,
and the arm extends `run_mirror_landed` over `build_landed_repo` in `tools/policy/check_policy.py`. No
reuse scout record exists for this unit. For the checkout lookup itself no existing seam fits.
`readCommonDir` in `tools/runtime/gate-guard.js` and `resolveCheckoutRoot` in
`tools/roles/spawn-guard.js` each answer half of it, and both live in other kits. The policy kit is
copy-installed and declares neither, and its reader must load where they are absent. The rule itself is
the one `derive_kit_rel` in `tools/policy/policy.py` already holds for the render. The recall query
returned KICK-dKeptSession-40, KICK-dKeptSession-49 and TOOL-dGroundRules-5 for this reader, and none
of the hits read decided how it behaves across worktrees.

Recall terms used: policy-mirror kitRel readPolicy worktree primary checkout CLAUDE_PROJECT_DIR stale
mirror landed revision git-common-dir show-prefix

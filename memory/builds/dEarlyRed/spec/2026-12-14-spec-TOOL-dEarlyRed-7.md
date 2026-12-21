# TOOL-dEarlyRed-7 — one shipped replay verb: a tree-preserving rewrite of a branch that edits one commit's trailer, then a hash remap of the records that skips the frozen ones by rule

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 0ce348c9 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-7-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-7-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-7-deviation-5.md](../build/2026-12-14-build-TOOL-dEarlyRed-7-deviation-5.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-7-deviation-6.md](../build/2026-12-14-build-TOOL-dEarlyRed-7-deviation-6.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-7-deviation-7.md](../build/2026-12-14-build-TOOL-dEarlyRed-7-deviation-7.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-7-widen-3.md](../build/2026-12-14-build-TOOL-dEarlyRed-7-widen-3.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md](../build/2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md](../build/2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 |
| [2026-12-19-prompt-TOOL-dEarlyRed-5-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-5-2-spec-writer.md) | log | TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 |
| [2026-12-19-prompt-TOOL-dEarlyRed-5-fold.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-5-fold.md) | research | TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 |
| [2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md) | diff-review | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 |

<!-- /gen:spec-records -->

## 1. Goal

Twice a landing has waited on a history replay to correct one commit's trailer, and each time the
replay was a scratch program saved under the build's `build/` folder: dFreeFlow's and dWitnessedBar's.
Each rewrote the range keeping every tree, edited the one message, remapped the cited hashes of later
messages, then remapped the hashes the records cite, and dFreeFlow's left the frozen records alone by
hand. This unit ships the common part as one verb of the unattended kit, with the frozen classes a
declared rule, and holds it to dFreeFlow's replay byte for byte.

## 2. Scope (IN)

- **S1** — `tools/unattended/replay.py`, one verb:
  `--base <rev> --commit <rev> --trailer-from <line> --trailer-to <line> [--body <line>] --map <path>`,
  and `--plan` with the same arguments, which writes nothing. It refuses as §4 "Refusals" states,
  rewrites as §4 "The rewrite" states, moves the branch as §4 "The branch" states, and remaps as §4
  "The remap" states. Observed by AC1, AC2, AC3 and AC4.
- **S2** — The frozen classes are one declared tuple, `FROZEN_CLASSES`, read by the remap and printed
  by `--plan`, as §4 "The frozen classes" states. Observed by AC2.
- **S3** — `--fixture`, a mode that builds a small repository in a scratch directory and stages the
  refusals and one rewrite of its own, exit 0 when every case holds. Observed by AC4.
- **S4** — The docs: a section of `tools/unattended/README.md`; a new page `help/replay.md`, when a
  replay is owed, the command, what it moves and what it leaves; and its line in `help/README.md`.
  Observed by AC5.
- **S5** — The codebase map's `memory/map/generated/symbols.json`, re-rendered with the module's
  functions; the unattended dossier's `tools/unattended/*` row already holds the file. Observed by AC5.
- **S6** — One arm in `tools/unattended/unattended.test.sh` running `--fixture`, the `New arm:` line of
  §7. NOT OBSERVED by a criterion of §6: a suite arm, observed red and then green by the main loop.

## 3. Non-goals (OUT)

- No push. The rewritten branch reaches the remote only through the lander, and a force push of a
  rewritten branch is the owner's call, as dFreeFlow's run recorded it.
- No splitting of a commit into parts, dWitnessedBar's red-fix lane split: one trailer edit per run.
- No commit of the remapped files: the caller commits them, as dFreeFlow's `records(...)` commit did.
- No regeneration of an index: a generated region that cites a hash is re-rendered by its generator.
- No edit of `tools/push-main.sh`. A landing refused for a trailer is refused by the pre-push hook,
  not the lander, and `help/replay.md` is where the route is found.
- No edit of `tools/memory-tree/routed_commits.py` or `commit_trailers.py` of the memory-tree kit,
  sibling sessions' files.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### The evidence

dFreeFlow's program (`memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-replay.py`):
its `write` walks `rev-list --reverse --topo-order <base>..HEAD`, leaves every commit before the
target alone, replaces the one trailer line in the target's raw message, inserts the detail as a body
paragraph before it, and writes each commit from the target on with `git hash-object -t commit -w`
over its raw object with parents mapped and message hashes remapped by a unique-prefix rule; its
`remap` rewrites every tracked `memory/` text file by the same rule
(`memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-replay.py@0d7992bd:52`).
dWitnessedBar's program adds commit splitting and a 7-character prefix index
(`memory/builds/dWitnessedBar/build/2026-11-22-build-TOOL-dWitnessedBar-1-replay.py@e00ca019:121`),
which S1 does not take.

Measured at writing in a shared scratch clone: dFreeFlow's `write`, run at the pre-replay tip kept as
the local branch `backup/dFreeFlow-pre-replay`, `846e8f1f`, with base `5f049fea`, ends at
`b0719580f38cb45207d4ba7aee68f9c350cf4d58`, the commit dFreeFlow's landing carries, and maps
`ecf7bbdb6` to `31f5bc803`. PINNED at `0ce348c9`. dFreeFlow's records commit after the replay,
`cb7b7019c`, remapped hashes in ten files and left the specs, every `prompts/` record and the
acceptance ledgers unchanged; its message names those classes as frozen.

### Refusals

Each exits 2 with one `replay: REFUSED — <why>` line on stderr, before any object is written and any
ref moves:

- the tracked tree is dirty, `git status --porcelain --untracked-files=no` printing a line, which the
  line names;
- `HEAD` is detached, or `--commit` is not in `<base>..HEAD`;
- the target's trailer block, its message's last paragraph, holds no line equal to `--trailer-from`;
- a commit from the target on carries a `gpgsig` header, or an `encoding` header other than UTF-8,
  since a rewrite cannot keep either;
- `refs/heads/backup/<branch>-pre-replay` already exists.

### The rewrite

Git reads go through `tools/unattended/commit_trailers.py#run_git`, the kit's pinned runner, so a
replace ref or a graft cannot change what is rewritten. From the target on, in `--reverse
--topo-order`, each commit's raw object is decoded as UTF-8. The target's `--trailer-from` line is
replaced by `--trailer-to`; with `--body`, the line and a blank line are inserted immediately before
the trailer block. Every commit's `parent` lines are mapped through the commits already written, and
every hex token of its message, 7 to 40 characters not touching an alphanumeric, that prefixes
exactly one rewritten commit, becomes the same-length prefix of its new hash: dFreeFlow's rule,
byte for byte. Each object is written with `hash-object -t commit -w --stdin`. Each line printed is
`<old12> <new12> <subject, 70 characters>`. The new head's tree must equal the old head's, else the
verb exits 1 having moved nothing. The map is written as dFreeFlow's program writes it, `{old: new}`
through `json.dump` with `indent=1` into a text-mode file, so its bytes are that program's on the
same platform.

### The branch

`git update-ref refs/heads/backup/<branch>-pre-replay <old head>`, then `git update-ref
refs/heads/<branch> <new head> <old head>`, so a branch another process moved is not overwritten.
The index and the working tree need nothing: the head's tree did not change. The last line is
`replay: OLD <old head> NEW <new head> · backup refs/heads/backup/<branch>-pre-replay`.

### The frozen classes

`FROZEN_CLASSES`, matched on a path under the memory root `.unattended.conf` names, first match:

| Class | Path | Why |
|---|---|---|
| `spec` | `builds/*/spec/**` | a spec's text moves only with a rev and a revision-log line |
| `prompts` | `builds/*/prompts/**` | a handoff, brief or fold is handed to an agent and pinned by its hash |
| `acceptance` | `builds/*/build/*-acceptance-*` | a ledger or record answers a criterion at a recorded sha |

The measured case agrees with all three: dFreeFlow's commit left every file of the three classes that
cites a rewritten hash unchanged, nine `prompts/` and three spec and ledger files among them.

### The remap

After the branch moves, every tracked file under the memory root that reads as UTF-8 and holds no NUL
byte is remapped by the rewrite's rule over the map, unless a frozen class holds it. Each changed file
is written in place and printed as `remapped <path>`; each frozen file whose text the rule would
change is printed as `frozen <class> <path> · <n> stale citation(s)`, so the reader knows which old
hashes stay, reachable from the backup branch. The last line counts both.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `replay.py` | module | `tools/unattended/` |
| `FROZEN_CLASSES` | tuple of (class, glob) | the module |
| `read_range` | function: the walk and the refusals over commits | the module |
| `write_rewrite` | function: the rewrite | the module |
| `set_hashes` | function: the prefix rule over one text | the module |
| `set_branch` | function: the two ref updates | the module |
| `write_remap` | function: the remap | the module |
| `run_fixture` | function: `--fixture` | the module |

### Rollout

Units 4 and 7 both write `tools/unattended/README.md`, and units 5 and 7 both write `help/README.md`,
so each pair sequences.

### Files touched (estimate)

- `tools/unattended/replay.py` (new)
- `tools/unattended/unattended.test.sh`
- `memory/project/shell-role.txt`, the `tools/unattended/unattended.test.sh` row, which S6's arm grows
  past its count, raised to the measured count through the widen door under a widen record
- `tools/unattended/README.md`
- `help/replay.md` (new), which shows the `--plan` form and the writing form in one bash block marked
  `run: no`, and anchors the verb's usage row by its fingerprint
- `tools/govkit/usage.toml`, a new `[[usage]]` row `script:{prefix}/unattended/replay.py`, shape
  `verb`, flags `--plan --fixture --base= --commit= --trailer-from= --trailer-to= --body= --map=`: the
  docs leg reads a page's command with no row as `UNROWED`
- `help/README.md`
- `memory/map/generated/symbols.json`

The shell-role row, its widen record, the usage row and the page's anchor are the main loop's to write:
they sit outside the builder pass's declared write set.

### Alternatives rejected

- A `push-main.sh` verb. The lander is shell under a shrink-only row, and the rewrite is Python.
- dWitnessedBar's splitting. It answers one lane rule's limits, and one recorded instance is not a
  kind.
- Remapping every file, dFreeFlow's program as written. Its own records commit shows the frozen
  classes were then restored by hand.
- Moving the branch by `git reset --hard`. A tree-preserving rewrite needs no checkout, and a reset
  would discard a file the dirty check missed.

## 5. Production-readiness checklist

- security — a history-rewrite verb: it writes git objects, two refs and memory files, all inside the
  repository it runs in. It refuses a dirty tree, keeps a backup ref, moves the branch only over the
  old value, and never pushes. Signed commits are refused rather than silently stripped.
- perf / scale — one `cat-file` and one `hash-object` per commit in the range, and one pass over the
  memory root's tracked text.
- error / empty / loading states — each refusal names its cause and moves nothing; a tree mismatch
  exits 1 before the refs move.
- observability — one line per rewritten commit, the OLD and NEW line, one line per remapped or
  frozen file.
- risks — a hex token in a message that prefixes a rewritten commit by coincidence is remapped; the
  unique-prefix rule bounds it to tokens of seven or more characters, as dFreeFlow's did.
- testing — the probes of §6 in a scratch clone and `--fixture`; one arm in the unattended suite.
- migration — none.
- user docs — `help/replay.md`.

## 6. Acceptance criteria

The clone probes run in a scratch clone of this repository under `%TEMP%/er7`, made with `git clone
--shared`, on a branch `p` created at `origin/backup/dFreeFlow-pre-replay`. `Y` is
`python tools/unattended/replay.py --base 5f049fea --commit ecf7bbdb6 --trailer-from 'Red-fix:
lexicon naming predicates (verb offenders 1449 over pin 1448: spawn50)' --trailer-to 'Red-fix:
lexicon naming predicates' --body 'The leg read verb offenders 1449 over pin 1448: spawn50.' --map
<scratch>/map.json`, run from the clone's root with the unit's module copied in. `F` is the same
module run with `--fixture` alone, from this repository's root.

- **AC1** — When `Y` runs, its OLD and NEW line reads NEW
  `b0719580f38cb45207d4ba7aee68f9c350cf4d58`, `git rev-parse p` prints that sha, `git rev-parse
  backup/p-pre-replay` prints `846e8f1f8b41d07f775e0316288337c37f21beda`, and the map file is byte
  for byte the one dFreeFlow's program `write` writes in the same clone.
  Red when: a byte of a rewritten object differs from dFreeFlow's replay, which moves every later sha.
  fixture: the local branch `backup/dFreeFlow-pre-replay` and its objects, on this node and not
  pushed; a node without them cannot observe this.
  cost: one shared clone, seconds.
  figure: both shas are PINNED, measured at writing by running dFreeFlow's program in such a clone.
- **AC2** — When `Y` has run, the files it prints as `remapped` are exactly the ten files
  of `git diff --name-only b0719580 cb7b7019c` other than the build README, the saved program and the
  spec whose generated region it re-rendered; nine are byte-identical to their blob at `cb7b7019c`, and
  `memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-4-red-fix-2.md` differs from it only
  in the two lines that commit edited by hand, its title and its `Leg` field. Every file it prints
  as `frozen` sits under a `spec/` or `prompts/` folder or is an acceptance ledger.
  Red when: a frozen class is remapped, or a record dFreeFlow remapped is skipped.
  figure: ten and nine are PINNED, measured at writing by the rule over the same clone.
- **AC3** — When, in the clone before `Y`, one tracked file is edited and `Y` runs, it exits 2
  printing `replay: REFUSED` and the file's path, and `git rev-parse p` and `git for-each-ref
  refs/heads/backup/` print what they printed before.
  Red when: a dirty tree is rewritten under, or a ref moves before the refusal.
- **AC4** — When `F` runs, it exits 0 printing one `ok` line
  per staged case: the dirty tree, a detached HEAD, a target outside the range, a missing trailer
  line, a signed commit, an existing backup ref, and one rewrite whose new head's tree equals the old.
  Red when: any refusal is removed, so its case writes an object or moves a ref.
- **AC5** — When `git grep -n 'replay.py' -- tools/unattended/README.md help/README.md` and
  `git grep -n 'write_rewrite' -- memory/map/generated/symbols.json` run, each file prints at least one
  line.
  Red when: the verb ships with no page naming it, or the map lacks it.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `unattended kit gate` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `portability (shell lines only shrink)` · `adopt program selftest` · `adopt instructions selftest` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix`

`unattended kit gate` is the kit's own leg, and the driver-populations leg is the one whose guard
names the unattended suite. `docs` grades the new page, its usage row and the index, and
`portability (shell lines only shrink)` the raised row. The two adopt selftests are the legs whose
guards name the kit's directory, and the three `govkit` legs those whose guards name the usage table's.
The close runs
the unattended kit's suites directly, as the brief's gates say.

New arm: tools/unattended/unattended.test.sh · covers AC3 AC4 · the module's `--fixture` run once, every staged case `ok`; red with the dirty-tree refusal removed, where the fixture's dirty case rewrites · the suite's own count, raised by one

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief`, unit 7, grounded at `0ce348c9`.
- rev-2 · 2026-12-19 · §4 · §7 · folds three deviation records:
  `2026-12-14-build-TOOL-dEarlyRed-7-deviation-5` (§4 Inventory: the two ref updates are `set_branch`),
  `2026-12-14-build-TOOL-dEarlyRed-7-deviation-6` (§4 Files touched: the suite's shell-role row) and
  `2026-12-14-build-TOOL-dEarlyRed-7-deviation-7` (§4 Files touched: the usage row, and the page that
  anchors it). §7 names the leg that grades the raised row, and the adopt and `govkit` legs whose
  guards the files touched trip. No criterion moves.

## 10. Reuse audit

The seams: `tools/unattended/commit_trailers.py#run_git`, the kit's pinned git runner; the memory-root
read `.unattended.conf` already answers for gate-guard; and dFreeFlow's program, whose rewrite and
prefix rule are taken byte for byte, measured reproducing dFreeFlow's head in a clone. `python
tools/codebase-map/reuse_lookup.py "rewrite a branch history keeping every tree and remap commit
hashes in records"` ranked generic `tree`, `records`, `remove_tree` and `build_records` names, and no
history-rewrite helper: no existing seam fits a commit rewrite, the two programs being records. The
brief said the remap skips "specs, spawned handoffs, acceptance ledgers"; the measured commit also
left every brief, fold and packet under `prompts/` alone, so the class is the folder, which §4 derives.
Recall terms used: replay tree-preserving rewrite trailer hash remap frozen records specs handoffs
acceptance ledger backup branch.

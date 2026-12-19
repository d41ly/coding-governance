# TOOL-dEarlyRed-5 — the attributed bar reads a per-leg verdict cached at R's sha by a bar that ran there, and labels a red INHERITED without a re-run

**Status:** CLOSED · rev-1 · 2026-12-14 · node d · Tier-2 · base 0ce348c9 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-5-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-deviation-10.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-deviation-10.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-deviation-11.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-deviation-11.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-deviation-12.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-deviation-12.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-deviation-13.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-deviation-13.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-deviation-14.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-deviation-14.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-deviation-18.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-deviation-18.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-deviation-9.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-deviation-9.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-widen-4.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-widen-4.md) | widen | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-widen-5.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-widen-5.md) | widen | — |
| [2026-12-14-build-TOOL-dEarlyRed-5-widen-6.md](../build/2026-12-14-build-TOOL-dEarlyRed-5-widen-6.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-5-red-fix-1.md](../build/2026-12-19-build-TOOL-dEarlyRed-5-red-fix-1.md) | red-fix | — |
| [2026-12-19-build-TOOL-dEarlyRed-5-red-fix-2.md](../build/2026-12-19-build-TOOL-dEarlyRed-5-red-fix-2.md) | red-fix | — |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |
| [2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md) | diff-review | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |

<!-- /gen:spec-records -->

## 1. Goal

Under `GATE_ATTRIBUTE=<R>` the bar re-runs each red leg at `R` in a detached scratch worktree. That
costs a leg's run per red, and a leg whose verdict depends on a checkout, not on its inputs, answers
differently there than it did at `R` itself: dFreeFlow met a false "not an ancestor" ratchet red that
way, and attributed its reds by hand in a worktree at main's tip. Every bar that ran clean at a
commit already measured each leg's verdict and output there. This unit keeps them, per sha and per
leg row, and the attribution reads the kept verdict at `R` before it re-runs anything, labelling an
identical red INHERITED from it.

## 2. Scope (IN)

- **S1** — `tools/run-gates/attr_cache.py`, a module of the run-gates kit with two verbs, `write` and
  `read`, and the one key derivation both use, as §4 "The cache" states. Observed by AC1, AC2, AC3
  and AC4.
- **S2** — The writer: `run-gates.sh` calls `attr_cache.py write` once per run, beside the reuse
  cache's writer, for a run whose tree was clean when it started and did not move, as §4 "The
  writer" states. Observed by AC5.
- **S3** — The reader: `derive_attribution` asks `attr_cache.py read` after the comparator rule and
  before the R run, for a row of `R` with no `signature`, and classifies from a hit as §4 "The
  reader" states. A miss runs at `R` exactly as today. Observed by AC5 and AC6.
- **S4** — The summary line gains ` · <k> from the cache` where `k` is above zero, and a cached
  verdict's reason names the run that measured it. Observed by AC5.
- **S5** — The shell-role row of `tools/run-gates/run-gates.sh` is raised to its measured count
  through `ratchet.py widen`, in the unit's pass: the growth S2 and S3 cost is named here, so it owes
  a widen record and no deviation record. Observed by AC7.
- **S6** — The docs: "Whose red is it" in `tools/run-gates/README.md`; a new page
  `help/bar-attribution.md`, how to attribute a red bar and what the cache answers; and its line in
  `help/README.md`. Observed by AC8.
- **S7** — The codebase map: `memory/map/features/run-gates.md` gains the module's key, and
  `memory/map/generated/symbols.json` is re-rendered. Observed by AC8.
- **S8** — One new arm in `tools/run-gates/run-gates.test.sh`, the `New arm:` line of §7.
  NOT OBSERVED by a criterion of §6: a suite arm, observed red by a direct check and green at the
  close.

## 3. Non-goals (OUT)

- No change to KF3 or to rules 1 to 3 of the classifier. §4 "KF3 and the comparator" says why the
  cache sits after them.
- No cached answer for a row of `R` that declares a `signature`: rule 5 compares the signature's
  stdout at both ends, which no bar at `R` ran. Such a leg is re-run as today.
- No change to the exit code, the `blocks` derivation, the age probe's runs or the attribution
  record's columns: only the reason text and the summary tail move.
- No cache shared between clones or pushed: it lives in the git common dir, as the reuse cache does.
- No change to the bar's legs or ceilings, the brief's non-goal.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### What the attribution does today

`run_attribution` resolves `R`, sources `lib-attribute.sh`, reads the diff between `R` and the
working tree, forces OWN on every red where that diff touches the runner, the fingerprint helper,
`lib-attribute.sh`, `lib-verdict.sh` or the pre-push hook (KF3), and reads `R`'s manifest rows from
the object store (`tools/run-gates/run-gates.sh#run_attribution`). `derive_attribution` then takes,
per red leg: CONTENDED on a fired ceiling; OWN for no row at `R`, an argv differing from `R`'s, or a
diff touching the leg's comparator; and only then makes one scratch worktree of `R` and re-runs the
leg there, comparing normalised outputs (`tools/run-gates/run-gates.sh#derive_attribution`). The
normaliser is the one `lib-attribute.sh` writes (`tools/run-gates/lib-attribute.sh#write_normaliser`).

Every bar that started clean and did not move already writes per-leg facts keyed to its inputs: the
reuse cache's `ok` entries (`tools/run-gates/run-gates.sh@4b3a3a20:6300`), the held tier's last-run
records keyed by the row hash `rowhashes[$i]` (`tools/run-gates/run-gates.sh@4b3a3a20:6291`), and
per run the record `<git-dir>/gate-run/<run id>/` holding each leg's `<i>.leg` row and its redacted
`<i>.out` copy (`tools/run-gates/README.md@3a75f58a:1022`). None of them is read by the attribution.

### The cache

`<common dir>/gate-attr-cache/<sha[0:2]>/<sha>/<key>`, one file per leg a clean bar ran at `<sha>`,
and beside it `<key>.out` for a leg that failed. The entry is `key TAB value` lines: `status` (`ok`,
`fail` or `timeout`, the leg row's own status, its retry's where it was retried), `rc`, `run` (the
run id), `root` (the absolute root the bar ran in) and `when` (epoch seconds).

The key is `derive_entry_key(row hash, entry blob)`: the first 32 hex of
`sha256("attr-cache v1\n" + row hash + "\n" + entry blob)`. The row hash is the runner's own
`rowhashes[$i]`, so a changed manifest row moves it. The entry blob is the git blob id of the first
argv word that names a tracked file, the leg's script, `-` where none does: at the writer read from
`HEAD`'s tree, at the reader hashed from the working tree with `git hash-object`. A changed entry
script therefore misses the cache at the key, independently of the comparator rule.

`write --common <dir> --sha <40 hex> --run <run dir> --root <path> --legs <file>` reads one line per
executed leg from `<file>`, `index TAB row hash TAB argv` with the argv US-joined as the runner holds
it, reads that leg's status and rc from `<run dir>/<i>.leg` or `<i>.retry.leg`, and writes the entry,
copying the matching `.out` for a failed leg. Every file is written through a sibling temp name and
`os.replace`. It then removes `<sha>` directories older than 30 days by mtime, at most once a day by
the mtime of a `pruned` stamp. `read --common <dir> --sha <40 hex> --key <key>` prints the entry's
lines and, for a failed leg, `out TAB <absolute path>`, exit 0; a miss, a malformed entry or a
missing `.out` exits 1 printing nothing. Any I/O failure in either verb exits 2 and costs the saving,
never a verdict.

### The writer

After the reuse cache's block, when `RG_HEAD`, `RUNDIR` and the common dir are set, `TREE_CLEAN` is
`yes` and the tree did not move: one line per leg whose `.rc` is not one of `ondemand`, `skip`,
`docskip`, `scoped`, `reuse` or `optin` goes to a scratch file, and `attr_cache.py write` runs once.
A failure prints one `run-gates: attr-cache — <reason>` line on stderr and nothing else.

### The reader

In `derive_attribution`, after the comparator rule and before the R worktree is made, where `R`'s
row has no `signature`, `RUNDIR` holds this run's copy of the leg's output, and `attr_cache.py read`
answers for `ATTR_RSHA` and the leg's key:

| Cached status | Verdict | Reason |
|---|---|---|
| `ok` | OWN | `green at R, cached from run <run id>` |
| `fail`, normalised outputs byte-identical | INHERITED | `byte-identical output at L and at R's cached run <run id>` |
| `fail`, otherwise | MIXED | `the output differs from R's cached run <run id>` |
| `timeout`, or a miss | none | the R run proceeds as today |

The comparison is rule 5's arm without a signature: L's run-record copy of its output, `<i>.out` or
`<i>.retry.out` for a leg retried alone, and the cached `.out`, each normalised by
`write_normaliser` over its own root, compared byte for byte, with the set counts `A_I` and `A_O` the
arm already computes. Both sides are the runner's redacted copies, so redaction cannot differ. An
INHERITED verdict sets `A_LSET`, `A_RARGV`, `A_RSIG` and `A_RBOUND` as the arm does, so the age probe
runs unchanged. A counter `ATTR_CACHED` counts verdicts taken from the cache for S4's tail.

### KF3 and the comparator

The cache is read after rules 1 to 3 and replaces only the R run. KF3 forces OWN because a run that
edited its grader cannot vouch for the output it captured at L, and a cached `R` output does not
change that: L's side is still captured by the edited runner. The comparator rule fires on a diff
touching the leg's grader directory, and the key's entry blob misses on the script itself; a leg
whose grader moved reads OWN either way. So a build that edits the run-gates kit, this one included,
still reads every red OWN under KF3: the cache buys the cost of the re-run and the checkout-sensitive
leg, never a relaxation of KF3. TOOL-dWitnessedBar-3's block table reads the verdict word, which is
unchanged, so `blocks` is derived as before.

### The false ancestor red

The re-run at `R` happens in a detached worktree. A leg that reads history or the checkout, a `base`
or `history` class in the manifest's `reads`, sees a detached `HEAD` there and can red, or answer
differently, where the bar at `R` on its branch did not. The handoff brief records dFreeFlow's
attributed bar reporting a false "not an ancestor" ratchet red; the exact leg is UNVERIFIED, no
record of the run names it. A cache hit answers from the bar that ran at `R`, so the detached
worktree is never made for that leg. A miss still re-runs there and can still meet it.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `attr_cache.py` | module | `tools/run-gates/` |
| `derive_entry_key` | function: the key | the module |
| `write_entries` | function: the `write` verb | the module |
| `read_entry` | function: the `read` verb | the module |
| `remove_aged` | function: the 30-day prune | the module |
| `gate-attr-cache` | directory under the git common dir | the module |
| `ATTR_CACHED` | shell counter | `tools/run-gates/run-gates.sh` |

### What it does not check

That the bar at `R` ran the same environment as L's: the reuse cache's `reads` classes are not part
of this key. A leg's output that embeds a value the normaliser does not strip reads MIXED, the safe
direction. A cache written under a manifest that `GATE_LEGS` filtered carries the shimmed rows' hashes
and is read by nothing, since L's rows are the kit's own.

### Rollout

Units 1 and 5 both write `tools/run-gates/README.md`, and units 5 and 7 both write `help/README.md`,
so each pair sequences. The cache fills from the first clean bar after the unit lands; until a bar
has run at a given `R`, attribution against it runs at `R` as today.

### Files touched (estimate)

- `tools/run-gates/attr_cache.py` (new)
- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `help/bar-attribution.md` (new)
- `help/README.md`
- `memory/project/shell-role.txt`, the `tools/run-gates/run-gates.sh` row, through the widen door
- `memory/map/features/run-gates.md`
- `memory/map/generated/symbols.json`

### Alternatives rejected

- Reading `gate-verdict/<tree hash>` and the kept tails in `gate-tails/`. The verdict file names a
  failing leg's tail (`tools/run-gates/README.md@3a75f58a:1067`), PINNED: its last 60 lines and at
  most 8192 bytes, PINNED, which cannot be compared byte for byte
  with L's whole output, and it carries no green leg at all.
- Reading the reuse cache. It holds `ok` entries keyed by inputs and never a red, and a red is what
  attribution compares.
- Keying on the sha alone. A changed row at L would then read a verdict of a different command.
- Lifting KF3 on a hit. §4 "KF3 and the comparator".

## 5. Production-readiness checklist

- security — a new write path: files under the git common dir, written by the runner from its own
  run record. The cached `.out` is the runner's redacted copy, so a credential the redaction strips
  is never stored. Nothing is read from outside the common dir, and the read verb resolves no path
  from an entry's text except its own `.out`.
- perf / scale — one python spawn per clean bar to write, one per red leg to read. The store grows by
  one small file per leg per clean sha and is pruned at 30 days.
- error / empty / loading states — a miss, a malformed entry or a store failure runs at `R` as today;
  a writer failure is one stderr line.
- observability — the reason names the cached run id, and the summary counts cached verdicts.
- risks — a bar at `R` that ran on a dirty tree would cache a verdict of other bytes; the writer's
  clean-and-unmoved condition is what stops it, the reuse cache's condition.
- testing — the module's probes of §6; one arm in the run-gates suite for the attributed bar.
- migration — none: a new directory, created on first write.
- user docs — `help/bar-attribution.md` and the run-gates README.

## 6. Acceptance criteria

`M` is `python tools/run-gates/attr_cache.py`, run from the repository root. `D` is a scratch
directory under `D:/tmp/claude/s/066523575844/scratchpad/dEarlyRed/wf/er5`, holding a fake run record
`run/` with `0.leg` reading `x TAB fail TAB 1 TAB 2 TAB 0 TAB 0 TAB - TAB 0` and `0.out` reading `bad`,
a fake common dir `common/`, and `legs` holding one line `0 TAB h1 TAB bash US tools/x.sh`.

- **AC1** — When `M` runs `write --common D/common --sha` forty `a`s `--run D/run --root D --legs
  D/legs`, then `read` with the same sha and the key `derive_entry_key("h1", "-")` returns, it
  exits 0 printing `status` TAB `fail`, `rc` TAB `1` and an `out` line whose file reads `bad`.
  Red when: the writer stores nothing, or the reader cannot find what it stored.
- **AC2** — When `read` runs with the key `derive_entry_key("h2", "-")`, a changed row hash, it
  exits 1 printing nothing; and with the key derived from `h1` and a different entry blob, it exits
  1 too.
  Red when: a changed leg row or entry script reads the old verdict.
- **AC3** — When the entry file is truncated to its first line and `read` runs, it exits 1.
  Red when: a malformed entry is read as a verdict.
- **AC4** — When the `<sha>` directory's mtime is set 31 days back and `write` runs for another sha,
  the old directory is gone.
  Red when: the store is never pruned.
- **AC5** — In a fixture repository holding the run-gates kit and one leg whose script prints `bad`
  and exits 1 on a branch checkout and exits 0 on a detached `HEAD`: a plain bar at commit A, clean,
  then a commit B adding a text file, then the bar at B with `GATE_ATTRIBUTE` naming A prints a
  `GATE attr` line for the leg reading `INHERITED` whose reason names `cached run`, a summary ending
  ` · 1 from the cache`, and no `R worktree` line. At BASE the same steps print `OWN · green at R`,
  the behaviour this unit replaces, observed first.
  Red when: the reader is not consulted, or a cached `fail` is not compared.
  permission: the steps run the merge bar's runner in the fixture, which only the main loop runs; the
  run-gates suite's new arm is the same case.
  cost: two bars over a one-leg fixture, seconds.
- **AC6** — When `git grep -n 'attr_cache.py read' -- tools/run-gates/run-gates.sh` runs, its one
  hit sits inside `derive_attribution` after the line holding `the diff against R touches its
  comparator` and before the line holding `add_scratch_worktree`.
  Red when: the cache is read before KF3 or the comparator rule, which would let a run vouch for
  its own grader.
- **AC7** — When `python tools/gate-lint/sh_hygiene.py --shell-role --measure .
  tools/run-gates/run-gates.sh` runs at the unit's commit, the count it prints equals the second
  field of the runner's row of `memory/project/shell-role.txt`, and that row's last field names this
  unit's widen record. The measure mode grades nothing.
  Red when: the runner's growth lands with no raise, so the next bar reds on it.
- **AC8** — When `git grep -n 'gate-attr-cache' -- tools/run-gates/README.md
  tools/run-gates/run-gates.sh` and `git grep -n 'bar-attribution' -- help/README.md` run, each file
  prints at least one line, and `git grep -n 'attr_cache' -- memory/map/features/run-gates.md
  memory/map/generated/symbols.json` prints a line in each.
  Red when: the README, the help index or the map omits the cache.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

`portability (shell lines only shrink)` grades the raised row, and the spawn-idiom leg the runner's
new lines. `docs` grades the new page and the index. The close runs the run-gates kit's suites
directly; `run-gates canary` is a slow suite, run only on the owner's typed opt-in, so its new arm is
observed red by a direct check.

New arm: tools/run-gates/run-gates.test.sh · covers AC5 · the AC5 fixture: a bar at A, then the attributed bar at B, its leg red on a branch checkout and green detached; red with the reader's call removed from `derive_attribution`, where the leg reads OWN · the suite's own count, raised by the arm's assertions

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief`, unit 5, grounded at `0ce348c9`.

## 10. Reuse audit

The seams this unit extends: `tools/run-gates/run-gates.sh#derive_attribution`, where the reader is
one step before the R run; the per-run record and its redacted `<i>.out` copies, which the writer
reads instead of capturing anything new; the runner's `rowhashes`, the row identity two other
per-leg stores already key on; and `tools/run-gates/lib-attribute.sh#write_normaliser`, the one
normaliser, never a second. `python tools/codebase-map/reuse_lookup.py "cache a leg verdict per
commit and reuse it when attributing a red leg"` ranked generic `legs`, `leg` and commit-writer names
and no per-sha leg verdict store; the closest stores, the reuse cache and the per-tree verdict, are
rejected in §4 with the reason each cannot answer. `tools/unattended/history_store.py` is an
immutable verdict store of another kit, which a copy-installed run-gates kit cannot import. The brief
says a kit whose bytes move bumps its version; the lander mints it (`tools/push-main.sh@a9970088:26`).
The recall query returned the reuse scout's note that attribution is report-only and the only
blocking policy reads `INHERITED_RED`, consistent with S3 leaving the exit code alone.
Recall terms used: GATE_ATTRIBUTE attributed bar inherited red OWN origin main leg verdict cache
comparator.

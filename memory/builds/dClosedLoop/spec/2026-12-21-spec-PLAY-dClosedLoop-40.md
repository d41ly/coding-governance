# PLAY-dClosedLoop-40 — the departures instrument made fast, its bytes unchanged

**Status:** CLOSED · rev-1 · 2026-12-21 · node d · Tier-1 · base 5de5f342 · streams playbook

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-21-build-PLAY-dClosedLoop-40-red-fix-1.md](../build/2026-12-21-build-PLAY-dClosedLoop-40-red-fix-1.md) | red-fix | — |
| [2026-12-21-build-PLAY-dClosedLoop-40-widen-1.md](../build/2026-12-21-build-PLAY-dClosedLoop-40-widen-1.md) | widen | — |
| [2026-12-21-prompt-PLAY-dClosedLoop-40-1-prompt-writer.md](../prompts/2026-12-21-prompt-PLAY-dClosedLoop-40-1-prompt-writer.md) | log | — |
| [2026-12-21-prompt-PLAY-dClosedLoop-40-2-spec-writer.md](../prompts/2026-12-21-prompt-PLAY-dClosedLoop-40-2-spec-writer.md) | log | — |
| [2026-12-21-prompt-PLAY-dClosedLoop-40-brief.md](../prompts/2026-12-21-prompt-PLAY-dClosedLoop-40-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`deviations.py --report <slug>` reads one build's population, not all 22 chain builds', and reads
its git history in batches. A landing's `--write` and `--check` then each take minutes instead of
the 80 the brief reports, and print the same bytes they print today.

## 2. Scope (IN)

All five items change one file, the instrument
`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py`, named
`deviations.py` below.

- **S1** — `read_population(root, pin, slug)` runs its spec-revision, ledger, rescope and hand-back
  arms over `slug`'s build alone when a slug is given. It asks for an audit pin's adding commit only
  for a review pinning a unit those arms read. `spec_of` still maps every chain build's units,
  because a rescope or hand-back row may name another build's unit. Observed by AC1.
- **S2** — Every `<rev>:<path>` blob read that the population and the report make in a loop goes
  through ONE `tree_lib.read_blobs_at` call per loop. Each answer equals what the old
  `run_git(root, "show", ...)` read returned, a lone CR folded to LF as its `text=True` read folded
  it. Observed by AC2.
- **S3** — `check_ancestor` is answered from the parent map of the one `git log` that
  `read_commit_log` already runs. Observed by AC3.
- **S4** — The per-spec `git log` of `read_spec_revisions` keeps its argv and runs in a bounded
  thread pool, as `deviation_join.read_row_commits` runs its pickaxes. Observed by AC4.
- **S5** — A text's gen-region strip runs once per distinct text. Observed by AC5.
- **S6** — The report and both fixtures print the same bytes before and after, and the after wall
  time of `--write` and `--check` is measured. Observed by AC6, AC7 and AC8.

## 3. Non-goals (OUT)

- No change to a rendered byte, a member's order, an entry or the report's grammar. Citing a §8
  mark by its fork id instead of its line number changes the bytes and is a unit of its own.
- No change under `tools/memory-tree/`. The product successor `deviation_join.py` is imported for
  two names and is not edited.
- No population or fixture semantics change, and no new plant.
- No batching of the git reads the brief does not name: the rescope arm's per-row pickaxe
  (`deviations.py#read_row_commit`), the hand-back arm's per-prompt adding commit
  (`deviations.py#read_adding_commit`), the first pass's `diff-tree` per candidate
  (`deviations.py#check_product_commit`) and the four instrument `rev-parse` reads stay one spawn
  each. S1 already narrows the first two to one build.
- No rewrite of a departures report already written. Each report's Head pins the instrument's blob,
  so a report written before this unit re-renders red on that Head line alone, which is the pin
  doing its job.

### Edges

none

## 4. Design

### S1 — one build's arms

Today `deviations.py#read_population` runs every arm over every chain build and filters the members
to `build in (None, slug)` at the end. Each arm's members carry the build the arm iterated
(`deviations.py#derive_revision_members`, `#scan_ledger_members`, `#scan_rescope_members`,
`#scan_handback_members`), so iterating `[slug]` alone yields the same members in the same order.

- `read_specs` still runs over every chain build, and `spec_of` is built from that whole list, as
  today. The list the revision arm reads, and `facts["specs"]` and `nopin`, are the slug's specs.
- The ledger, rescope and hand-back arms take `[slug]` in place of `builds` when a slug is given.
- `scan_audit_pins` gains a `units` argument, the set of units the revision arm reads. It still
  reads every chain build's `reviews/` folder, because a review in one build may pin another's
  unit. It calls `read_adding_commit` only for a `spec-audit` review whose **Serves:** pins a member
  of `units` at a revision, and keeps only those pins, so the `--no-walk=sorted` log runs only for
  those units. The pins are read only through `pins.get(unit)` for a spec's unit and through
  `nopin`, so the result is unchanged in both modes.
- The closing `build in (None, slug)` filter stays. It is what still scopes the baseline and clause
  arms.
- With no slug, every arm reads every chain build, as today.

### S2 — one blob batch per loop

A new function `deviations.py#read_blobs(root, requests)` returns
`{(rev, path): the text run_git's show would return, or None}` for a list of `(rev, path)` pairs.

1. It calls `tree_lib.read_blobs_at(root, requests)` once, through the module attribute, so a probe
   can count the call. The instrument imports `tree_lib` from the kit directory `bare-ids.py`
   already puts on `sys.path` (`tools/memory-tree/tree_lib.py#read_blobs_at`).
2. Each non-None answer has its remaining `\r` replaced by `\n`. `read_blobs_at` folds only CRLF,
   while the old read's `text=True` universal-newline decode also folded a lone CR.
3. `read_blobs_at` answers None for a missing object, a non-blob and a blob that is not UTF-8. The
   old read returned None only for the first; it decoded the other two with `errors="replace"`.
   So the None answers are asked again in ONE `git cat-file --batch-check`, run through
   `tree_lib.read_git_output` with the `<rev>:<path>` lines as stdin. A request whose answer line
   ends ` missing` or ` ambiguous` stays None. Any other answer is re-read with
   `run_git(root, "show", f"{rev}:{path}")`, the old read itself. No call is made when no answer is
   None.
4. An `OSError` from either reader is raised as `Unmeasured` naming it, so the run exits 2.

Each loop below collects its pairs first, makes one `read_blobs` call, then runs its old body
against the answers in the old order:

| Loop | Pairs it reads | Old read |
|---|---|---|
| `read_spec_revisions`, over the specs S1 leaves | each revision's `<first parent>:<path>` and `<sha>:<path>` | two `show` per revision |
| `scan_rescope_members`, over its retire and supersede rows | `<row commit>:<spec_of[item]>` | one `show` per row |
| `scan_handback_members`, over its DIVERGENCE prompts | `<adding commit>:<spec_of[unit]>` | one `show` per prompt |
| `derive_run_kind`, over the specs `ls-tree` lists | `<base>:<spec path>` | one `show` per spec |
| `derive_entries`, over the range paths that reach `check_gen_only` | `<start>:<path>` and `HEAD:<path>` | two `show` per path |

- `read_spec_revisions` takes the list of spec paths and returns
  `{path: [(sha, before, after)]}`. A revision whose `before` answer is None is skipped, and an
  `after` answer of None reads `""`, as today.
- `check_gen_only` takes the two texts in place of `(root, start, path)`. `derive_entries` applies
  its first three filters, batches the survivors, and keeps the short-circuit order, so
  `check_ask_rows_only` is still asked only of a path `check_gen_only` refused.
- `derive_run_kind` keeps its signature and return, because
  `memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-1-build-state.py` calls it.
- The single reads stay on `run_git`: the pin's v2, the README and BACKLOG at the base, the
  decisions at P and dClosedLoop's BACKLOG at HEAD.

### S3 — ancestry from the log's parent map

`deviations.py#read_commit_log` adds `%P` to its one `git log` format and returns
`(sha, subject, trailer, parents)` rows, `parents` a tuple. `deviations.py#read_first_pass` unpacks
the fourth field and ignores it. `derive_revision_members` builds `{sha: parents}` from the rows and
asks `a in read_ancestors(parents, b, cache)` where it called `check_ancestor(root, a, b)`, one
`cache` dict per call. `read_ancestors` is imported from `deviation_join`
(`tools/memory-tree/deviation_join.py#read_ancestors`), and `check_ancestor` is deleted.

The answer is the same because every `a` and `b` asked is reachable from HEAD. Each `a` comes from a
`git log` of the spec at HEAD. Each `b` is a first pass from the HEAD log, or an adding commit from a
`git log` at HEAD. The walk includes `b` itself, as `merge-base --is-ancestor` answers true for
`a == b`.

### S4 — the per-spec logs in a bounded pool

`read_spec_revisions` runs its per-path `git log` through
`concurrent.futures.ThreadPoolExecutor(min(PICKAXE_JOBS_MAX, os.cpu_count() or 1))` and `pool.map`,
which keeps request order. The argv is unchanged:
`log --full-history --no-merges --date-order --reverse --format=%H %P -- <path>`.
`PICKAXE_JOBS_MAX` is imported from `deviation_join`
(`tools/memory-tree/deviation_join.py#read_row_commits`), so the bound has one owner. The blob batch
of S2 runs after the pool, in the caller's thread.

### S5 — one strip per distinct text

`deviations.py#extract_outside_gen` gains `@functools.lru_cache(maxsize=None)`. Its input is a
`str` and its output `bytes`, both immutable. `extract_authored` and `check_gen_only` both reach the
strip through it, and a revision's `after` is the next revision's `before`, so each spec text spawns
one `awk`.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `read_blobs` | function, new | `deviations.py`, S2 |
| `read_spec_revisions` | function, its first argument becomes a path list | `deviations.py`, S2 and S4 |
| `check_gen_only` | function, its arguments become the two texts | `deviations.py`, S2 |
| `scan_audit_pins` | function, gains `units` | `deviations.py`, S1 |
| `check_ancestor` | function, deleted | `deviations.py`, S3 |

### Probes

Two probe scripts observe AC1 to AC5. The builder saves each under a scratch directory, `$S` below,
and runs it from the worktree root.

`$S/probe-spawns.py` records every spawn of the slug's population, then of the report's loops, with
`read_population` stubbed to the first phase's answer:

```python
"""probe-spawns.py <slug>: every spawn the population and the report's loops make."""
import importlib.util, os, subprocess, sys, threading, time
from pathlib import Path
P = "memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py"
s = importlib.util.spec_from_file_location("dv", P)
d = importlib.util.module_from_spec(s)
s.loader.exec_module(d)
slug, real, lock, seen = sys.argv[1], subprocess.run, threading.Lock(), []

def run(cmd, *a, **k):
    t0 = time.monotonic()
    done = real(cmd, *a, **k)
    with lock:
        seen.append((list(cmd), k.get("input"), t0, time.monotonic()))
    return done

def git_of(rows):
    out = []
    for c, _i, t0, t1 in rows:
        if os.path.basename(c[0]).startswith("git"):
            a = c[1:]
            out.append((a[2:] if a[:1] == ["-C"] else a, t0, t1))
    return out

subprocess.run = run
pop = d.read_population(".", d.BASELINE, slug)
phase1 = list(seen)
d.read_population = lambda *a, **k: pop
src = d.read_report_sources(".", slug, d.BASELINE)
d.derive_entries(src)
subprocess.run = real
mine = f"memory/builds/{slug}"
units = [u for u, p in pop[2]["spec_of"].items() if p.startswith(mine + "/")]
foreign = set()
for a, _t0, _t1 in git_of(phase1):
    for tok in a:
        p = tok.split(":", 1)[-1]
        if not p.startswith("memory/builds/") or p == mine or p.startswith(mine + "/") or p == d.V2:
            continue
        if "/reviews/" in p and any(u in Path(p).read_text(encoding="utf-8") for u in units):
            continue
        foreign.add(p)
print(f"foreign {len(foreign)}", *sorted(foreign))
print(f"spec_of builds {len({p.split('/')[2] for p in pop[2]['spec_of'].values()})}")
every = git_of(seen)
print(f"blob batches {sum(a[:2] == ['cat-file', '--batch'] for a, *_ in every)}")
for a, *_ in every:
    if a[:1] == ["show"]:
        print("show", *a[1:])
print(f"merge-base {sum(a[:1] == ['merge-base'] for a, *_ in every)}")
head = ["log", "--full-history", "--no-merges", "--date-order", "--reverse", "--format=%H %P", "--"]
logs = [(a, t0, t1) for a, t0, t1 in every if a[:2] == ["log", "--full-history"]]
peak = max((sum(s0 <= t0 < s1 for _b, s0, s1 in logs) for _a, t0, _t in logs), default=0)
print(f"spec logs {len(logs)} · argv changed {sum(a[:-1] != head for a, *_ in logs)} · overlap "
      f"{peak} · bound {min(d.PICKAXE_JOBS_MAX, os.cpu_count() or 1)}")
awk = [i for c, i, *_ in seen if os.path.basename(c[0]).startswith("awk")]
print(f"awk {len(awk)} · distinct {len(set(awk))}")
```

`$S/probe-blobs.py` compares `read_blobs` with the old read over a throwaway repository holding a
lone CR, a non-UTF-8 blob, a plain blob, a tree and a missing path:

```python
"""probe-blobs.py: read_blobs answers what run_git's show answered."""
import importlib.util, subprocess, tempfile
from pathlib import Path
P = "memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py"
s = importlib.util.spec_from_file_location("dv", P)
d = importlib.util.module_from_spec(s)
s.loader.exec_module(d)
BODIES = {"lone-cr": b"a\rb\r\nc\r\r\n", "not-utf8": b"\xff\xfe x\r\n", "plain": b"x\n",
          "dir/f": b"y\n"}
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as r:
    for name, body in BODIES.items():
        Path(r, name).parent.mkdir(exist_ok=True)
        Path(r, name).write_bytes(body)
    for argv in (["init", "-q"], ["-c", "core.autocrlf=false", "add", "-A"],
                 ["-c", "user.name=p", "-c", "user.email=p@example.invalid", "commit", "-qm", "p"]):
        subprocess.run(["git", "-C", r, *argv], check=True)
    keys = [("HEAD", n) for n in (*BODIES, "dir", "absent")]
    got = d.read_blobs(r, keys)
    for k in keys:
        print(k[1], got[k] == d.run_git(r, "show", f"{k[0]}:{k[1]}"))
```

### The before-and-after harness

AC6, AC7 and AC8 run in one detached worktree at the base, with the built instrument copied over
the tracked one. The report reads the instrument's blob from `HEAD`, never from the file, and the
fixture copies the file's bytes into its repository, so both instruments see one input in every
run. `$B` is the build's worktree root.

```bash
I=memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py
git -C "$B" worktree add --detach "$S/wt" 5de5f342f
git -C "$B" show "5de5f342f:$I" > "$S/before.py"
cp "$B/$I" "$S/wt/$I"
cd "$S/wt"
```

### Alternatives rejected

- `read_blobs_at` alone, with None taken as final. It is one call shorter, and it turns a non-UTF-8
  blob the old read decoded with replacement into an absent one, which changes bytes on a tree
  holding one.
- A `run_git` show for each None answer. It is exact, but every spec's creation commit asks a
  parent that lacks the path, so it spends one spawn per spec, the cost S2 removes.
- Copying `read_ancestors` and the pool bound into the instrument. `deviation_join` owns both, and
  the instrument already loads the kit's modules.

### Files touched (estimate)

- `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py`

## 5. Acceptance criteria

- **AC1** — When `python "$S/probe-spawns.py" dWellOiledMachine` runs from the build's worktree root,
  it prints `foreign 0` and a `spec_of builds` count above 1.
  Red when: an arm still iterates every chain build, so a pickaxe folder, a prompt or a review
  pinning no unit of the slug appears in a population spawn; or `spec_of` narrows to the slug.
- **AC2** — When the same probe runs, it prints `blob batches` at most 5 and `show` lines naming
  only the five single reads S2 keeps. When `python "$S/probe-blobs.py"` runs, it prints six lines,
  each ending `True`.
  Red when: a loop still spawns a `show` per request, a lone CR comes back as CR, or a non-UTF-8
  blob or the tree reads None where the old read decoded it.
- **AC3** — When the same `probe-spawns.py` run ends, it prints `merge-base 0`.
  Red when: `check_ancestor` still spawns `git merge-base --is-ancestor`.
- **AC4** — When the same `probe-spawns.py` run ends, it prints `argv changed 0` and an `overlap`
  above 1 and at most its `bound`.
  Red when: the per-spec logs run serially, run past the bound, or change their argv.
  fixture: a host with at least two CPUs, since a one-CPU bound is 1.
- **AC5** — When the same `probe-spawns.py` run ends, its `awk` count equals its `distinct` count.
  Red when: `extract_outside_gen` is uncached, so a revision's `after` and the next `before` each
  spawn `awk`.
- **AC6** — When, in `$S/wt`, `python "$S/before.py" --report dWellOiledMachine > "$S/before.txt"`
  and `python "$I" --report dWellOiledMachine > "$S/after.txt"` have both run, `cmp
  "$S/before.txt" "$S/after.txt"` prints nothing and both runs exit with the same code. Both files' last
  summary line opens `deviations: report dWellOiledMachine ·`.
  Red when: a member, an entry, a Head line or the order differs, or either run printed `nothing
  measured`.
  cost: the before run is the slow instrument, about 80 minutes on a Windows node by the brief's
  claim; start it in the background first.
- **AC7** — When, in `$S/wt`, each instrument runs `--fixture` and then `--report dTrueNorth
  --fixture`, every plant composed, `cmp` of the before and after output of each mode prints
  nothing.
  Red when: a fixture member, entry or verdict line differs, the `two-branch` and `audit-pin` plants'
  ancestry answers included.
- **AC8** — When, in `$S/wt`, `time python "$I" --report dWellOiledMachine --write` and then `time
  python "$I" --report dWellOiledMachine --check` run, each `real` time is under 8 minutes and the
  `--check` run prints no `differs from its render` line. Both times are recorded beside the 80
  minutes before.
  Red when: either run takes 8 minutes or more, or the report `--write` wrote fails its own compare.
  figure: the 80 minutes is PINNED, the brief's claim of 2026-12-21 for a Windows node and not
  re-measured here; the 8-minute ceiling is one tenth of it, the goal's "minutes, not 80"; the after
  times are DERIVED at observation.

## 6. Gates

The bar runs once after the build, through `bash tools/push-main.sh`. The legs this unit's file
trips:

`chain-packet self-test` · `recall floor` · `recall floor arms` · `policy fixtures` · `memory hygiene`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-21 · initial draft.

## 9. Reuse audit

The seams extended, each read at the base: `tools/memory-tree/tree_lib.py#read_blobs_at`, the kit's
one `git cat-file --batch` reader, which `tools/memory-tree/deviation_join.py#read_blobs` wraps the
same way; `tools/memory-tree/deviation_join.py#read_row_commits`, whose bound and pool shape S4
reuses; and `tools/memory-tree/deviation_join.py#read_ancestors`, imported for S3. No reuse scout
record of dClosedLoop names this unit, so the probe was the brief's Reuse section and a grep of the
kit.

Recall terms used: `read_blobs_at`, `cat-file --batch`, `batch-check`, `read_ancestors`,
`PICKAXE_JOBS_MAX`, `ThreadPoolExecutor`, `read_adding_commits`, `GEN_REGION_AWK`, `lru_cache`.

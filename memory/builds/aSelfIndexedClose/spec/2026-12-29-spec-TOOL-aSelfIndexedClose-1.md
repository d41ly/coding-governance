# TOOL-aSelfIndexedClose-1 — an unattended close renders and stages the views its records move before it commits

**Status:** CLOSED · rev-1 · 2026-12-30 · node a · Tier-2 · base 609c8f78 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-30-build-TOOL-aSelfIndexedClose-1-acceptance-ledger.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-TOOL-aSelfIndexedClose-1-agent-ledger.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-1-agent-ledger.md) | log | TOOL-aSelfIndexedClose-2 |
| [2026-12-30-build-TOOL-aSelfIndexedClose-1-deviation-2.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-1-deviation-2.md) | deviation | — |
| [2026-12-30-build-TOOL-aSelfIndexedClose-1-role-metrics.tsv](../build/2026-12-30-build-TOOL-aSelfIndexedClose-1-role-metrics.tsv) | log | TOOL-aSelfIndexedClose-2 |
| [2026-12-30-build-TOOL-aSelfIndexedClose-1-widen-1.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-1-widen-1.md) | widen | — |
| [2026-12-30-build-TOOL-aSelfIndexedClose-1-widen-2.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-1-widen-2.md) | widen | — |
| [2026-12-29-prompt-TOOL-aSelfIndexedClose-1-1-prompt-writer.md](../prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aSelfIndexedClose-1-2-spec-writer.md](../prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md](../prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md) | research | TOOL-aSelfIndexedClose-2 |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-1-1-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-1-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-1-2-builder.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-1-2-builder.md) | log | — |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-1-3-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-1-3-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-1-4-builder.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-1-4-builder.md) | log | — |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-1-fix-round1.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-1-fix-round1.md) | journal | — |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-1-fold.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-1-fold.md) | research | TOOL-aSelfIndexedClose-2 |
| [2026-12-30-review-TOOL-aSelfIndexedClose-1-diff-review-round1.md](../reviews/2026-12-30-review-TOOL-aSelfIndexedClose-1-diff-review-round1.md) | diff-review | TOOL-aSelfIndexedClose-2 |

<!-- /gen:spec-records -->

## 1. Goal

An unattended `--close` commits its own record in an adopter whose pre-commit hook does not render the
build index. Today a bar that leaves a flake or leg-tail record moves the build README's generated
region, the close commits without rendering it, the hook refuses, and the close ends at check 69 with
every Definition-of-Done item met.

## 2. Scope (IN)

- **S1** — A new helper in `tools/unattended/unattended.sh`, `write_close_views`, stands beside
  `write_close_commit`. It calls `render_index_views own` and prints one line on how that went. It returns
  0 always, so a miss refuses nothing. Observed by AC1, AC3 and AC4.
- **S2** — `write_close_commit` calls it after its nothing-staged return and before its commit. A re-close
  that changed no byte of the record still renders nothing and commits nothing. Observed by AC1 and AC5.
- **S3** — Under `primary`, `--close` calls it just before the last line, which names the commit the
  operator owes, so that commit carries the views too. Observed by AC2.
- **S4** — New arms in `tools/unattended/unattended.test.sh`, over the fixture of the view-render arms,
  hold S1 to S3. Observed by AC1 to AC5, each of which its arm repeats.
- **S5** — `tools/unattended/README.md` and `help/commit-render.md` say that the close renders its own
  views, whatever the hook does. Observed by AC6.

## 3. Non-goals (OUT)

- No change to `memory.staged-render`, to its default or to the pre-commit hook. The driver does not lean
  on the hook, and it does not read the key.
- No change to `render_index_views`, to `write_ask_views` or to `write_run_record`. The render at the asks
  stays, because its staged paths go into the set the bar tie reads.
- No render on a close that ends before its phase write. A refused close, and check 105 on a node that may
  not land, leave staged records whose commit a session makes by hand, and the hook then names the repair.
- No new `fail` branch, no change to check 69 and no use of a flag that skips a hook.
- No kit version is raised here. The lander does that at the push.

### Edges

- **hands-off** external — the staged records of a close that ends before its phase write, as above.

## 4. Design

### The defect, observed

`run_leg_records` (`tools/unattended/unattended.sh#run_leg_records`) stages each flake and leg-tail record
as the bar is read. The only render on that path is `write_ask_views`, which runs only where an ask was
filed. `write_close_commit` then commits. The probe below, over the driver at the base, exits 2 at check 69
naming the fixture build's README as `stale — differs from a fresh render`. Gov does not meet it, since
its own policy file sets `memory.staged-render` to `on` and its hook renders into the commit.

### The helper

```bash
write_close_views() { # -> 0 always; one line on how the render went
  local why=""
  render_index_views own || :
  if [ -n "$IV_WHY" ]; then why=$IV_WHY
  elif [ "$IV_RC" != 0 ]; then why="the generator exited $IV_RC after ${RB_TOOK}s"
  elif [ "$IV_STAGED" = 0 ]; then why="git could not stage the $IV_COUNT path(s) the render moved: $IV_PATHS"
  fi
  ...   # one of the two lines below, then the generator's own output, indented, where it exited non-zero
  return 0
}
```

| State | The line, after `unattended: --close — ` |
|---|---|
| rendered and staged | `re-rendered the generated views and staged <n> path(s): <paths, or none>` |
| any miss | `the generated views were not re-rendered and staged: <why>; until they are, the commit of this record meets a stale index — repair: <IV_FIX><derive_index_repair>` |
| either, with `IV_LEFT` not empty | the line, then `; left unstaged, changed outside this render: <paths>` |

- `own` stages only a path that still holds the blob the generator said it wrote, so a file another process
  saved during the render is named and never staged. `render_index_views` also renders nothing over a dirty
  input. Both rules live there, and this helper repeats neither.
- The line on a miss does not hold the words `re-rendered the generated views`, which an existing arm
  asserts are absent over a dirty README.
- Write no apostrophe inside a `${IV_LEFT:+…}` expansion. Two of them, one per branch of an `if`, pair up
  across the `else`, so one branch prints nothing and `bash -n` stays silent. A draft met this on bash 5.3.

### Where it is called

`write_close_commit` returns early where the run-state file has no staged change. The call goes between that
return and the bounded `git commit`, which resets `RB_OUT` itself, so check 69 still prints the commit's
output. In `verb_close` the second call stands just before the `echo` that opens `unattended: close OK` under
`primary`. That commit is the operator's, and the views are in its stage.

`write_run_record` renders again after a clean close where a runlog kit is installed. Under `in-place` that
is a second commit and comes too late for this one. Under `primary` it hides the defect in a repository that
holds that kit, so the fixture holds none.

### The probe

The criteria run this script, kept in the run's scratch. It lifts the fixture's functions out of the suite and
runs no suite. `<kit>` is the unattended kit graded, so the base reads through a copy of the kit at 609c8f78.

```bash
#!/usr/bin/env bash
# <scratch>/close_probe.sh <gov root> <kit> in-place|primary|dirty|no-generator|same
T="$1/tools/unattended/unattended.test.sh"; HERE=$2; SCRIPT=$2/unattended.sh; case=$3; st=0; n=0
KIT_REL=tools/unattended; TOOL_REL=tools; rv_top=$1; rv_py=python; rv_gen=tools/memory-tree/gen_build_index.py
rv_asks=$(sed -n 's/^ASKS_CMD="\(.*\)"$/\1/p' "$1/.unattended.conf")
RVOVR="--override closing-review-recorded --reason none --override build-complete --reason open"
eval "$(sed -n '/^add_facts() {/,/^}/p; /^slice_fn() {/,/^}/p; /^  run_rv() {/p; /^  run_rv_git() {/p
  /^  build_rv_fixture() {/,/^  }$/p; /^  check_rv_commit() {/,/^  }$/p' "$T")"
if [ "$case" = same ]; then            # the record is unstaged, so nothing may be rendered or committed
  cd "$(mktemp -d)" && git init -q . && echo rec > RUN.md && git add RUN.md
  git -c user.name=t -c user.email=t@t.test -c core.hooksPath=/none commit -q -m base; h=$(git rev-parse HEAD)
  GIT() { git "$@"; }; write_close_views() { echo RENDERED; }; LANDER=lander
  slice_fn write_close_commit; write_close_commit tMend RUN.md
  [ "$h" = "$(git rev-parse HEAD)" ] && echo "head: same"; exit
fi
rv_dir=$(mktemp -d); rv_oroot=$(mktemp -d); rv_out=$(mktemp -d); mode=primary
case "$case" in in-place|no-generator) mode=in-place ;; esac
build_rv_fixture "$mode"; mkdir -p "$rv_dir/tools/run-gates"
cat > "$rv_dir/bin/bar.sh" <<'B'
d="$(git rev-parse --git-dir)/gate-run/$GATE_RUN_ID"; mkdir -p "$d"
printf 'head\t%s\ntree_clean\tyes\n' "$(git rev-parse HEAD)" > "$d/header"
printf 'verdict\tGREEN\nfailed\t0\ntree_moved\tno\n' > "$d/verdict"
B
cat > "$rv_dir/tools/run-gates/verdict_flow.py" <<'P'
import pathlib, sys
a = sys.argv
if a[1] != "flakes":
    sys.exit(print("laps  none"))
b, u = a[a.index("--build") + 1], a[a.index("--unit") + 1]
p = pathlib.Path(f"memory/builds/{b}/build/2026-08-02-build-{u}-flake-1.md")
p.parent.mkdir(exist_ok=True)
p.write_text(f"# Flake record\n\n**Serves:** log {u}\n", encoding="utf-8", newline="\n")
print(f"verdict-flow: wrote {p.as_posix()} · 1 leg(s), 0 flake(s)")
P
if [ "$case" = no-generator ]; then run_rv_git rm -qf "$rv_gen"; run_rv_git config core.hooksPath /none; fi
run_rv_git add -A; run_rv_git commit -q --amend --no-edit --no-verify
[ "$case" != dirty ] || echo edit >> "$rv_dir/memory/guides/BUILD-METHOD.md"
out=$(run_rv --close tMend $RVOVR); echo "close: exit $?"
grep -a 'generated views\|check 69\|close OK\|stale' <<<"$out"
run_rv_git status --porcelain | sed 's/^/status: /'
[ "$case" != primary ] || { run_rv_git commit -q -m "records(tMend): close — LANDING" >/dev/null 2>&1; echo "operator commit: exit $?"; }
run_rv_git log -1 --format='head: %s'; run_rv_git show --name-only --format= HEAD | sed 's/^/holds: /'
[ "$case" = no-generator ] || check_rv_commit | grep -a 'build-index: clean\|DRIFT'
rm -rf "$rv_dir" "$rv_oroot" "$rv_out"
```

### Inventory

One function, `write_close_views`, graded by the `sh.function` cell of `.lexicon.conf`. It mints no conf
key, no verb, no check number and no file.

### Files touched (estimate)

- `tools/unattended/unattended.sh` — the helper and its two calls
- `tools/unattended/unattended.test.sh` — the arms, their skip count and the floors
- `tools/unattended/README.md` — the paragraph on what a clean close renders
- `help/commit-render.md` — a short section on the unattended close
- `memory/project/shell-role.txt` — the rows of the two shell files, raised to their new counts through a
  widen record in this build's `build/` folder
- `memory/map/generated/symbols.json` — rendered

The last one is a rendered file that unit 2 moves as well. Whichever lands second renders it again.

### Bug classes

- `fixture-passes-by-finding-nothing` — a close that leaves no record, or a hook that renders, passes at the
  base too. Each arm asserts that the flake record is in the commit or in the stage.
- `failed-stage-reads-as-nothing-staged` — the helper reads `IV_STAGED` and never reports a stage git refused.
- `two-answers-to-one-question` — the staging rules stay in `render_index_views`, and nothing here copies them.

### Alternatives rejected

- A render inside `run_leg_records`, by the writer of the record — lost to cost and to order: it would render
  once per record kind, and before the close's last writes · `tools/unattended/unattended.sh`
- `memory.staged-render` turned on by default — lost to scope: a hook that adds paths nobody staged is the
  adopter's choice · `help/commit-render.md`
- A refusal where the render misses — lost to the paid bar: a hand render repairs it, and the hook still
  decides · `memory/builds/dMendedRecall/spec/2026-10-01-spec-TOOL-dMendedRecall-2.md`

## 5. Production-readiness checklist

- security — no new input and no new write surface. The paths staged are the ones the generator names, each
  held to its blob, and the hook is never skipped.
- perf / scale — one more render per close, bounded by `GATE_BOUND` as every bounded command is. The
  generator's check took 29 s over this repository, PINNED on node a on 2026-12-29. A close that filed an ask
  renders twice.
- error / empty / loading states — no generator, a dirty input, a generator that fails and a stage git refuses
  each print the miss line with the repair, and the close goes on. With no memory-tree kit at all no close
  runs, at the base too: `load_slug_class` finds no slug grammar and check 1 refuses. So the state this helper
  can meet is a kit that lacks its generator.
- observability — one line per close says what was staged or why nothing was.
- risks — under `in-place` a render that also meets another process's change leaves that path unstaged and the
  tree dirty, and the line names it.
- testing — the probe above, and the arms by a direct run of their block. The suite itself waits for the
  owner's typed opt-in.
- migration — none. The kit's next update carries it, and no conf key moves.
- user docs — `help/commit-render.md`.

## 6. Acceptance criteria

`<kit>` is this unit's `tools/unattended`, as an absolute path. The fixture's pre-commit is the generator's
`--check` and renders nothing.

- **AC1** — When `bash <scratch>/close_probe.sh <gov> <kit> in-place` runs, it prints `close: exit 0`, a line
  holding `re-rendered the generated views and staged 1 path(s)` and the fixture build's README, and
  `head: records(tMend): close — LANDING`. The `holds:` lines name `RUN.md`, `README.md` and the flake record,
  no `status:` line follows, and the clean checkout prints `build-index: clean`.
  Red when: the call in `write_close_commit` is taken out. The base prints `close: exit 2` and check 69.
- **AC2** — When `close_probe.sh <gov> <kit> primary` runs, the `status:` lines show the record, the README and
  the flake record staged, then `operator commit: exit 0`, and the clean checkout prints `build-index: clean`.
  Red when: the call under `primary` is taken out. The base prints `operator commit: exit 1`.
- **AC3** — When `close_probe.sh <gov> <kit> dirty` runs, over an unstaged edit of a tracked guide, the close
  exits 0. Its line says the views were not re-rendered and staged, and names
  `memory/guides/BUILD-METHOD.md` and the repair. No `status:` line shows the build README, and the guide's
  edit stays unstaged.
  Red when: the helper calls the generator itself, or the miss prints nothing or refuses.
- **AC4** — When `close_probe.sh <gov> <kit> no-generator` runs, over a memory-tree kit without its
  `gen_build_index.py` and with no hook, it prints `close: exit 0`, the miss line, and `head: records(tMend): close — LANDING`.
  Red when: a miss returns non-zero into the close, or stops it.
- **AC5** — When `close_probe.sh <gov> <kit> same` runs, over a record with no staged change, it prints
  `nothing was committed` and `head: same`, and no `RENDERED` line.
  Red when: the call stands above the nothing-staged return.
- **AC6** — When `grep -c 'write_close_views' tools/unattended/README.md` runs, it prints 1 or more, where the
  base prints 0. `grep -c 'unattended close' help/commit-render.md` prints 1 or more, where the base prints 0.
  Read whole, both say that the close renders its own views with the key off, that a dirty input stops the
  render and not the close, and that the hook still decides.
  Red when: a page leaves the render to the hook alone, or says a miss refuses the close.

## 7. Gates

`unattended kit gate` · `unattended skill wiring` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `harness arms (fail branches armed or pinned)` · `portability (shell lines only shrink)` · `scratch-guard self-test` · `tier2-review self-test` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `docs` · `memory hygiene`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 AC4 AC5 · each call taken out in turn, the call moved above the nothing-staged return, and a miss made to return 1 into the close · the suite's assertion floor and its shard's, raised by the arms' count

The arms go in the view-render block. `build_rv_fixture` takes a second argument for a green bar and a planted
`flakes` verb, committed before the hook is armed, as the probe plants them. The block's skip branch counts the
new assertions too. The main loop observes the block RED at the base and GREEN after, by a direct run of it.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-29 · initial draft.

## 10. Reuse audit

The seam is `render_index_views` in `tools/unattended/unattended.sh`, whose `own` mode `write_opening_commit`
and `run_attended_hold` already call. The shape of the line is `write_ask_views`'. No reuse scout ran for this
unit, so the finding rests on reading those functions and every caller of the render. No existing seam fits
the reporting line itself: `write_ask_views` counts asks in each of its lines and records the bar tie's set.

`TOOL-dMendedRecall-2` turned down a render at commit time, because one in `write_close_commit` alone leaves
the `primary` path stale. The second call, under S3, answers that. `TOOL-dAlignedCarrier-9` is the same failure
met through the asks.

Recall terms used: write_close_commit, render_index_views, staged-render, check 69, in-place, flake record,
leg-tail, views, pre-commit, hygiene check 9.

# DEPL-dBlankedReceipt-6 — the lookup-cutoff fixture arm builds the history each case names and asserts it before the engine runs

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 16191ff7 · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2 DEPL-dBlankedReceipt-3 DEPL-dBlankedReceipt-4 DEPL-dBlankedReceipt-5 |
| [2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2 DEPL-dBlankedReceipt-3 DEPL-dBlankedReceipt-4 DEPL-dBlankedReceipt-5 |
| [2026-12-19-build-DEPL-dBlankedReceipt-6-1-acceptance-ledger.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-6-1-acceptance-ledger.md) | log | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-6-deviation-12.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-6-deviation-12.md) | deviation | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-6-deviation-13.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-6-deviation-13.md) | deviation | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-6-disposition-5.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-6-disposition-5.md) | disposition | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-6-override-2.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-6-override-2.md) | override | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-6-1-prompt-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-6-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-6-2-spec-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-6-2-spec-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-6-3-prompt-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-6-3-prompt-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-6-4-spec-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-6-4-spec-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-6-fold.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-6-fold.md) | research | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-6-repair-brief.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-6-repair-brief.md) | research | — |
| [2026-12-19-review-DEPL-dBlankedReceipt-6-closing-diff-round2.md](../reviews/2026-12-19-review-DEPL-dBlankedReceipt-6-closing-diff-round2.md) | diff-review | DEPL-dBlankedReceipt-5 |

<!-- /gen:spec-records -->

## 1. Goal

DEPL-dBlankedReceipt-5's fixture arm, `run_lookup_case` in
`tools/memory-tree/check-memory-hygiene.test.sh`, never builds a fixture history. Its six commit
calls are spelled `run_dated_commit2026-...` with no space, an unknown command that exits 127, and
the setup block's output goes to `/dev/null`. HEAD is never born, so no case builds the merge,
deletion or shallow clone it names. That is blocker B1 of the closing diff review, round 1
(`2026-12-19-review-DEPL-dBlankedReceipt-5-closing-diff-round1`).

This unit repairs the arm. Each case builds its history, stops red on any setup step that fails, and
asserts the state it built before the engine runs. The arm then reds at the base engine on its merge
case and passes all five cases at the unit's engine. It owns the repair brief's D11, D12, D13, T8
and T9 (`2026-12-19-prompt-DEPL-dBlankedReceipt-6-repair-brief`); §6 maps each to its criteria.

## 2. Scope (IN)

- **S1** — The six fixture commit calls are spelled as calls of `run_dated_commit` with the date as
  its first argument, `run_dated_commit 2026-08-20T00:00:00 base` and the five like it. Observed by
  AC1, AC2 and AC4.
- **S2** — A fixture setup step that fails ends the case red, never silently. The case's subshell
  sets `set -e` before the fixture block, and the block is the §4 case text as spelled: no `&&`
  chain, every commit call on its own line, and short steps joined by semicolons. `set -e` sees every
  member of a semicolon list, so a failed step ends the case before the setup line and the engine
  run. Observed by AC5.
- **S3** — Each case asserts its own setup after the fixture block and before the engine runs. HEAD
  is born in every case. MERGE_HEAD stands in merge. A commit deleting the lookup is in history in
  merge, read from MERGE_HEAD, and in indel, read from HEAD. In deleting, the lookup is in HEAD's tree
  and not in the index. A failed assertion prints `lookup fixture <case>: setup FAIL — <what>` on
  stderr and ends the case. All met, the case prints `lookup fixture <case>: setup ok` on stdout and
  then runs the engine. Observed by AC2, AC4, AC6, AC7 and AC8.
- **S4** — Each of the five call sites asserts `lookup fixture <case>: setup ok` with the suite's
  `hit` as its first line, before its verdict lines. The comment above the calls says each case
  first proves its fixture. Observed by AC9.

## 3. Non-goals (OUT)

- Round 1's M1, the re-added lookup's cutoff in `check-memory-hygiene.sh`. It is a medium, carried
  to the exit as M8 says.
- The left-shift gate round 1 proposes for unspaced function calls. `TOOL-aPrunedIndex-25` already
  holds that class, `fixture-passes-by-finding-nothing`.
- Any change to `tools/memory-tree/check-memory-hygiene.sh`.
- The verdict lines of the five cases. Their `hit` and `miss` strings stay byte-identical, and so do
  `write_lookup_spec`, `run_dated_commit` and the fixture conf the arm writes.
- New cases. Round 1's M1 fix proposes two, for a delete, re-add and staged-delete history and for a
  merge whose HEAD holds the lookup; they belong to whichever unit takes M1.
- The kit version, minted by `tools/push-main.sh` at the landing.
- Any write into an adopter repository.

### Edges

- **consumes-from** external — DEPL-dBlankedReceipt-5's arm, which this unit repairs, and its engine,
  both as landed at `df09346b6`. That unit is CLOSED and its text frozen, so it declares no edge
  back and the edge is not a sibling join. Without that engine the merge case has no green to reach.
- **hands-off** external — round 1's M1, carried to the exit as a medium.
- **hands-off** external — the unspaced-call class gate, held by `TOOL-aPrunedIndex-25`.

## 4. Design

### The defect, read at `df09346b6`

The suite's blob is `024d66fa` at `df09346b6` and at this run's HEAD `db63a9489`, compared by
`git rev-parse` on 2026-12-19. The helper is defined at
`tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:4964`. The six calls are at
`tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:4972`, `:4975`, `:4976`, `:4978`, `:4980`
and `:4982`, each spelled `run_dated_commit2026-...`. The fixture block is `{ ... } >/dev/null 2>&1`
(`tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:4968` to `:4986`), and the engine runs
after it whatever it built (`:4987`). The call sites assert verdicts only
(`tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:4991` to `:5005`), through the suite's
`hit` and `miss` (`tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:1314` and `:1315`).

Two readings, PINNED on 2026-12-19 with GNU bash 5.3.9:

| Reading | Result |
|---|---|
| The arm as landed, `held` case, at the unit's engine | no setup line; the engine still runs and prints the `tFixture-65.md` verdict over an unborn HEAD |
| A `set -e` subshell whose caller sits in a tested context | `set -e` is ignored, so a failed step runs on to the next |

The second reading is bash's documented rule: `set -e` is ignored in a function or compound command
run where its status is tested, and in every member of an `&&` list but the last. So S2 alone holds
only while the call sites stay at top level, as they are, and S3's assertions are what hold
otherwise. Each covers the other's gap.

### The case after this unit

`run_lookup_case` keeps its signature and its fixture, and changes in four places: `set -e` at the
top of the subshell, one step per line, the assertion block, and the setup line. The plants of §6
are keyed to the lines this text spells, so the builder keeps them as written: the `merge` merge
line, and the `git rm -q "$_lk"` that opens the `indel)` and `deleting)` arms.

```bash
run_lookup_case() { # case -> a fresh fixture staged as the case states, and the engine's --staged output over it
  _ls=$(mktemp -d)
  ( cd "$_ls" || exit 1
    set -e
    {
      git init -q --template= -b main .
      printf '...the conf line, unchanged...' > .memory-tree.conf
      mkdir -p kits/map "$D/spec"; : > "$_lk"; printf 'sentinel\n' > memory/HYGIENE.md
      git add -A
      run_dated_commit 2026-08-20T00:00:00 base
      _lsl="The seam is \`$_lk\`."
      case $1 in
        merge) git checkout -q -b side; : > side.txt; git add side.txt
          run_dated_commit 2026-08-21T00:00:00 side
          git checkout -q main; git rm -q "$_lk"
          run_dated_commit 2026-09-01T00:00:00 deleted
          write_lookup_spec 2026-09-02 64 '...unchanged...'
          git add -A
          run_dated_commit 2026-09-02T00:00:00 spec
          git checkout -q side; git merge -q --no-ff --no-commit main ;;
        held) write_lookup_spec 2026-09-02 65 '...unchanged...'; git add -A ;;
        indel) git rm -q "$_lk"
          run_dated_commit 2026-09-01T00:00:00 deleted
          write_lookup_spec 2026-09-01 67 "$_lsl"; write_lookup_spec 2026-08-31 68 "$_lsl"; git add -A ;;
        shallow) git rm -q "$_lk"
          run_dated_commit 2026-09-01T00:00:00 deleted
          git clone -q --depth 1 "file://$_ls" s; cd s; mkdir -p "$D/spec"
          write_lookup_spec 2026-09-02 69 "$_lsl"; git add -A ;;
        deleting) git rm -q "$_lk"; write_lookup_spec 2026-09-02 66 "$_lsl"; git add -A ;;
      esac
    } >/dev/null 2>&1
    _lbad=
    git rev-parse -q --verify HEAD >/dev/null || _lbad="HEAD is not born"
    case $1 in
      merge) _ltip=MERGE_HEAD
        git rev-parse -q --verify MERGE_HEAD >/dev/null || _lbad="no MERGE_HEAD, so no merge is in progress" ;;
      *) _ltip=HEAD ;;
    esac
    case $1 in merge|indel)
      [ -n "$(git log --diff-filter=D --format=%H "$_ltip" -- "$_lk" 2>/dev/null)" ] \
        || _lbad=${_lbad:-"no commit deleting $_lk in $_ltip's history"} ;; esac
    case $1 in deleting)
      [ -n "$(git ls-tree -r --name-only HEAD -- "$_lk")" ] || _lbad="HEAD's tree does not hold $_lk"
      [ -z "$(git ls-files -- "$_lk")" ] || _lbad="the index still holds $_lk" ;; esac
    [ -z "$_lbad" ] || { echo "lookup fixture $1: setup FAIL — $_lbad" >&2; exit 1; }
    echo "lookup fixture $1: setup ok"
    bash "$SCRIPT" --staged 2>&1 )
  rm -rf "$_ls"
}
```

The `...unchanged...` elisions stand for the landed text, which the builder does not touch. The
engine run stays the subshell's last command, so its non-zero exit under `set -e` ends the subshell
after its output is written. The deletion assertion of merge reads MERGE_HEAD because that is where
the fixture puts the deletion: HEAD is `side`, whose own history never removes the file, which is
the state D8 is about. In the shallow case every assertion runs in the clone `s`, where HEAD is the
one fetched commit.

The FAIL line goes to stderr because the suite captures stdout into `$out` and prints only what
`hit` and `miss` print. On stderr it reaches the suite's log beside the `FAIL missing:` line the
setup `hit` prints.

### The call sites after this unit

```bash
# Each case first proves its fixture built what it names, then that its spec was staged and graded.
out=$(run_lookup_case merge)
hit  'lookup fixture merge: setup ok'
hit  '2026-09-02-spec-tFixture-64.md is staged as A'
miss 'tFixture-64.md (§10 Reuse audit'          # D8: the merge is graded as the tree it creates
out=$(run_lookup_case held)
hit  'lookup fixture held: setup ok'
...
```

The same `hit` opens the indel, shallow and deleting call sites, and every verdict line is kept.

### What the arm does not check

- The assertions prove the shape of the history, never its dates. The indel verdict line's
  `stopped counting at its deletion, 2026-09-01)` is what pins the deletion's date.
- The shallow case asserts only that HEAD is born in the clone. Its shallowness is witnessed by the
  engine's SKIPPED line, which the call site asserts.
- The held case asserts only that HEAD is born. That the lookup is in its index follows from the
  base commit, and nothing asserts it separately.
- A step that `set -e` cannot see, in a caller context that ignores it, is caught only when it
  breaks a state S3 asserts. A step outside that set, such as a `write_lookup_spec` that wrote
  nothing, then reaches the engine, where the verdict lines that need that spec's line catch it.

### Inventory

| Minted | Kind | Cell |
|---|---|---|
| `_lbad` | shell variable in `tools/memory-tree/check-memory-hygiene.test.sh` | none declared for shell variables |
| `_ltip` | shell variable in the same file | none declared for shell variables |
| `lookup fixture <case>: setup ok` | output line of the arm | none |
| `lookup fixture <case>: setup FAIL — <what>` | output line of the arm | none |

No shell function is minted, so `memory/map/generated/symbols.json` does not move.

### Alternatives rejected

- **`|| exit 1` after each step**, round 1's second option. It is about twenty suffixes, and a step a
  later edit adds without one is silent again. `set -e` with one step per line covers a step added
  later by default.
- **A setup assertion helper.** No other arm of the suite needs one, and an inline block with one
  exit point is what the five cases share.
- **The FAIL line on stdout.** It would land in `$out`, which no line prints, so the suite's log
  would show only the missing setup line and not which assertion failed.
- **Asserting the setup through `miss 'setup FAIL'`.** A `miss` passes on an empty output, the
  class this unit repairs. The positive `setup ok` line is what reds on a fixture that built
  nothing.

### Rollout

One commit on the run branch, editing the suite alone. The memory-tree kit's version is minted at
the landing.

### Files touched (estimate)

- `tools/memory-tree/check-memory-hygiene.test.sh`: S1, S2, S3, S4

No line this unit adds spells the lookup's file name: the arm reads it through `_lk`, whose line keeps
its row in the dead-path waiver list, untouched.

## 5. Production-readiness checklist

- security — N/A: a fixture arm of a self-test, writing only under its own `mktemp -d` directory.
- perf / scale — the five cases run the engine as now, about 4 seconds each on this node, PINNED on
  2026-12-19. The assertions add five `git` reads per case at most.
- error / empty / loading states — S2 and S3 are this row: a setup step that fails, or a state the
  fixture did not build, ends the case before the engine runs, and the setup `hit` reds.
- observability — the FAIL line names the assertion that failed and the case it failed in.
- risks — a builder who rewrites a line the §6 plants key on leaves a plant matching nothing. Each
  plant's criterion then shows a `setup ok` line where it expects a FAIL line, so the mismatch is
  visible, not silent.
- testing — §6's direct probes, and the arm itself, declared under §7.
- migration — none. Adopters receive the suite at their next update.
- user docs — N/A: no user-facing behaviour moves. The suite's README row stays true
  (`tools/memory-tree/README.md@af03dc0c:59`, the suite's row, read on 2026-12-19).

## 6. Acceptance criteria

The commands run from the worktree root at the unit's commit. `lk <engine> <case> [plant]` runs the
arm's own `run_lookup_case`, cut from the suite, in a fresh shell, so `set -e` holds as at the
suite's top level. It prints every line naming the setup, a `tFixture-6` spec or the lookup cutoff.
`K` is the unit's engine and `B` is the base engine, exported from `f651fbfca` (blob `69c02636`, the
same as `16191ff7`'s, compared by `git rev-parse` on 2026-12-19). `R` is the run's scratchpad,
spelled as a POSIX path: `tar` refuses a drive-letter root, and then no base engine is exported.

```bash
R=/path/to/the/run/scratchpad   # set to the run's own, in its POSIX spelling
W=$PWD; export T=$W/tools/memory-tree/check-memory-hygiene.test.sh
K=$W/tools/memory-tree/check-memory-hygiene.sh; B=$R/dbr6base/tools/memory-tree/check-memory-hygiene.sh
rm -rf "$R/dbr6base"; mkdir -p "$R/dbr6base" && git archive f651fbfca tools | tar -x -C "$R/dbr6base"
LK=$R/dbr6-lk.sh
cat > "$LK" <<'EOS'
SCRIPT=$1; D=memory/builds/tFixture
eval "$(sed -n '/^good() { cat <<.EOF.$/,/^good10() /p' "$T")"
case ${3:-} in
  merged) _p='s/git merge -q --no-ff --no-commit main/git merge -q --no-ff -m merged main/' ;;
  kept) _p='/deleting)/s/git rm -q "$_lk"/:/' ;;
  undeleted) _p='/indel)/s/git rm -q "$_lk"/: > x.txt; git add x.txt/' ;;
  *) _p='' ;;
esac
eval "$(sed -n '/^_lk=kits\/map\/reuse_lookup.py$/,/^out=\$(run_lookup_case merge)$/p' "$T" | sed '$d' | sed "$_p")"
case ${3:-} in fails) run_dated_commit() { return 127; } ;; noop) run_dated_commit() { :; } ;; esac
run_lookup_case "$2" 2>&1 | grep -F -e 'lookup fixture' -e 'tFixture-6' -e 'stopped counting' -e 'lookup cutoff'
EOS
lk() { bash "$LK" "$@"; }
```

- **AC1** — When `grep -c 'run_dated_commit[0-9]' "$T"` runs it prints `0`, and when
  `grep -c 'run_dated_commit 2026-' "$T"` runs it prints `6`. This is S1.
  Red when: any of the six calls keeps the date glued to the function name, as at `df09346b6`.
  figure: both counts PINNED, the six calls of §4's case text.
- **AC2** — When `lk "$K" merge` runs, it prints `lookup fixture merge: setup ok`, then the
  build-index line naming `2026-09-02-spec-tFixture-64.md is staged as A`, and no line holding
  `tFixture-64.md (§10 Reuse audit`. This is D11's merge case and T8's green half.
  Red when: the fixture builds no merge, so no setup line prints, or the engine names the
  MERGE_HEAD-side spec past the cutoff.
- **AC3** — When `lk "$B" merge` runs, it prints `lookup fixture merge: setup ok`, and one line holding
  `tFixture-64.md (§10 Reuse audit` and `(a reuse_lookup citation`. The suite's `miss` for that
  string is what reds there, on the verdict and not on the setup. This is D12 and T8's red half.
  Red when: the setup fails at the base engine, or the base engine stays silent on the spec, so the
  arm cannot tell the two engines apart.
  figure: the base verdict PINNED on 2026-12-19 over a scratch copy of the §4 case text.
- **AC4** — When `lk "$K" held`, `lk "$K" indel`, `lk "$K" shallow` and `lk "$K" deleting` run, each
  prints `lookup fixture <case>: setup ok` for its case first. Held then prints the line holding
  `tFixture-65.md (§10 Reuse audit` and `(a reuse_lookup citation`. Indel prints the line holding
  `tFixture-67.md (§10 Reuse audit` and `stopped counting at its deletion, 2026-09-01)`, and no line
  holding `tFixture-68.md (§10 Reuse audit`. Shallow prints the line holding
  `the §10 lookup cutoff is SKIPPED — this is a shallow repository`, and no line holding
  `tFixture-69.md (§10 Reuse audit`. Deleting prints the build-index line naming
  `2026-09-02-spec-tFixture-66.md is staged as A`, and no line holding `tFixture-66.md (§10 Reuse audit`.
  This is D11's other four cases and T9.
  Red when: a case builds less than it names, so its setup line is missing, or its verdict moves.
- **AC5** — When `lk "$K" held fails` runs, with `run_dated_commit` planted to return 127, it prints
  nothing: no `lookup fixture held: setup ok` line and no engine line. The suite's setup `hit` then
  prints `FAIL missing: lookup fixture held: setup ok`. This is D13 and S2.
  Red when: a failed step runs on to the engine, so the setup line or a verdict line still prints.
- **AC6** — When `lk "$K" held noop` runs, with `run_dated_commit` planted to do nothing and return 0,
  it prints `lookup fixture held: setup FAIL — HEAD is not born` and no engine line. This is S3's
  HEAD assertion, seen red on a setup that fails without an error.
  Red when: the HEAD assertion is missing, so the engine runs over an unborn HEAD.
- **AC7** — When `lk "$K" merge merged` runs, with the merge planted to commit, it prints
  `lookup fixture merge: setup FAIL — no MERGE_HEAD, so no merge is in progress`. And when
  `lk "$K" indel undeleted` runs, with indel's `git rm` planted to stage another file, it prints
  a line opening `lookup fixture indel: setup FAIL — no commit deleting` and naming the lookup's path
  and `HEAD's history`.
  These are S3's MERGE_HEAD and deletion assertions.
  Red when: either assertion is missing, so its case runs the engine over a history without the
  merge or the deletion it names.
- **AC8** — When `lk "$K" deleting kept` runs, with deleting's `git rm` planted away, it prints
  a line opening `lookup fixture deleting: setup FAIL — the index still holds` and naming the
  lookup's path. This is S3's deleting assertion.
  Red when: the index assertion is missing, so the deleting case grades an index that still holds
  the lookup.
- **AC9** — When `grep -cE "^hit +'lookup fixture (merge|held|indel|shallow|deleting): setup ok'$" "$T"`
  runs it prints `5`, and when `grep -A1 '^out=\$(run_lookup_case' "$T"` runs, each call is followed by
  its own case's setup `hit`. This is S4.
  Red when: a call site lacks its setup `hit`, so a case whose fixture fails is graded on its verdict
  lines alone.
  figure: the count PINNED, one per case.

## 7. Gates

No pass runs the bar or a self-test suite: each criterion above is a direct probe of the arm's own
code, cut from the suite.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `memory-hygiene self-test`

`memory-hygiene self-test` holds the repaired arm and runs outside any pass, as the kit documents.
The merge bar `bash tools/run-gates/run-gates.sh` runs green at the push boundary, through
`bash tools/push-main.sh`.

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC2 AC4 · the lookup cutoff arm's five cases, each opening on its setup line; red at the base engine exported from f651fbfca on the merge case alone, and red at df09346b6's arm on every case's missing setup line · none

The main loop observes the arm RED by a direct check: AC3's base half, which shows the merge case's
`miss` string printed after its setup line. It observes the arm GREEN, all five cases, by AC2 and AC4
at the unit's engine, before the suite runs as a whole.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft from the repair brief
  `2026-12-19-prompt-DEPL-dBlankedReceipt-6-repair-brief`, grounded at `16191ff7` with the arm read at
  `df09346b6`. Its three items are S1 to S3; S4 is the call-site half of item 3, without which a case
  whose setup fails would be graded on its verdict lines alone. The harness and every plant of §6 were
  run on 2026-12-19 over a scratch copy of the §4 case text, at both engines.
- rev-2 · 2026-12-19 · §2 S2 · §6 · folds `2026-12-19-build-DEPL-dBlankedReceipt-6-deviation-12`
  (editorial): S2 states the §4 case text as spelled, short steps joined by semicolons; and
  `2026-12-19-build-DEPL-dBlankedReceipt-6-deviation-13` (editorial): the §6 harness roots its files
  at the run's scratchpad in a POSIX spelling, in place of `$TEMP`. No criterion's observation moves.

## 10. Reuse audit

No reuse scout record names this unit (the dispatch's `task:reuse`), so the probes ran here. The seam
extended is `run_lookup_case` in `tools/memory-tree/check-memory-hygiene.test.sh` with its helpers
`run_dated_commit` and `write_lookup_spec`, kept byte-identical. The setup line is asserted through
the suite's existing `hit` (`tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:1314`), so no
assertion helper is added. For the setup assertion itself no existing seam fits: the suite defines
`hit`, `miss`, `chit` and `cnot` (`tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:1656`),
all reading `$out` after the engine runs, and a grep of the kit's suites for `setup ok` finds none.
The memory-recall query `fixture arm asserts the history it built before the engine runs` (qid 2037)
returned the round-1 review, the class page `memory/gotchas/fixture-passes-by-finding-nothing.md`,
`TOOL-aPrunedIndex-25` and TOOL-aWokenSentinel-26, whose `same` lines assert an arm's entry state in
another suite. That suite's `same` is not defined in this one, and the positive setup line through
`hit` asks for no new helper.

Recall terms used: `fixture setup liveness assertion run_lookup_case MERGE_HEAD unborn HEAD set -e fixture-passes-by-finding-nothing`.

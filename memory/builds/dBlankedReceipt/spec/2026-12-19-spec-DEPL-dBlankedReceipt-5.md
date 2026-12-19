# DEPL-dBlankedReceipt-5 — hygiene check 12 derives its lookup cutoff from the tree being committed and both parents' history

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 16191ff7 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2 DEPL-dBlankedReceipt-3 DEPL-dBlankedReceipt-4 DEPL-dBlankedReceipt-6 |
| [2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2 DEPL-dBlankedReceipt-3 DEPL-dBlankedReceipt-4 DEPL-dBlankedReceipt-6 |
| [2026-12-19-build-DEPL-dBlankedReceipt-5-1-acceptance-ledger.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-5-1-acceptance-ledger.md) | log | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-5-deviation-10.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-5-deviation-10.md) | deviation | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-5-deviation-11.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-5-deviation-11.md) | deviation | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-5-red-fix-2.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-5-red-fix-2.md) | red-fix | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-5-widen-4.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-5-widen-4.md) | widen | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-5-widen-5.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-5-widen-5.md) | widen | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-5-widen-6.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-5-widen-6.md) | widen | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-5-widen-7.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-5-widen-7.md) | widen | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-5-1-prompt-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-5-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-5-2-spec-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-5-2-spec-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-5-3-prompt-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-5-3-prompt-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-5-4-spec-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-5-4-spec-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-5-discovery-brief.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-5-discovery-brief.md) | research | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-5-fold.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-5-fold.md) | research | — |
| [2026-12-19-review-DEPL-dBlankedReceipt-5-closing-diff-round1.md](../reviews/2026-12-19-review-DEPL-dBlankedReceipt-5-closing-diff-round1.md) | diff-review | — |
| [2026-12-19-review-DEPL-dBlankedReceipt-6-closing-diff-round2.md](../reviews/2026-12-19-review-DEPL-dBlankedReceipt-6-closing-diff-round2.md) | diff-review | DEPL-dBlankedReceipt-6 |

<!-- /gen:spec-records -->

## 1. Goal

Hygiene check 12 decides its §10 lookup cutoff from HEAD's tree and HEAD's history. A staged run
during a merge grades a different tree: the index, whose parents are HEAD and MERGE_HEAD. This unit
derives the cutoff from the tree the commit records and from the history of both its parents, so a
merge commit is graded as the tree it creates. The pre-commit hook refused the branch-first
reconciling merge of `origin/main` into this run's branch over a spec that passes at main. The
reconciliation was then committed main-first as `ed012c6d7`, which the hook grades from main's tree.
This unit makes a branch-first merge pass too.

It owns the discovery brief's D8, D9 and D10 and its testing criteria T6 and T7
(`2026-12-19-prompt-DEPL-dBlankedReceipt-5-discovery-brief`). §6 maps each to its criteria.

## 2. Scope (IN)

- **S1** — Under `--staged`, the presence test for the lookup file reads the index, the tree being
  committed. A run that is not staged reads HEAD's tree, as now. Observed by AC1, AC2 and AC5.
- **S2** — The commit that took the lookup file out of the tree, and its committer date, are read
  in one `git log` over HEAD and, while a merge is in progress, MERGE_HEAD. Observed by AC1 and AC3.
- **S3** — The side set `c12_lside` reads its ancestry path from that commit to each of the same
  tips, not to HEAD alone. A spec added after the lookup left the tree, on the MERGE_HEAD side of a
  merge, is then graded past the cutoff. Observed by AC1.
- **S4** — With the lookup absent from the graded tree and no commit taking it out in either
  parent's history, a parent whose tree still holds it means the commit being graded is the one that
  takes it out, and no cutoff stands yet. With no parent holding it, every spec is past the cutoff,
  as now. Observed by AC5.
- **S5** — The shallow-repository skip and its announce line are unchanged and keep their place,
  ahead of any history read. Observed by AC4.
- **S6** — A fixture arm in `tools/memory-tree/check-memory-hygiene.test.sh` stages the D8 merge and
  the D9 cases under `--staged`. NOT OBSERVED by a criterion of this pass: it is a suite arm, declared
  under §7 and observed RED then GREEN by the main loop at the close.
- **S7** — The block's header comment in `tools/memory-tree/check-memory-hygiene.sh` states the
  tree and the history the cutoff is read from. Observed by AC7.
- **S8** — `help/reuse.md` gains a sentence in its "The section 10 cutoff"
  bullet. It says a commit, a merge included, is graded as the tree it records. Observed by AC7.
- **S9** — Every line of the two kit files that this unit adds or edits and that spells the lookup's
  file name is waived in `memory/project/dead-path-waivers.txt`. A row whose line this unit takes out
  of the file goes with it, and a waived text the new arm repeats has its count raised. Observed by
  AC8.
- **S10** — `memory/guides/SESSION-KICKOFF.md` moves its `last-audit` stamp, since its `watch:` line
  names the engine. NOT OBSERVED by a criterion: the manifest check's staged leg refuses the commit
  without it.

## 3. Non-goals (OUT)

- Any other check that reads HEAD during a staged run. A sweep for that class is an ask, not this
  unit. The backlog already holds two instances of it, `TOOL-dTotalRecall-127` and
  `TOOL-dSweptBranches-22`.
- Check 12's §10 predicates, the `pastL` test, its two failure messages, and the cutoff's meaning:
  the committer date of the commit that took the lookup out of the graded tree.
- The presence test of a run that is not staged. It keeps reading HEAD, as the brief's limitations
  state.
- The kit version. `KIT_MEMORY_TREE_VERSION` is minted by the lander, never bumped on a branch
  (`tools/memory-tree/check-verdict-epoch.sh@e51ee894:9`).
- The kit's shipped docs, `tools/memory-tree/README.md` and `SPEC-TEMPLATE.template.md`. Each says the
  cutoff is derived from history and stays true.
- Any write into an adopter repository.

### Edges

- **consumes-from** external — the reconciling merge `ed012c6d7`, which brought `origin/main` at
  `16191ff7` into the run branch with the `c12_lcut` block, the lookup's deletion commit, the
  TOOL-dLinkedLibrary-3 fixture arm and the dead-path waiver rows this unit edits. Without it the run
  branch holds none of them (§8 F1).
- **hands-off** external — the class sweep of checks that read HEAD under `--staged`, left as an ask
  beside `TOOL-dTotalRecall-127` and `TOOL-dSweptBranches-22`.
- **hands-off** external — the memory-tree version bump, minted by `tools/push-main.sh` at the
  landing.

## 4. Design

### The defect, measured at `16191ff7`

The block reads the presence of the lookup from HEAD's tree
(`tools/memory-tree/check-memory-hygiene.sh@69c02636:2353`). It reads the deletion's date and
commit with two `git log` calls that take no revision, so they walk HEAD alone
(`tools/memory-tree/check-memory-hygiene.sh@69c02636:2357` and `:2362`). Its side set already reads
MERGE_HEAD for the added specs (`:2363`-`:2366`), but subtracts the specs on the ancestry path from
the deletion to HEAD alone (`:2367`). The awk test that consumes the three values is
`pastL = (lcut != "" && fdate >= lcut && index(lside, " " f " ") == 0)`
(`tools/memory-tree/check-memory-hygiene.sh@69c02636:3199`).

The pre-commit hook runs the engine of the worktree with `--staged`
(`.githooks/pre-commit@f5aeef1d:292`), resolved through `GOV_KITROOT=tools`
(`.githooks/gate-env.sh@f2218a1f:88`). Mid-merge that is the merged copy. Every blob cited here is
the same at the run branch's `ed012c6d7` as at `16191ff7`, compared by `git rev-parse` on 2026-12-19.

Three readings, PINNED on 2026-12-19:

| Reading | Result |
|---|---|
| The base engine over the D8 fixture of §6, `--staged` mid-merge | names `tFixture-64` with the lookup-citation message |
| S1 and S2 alone, side set still read to HEAD, same fixture | names `tFixture-64` with the same message: the spec lands in `c12_lside` |
| S1 and S2 with no S4 rule, the §6 `deleting` fixture | names `tFixture-66` with the scout-record message, where the base is silent |

So S3 and S4 are not optional extras: each is the smallest change that keeps a verdict D8 or D9
needs. The real tree agrees. With both tips read, the side set at `16191ff7` loses
`TOOL-dLinkedLibrary-112` to `-117`, spec 116 among them, which main grades past the cutoff
(probe of `git log --ancestry-path` over the run branch and `origin/main`, 2026-12-19).

### The block after this unit

One pass, in this order. `c12_tips` is computed first, as the existing line computes it, and read by
every step below.

1. `c12_ltree` is the graded tree's listing: `git ls-files` under `--staged`, else
   `git ls-tree -r --name-only HEAD`. The block runs when the §10 evidence cutoff is set, check 12
   selected a spec, and `c12_ltree` holds no path ending in the lookup's file name.
2. A shallow repository announces its skip and stops, byte for byte as now.
3. `c12_lrow` is one `git log -1 --diff-filter=D --format='%H %cs'` over `$c12_tips`, with the
   pathspec the block uses now. `c12_ldel` and `c12_lcut` are its two fields.
4. With `c12_lrow` empty, `c12_lcut` is `0000-00-00` unless a tip's tree, by
   `git ls-tree -r --name-only <tip>`, holds the lookup. Then it is empty: no cutoff stands.
5. With `c12_ldel` set, `c12_lside` is as now, except that its second listing reads
   `--ancestry-path "^$c12_ldel" $c12_tips`.

The awk program, its `-v` arguments and every predicate stay byte-identical.

The non-merge, non-staged case reads one `git log` instead of two, over the same single tip. Its
values are the same. A staged non-merge commit whose index matches HEAD for the lookup's path reads
the same tree as before. The verdicts that move are the merge ones and one edge: a staged commit
that re-adds the lookup after its deletion now has no cutoff, because the tree it creates holds the
file.

### What the block does not check

The presence test matches any path ending in the lookup's file name, as now. A merge whose result
re-adds the file reads no cutoff, whatever either parent holds. A non-staged run in the middle of a
merge reads HEAD's tree, so it finds no cutoff while HEAD holds the lookup. `git log -1` over two
tips takes the newest deletion by commit date, so a lookup taken out on both sides is dated by the
later commit.

### Inventory

| Minted | Kind | Cell |
|---|---|---|
| `c12_ltree` | shell variable in `tools/memory-tree/check-memory-hygiene.sh` | none declared for shell variables |
| `c12_lrow` | shell variable in the same file | none declared for shell variables |

### Alternatives rejected

- **S1 and S2 alone, the brief's two items.** The second reading of §4 shows the D8 fixture still
  reds: the side set takes the MERGE_HEAD-side spec for a branch-side one.
- **An index presence test with no S4 rule.** The commit that takes the lookup out would find no
  deletion in history and grade every spec past a cutoff of `0000-00-00`, the third reading of §4.
- **Reading the index in every mode.** The brief's limitations keep a non-staged run as it is.
- **Today's date as the cutoff of the commit that takes the lookup out.** No commit date exists yet,
  and the base grades that commit with no cutoff, which D9 keeps.

### Rollout

The edit, the fixture arm, the waiver rows, the help sentence and the manifest stamp land in one
commit. The engine without the waiver rows reds the dead-path leg. The waiver rows without the engine
read stale. The commit is one ordinary commit on the run branch, after `ed012c6d7` (§8 F1).

### Files touched (estimate)

- `tools/memory-tree/check-memory-hygiene.sh`: S1, S2, S3, S4, S5, S7
- `tools/memory-tree/check-memory-hygiene.test.sh`: S6
- `memory/project/dead-path-waivers.txt`: S9
- `help/reuse.md`: S8
- `memory/guides/SESSION-KICKOFF.md`: its `watch:` line names the engine, so its `last-audit` stamp
  moves in the same commit (S10)
- `memory/builds/dBlankedReceipt/build/2026-12-19-build-DEPL-dBlankedReceipt-5-widen-4.md`: written
  by `ratchet.py widen` (`tools/memory-tree/ratchet.py#run_widen`), the ledger's widen door, which
  alone gives S9's two new waiver rows their `widened:<record>` disposition. It is committed first,
  in a records commit, because the dispatch did not declare it (S9)
- `memory/map/generated/symbols.json`: re-rendered by `gen_map.py --write`, since the codebase map
  indexes every shell function and S6's arm adds `write_lookup_spec`, `run_dated_commit` and
  `run_lookup_case`

## 5. Production-readiness checklist

- security — no new write path, input or surface. The block reads git's object database and index
  as it does now.
- perf / scale — one `git ls-files` replaces one `git ls-tree` under `--staged`, and one `git log`
  replaces two. The tip-tree reads of step 4 run only when no deletion is found. The new arm adds
  four fixture runs, about 4 seconds each, PINNED on 2026-12-19 on this node.
- error / empty / loading states — a MERGE_HEAD that does not resolve leaves `c12_tips` as HEAD, as
  now. An empty `git log` is step 4's case. A shallow repository is S5's.
- observability — no new output line. The failure messages name the cutoff date as now.
- risks — a merge that conflicts in the block itself is resolved by hand at the reconciling merge.
  A waiver row keyed to a line the builder words differently reds the dead-path leg at the close,
  naming the line.
- testing — S6's arm, and the direct fixture probes of §6.
- migration — none. Adopters receive the engine at their next update, and their verdicts outside a
  merge do not move.
- user docs — `help/reuse.md` gains S8's sentence. No other page under `help/` names the cutoff,
  measured by `git grep -n "lookup" 16191ff7 -- help/` on 2026-12-19.

## 6. Acceptance criteria

The commands run from the worktree root at the unit's commit. `fx <kit> <case>` builds a fresh
fixture repository and prints every line of a `--staged` run of that kit's engine that names a
`tFixture-6` spec or the lookup cutoff. `K` is the unit's kit and `B` is the base kit, exported from
`16191ff7`. The spec bodies are the suite's own `good10`, with the substitutions the
TOOL-dLinkedLibrary-3 arm makes.

```bash
W=$PWD; K=$W/tools/memory-tree; B=$TEMP/dbr5base/tools/memory-tree
mkdir -p "$TEMP/dbr5base" && git archive 16191ff7 tools | tar -x -C "$TEMP/dbr5base"
fx() { ( F=$TEMP/dbr5-$2-${1//[^a-z]/}; rm -rf "$F"; mkdir -p "$F"; cd "$F" || exit 2
  git init -q --template= -b main .
  eval "$(sed -n '/^good() { cat <<.EOF.$/,/^good10() /p' "$1/check-memory-hygiene.test.sh")"
  D=memory/builds/tFixture
  sp() { good10 | sed "s/tFixture-1/tFixture-$2/; s/2026-08-10/$1/g; s/base 0123abcd/base 0123abcd · streams architecture/" \
    | sed "s|^No existing seam fits\.\$|$3 Recall terms used: alpha beta gamma delta.|" > "$D/spec/$1-spec-tFixture-$2.md"; }
  c() { GIT_COMMITTER_DATE=$1 git -c commit.gpgsign=false commit -q --no-verify -m "$2"; }
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSPEC10_CUTOFF="2026-08-04"\nSPEC10_EVIDENCE_CUTOFF="2026-08-24"\n' > .memory-tree.conf
  mkdir -p kits/map "$D/spec"; : > kits/map/reuse_lookup.py; printf 'sentinel\n' > memory/HYGIENE.md
  git add -A && c 2026-08-20T00:00:00 base
  L='The seam is `kits/map/reuse_lookup.py`.'
  case $2 in
  merge) git checkout -q -b side && : > side.txt && git add side.txt && c 2026-08-21T00:00:00 side
    git checkout -q main && git rm -q kits/map/reuse_lookup.py && c 2026-09-01T00:00:00 deleted
    sp 2026-09-02 64 'The seam is in `2026-09-02-build-ARCH-tFixture-64-reuse-scout-a.md`.'
    git add -A && c 2026-09-02T00:00:00 spec && git checkout -q side && git merge -q --no-ff --no-commit main ;;
  held) sp 2026-09-02 65 'The seam is in `2026-09-02-build-ARCH-tFixture-65-reuse-scout-a.md`.'; git add -A ;;
  indel) git rm -q kits/map/reuse_lookup.py && c 2026-09-01T00:00:00 deleted
    sp 2026-09-01 67 "$L"; sp 2026-08-31 68 "$L"; git add -A ;;
  shallow) git rm -q kits/map/reuse_lookup.py && c 2026-09-01T00:00:00 deleted
    git clone -q --depth 1 "file://$F" s && cd s && mkdir -p "$D/spec" && sp 2026-09-02 69 "$L" && git add -A ;;
  deleting) git rm -q kits/map/reuse_lookup.py; sp 2026-09-02 66 "$L"; git add -A ;;
  esac
  bash "$1/check-memory-hygiene.sh" --staged 2>&1 | grep -F -e 'tFixture-6' -e 'lookup cutoff' ) ; }
```

- **AC1** — When `fx "$K" merge` runs, and when `fx "$B" merge` runs, each prints the build-index line
  `render owed under --staged — ` naming `2026-09-02-spec-tFixture-64.md is staged as A`, a line no
  change to check 12 can move, which proves the spec was staged
  (`tools/memory-tree/gen_build_index.py@d165cb2e:11717`). At the unit's kit it prints no check 12
  line, none holding `tFixture-64.md (§10 Reuse audit`. At the base kit it prints one check 12 line
  holding `tFixture-64.md (§10 Reuse audit` and `(a reuse_lookup citation`. This is D8.
  Red when: the presence test still reads HEAD, the deletion is read from HEAD's history alone, or
  the side set's ancestry path still ends at HEAD, so the MERGE_HEAD-side spec is graded as if no
  cutoff stood.
  figure: the base line PINNED on 2026-12-19 at `16191ff7`.
- **AC2** — When `fx "$K" held` runs, and when `fx "$B" held` runs, each prints one line naming
  `tFixture-65.md` that holds `(a reuse_lookup citation`. This is D9's first case: the lookup held
  and no merge in progress means no cutoff.
  Red when: the index read finds no lookup in a tree that holds one, or a cutoff stands while the
  file is present.
- **AC3** — When `fx "$K" indel` runs, and when `fx "$B" indel` runs, each prints one line naming
  `tFixture-67.md` that holds `(a reuse scout record citation` and `2026-09-01`, and no line naming
  `tFixture-68.md`. This is D9's second case: the deletion in HEAD's history dates the cutoff.
  Red when: the single `git log` reads the wrong field into `c12_lcut`, or reads no tip.
- **AC4** — When `fx "$K" shallow` runs, and when `fx "$B" shallow` runs, each prints the line
  holding `the §10 lookup cutoff is SKIPPED — this is a shallow repository`, the build-index line
  `render owed under --staged — ` naming `tFixture-69.md`, and no check 12 line, none holding
  `tFixture-69.md (§10 Reuse audit`. This is D9's third case.
  Red when: a history read moves ahead of the shallow test, so a shallow clone derives a cutoff of
  `0000-00-00` and names the spec.
- **AC5** — When `fx "$K" deleting` runs, and when `fx "$B" deleting` runs, each prints the
  build-index line `render owed under --staged — ` naming `2026-09-02-spec-tFixture-66.md is staged
  as A`, and no check 12 line, none holding `tFixture-66.md (§10 Reuse audit`. This is S4: the commit
  that takes the lookup out keeps the base's verdict, no cutoff.
  Red when: an index without the lookup and no deletion in history is read as `0000-00-00` though
  HEAD still holds the file, so the spec is named with the scout-record message.
  figure: that red PINNED on 2026-12-19 on a scratch copy without the S4 rule.
- **AC6** — When `git log -1 --format='%P' ed012c6d7` runs, it prints `16191ff7` in full as the first
  parent and the run branch's `9f4dbd808` as the second. That merge is the real reconciliation of
  `origin/main` into `branch/focused-blackwell-020491`, committed main-first through the pre-commit hook
  with no bypass. This is D10, already observed by the driver, which saw `check-memory-hygiene.sh
  --staged` exit 0 over that merge before committing it. A branch-first merge, the order the lander
  asks for, is this unit's own job, and AC1's fixture observes it.
  Red when: the merge is rewritten or carries a bypass, so the run branch holds no hook-graded
  reconciliation.
  figure: the parents and the driver's exit 0 PINNED on 2026-12-19.
- **AC7** — When `grep -c "the tree being committed" tools/memory-tree/check-memory-hygiene.sh` runs,
  it prints at least `1`, a line of the block's header comment, where the base prints `0`. And
  `grep -n -i "merge" help/reuse.md` prints a line of its "The section 10 cutoff" bullet, where the
  base page prints none.
  Red when: the header still says the cutoff is read from HEAD's file, or the help page still says
  only "While the file is still in your tree".
- **AC8** — When `bash tools/check-dead-paths.sh` runs at the unit's commit, it prints no unwaived
  hit and no stale waiver row in either of the two kit files the unit edits, the engine and its
  suite.
  Red when: a line the unit adds or edits spells the lookup's file name with no row, or a row still
  keys a line the unit reworded.

## 7. Gates

The close runs the plain bar once, after the last unit is terminal. No pass runs it, and no pass runs
a self-test suite: each criterion above is a probe of this unit's own code or its fixture.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `memory-hygiene self-test` · `dead-path carriers (deleted files still named)` · `branch-guard self-test` · `recall floor` · `recall floor arms`

`memory-hygiene self-test` holds S6 and runs outside any pass, as the kit documents. The last three
legs are owed because their guards name a file of §4's estimate, and each runs outside any pass.

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 AC3 AC4 AC5 · the lookup cutoff under --staged: a merge in progress whose MERGE_HEAD takes the lookup out and adds a spec past it citing a scout record, the lookup held, the lookup taken out in HEAD's history, a shallow clone, and the commit that takes it out; red at 16191ff7 on the merge case alone · none

The main loop observes the arm RED by a direct check: it runs the arm's merge case against the base
kit exported from `16191ff7`, as AC1's base half does, and sees `tFixture-64` named. It observes the
arm GREEN, all five cases, against the unit's kit. The four D9 cases are green at both, which is T7.

## 8. Open questions

- **FACT-QUESTION · F1 — Where is the unit's commit made, so that the run branch holds the block it
  edits?** The block existed only on `origin/main`; the run branch's engine predated it, and the
  hook refused the branch-first reconciling merge.
  - (a) The builder commits the unit on a branch cut at `16191ff7`, and the run branch merges that
    branch as its reconciliation.
  - (b) The builder starts `git merge --no-commit origin/main` on the run branch and makes the unit's
    change inside the merge.
  - (c) The unit lands on `origin/main` alone first, through `tools/push-main.sh`, and the run branch
    then merges the new `origin/main`.
  - (d) Reconcile main-first, with `origin/main` as the merge's first parent, so the hook grades
    main's tree and its deletion; then build the unit as one ordinary commit on the run branch.

  RESOLVED (agent, 2026-12-19): (d). The driver committed the main-first merge `ed012c6d7` through
  the hook with no bypass, after observing `check-memory-hygiene.sh --staged` exit 0 over it. Its
  parents are `16191ff7` and `9f4dbd808`, and the run branch now holds the block, so the fact decides
  the fork.
  options: (d) > (a) > (c) > (b) · pick: (d) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft from the discovery brief
  `2026-12-19-prompt-DEPL-dBlankedReceipt-5-discovery-brief`, grounded at `16191ff7`. The brief's two
  items are widened by S3, the side set's ancestry path, and S4, the commit that takes the lookup
  out, each shown necessary by a scratch reading in §4. Before the first commit, F1 was resolved
  (d) by the driver's main-first merge `ed012c6d7`, and AC6 records D10 as observed there.
- rev-2 · 2026-12-19 · §4 · AC1 AC4 AC5 · folds `2026-12-19-build-DEPL-dBlankedReceipt-5-deviation-10`
  and `2026-12-19-build-DEPL-dBlankedReceipt-5-deviation-11`, the deviation records of the pass
  `df09346b6`. Files touched gains the widen record `ratchet.py widen` writes for S9's rows and the
  `symbols.json` the codebase map re-renders over S6's three new functions. AC1, AC4 and AC5 read the
  check 12 line `<spec> (§10 Reuse audit` as absent and the build-index render-owed line as present
  at both kits, since the harness's filter matches that note for every staged spec.

## 10. Reuse audit

The seam extended is the `c12_lcut` block of `tools/memory-tree/check-memory-hygiene.sh`
(TOOL-dLinkedLibrary-3 S2), read at `16191ff7`: its `c12_tips` line already names MERGE_HEAD, and this
unit makes the presence test, the deletion read and the side set's ancestry path read the same tips.
The `STAGED` flag set at the argument read (`tools/memory-tree/check-memory-hygiene.sh@69c02636:321`)
selects the index. The fixture arm follows the TOOL-dLinkedLibrary-3 arm's shape and reuses the
suite's `good10` body. `python tools/codebase-map/reuse_lookup.py "derive a cutoff date from the git
history of the tree being committed, including the merge head"` ranked name-stem helpers (`tree`,
`git`, `merge`, `run_git`, `read_git`). None derives a date in this engine's shell, so none is
reused. The memory-recall query found the brief itself and the backlog asks `TOOL-dTotalRecall-127`
and `TOOL-dSweptBranches-22`, the same class at other sites, which §3 leaves out.

Recall terms used: `lookup cutoff check 12 staged merge MERGE_HEAD reuse scout section 10 deletion HEAD index`.

# TOOL-aLapsedWaiver-3 — a landed commit that breaks a rule is filed once in a debt file, and blocks nobody

**Status:** SPECCED · rev-2 · 2026-12-25 · node a · Tier-2 · base 0639f35227d4b73ccf257317ddffa299c9d5b0c5 · streams tooling · order 3 · closes TOOL-dLinkedLibrary-128

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments.md](../build/2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments.md) | research | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md](../build/2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md) | research | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-1-prompt-writer.md) | log | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-5-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-5-prompt-writer.md) | log | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md) | research | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-3-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-3-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-3-2-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-3-2-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-3-3-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-3-3-spec-writer.md) | log | — |
| [2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md](../reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md) | spec-audit | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round2.md](../reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round2.md) | spec-audit | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |

<!-- /gen:spec-records -->

## 1. Goal

The leg refuses only commits that are not on the remote default branch. A commit that got there anyway is printed until the
next landing files it as one row of a debt file, and it is judged once. The waiver key goes, and remote CI refuses each bad
commit in the run of the landing that let it through.

## 2. Scope (IN)

- **S1** — The leg blocks on the commits that are not landed: `GATE_PUSH_BASE..HEAD`, else what `HEAD` holds past the remote
  default tip. Observed by AC2 and AC11.
- **S2** — The landed commits are graded beside it and never move the exit. One that is not filed yet is printed, and a filed
  one is only counted. Observed by AC1.
- **S3** — `memory/project/routed-debt.txt` holds one mark line, the landed commit up to which the history was judged, and one
  row for each violation: the sha, the landing that brought it in, the finding. Observed by AC3 and AC7.
- **S4** — The leg and the write judge only the landed commits after the mark, and a row of the landed file never changes.
  Observed by AC4.
- **S5** — The file is a `[[generated]]` output of the memory-tree kit, so the lander's `regen.py --write` files the rows and
  moves the mark. Its check refuses a row that is no landed violation, and never a row that is missing. Both verbs refuse
  where the remote ladder refuses. Observed by AC3, AC5, AC6 and AC11.
- **S6** — The memory hygiene engine admits the file in every adopter. The runbook and the kit README give its `merge=ours`
  line, and a merge that touches it on both sides makes no conflict. Observed by AC6 and AC13.
- **S7** — `ROUTED_COMMIT_WAIVED` is retired, with a reversible `[[upgrade]]` step. Observed by AC8 and AC9.
  **Readers:** by name: `check_conf`, the leg and `--selftest` in `tools/memory-tree/routed_commits.py`; `optional_keys` in
  `tools/memory-tree/kit.toml`; `.memory-tree.conf`; `tools/memory-tree/.memory-tree.conf.example`;
  `tools/memory-tree/README.md`; the exemption list of `tools/memory-tree/check-memory-hygiene.test.sh`; the fixture conf of
  `tools/memory-tree/transition-audit.test.sh`; `memory/project/legacy-homes.txt`; `memory/guides/SESSION-KICKOFF.md`;
  `memory/gotchas/history-leg-graded-before-the-reconcile-commit.md`; by value: the `waived` counts in the leg's two summary
  lines, which only its own self-test compares. This unit rewrites each.
- **S8** — Remote CI grades `github.event.before..github.sha` by the same rules, in one step of the `bar` job. Observed by AC10.
- **S9** — The deviation join gets the two populations it gets today. Observed by AC12.
- **S10** — The help pages, the kit README, the runbook, the hygiene rules, the leg's descriptor and the module's docstring say
  what a landed commit costs and what is no longer caught. Observed by AC13.
- **S11** — Where no remote-tracking ref can say what has landed, the commits at or before the mark count as landed. One run
  of `--debt-write` makes the file where there is none, no later run moves its mark there, and each refusal there names
  that command. Observed by AC14.
- **S12** — `--debt-write` repairs whatever `--debt-check` refuses, a line that does not parse included. Observed by AC15.

## 3. Non-goals (OUT)

- A waiver under another name. No code reads a row to let a commit through.
- What the limits count, which is TOOL-aLapsedWaiver-1, and where a commit is refused before it lands, which is
  TOOL-aLapsedWaiver-2.
- An edit of `tools/push-main.sh`.
- The deviation join and its time. It still reads the whole history on every run of the leg.
- A verb that judges filed history again under new rules, or takes a row out.
- `memory/project/pass-order-waiver.txt` and every other waiver list.
- A key that names further landed refs, such as the upstream branch of a fork (section 8, F4).
- An edit of the canonical block `resolve_compare_base`, or of the drift-audit kit (section 10).
- A self-test suite run whole.

### Edges

- **consumes-from** `TOOL-aLapsedWaiver-1` — limits that leave a fresh generated file out, and the thirty waiver rows that are
  still violations. Without it the debt file would hold commits that broke no rule
- **consumes-from** `TOOL-aLapsedWaiver-2` — `check_commit_rules` with its `landed` switch, `load_named_specs`,
  `resolve_landed_tip` with its three outcomes, `parse_debt_mark`, the line that ends a refusal where no ref says what has
  landed, and the verb `--grade-commits`, which the step of remote CI runs

The mark line has one reader, `parse_debt_mark` of that unit, which is built first. `parse_debt_file` of this unit reads the
rows and calls it for that one line.

## 4. Design

### Current code

Read at the base commit.

| Fact | Where |
|---|---|
| With a base the leg grades the range and the whole history, and either one moves the exit | `tools/memory-tree/routed_commits.py#check_routed_commits` |
| With no usable base the whole history is the one population, and it blocks | `tools/memory-tree/routed_commits.py#derive_commit_range` |
| An id is looked up in the specs at `HEAD`, so a spec that moves later turns a landed good commit into a violation | `tools/memory-tree/routed_commits.py#load_spec_paths` |
| The push hook sets the base for a push to the default branch, from git's own ref line, and unsets it for a branch bar | `.githooks/pre-push` |
| The lander runs `regen.py --write` over the merged tree before its bar, and commits what changed, new files too | `tools/push-main.sh`, `run_regen` and `write_staged_change` |
| A write that exits 1 and whose check fails stops the landing; a missing row in a file does not | `tools/run-gates/regen.py#run_writes` |
| The pass-order leg already leaves out what is on the remote tip, and widens to the whole history where it cannot tell | `tools/unattended/check-pass-order.sh`, TOOL-dUnstuckLanding-17 |
| Generated files under `memory/` carry `merge=ours`, and the landing renders them again | `.gitattributes` |
| The remote verdict reads the conclusion of the bar step alone, not of its job | `tools/run-gates/remote_verdict.py` |

All 42 waived commits are on the remote default branch (PINNED 2026-12-25, by `git merge-base --is-ancestor`).

### The mark, adopted

The brief lets the leg grade the whole history on each run and join it to the rows. This unit adds one line to the file, the
mark, and judges a landed commit once. It holds against every line of the brief, for these reasons:

- **A verdict on old history moves by itself.** It depends on the specs, the family list and the product paths at `HEAD`. A
  spec that moves would add rows for good commits, and a relaxed rule would make filed rows wrong, so the check would fail
  for a reason nobody caused.
- **The landing moves too.** It is read off the first-parent line of the default branch. Two of the waived commits resolve to
  `66b28f8c6f` from the older tip `7e22984c13` and to `afdac093f4` from today's (PINNED 2026-12-25). A file rendered whole
  would change its own rows.
- **No landed commit is asked twice about its generated files.** Once a landing has filed its predecessor, the leg asks about
  the commits after the mark alone.
- **The line that every landing changes costs nothing at a merge.** With `merge=ours` and its driver set, two moved marks
  merged with no conflict; without the driver they conflicted, as every other generated file does. The write reads the landed
  copy, so it repairs whichever side the merge kept.

The price is in "What the check no longer catches". The mark also gives each landing a changed file, so an attended landing
that had nothing to regenerate now makes one `regen:` commit.

### The file

```text
# routed-debt.txt — landed commits that break a rule of routed_commits.py. Written by `routed_commits.py --debt-write`. A row excuses nothing.
judged-through	<sha40>
<sha40>	<landing sha40>	names no unit
<sha40>	<landing sha40>	L1 size: 92 line(s) over 2 path(s); the bound is 69 line(s)
```

Fields are parted by one tab. A finding is the leg's own text, its ids first where the commit names any, and several findings
of one commit are joined by ` ; `. New rows go under the old ones, oldest commit first. The path is
`<MEMORY_ROOT>/project/routed-debt.txt`.

The **landing** is the oldest commit on the first-parent line of the landed point that holds the commit. It is the merge that
brought the commit in, or the commit itself where it was made on that line. `derive_landing` finds it for every row with one
git call, `git rev-list --parents <landed point>`: it walks the first-parent chain oldest first, and a commit that a link of
the chain reaches for the first time has that link as its landing.

### Which commits are landed

`resolve_landed_tip` of TOOL-aLapsedWaiver-2 says what the remote default branch holds. The table "What has landed" of that spec
states its three outcomes. A remote with no tracking ref at all takes the third, as a repository with no remote does.
`resolve_landed_point(repo)` is new. It returns `(sha, ref, reason)`:

| Outcome | How it is told | The landed point |
|---|---|---|
| the tip is known | a sha, an empty reason | the merge base of `HEAD` and the tip, so a branch that is behind is judged on what it holds |
| the tip cannot be told | an empty sha, a reason | none; the ref and the reason pass through. An empty ref is a refusal of the remote ladder. Any other names the ref that is not there |
| no ref says what has landed | an empty sha, an empty reason | the commit that the mark names, or none where there is no file or the clone does not hold that commit |

A `HEAD` that shares no commit with the tip is the second outcome, with that as its reason.

| `GATE_PUSH_BASE` | Outcome | Blocks | `landed` | Reported beside it |
|---|---|---|---|---|
| names a commit | known | `<base>..HEAD` | False | what is landed after the mark, less the range |
| names a commit | cannot be told | `<base>..HEAD` | False | nothing, and a line that says why |
| unset, all zeros, or names no commit | known | `HEAD ^<tip>` | False | what is landed after the mark |
| unset, all zeros, or names no commit | cannot be told | all of `HEAD`, and a line that says why (section 8, F1) | True | nothing |
| any | no ref says | `<base>..HEAD`, or all of `HEAD` where the base names no commit, each less the commits at or before the mark | True | nothing |

**A base.** Where a tip is known the range blocks even where its commits are landed by now. Remote CI and a person who asks
about one landing need that. A local bar never meets the case: the push hook's base is the remote's own sha.

**A base of zeros.** The push creates the branch. A commit that a known tip holds has landed all the same, at the ladder's
remote, so it does not block. After a move to another host nothing could clear it otherwise.

**The `landed` switch.** Where all of `HEAD` blocks, old history is in it. The rules are then asked as the history half asks
them today: a red fix is admitted whatever `bar.inline-red-fixes` says. Else a key turned off would refuse every red fix that
landed while it was on. The last row asks the same way, as `--grade-commits` does: the key is read at the landed revision, and
there is none.

**No ref says what has landed.** One explicit run of `--debt-write` makes the file where there is none. **The mark is trusted in
this state**: it comes from the tree that is graded, and nothing can check it. Where a tip is known, a mark counts only as an
ancestor of the landed point, so there it exempts nothing that has not landed.

### The leg

`check_routed_commits` reads the conf, the specs and the records of the whole history as it does today. It then calls
`check_commit_rules` for the commits that block, with `landed` as the table says, and with `landed=True` for the landed ones
after the mark. The mark comes from the file in the working tree. Where the tip is known, a file that is absent, or whose mark
is no ancestor of the landed point, gives no mark, and the landed commits are judged from the cutoff. A violation whose sha
has a row is counted, any other is printed.

Where a tip is known, neither the file nor its content reaches the exit. Where no ref says what has landed, the mark does, and
the rows do not. The leg also reads the file at the landed point, and prints each line there that does not parse, because
`regen.py` shows what a write printed only when it fails.

```text
routed-commits: UNLANDED past refs/remotes/origin/main 9c0d1e2f · graded 3 · 0 exempt by the 2026-10-09 cutoff · 1 merge(s) · 4 not routed · …
routed-commits: LANDED on refs/remotes/origin/main 5e6f7a8b..9c0d1e2f · graded 41 · … · 1 not filed · 30 row(s) in memory/project/routed-debt.txt
routed-commits: LANDED — on the remote default branch and against a rule. It blocks nothing, and the next landing files it:
  1a2b3c4d fix: a — no unit id — names no unit
routed-commits: LANDED — a line of memory/project/routed-debt.txt does not parse, and the next landing files its commit again: 1a2b3c4d names no unit
```

In the third outcome there is no `LANDED` line, and the first line opens as below, or with `UNLANDED, all of HEAD` where the file
gives no mark. A refusal there ends with the line of TOOL-aLapsedWaiver-2 that names `--debt-write`:

```text
routed-commits: UNLANDED past the mark 9c0d1e2f of memory/project/routed-debt.txt, since no ref says what has landed · graded 2 · …
```

The first line keeps `RANGE <base8>..<head8>` where a base is set. The `waived` counts leave both summary lines, and the
half named `WHOLE beside RANGE` goes. The limits line of each population stays. An unarmed conf, a shallow clone, an empty id
map and a cut log are refused with exit 2 as before.

The deviation join is handed what it is handed today: the range where a base names a commit, and always the whole history.

### The two verbs

Both take no argument. What they do depends on the state of the clone:

| State | Both verbs |
|---|---|
| `ROUTED_PATHS` or `ROUTED_COMMIT_CUTOFF` is blank | exit 0 with one line, nothing written |
| the tip is known, or no ref says what has landed | work, as below |
| the default branch's ref is not there, or the remote's `HEAD` names no branch | exit 0 with the reason, nothing written |
| the remote ladder refuses | exit 2 with the ladder's own text, which names `export GOV_REMOTE=<remote>` |

In the last row the check refuses too, because `regen.py` reads a write that fails beside a check that passes as declined, and
goes on. So it prints `FAILED` with that text, and the landing stops. `tools/push-main.sh --prepare` meets this in a clone with
several remotes, since it works on a detached `HEAD`.

**The settled copy** is the file whose rows are not judged again. Where the tip is known it is the file at the landed point.
Where no ref says what has landed it is the file at `HEAD`.

`--debt-write`:

1. Take the settled copy. Where that commit has no file, take the one in the working tree.
2. **The end** is the landed point where the tip is known. Else it is the file's mark, and `HEAD` where the file gives no mark
   that is an ancestor of `HEAD`. So the first run there files the history through `HEAD`, and no later run moves the mark.
3. **The start** is the file's mark. It is the cutoff where there is no file, where any line of it does not parse, or where its
   mark is missing, doubled or no ancestor of the end.
4. Keep the rows of a settled copy byte for byte. Judge each row of a working tree's file again: write the row that today's
   rules give its commit, or drop it where they give none. Drop and print a line that does not parse.
5. Read the non-merge commits after the start up to the end, load their specs with `load_named_specs`, and call
   `check_commit_rules` with `landed=True`. Add a row for each violation whose sha has none.
6. Set the mark to the end. Write the file only where its bytes change, print one line, and exit 0.

A commit is its own ancestor here and in the check. `--debt-check` exits 1 and names the line for each of these:

- a line that does not parse, or a file with no mark line or with two;
- a mark that is no ancestor of the landed point, or of `HEAD` where no ref says what has landed;
- a row that the settled copy does not hold byte for byte, unless its commit is landed, its landing is landed and holds it, and
  today's rules give the commit exactly that finding. Where no ref says what has landed, "landed" is at or before the mark.

Only the commits of rows that are not in the settled copy are judged, so the check of an unchanged file costs a few git calls.
An absent file, a missing row and an older mark exit 0. After a refusal it prints the write as the remedy, and steps 3 and 4
repair each case.

```toml
[[generated]]
path = "{memory_root}/project/routed-debt.txt"
generator = "routed_commits.py"
why = "the landed commits that break a rule of the routed-commits leg, filed at the landing after theirs"
write = ["python", "{kit}/routed_commits.py", "--debt-write"]
check = ["python", "{kit}/routed_commits.py", "--debt-check"]
stage = 2
```

A landing files what the landing before it brought in, because its own commits are not landed while it runs. The first file is
written in this unit's pass and committed with it. From then on the working tree's mark spares each run the old history, also
before the file itself is landed. Until then each write judges its rows again, and those alone.

With no remote, `regen.py --write` runs the same command: it makes the file where there is none, and later changes nothing.

### The key and its step

`ROUTED_COMMIT_WAIVED` leaves `.memory-tree.conf` with its comment, the example conf and `optional_keys`. The leg does not read
it, so a conf that still assigns it changes nothing. `check_conf` returns four values and no longer five.

The row is `memory-tree/routed-commit-waivers-retired` in `tools/memory-tree/kit.toml`, with
`surfaces = ["conf-key:.memory-tree.conf#ROUTED_COMMIT_WAIVED"]` and `needs-target = false`. Its program is
`tools/govkit/steps/routed_waivers.py`, with the verbs of its siblings:

| Verb | What it does | Exit |
|---|---|---|
| `up` | takes every assignment of the key out of the conf through `write_before_image`, and keeps each other line | 0, or 1 with nothing written where the conf is not UTF-8 |
| `down` | puts the conf back byte for byte from the before-image | 0, or 1 where the conf changed since |
| `witness` | says whether the conf assigns the key | 0 where it does not, or there is no conf; else 1 |

A conf with no such line exits 0 and writes nothing. The up does not write the debt file: the target's next
`regen.py --write` does, with the target's own rules. Where the key held a value and `git for-each-ref refs/remotes` prints
nothing, no landing will do it, and the up prints one line that names `routed_commits.py --debt-write`. The program uses
`check_assigned` and `render_conf_rest` of `conf_to_policy.py`. `conf_pins_to_ledger.py` has the same shape, but it is the
program of landed rows and its bytes are frozen.

### Remote CI

One step of the `bar` job, after the merge bar and before the run record is copied:

```yaml
- name: the routed commits this push brought in, graded once
  if: ${{ !cancelled() }}
  working-directory: ${{ env.PRIMARY_TREE }}
  env:
    BEFORE: ${{ github.event.before }}
  run: |
    set -o pipefail
    case "$BEFORE" in *[!0]*) range="$BEFORE..$GITHUB_SHA" ;; *) range=$GITHUB_SHA ;; esac
    git rev-list --no-merges "$range" | python tools/memory-tree/routed_commits.py --grade-commits "$GITHUB_SHA"
```

The next push has another `before`, so the commit is refused in one run alone. A `before` that the clone does not hold, after a
forced push, fails the step. The leg inside the bar has no base there, so its range is empty and it only reports. The step
runs after a red bar too. It does not change the remote verdict, which reads the bar step (section 8, F2).

### What the check no longer catches

- A landed commit that only a later rule, a later product path or a moved spec would refuse. Its verdict is the one it got
  when it was filed.
- A verdict that was wrong when it was filed. The row stays, and it costs nobody anything.
- A row that was deleted, or a mark that was moved on by hand, once that landed past the lander. The lander builds the file
  from the landed copy, so on every other way it is repaired. The check says nothing, since a missing row never fails.
- A waived commit of the first file that was missing from it. The write takes the working tree's file until one is landed.
- The remote default branch of a clone that has not fetched. The leg reads the tracking ref.
- The landed commits where the tip cannot be told. With a base the leg reports none and says why. With several remotes and
  none chosen, nothing is filed until `GOV_REMOTE` is exported.
- A bad commit on the default branch of another configured remote, under a `GOV_REMOTE` that names it. It counts as landed. The
  lines name the ref.
- Where no ref says what has landed, a bad commit under a mark that was moved by hand, or under a file that was deleted and
  made again. The mark is trusted there.
- The lane key in that state, and wherever all of `HEAD` blocks. A red fix is admitted whatever the key says.
- The violation of a line that does not parse, where today's rules give its commit no finding. It gets no new row.
- The true landing where several pushes went by without the lander, or where a later merge put the old default branch on its
  second parent. The row then names a later commit.
- A bad commit that remote CI did not see: a push of a repository with no such workflow, or a cancelled run. It is still
  printed and filed.

### Where it refuses more than it should

- **A fork.** What has landed is the default branch of one remote. A merge of `upstream/main` into a fork that tracks `origin` brings
  in commits that `origin/main` does not hold, and nobody in the fork can change a bad one. The leg blocks on it, through
  `<base>..HEAD` too, as today. With no base `GOV_REMOTE=upstream` lets it through; with one the landing needs the owner's
  override. `--debt-check` refuses the upstream file's mark while `origin/main` is behind it, and the write puts the fork's
  own copy back. No key names a second landed ref (F4).
- **The first push to a new host.** `github.event.before` is zeros there, so the step of remote CI refuses the old violations, in
  that one run.

### What this supersedes

- TOOL-aRoutedQuill-10: the history beside the pushed range no longer blocks the push. That unit did it because remote CI
  graded the whole history, and remote CI does not any more.
- TOOL-aNimbleMend-10 in what excuses a finding in the history: nothing does, and nothing needs to.
- TOOL-dLinkedLibrary-120 in its accept line alone, which lets the owner keep eight commits in the key that goes here. Seven of
  them are inside the new limits, and `a1c58755fb` is a debt row. The ask stays open until the owner answers F3.
- TOOL-dLinkedLibrary-128: the lander's mint is admitted as a class since TOOL-dEarlyVerdict-8, and both commits it names are
  debt rows.

### Inventory

| Minted | Where | Cell |
|---|---|---|
| `resolve_landed_point`, `parse_debt_file`, `derive_landing`, `write_debt_file`, `check_debt_file` | `tools/memory-tree/routed_commits.py` | the verb table of `.lexicon.conf` |
| the verbs `--debt-write` and `--debt-check` | `tools/memory-tree/routed_commits.py` | none declared |
| the file `routed-debt.txt` | the project folder of the memory tree | the name list of check 3 |
| the step `memory-tree/routed-commit-waivers-retired` | `tools/memory-tree/kit.toml` | none declared |
| `cmd_up`, `cmd_down`, `cmd_witness` and `main` of `routed_waivers.py` | `tools/govkit/steps/` | the siblings' names |

### Rollout

Live at the merge, with no switch. An adopter gets the kit and the step in one update. Its first `regen.py --write` judges the
landed history from the cutoff, once, and a history with many over-limit red fixes can pass `GATE_REGEN_BOUND` there. It then
runs `--debt-write` by hand and commits the file. An adopter adds the `merge=ours` line that the runbook and the kit README
list. The lander mints the kit versions. The row of `landed-steps.txt` names the commit that adds the step, so it is written in
the commit after it.

An adopter with old violations and no remote, or a remote with no tracking ref yet, is refused after the update until
`--debt-write` has run once and the file is committed. The step, the leg and the push hook each name the command. Every commit
up to that mark is then trusted, and a bad one after it is refused.

A clone with several remotes and none chosen exports `GOV_REMOTE` before it prepares a landing.

### Files touched (estimate)

- `tools/memory-tree/routed_commits.py`
- `tools/memory-tree/kit.toml`
- `tools/memory-tree/README.md`
- `tools/memory-tree/.memory-tree.conf.example`
- `tools/memory-tree/HYGIENE.template.md`
- `tools/memory-tree/check-memory-hygiene.sh`
- `tools/memory-tree/check-memory-hygiene.test.sh`
- `tools/memory-tree/transition-audit.test.sh`
- `tools/govkit/steps/routed_waivers.py` (new)
- `tools/govkit/selftest.py`
- `tools/govkit/usage.toml`
- `tools/gate-legs.json`
- `.github/workflows/remote-ci.yml`
- `.memory-tree.conf`
- `.gitattributes`
- `WIRE-INTO-PROJECT.md`
- `help/commit-checks.md`
- `help/red-fix-lane.md`
- `help/upgrade-steps.md`
- `help/README.md`
- `memory/HYGIENE.md`
- `memory/guides/SESSION-KICKOFF.md`
- `memory/gotchas/history-leg-graded-before-the-reconcile-commit.md`
- `memory/project/routed-debt.txt` (new)
- `memory/project/legacy-homes.txt`
- `memory/project/landed-steps.txt`
- `memory/project/shell-role.txt`
- `memory/project/code-purpose-pending.txt`
- `memory/map/generated/symbols.json`

`tools/gate-legs.json` is rendered from the descriptor, whose `reads` reason names the new base. In
`memory/guides/SESSION-KICKOFF.md` the entry on the waiver key goes, and the `last-audit` stamp moves.
`legacy-homes.txt` loses its row through `policy.py lists --write`. The hygiene template lists the
file, and `memory/HYGIENE.md` is its render. The last three are ledgers and renders that follow the code.

### Bug classes

- `history-leg-graded-before-the-reconcile-commit` — the first file is written after the last merge into the branch
- `two-answers-to-one-question` — the leg, the write, the check and remote CI must judge by the one function
- `fixture-passes-by-finding-nothing` — a fixture whose bad commit is not landed reports nothing under `LANDED`
- `inherited-env-retargets-a-check` — a bar that exports `GATE_PUSH_BASE` must not move what the two verbs write, and
  `GOV_REMOTE` moves it by design

### Alternatives rejected

- **The file with no mark.** It is the brief as written. Every run judges all landed history, and the two moving answers above
  change rows that nobody touched.
- **The mark moves only when there is a row to file.** The landed commits after the mark would grow with each clean landing.
- **The check compares the whole file with a fresh render.** It would fail on a missing row, which each landing leaves for
  the next one.
- **A `[[ledger]]` population.** Its append-only direction needs a hand-written record for each new row.
- **`GATE_PUSH_BASE` set on the whole bar of remote CI.** Four other legs read it and would grade another range there.
- **A write that refuses a line that does not parse.** It starts from the landed copy, so every landing would stop on it.
- **A first file judged from the cutoff until it is landed.** An adopter whose history passes `GATE_REGEN_BOUND` could never land it.

## 5. Production-readiness checklist

- security — The unit takes a refusal away from landed commits alone. The branch and the sha of what is landed come from the
  remote's own tracking refs. `GOV_DEFAULT_BRANCH` is not read, and `GOV_REMOTE` can choose which configured remote is asked. With no
  tracking ref at all, the mark in the graded tree is trusted. No code admits a commit because it has a row.
- perf / scale — The leg judges fewer commits than today and reads the same history for the join. The write and the check read
  one file at the landed point and the commits after the mark. The first write judges all from the cutoff.
- error / empty / loading states — Each outcome of the tip, an absent file, a line that does not parse and a blank key are named in
  section 4.
- observability — Each run prints how many landed commits are not filed, and names them. Each row names its landing.
- risks — A landing that skips every hook and the lander leaves its commits unfiled until the next one. Remote CI refuses them
  in its own run meanwhile. A prepared landing can stop for `GOV_REMOTE`, as Rollout says.
- testing — Direct runs in a small fixture with a bare remote and in a scratch clone, and arms in four suites.
- migration — The step has a down that restores the conf byte for byte. Reverting the unit's commit brings the key and its
  thirty rows back, and the debt file is then read by nothing.
- user docs — A section "A commit that landed anyway" in `help/commit-checks.md`, with the fork and the repository that has no
  remote; a section on the step in `help/upgrade-steps.md`; and the sentences of `help/red-fix-lane.md` that speak of waivers
  and of the history. `WIRE-INTO-PROJECT.md` and the hygiene rules gain the file.

## 6. Acceptance criteria

The debt fixture is a scratch repository with the conf of `set_fixture_conf`, one committed spec that defines `TOOL-tFix-1`, the
memory-tree and run-gates kits, and a bare remote whose default branch is `main`. "Landed" means pushed there with
`--no-verify` and fetched. The scratch clone is a clone of this repository with the change committed. "Before" is the code at
the last commit of TOOL-aLapsedWaiver-2, and never another commit checked out: each comparison runs the old and the new
`routed_commits.py` in one repository at one `HEAD`, the old file written over the new one at its own path. The code is then all
that differs. `whole.py` is the script of `2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments`.

- **AC1** — When `routed_commits.py` runs in the debt fixture with a commit `fix: a` landed and one good commit on top, it exits
  0 and its output names the bad commit once, under `LANDED`; before, it exits 1. After `--debt-write` it exits 0, names the
  commit nowhere, and holds `0 not filed` and `1 row(s)`.
  Red when: the history still moves the exit, or a filed commit is still listed.
- **AC2** — When `fix: b` stands on the branch and is not landed, `routed_commits.py` exits 1 naming it, with `GATE_PUSH_BASE`
  unset, set to the remote tip, set to zeros, and set to a sha the clone does not hold. With `HEAD` at the remote tip, a base before
  the bad landing exits 1, and a base at that landing, a base of zeros and no base exit 0.
  Red when: a landed commit is taken out of a range that names it, a base of zeros blocks on what has landed, or the unset
  base blocks on nothing.
- **AC3** — When `--debt-write` runs in the debt fixture after a merge that brought `fix: a` in and after a bad commit made on
  `main` itself, the file holds one mark, equal to the remote tip, and two rows. The first names the merge as its landing,
  the second names itself. A second run leaves the bytes and exits 0. `GATE_PUSH_BASE` set to any commit changes nothing.
  `derive_landing` raises the module's own count `GIT_SPAWNS` by one, for one row and for both.
  Red when: the landing is the tip for every row, the mark is `HEAD`, or each row costs a git call.
- **AC4** — When the file is written and landed, and a later landed commit deletes the spec of `TOOL-tFix-1`, `routed_commits.py` names none
  of the older commits, and `--debt-write` adds no row for them. When a later commit adds the spec that a filed commit lacked,
  its row keeps its bytes and `--debt-check` exits 0. With `check_commit_rules` replaced from `python -c` by a recorder, no
  commit at or before the mark is handed to it.
  Red when: the history before the mark is judged again.
- **AC5** — When one line is added by hand to the file, `--debt-check` exits 1 and prints it for each of: a landed good commit, a
  commit that is not landed, a landed violation with another finding, a landing that does not hold the commit, a line with no
  tab, a second mark, and a mark that names no landed commit. It exits 0 with a row taken out, with an older mark, and with no
  file at all.
  Red when: a row is accepted on its sha alone, or a missing row fails the check.
- **AC6** — When two branches of the debt fixture each hold a file with another mark, and `.gitattributes` and
  `merge.ours.driver` are set as here, `git merge` makes no conflict, and `regen.py --write` then writes the file of AC3. In
  the scratch clone `git check-attr merge <the debt file>` prints `ours`, `regen.py --list` names the file in stage 2, and `check-memory-hygiene.sh --only 3` exits 0 with `PROJECT_REGISTRY_EXTRA` not naming the file; before, check 3
  refuses it.
  Red when: the write starts from the file that the merge kept, or the name is admitted by this repository's conf alone.
- **AC7** — When the debt file is read in this repository, its shas are the thirty that
  `ROUTED_COMMIT_WAIVED` held at the last commit of TOOL-aLapsedWaiver-2, each once, and its mark is the merge base of `HEAD`
  and the remote default tip at the write. `--debt-check` exits 0. When `whole.py` runs over the scratch clone, the exit is 0.
  Red when: a waived violation has no row, or a commit that broke no rule has one.
  figure: thirty is PINNED 2026-12-25; a violation that another build lands before the write adds its own row.
- **AC8** — When `git grep -l ROUTED_COMMIT_WAIVED -- ':!memory/builds'` runs, it lists the step's program, its row in
  `tools/memory-tree/kit.toml`, the step's arm in the deployer's self-test, `help/upgrade-steps.md` and no other file. With the key put back in
  the conf of the debt fixture and naming a bad unlanded commit, `routed_commits.py` exits 1 as without it.
  Red when: a reader of the key is left, or the key still excuses.
- **AC9** — When `routed_waivers.py up <repo>` runs on a repository whose conf assigns the key twice among other lines, it exits 0,
  the other lines are unchanged, and `witness` goes from 1 to 0. `down` restores the bytes and `witness` prints 1 again. A conf
  with no such line, and no conf, write nothing and exit 0. A conf that is not UTF-8 exits 1 with its bytes unchanged.
  With no remote-tracking ref the `up` names `--debt-write` where the key held a value, and does not where it was blank.
  Red when: the down rebuilds the conf in place of restoring it, or the up drops a neighbour line.
- **AC10** — When the three command lines of the new step run in the debt fixture with `BEFORE` and `GITHUB_SHA` set by hand, they
  exit 1 naming the commit for the landing that brought `fix: a` in, 0 for the landing after it, and not 0 for a `BEFORE` that
  names no commit. `grep -c "github.event.before" .github/workflows/remote-ci.yml` prints 1, and the name of the merge bar's
  step still equals the one in `tools/run-gates/kit.toml`.
  Red when: the range starts at the default tip, which is `HEAD` in that run, or a failed listing passes.
- **AC11** — When no base is set and the tip cannot be told, `routed_commits.py` exits 1 naming the bad landed commit, and prints the
  reason and its command, in each of three states of the debt fixture:
  - `refs/remotes/origin/main` is deleted and another tracking ref stays. It names `git fetch origin`.
  - The default branch is `trunk`, `refs/remotes/origin/HEAD` is gone and an old `origin/main` is present. It names
    `git remote set-head origin -a`, and nothing is graded against `origin/main`.
  - There are two remotes and `HEAD` is detached. It names `export GOV_REMOTE=<remote>`.

  In the first two `--debt-write` and `--debt-check` exit 0 and write nothing. In the third both exit 2, and `regen.py --write`
  exits 1 and prints the ladder's text. With `GOV_REMOTE=origin` exported it exits 0, the file holds the row, and the leg's line
  names `refs/remotes/origin/main`. With `GOV_REMOTE` naming the second remote the line names that one's ref.
  `GOV_DEFAULT_BRANCH=other` changes no answer.
  Red when: a tip that cannot be told narrows the range to nothing, `main` is guessed, or a refusal of the ladder reads as
  declined.
- **AC12** — When `check_deviation_join` is replaced from `python -c` by a recorder in the scratch clone, the modes, the shas and
  the label of the range that `check_routed_commits` hands it equal those that the old `routed_commits.py` hands it in the same
  clone, `HEAD` unmoved, with a base and without one.
  Red when: the join loses the whole history, or gets the unlanded range as a second population.
- **AC13** — When `help/commit-checks.md` is read, it holds the `LANDED` line of section 4, the path of the file, what a row means,
  and what is no longer caught. `help/red-fix-lane.md` names no waiver, and `help/upgrade-steps.md` shows the three commands of the
  step and `--debt-write`. Each grep here fails on the tree before:
  - `grep -c "routed-debt.txt merge=ours"` prints 1 for `WIRE-INTO-PROJECT.md`, `tools/memory-tree/README.md` and `.gitattributes`.
  - `grep -c "routed-debt.txt"` prints 1 or more for `tools/memory-tree/HYGIENE.template.md` and `memory/HYGIENE.md`.
  - `grep -c "debt-write" tools/memory-tree/README.md` prints 1 or more, and
    `grep -c "graded with the WHOLE history beside it" tools/memory-tree/README.md` prints 0.
  - `sed -n '1,/^import /p' tools/memory-tree/routed_commits.py`, which prints the docstring, holds `--debt-write` and no
    `WHOLE beside RANGE`.
  - `grep -c "the remote default tip"` prints 1 or more for `tools/memory-tree/kit.toml` and `tools/gate-legs.json`, in the leg's
    `reads` reason.

  Red when: a page still tells the reader to list a commit in the conf, or a text keeps the old populations.
- **AC14** — When the debt fixture has no remote and holds an old `fix: a`, `routed_commits.py` exits 1 and names that commit and
  `--debt-write`. After one `--debt-write` it exits 0, the file holds the row and a mark at `HEAD`, and `--debt-check` exits 0.
  With that file committed and a `fix: b` made after it, the exit is 1 and names `fix: b` alone, also after `regen.py --write`,
  which leaves the file's bytes. All of it holds with a new, empty remote and a base of zeros. With `read_lane_state` replaced from
  `python -c` to answer off, an old red fix with a valid trailer and no unit id is no violation: with no remote and no file, in
  each state of AC11 with no base, and landed under a base of zeros.
  Red when: the mark moves on a second write, the refusal names no command, or the lane key is asked of old history.
- **AC15** — When the landed file holds a line that does not parse, once with a readable sha and once without, the leg prints that
  line, `--debt-write` exits 0, the violation it stood for has a row again, and every other row keeps its bytes. When no landed
  commit holds the file, and the finding of one row in the working tree no longer holds because its spec came in, `--debt-check`
  exits 1. After the `--debt-write` that it prints, it exits 0 and that row is gone.
  Red when: a row is lost with its commit before the mark, or the remedy that the check prints changes nothing.

## 7. Gates

The quick checks, `tools/run-gates/pass-legs.sh`, run after this unit. No suite runs whole.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `routed commits name a specced unit` · `routed-commits selftest` · `memory-hygiene self-test` · `transition-audit arms` · `straggler-guard arms` · `kit/dogfood doc parity` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `policy fixtures` · `branch-guard self-test` · `recall floor` · `recall floor arms` · `docs`

New arm: tools/memory-tree/routed_commits.py · covers AC1 AC2 AC3 AC4 AC5 AC11 AC12 AC14 AC15 · in `--selftest`, over a scratch repository with a bare remote: the landed, unlanded and filed commit, each row of the table of bases and outcomes, two remotes with `GOV_REMOTE`, a default branch that is not `main`, no remote with and without the file, the lane key off over old history, the lines a check refuses and the write that repairs each, and the git calls of `derive_landing`; the arms on the waiver key go; staged by the landed half put back into the exit, by the mark ignored, by the mark moved with no remote, by `landed=False` over all of `HEAD`, and by a line that does not parse dropped with its mark kept · none
New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC6 · the fixture's project folder holds the file and check 3 passes, and the exemption list loses the key; staged by the name cut from the list · none
New arm: tools/govkit/selftest.py · covers AC9 · `check_routed_waivers_step`, beside the round-bound step's; staged by an up that drops the line below the key · none
New arm: tools/memory-tree/transition-audit.test.sh · covers none · the fixture conf of block F12 loses the key; staged by nothing, since the leg does not read it · none

## 8. Open questions

- **F1 — What does the leg block on where the tip cannot be told and no base is set?** The brief names the tip and not its
  absence. There are three causes, and each has its own command, which the leg prints:
  - several remotes with none chosen, or a `GOV_REMOTE` that names none: `export GOV_REMOTE=<remote>`;
  - a remote whose `HEAD` names no branch here: `git remote set-head <remote> -a`;
  - a default branch with no tracking ref while others are there: `git fetch <remote>`.

  No remote, and a remote with no tracking ref at all, are not this question: the mark answers there.
  - (a) The whole history, with the line that says why. A clean history passes. One with landed violations fails until the
    command has run.
  - (b) Refuse with exit 2. A clean history fails too.
  - (c) Nothing, with a line. A bad commit passes a bar that could not look.
  - Recommendation: (a). It never narrows, it stops less than (b), and the pass-order leg widens in the same case.
- **F2 — What does remote CI run over the landing's range?** The brief says that it grades this leg.
  - (a) The verb `--grade-commits`, in a step of its own. It is the leg's own rule function and leaves out the deviation join,
    which the bar has run already in the same job.
  - (b) The whole leg once more with `GATE_PUSH_BASE` set for that step. The join then runs twice in one job. In a cold clone
    it was not finished after 17 minutes (PINNED 2026-12-25, the replay record), and the bar's wall leaves the job 20
    minutes (DERIVED, `timeout-minutes` less `GATE_WALL` in the workflow).
  - Recommendation: (a). The rules and the range are the brief's, and only the join is left out.
- **F3 — Does this unit close TOOL-dLinkedLibrary-120?** That ask waits for the owner to read eight red fixes and to keep each in
  the retired key or open a unit that reverts it. Section 4 says where the eight stand now. Only the owner can say that they are
  reviewed, so the header does not close the ask.
  - (a) The owner says that the eight stand, and this unit closes the ask on that word.
  - (b) The ask stays open with a new accept line: the owner has read `a1c58755fb`, and lets its debt row stand or opens a unit
    that reverts it.
  - Recommendation: (a). No choice about a waiver is left, and a revert can be asked for at any time. With no answer the ask
    stays open as it is.
- **F4 — Does a declared key name further landed refs, for a fork?** It would hold, say, `upstream/main`, read at the landed revision,
  and a bad commit there would block nothing.
  - (a) No key. The fork is the limit named in section 4.
  - (b) One key, read by the leg, the merge hook, remote CI and `--debt-check`.
  - Recommendation: (a). The brief asks for none, and it would be one more way to excuse a commit.

## 9. Revision log

- rev-1 · 2026-12-25 · initial draft, from `2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief`.
- rev-2 · 2026-12-25 · folds `2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1`, its items H3, M1, M3, M4, M7, M10, M11,
  M13 to M17, L1, L2, L4 and L5, and this unit's part of L3. H3, M3 and M14: where no ref says what has landed, the mark does
  (S11, AC14), and a base of zeros no longer blocks on what a known tip holds. M10 and M17: one rule for where the write starts
  (S12, AC15). M11: both verbs refuse with the ladder. S4 to S6, S10, AC2, AC3, AC9 and AC11 to AC13 change. F3 (M7) and
  F4 (M15) are new, and all four forks stay open.

## 10. Reuse audit

No scout record of this build names the unit. The seams were read in the code, and this unit extends each:

- `check_routed_commits`, `check_conf` and `derive_commit_range` in `tools/memory-tree/routed_commits.py`, and the functions
  that TOOL-aLapsedWaiver-2 mints there, `resolve_landed_tip` and `parse_debt_mark` among them.
- The `[[generated]]` rows of `tools/memory-tree/kit.toml`, which `tools/run-gates/regen.py` and the lander already run.
  `memory/project/code-purpose-pending.txt` is the nearest one: a generated file of the project folder with `merge=ours`.
- The name list of check 3 in `tools/memory-tree/check-memory-hygiene.sh`, for a file that a kit writes at every adopter.
- `check_assigned`, `render_conf_rest`, `write_before_image` and `write_from_before_image`, through
  `tools/govkit/steps/conf_to_policy.py`. Every program under `tools/govkit/steps/` was looked at. `review_rounds.py` is the
  nearest, and it maps its value to policy keys, which this key has none of.
- `build_landing_index` in `tools/drift-audit/drift_report.py`, as the algorithm of `derive_landing`: one `rev-list --parents`, and
  the first-parent chain walked oldest first. It is carried and not imported, because drift-audit is a separate kit that an
  adopter may not have. That kit is left untouched, since the shared rule is a few lines.

`resolve_compare_base` is the seam nearest to `resolve_landed_point`: a canonical block of `tools/lib/compare_base.py`, carried in
`tools/memory-tree/coverage_join.py`. It is left untouched. It answers with the remote tip where `HEAD` is an ancestor of it, and
the landed point must be `HEAD` there. It takes `main` where the remote's `HEAD` names no branch, and it answers no remote, a
missing ref and a refusal in one way. Every kit that carries it would have to change. The block and `resolve_landed_tip` share
the one ladder, `resolve_remote`.

For the mark no existing seam fits. `memory/project/transition-audit.txt` lists landed merges and is written by hand, and
`tools/memory-tree/history_store.py` keeps its last filled tip in one clone and shares it with nobody.

Recall returned TOOL-aRoutedQuill-10, TOOL-aSmoothedDispatch-20, TOOL-dWellOiledMachine-1014, TOOL-dLinkedLibrary-120 and
TOOL-dLinkedLibrary-128.

Recall terms used: routed-commits waiver ROUTED_COMMIT_WAIVED landed debt whole-history GATE_PUSH_BASE regen generated upgrade-step remote-ci watermark

# TOOL-aLapsedWaiver-3 — a landed commit that breaks a rule is filed once in a debt file, and blocks nobody

**Status:** SPECCED · rev-1 · 2026-12-25 · node a · Tier-2 · base 0639f35227d4b73ccf257317ddffa299c9d5b0c5 · streams tooling · order 3 · closes TOOL-dLinkedLibrary-128

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments.md](../build/2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments.md) | research | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md](../build/2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md) | research | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-1-prompt-writer.md) | log | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md) | research | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-3-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-3-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-3-2-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-3-2-spec-writer.md) | log | — |
| [2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md](../reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md) | spec-audit | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 |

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
- **S4** — The leg and the write judge only the landed commits after the mark, and a filed row never changes. Observed by AC4.
- **S5** — The file is a `[[generated]]` output of the memory-tree kit, so the lander's `regen.py --write` files the rows and
  moves the mark. Its check refuses a row that is no landed violation, and never a row that is missing. Observed by AC3, AC5
  and AC6.
- **S6** — The memory hygiene engine admits the file in every adopter, and a merge that touches it on both sides makes no
  conflict. Observed by AC6.
- **S7** — `ROUTED_COMMIT_WAIVED` is retired, with a reversible `[[upgrade]]` step. Observed by AC8 and AC9.
  **Readers:** by name: `check_conf`, the leg and `--selftest` in `tools/memory-tree/routed_commits.py`; `optional_keys` in
  `tools/memory-tree/kit.toml`; `.memory-tree.conf`; `tools/memory-tree/.memory-tree.conf.example`;
  `tools/memory-tree/README.md`; the exemption list of `tools/memory-tree/check-memory-hygiene.test.sh`; the fixture conf of
  `tools/memory-tree/transition-audit.test.sh`; `memory/project/legacy-homes.txt`; `memory/guides/SESSION-KICKOFF.md`;
  `memory/gotchas/history-leg-graded-before-the-reconcile-commit.md`; by value: the `waived` counts in the leg's two summary
  lines, which only its own self-test compares. This unit rewrites each.
- **S8** — Remote CI grades `github.event.before..github.sha` by the same rules, in one step of the `bar` job. Observed by AC10.
- **S9** — The deviation join gets the two populations it gets today. Observed by AC12.
- **S10** — The help pages, the kit README, the leg's descriptor and the module's docstring say what a landed commit costs and
  what is no longer caught. Observed by AC13.

## 3. Non-goals (OUT)

- A waiver under another name. No code reads a row to let a commit through.
- What the limits count, which is TOOL-aLapsedWaiver-1, and where a commit is refused before it lands, which is
  TOOL-aLapsedWaiver-2.
- An edit of `tools/push-main.sh`.
- The deviation join and its time. It still reads the whole history on every run of the leg.
- A verb that judges filed history again under new rules, or takes a row out.
- `memory/project/pass-order-waiver.txt` and every other waiver list.
- A self-test suite run whole.

### Edges

- **consumes-from** `TOOL-aLapsedWaiver-1` — limits that leave a fresh generated file out, and the thirty waiver rows that are
  still violations. Without it the debt file would hold commits that broke no rule
- **consumes-from** `TOOL-aLapsedWaiver-2` — `check_commit_rules` with its `landed` switch, `load_named_specs`,
  `resolve_landed_tip`, and the verb `--grade-commits`, which the step of remote CI runs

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
- **It needs no store.** After a landing has filed its predecessor, no landed commit is asked about its generated files again.
- **The line that every landing changes costs nothing at a merge.** With `merge=ours` and its driver set, two moved marks
  merged with no conflict; without the driver they conflicted, as every other generated file does. The write reads the landed
  copy, so it repairs whichever side the merge kept.

The price is in "What the check no longer catches". The mark also gives each landing a changed file, so an attended landing
that had nothing to regenerate now makes one `regen:` commit.

**What this changes in TOOL-aLapsedWaiver-1.** Its S5, AC7 and F2 go, with the part "The stored answer", the name
`red-fix-fresh` of its inventory and the `history_store.py` line of its section 10. An over-limit commit with a declared
output is asked again on each run only while it is unlanded or stands after the mark. Between that unit and this one the leg
makes the checkouts of the landed commits on each run, and the three units land together. F1 of that unit keeps its pick:
one commit still needs one answer at the commit, at the push and at the bar.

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
brought the commit in, or the commit itself where it was made on that line.

### Which commits are landed

`resolve_landed_point(repo)` is new. It returns the merge base of `HEAD` and the tip of `resolve_landed_tip`, or an empty sha
and the reason. The merge base and not the tip, so a branch that is behind is judged on what it holds.

| `GATE_PUSH_BASE` | The remote default tip | Blocks | Reported beside it |
|---|---|---|---|
| names a commit | any | `<base>..HEAD` | what is landed after the mark, less the range |
| all zeros | any | all of `HEAD`: the push creates the branch | nothing |
| unset, or names no commit | known | `HEAD ^<tip>` | what is landed after the mark |
| unset, or names no commit | no remote, or it cannot be told | all of `HEAD`, with a line that says why (section 8, F1) | nothing |

With a base, the range blocks even where its commits are landed by now. Remote CI and a person who asks about one landing
need that. A local bar cannot meet the case, since the push hook sets the base to the remote's own sha.

### The leg

`check_routed_commits` reads the conf, the specs and the records of the whole history as it does today. It then calls
`check_commit_rules` twice: with `landed=False` for the commits that block, and with `landed=True` for the landed ones after
the mark. The mark comes from the file in the working tree. A file that is absent, or whose mark is no ancestor of the landed
point, gives no mark, and the landed commits are judged from the cutoff. A violation whose sha has a row is counted, any other
is printed. Neither the file nor its content reaches the exit.

```text
routed-commits: UNLANDED past 5e6f7a8b · graded 3 · 0 exempt by the 2026-10-09 cutoff · 1 merge(s) · 4 not routed · …
routed-commits: LANDED 5e6f7a8b..9c0d1e2f · graded 41 · … · 1 not filed · 30 row(s) in memory/project/routed-debt.txt
routed-commits: LANDED — on the remote default branch and against a rule. It blocks nothing, and the next landing files it:
  1a2b3c4d fix: a — no unit id — names no unit
```

The first line keeps `RANGE <base8>..<head8>` where a base is set. The `waived` counts leave both summary lines, and the
half named `WHOLE beside RANGE` goes. The limits line of each population stays. An unarmed conf, a shallow clone, an empty id
map and a cut log are refused with exit 2 as before.

The deviation join is handed what it is handed today: the range where a base names a commit, and always the whole history.

### The two verbs

Both take no argument, and both exit 0 with one line where `ROUTED_PATHS` or `ROUTED_COMMIT_CUTOFF` is blank or the landed
point is empty. Exit 2 is a refusal.

`--debt-write`:

1. Take the file as it stands at the landed point. Where that commit has none, take the one in the working tree. A line that
   does not parse is left out and printed.
2. Read the non-merge commits after its mark up to the landed point, load their specs with `load_named_specs`, and call
   `check_commit_rules` with `landed=True`.
3. Add a row for each violation whose sha has none. The rows that were there stay byte for byte.
4. Set the mark to the landed point. Write the file only where its bytes change, print one line, and exit 0.

`--debt-check` exits 1 and names the line for each of these:

- a line that does not parse, or a file with no mark line or with two;
- a mark that is no ancestor of the landed point;
- a row that the file at the landed point does not hold byte for byte, unless its commit is landed, its landing is landed and
  holds it, and today's rules give the commit exactly that finding.

Only the commits of rows that are not in the landed copy are judged, so the check of an unchanged file costs a few git calls.
An absent file, a missing row and an older mark exit 0. After the refusal it prints the write as the remedy.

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
before the file itself is landed.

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
`regen.py --write` does, with the target's own rules. The program uses `check_assigned` and `render_conf_rest` of
`conf_to_policy.py`. `conf_pins_to_ledger.py` has the same shape, but it is the program of landed rows and its bytes are frozen.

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
- The true landing where several pushes went by without the lander, or where a later merge put the old default branch on its
  second parent. The row then names a later commit.
- A bad commit that remote CI did not see: a push of a repository with no such workflow, or a cancelled run. It is still
  printed and filed.

### What this supersedes

- TOOL-aRoutedQuill-10: the history beside the pushed range no longer blocks the push. That unit did it because remote CI
  graded the whole history, and remote CI does not any more.
- TOOL-aNimbleMend-10 in what excuses a finding in the history: nothing does, and nothing needs to.
- TOOL-aLapsedWaiver-1 in the parts named under "The mark, adopted".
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
runs `--debt-write` by hand and commits the file. An adopter adds the `merge=ours` line that the kit README lists. The lander
mints the kit versions. The row of `landed-steps.txt` names the commit that adds the step, so it is written in the commit
after it.

### Files touched (estimate)

- `tools/memory-tree/routed_commits.py`
- `tools/memory-tree/kit.toml`
- `tools/memory-tree/README.md`
- `tools/memory-tree/.memory-tree.conf.example`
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
- `help/commit-checks.md`
- `help/red-fix-lane.md`
- `help/upgrade-steps.md`
- `help/README.md`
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
`legacy-homes.txt` loses its row through `policy.py lists --write`. The last three are ledgers and renders that follow the code.

### Bug classes

- `history-leg-graded-before-the-reconcile-commit` — the first file is written after the last merge into the branch
- `two-answers-to-one-question` — the leg, the write, the check and remote CI must judge by the one function
- `fixture-passes-by-finding-nothing` — a fixture with no remote has no landed commit, so it reports nothing
- `inherited-env-retargets-a-check` — a bar that exports `GATE_PUSH_BASE` must not move what the two verbs write

### Alternatives rejected

- **The file with no mark.** It is the brief as written. Every run judges all landed history, and the two moving answers above
  change rows that nobody touched.
- **The mark moves only when there is a row to file.** The file would change less often, and the landed commits after the mark
  would grow with each landing that is clean.
- **The check compares the whole file with a fresh render.** It would fail on a missing row, which each landing leaves for
  the next one.
- **A `[[ledger]]` population.** Its append-only direction needs a hand-written record for each new row.
- **`GATE_PUSH_BASE` set on the whole bar of remote CI.** Four other legs read that variable and would grade another range
  there.

## 5. Production-readiness checklist

- security — The unit takes a refusal away from landed commits alone. What is landed comes from the remote's own tracking ref
  and never from the environment. No code admits a commit because it has a row.
- perf / scale — The leg judges fewer commits than today and reads the same history for the join. The write and the check read
  one file at the landed point and the commits after the mark. The first write judges everything from the cutoff.
- error / empty / loading states — No remote, a tip that cannot be told, an absent file, a file that does not parse and a blank
  key are each named in section 4.
- observability — Each run prints how many landed commits are not filed, and names them. Each row names its landing.
- risks — A landing that skips every hook and the lander leaves its commits unfiled until the next one. Remote CI refuses them
  in its own run meanwhile.
- testing — Direct runs in a small fixture with a bare remote and in a scratch clone, and arms in four suites.
- migration — The step has a down that restores the conf byte for byte. Reverting the unit's commit brings the key and its
  thirty rows back, and the debt file is then read by nothing.
- user docs — A section "A commit that landed anyway" in `help/commit-checks.md`, a section on the step in
  `help/upgrade-steps.md`, and the sentences of `help/red-fix-lane.md` that speak of waivers and of the history.

## 6. Acceptance criteria

The debt fixture is a scratch repository with the conf of `set_fixture_conf`, one committed spec that defines `TOOL-tFix-1`, the
memory-tree and run-gates kits, and a bare remote whose default branch is `main`. "Landed" means pushed there with
`--no-verify` and fetched. The scratch clone is a clone of this repository with the change committed. "Before" is the last
commit of TOOL-aLapsedWaiver-2. `whole.py` is the script of
`2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments`.

- **AC1** — When `routed_commits.py` runs in the debt fixture with a commit `fix: a` landed and one good commit on top, it exits
  0 and its output names the bad commit once, under `LANDED`; before, it exits 1. After `--debt-write` it exits 0, names the
  commit nowhere, and holds `0 not filed` and `1 row(s)`.
  Red when: the history still moves the exit, or a filed commit is still listed.
- **AC2** — When `fix: b` stands on the branch and is not landed, `routed_commits.py` exits 1 naming it, with `GATE_PUSH_BASE`
  unset, set to the remote tip, and set to a sha the clone does not hold. With `HEAD` at the remote tip, a base before the bad
  landing exits 1 and a base at that landing exits 0. A base of zeros exits 1.
  Red when: a landed commit is taken out of a range that names it, or the unset base blocks on nothing.
- **AC3** — When `--debt-write` runs in the debt fixture after a merge that brought `fix: a` in and after a bad commit made on
  `main` itself, the file holds one mark, equal to the remote tip, and two rows. The first names the merge as its landing,
  the second names itself. A second run leaves the bytes and exits 0. `GATE_PUSH_BASE` set to any commit changes nothing.
  Red when: the landing is the tip for every row, or the mark is `HEAD`.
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
  Red when: the down rebuilds the conf in place of restoring it, or the up drops a neighbour line.
- **AC10** — When the three command lines of the new step run in the debt fixture with `BEFORE` and `GITHUB_SHA` set by hand, they
  exit 1 naming the commit for the landing that brought `fix: a` in, 0 for the landing after it, and not 0 for a `BEFORE` that
  names no commit. `grep -c "github.event.before" .github/workflows/remote-ci.yml` prints 1, and the name of the merge bar's
  step still equals the one in `tools/run-gates/kit.toml`.
  Red when: the range starts at the default tip, which is `HEAD` in that run, or a failed listing passes.
- **AC11** — When `refs/remotes/origin/main` and its `HEAD` are deleted in the debt fixture and no base is set,
  `routed_commits.py` exits 1 naming the bad commit, and one line says why the landed commits could not be told. With no remote
  the exit is the same. `--debt-write` and `--debt-check` exit 0 there and write nothing.
  Red when: a tip that cannot be told narrows the range to nothing.
- **AC12** — When `check_deviation_join` is replaced from `python -c` by a recorder in the scratch clone, the modes and shas that
  `check_routed_commits` hands it, and the label of the range, equal those from before, with a base and without one.
  Red when: the join loses the whole history, or gets the unlanded range as a second population.
- **AC13** — When `help/commit-checks.md` is read, it holds the `LANDED` line of section 4, the path of the file, what a row means,
  and what is no longer caught. `help/red-fix-lane.md` names no waiver, `help/upgrade-steps.md` shows the three commands of the
  step, and `grep -c "debt-write" tools/memory-tree/README.md` prints 1 or more.
  Red when: a page still tells the reader to list a commit in the conf.

## 7. Gates

The quick checks, `tools/run-gates/pass-legs.sh`, run after this unit. No suite runs whole.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `routed commits name a specced unit` · `routed-commits selftest` · `memory-hygiene self-test` · `transition-audit arms` · `straggler-guard arms` · `kit/dogfood doc parity` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `policy fixtures` · `branch-guard self-test` · `recall floor` · `recall floor arms` · `docs`

New arm: tools/memory-tree/routed_commits.py · covers AC1 AC2 AC3 AC4 AC5 AC11 AC12 · in `--selftest`, over a scratch repository with a bare remote: the landed, unlanded and filed commit, each kind of base, the two verbs, and the lines a check refuses; the arms on the waiver key go; staged by the landed half put back into the exit, and by the mark ignored · none
New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC6 · the fixture's project folder holds the file and check 3 passes, and the exemption list loses the key; staged by the name cut from the list · none
New arm: tools/govkit/selftest.py · covers AC9 · `check_routed_waivers_step`, beside the round-bound step's; staged by an up that drops the line below the key · none
New arm: tools/memory-tree/transition-audit.test.sh · covers none · the fixture conf of block F12 loses the key; staged by nothing, since the leg does not read it · none

## 8. Open questions

- **F1 — What does the leg block on where the landed commits cannot be told?** This happens with no base set and several
  remotes with none chosen, or before the first fetch. The brief names the tip and not its absence.
  - (a) The whole history, with a line that says why and how to name the remote. A clean history passes. One with landed
    violations fails until the remote is named.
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

## 9. Revision log

- rev-1 · 2026-12-25 · initial draft, from `2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief`.

## 10. Reuse audit

No scout record of this build names the unit. The seams were read in the code, and this unit extends each:

- `check_routed_commits`, `check_conf` and `derive_commit_range` in `tools/memory-tree/routed_commits.py`, and the functions
  that TOOL-aLapsedWaiver-2 mints there.
- The `[[generated]]` rows of `tools/memory-tree/kit.toml`, which `tools/run-gates/regen.py` and the lander already run.
  `memory/project/code-purpose-pending.txt` is the nearest one: a generated file of the project folder with `merge=ours`.
- The name list of check 3 in `tools/memory-tree/check-memory-hygiene.sh`, for a file that a kit writes at every adopter.
- `check_assigned`, `render_conf_rest`, `write_before_image` and `write_from_before_image`, through
  `tools/govkit/steps/conf_to_policy.py`. Every program under `tools/govkit/steps/` was looked at. `review_rounds.py` is the
  nearest, and it maps its value to policy keys, which this key has none of.
- The landing rule of `options.py` in the instruments record, which named 21 landings for 42 commits (PINNED 2026-12-25).

For the mark no existing seam fits. `memory/project/transition-audit.txt` lists landed merges and is written by hand, and
`tools/memory-tree/history_store.py` keeps its last filled tip in one clone and shares it with nobody.

Recall returned TOOL-aRoutedQuill-10, TOOL-aSmoothedDispatch-20, TOOL-dWellOiledMachine-1014, TOOL-dLinkedLibrary-120 and
TOOL-dLinkedLibrary-128.

Recall terms used: routed-commits waiver ROUTED_COMMIT_WAIVED landed debt whole-history GATE_PUSH_BASE regen generated upgrade-step remote-ci watermark

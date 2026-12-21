# TOOL-dGradedGrowth-12 — the grandfathering reader's line count and the failed-grep refusal have plants, and unit 3's arms have their seen-red lines

**Status:** CLOSED · rev-1 · 2026-12-20 · node d · Tier-1 · base 5de5f342 · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dGradedGrowth-12-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dGradedGrowth-12-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dGradedGrowth-12-seen-red.md](../build/2026-12-20-build-TOOL-dGradedGrowth-12-seen-red.md) | log | TOOL-dGradedGrowth-3 |
| [2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md](../build/2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-17 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-10-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-10-spec-brief.md) | research | TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 |
| [2026-12-20-review-TOOL-dGradedGrowth-10-closing-diff-review-round2.md](../reviews/2026-12-20-review-TOOL-dGradedGrowth-10-closing-diff-review-round2.md) | diff-review | TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 |

<!-- /gen:spec-records -->

## 1. Goal

Two rules `TOOL-dGradedGrowth-3` shipped can be taken out with every row of `tags positional selftest` still
green, and the three arms it added have no seen-red line. This unit adds one plant for each rule, observes all
five plants red and then green, and records each observation by the plant's name. It closes M3, M4 and M5 of
`2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1`. No product behaviour changes.

## 2. Scope (IN)

- **S1** — The plant `positional-forked-return`, with its row in
  `tools/playbook/positional.py#SELFTEST_ROWS`: a record written before the check, whose first line holds a
  lone carriage return, is grandfathered at the line number git counts. Observed by AC1 and AC3.
- **S2** — The plant `positional-grep-fails`, with two rows: a `git grep` that git itself fails is a refusal
  from the section reader and from the whole check, exit 2. Observed by AC2 and AC3.
- **S3** — One seen-red record,
  `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-12-seen-red.md`, holding one seen-red
  line per row of the break table in section 4, each naming its plant. Observed by AC4 and AC5.

## 3. Non-goals (OUT)

- Any change to `read_git_grep`, `read_tracked_text`, `read_grandfathered` or `read_positional`. All four are
  right today; only an arm over them is missing.
- The join by arm in `tools/memory-tree/seen_red.py`. `TOOL-dGradedGrowth-13` asks for it, and this build does
  not write that kit.
- An edit to the seen-red record or the ledger of an earlier unit, or to an authored line of the closed spec of
  `TOOL-dGradedGrowth-3`. Each says what was true when it was written, and the new record pays the debt.
- A page under `help/` or the kit's README. Neither states a list of plants, and both already state the two
  rules. The gotcha class `splitlines-cuts-a-record-at-a-unicode-break` names the module as its gate, which
  still holds.
- The raise for a git that cannot be started, `git grep could not run`. The review does not name it.

## 4. Design

### What holds at base

A probe on 2026-12-20, in a scratch clone of `aa695bc20c` holding the two plants below, staged each break of
the table and read each plant's own run against its rows. It is this spec's evidence and not the record S3
owes.

- **M3.** `tools/playbook/positional.py#read_grandfathered` joins a file's lines with the numbers `git blame`
  prints. With its one call of `read_tracked_text` put back to a text-mode read, every row of
  `positional-line-break` stayed `ok`, and `positional-forked-before` ended on the line it ends on today.
- **M4.** No plant or row spells `git grep failed`. With the raise in
  `tools/playbook/positional.py#read_git_grep` removed, a check over a repository whose `git grep` exits 128
  exited 0 and printed `green`.
- **M5.** The only seen-red lines for the leg name the `positional-handed` rows.

### The two plants

Both go in `tools/playbook/gov_tag.py#run_positional_plant`, beside `positional-archived`, and both names join
`tools/playbook/gov_tag.py#PLANTS`. `record` and `cite` are that function's existing locals. Neither plant adds
a function, so no map file and no code-purpose row moves.

```python
    if plant == "positional-forked-return":  # TOOL-dGradedGrowth-12 S1: a grandfathered line at git's own number
        write_forked_record(root, kit, {record: "a line cut\rby a lone carriage return\n" + cite.format(1)})
        return check()
    if plant == "positional-grep-fails":  # TOOL-dGradedGrowth-12 S2: a grep git fails is no empty answer
        run_git(root, "config", "grep.threads", "none")  # git's own failure, and of `git grep` alone
        try:
            say(f"the section reader answered {len(read_positional(root))} rows")
        except ti.TagError as exc:
            say(f"the section reader refused: {exc}")
        return check()
```

**The carriage return.** Git counts the citation on line 2. A text-mode read counts it on line 3, where the
record has no blamed line. The missing commit then reads as an uncommitted one, so the citation is unlisted and
the check exits 1. The citation is the file's last line on purpose: with a pre-fork line below it, the wrong
line would still find an old commit and stay green at a wrong number.

**The failed grep.** `grep.threads` is a setting only `git grep` reads, and a value that is no number ends it
with exit 128 before it searches. The other git calls of the check run as they do today, so the refusal can
come from the grep alone. Nothing is patched, so the plant also covers the decoding of git's error text. The
rows assert the kit's words and not git's, which a translated git prints in another language.

The plant asks twice because two readers stand behind one raise. The whole check meets the file:line reader
first, so it would still refuse if `read_positional` went back to ignoring git's exit code. That old behaviour
is the one `TOOL-dGradedGrowth-3` removed, and the first row is the one that catches its return.

### The rows

| Plant | Exit | Text the row asserts |
|---|---|---|
| `positional-forked-return` | 0 | `positional — grandfathered:`, the planted record at line 2, then its reference, `{x}` at line 1, and `(written in` |
| `positional-grep-fails` | 2 | `the section reader refused: git grep failed:` |
| `positional-grep-fails` | 2 | `tags: refused · git grep failed:` |

The first row is spelled as the `positional-forked-before` row above it is, with `{x}` for the code file, so
the module holds no file:line citation of its own.

### The breaks

Each break is one edit in a scratch clone, refused unless it matches exactly one place, and undone before the
next. Row numbers count a plant's rows in `SELFTEST_ROWS` from 1.

| # | Break | Plant | Rows that fail |
|---|---|---|---|
| B1 | `read_git_grep` splits git's output with `splitlines()` | `positional-line-break` | 2, 4 and 5 |
| B2 | the read in `read_handed_lines` is text mode | `positional-line-break` | 5 and 6 |
| B3 | the test `if r in sources` of `check_positional` is never true | `positional-handed-listed` | all three |
| B4 | the `except LookupError` of `load_roles_lib` catches another type | `positional-no-roles` | both, on a traceback |
| B5 | the read in `read_grandfathered` is text mode | `positional-forked-return` | its one row |
| B6 | the raise on `returncode > 1` in `read_git_grep` is never taken | `positional-grep-fails` | both |
| B7 | `read_positional` catches the `TagError` and reads no hits | `positional-grep-fails` | 1 |

B1 and B2 are two breaks of one plant because it arms two criteria of `TOOL-dGradedGrowth-3`, the record
splitter and the handed reader's line count. Its rows 1, 3 and 7 stay `ok` under both, and the record names
them as controls. Under B7 row 2 stays `ok`, which shows why row 1 is there. Under B5 every row of
`positional-line-break` stays `ok`, which is the gap M3 reports.

### How the pass runs it

1. The pass commits the two plants and their rows. Call that commit `T`.
2. It clones the repository at `T` to `%TEMP%/gg12`, a short path outside the repository, since a fixture path
   under the run's scratchpad is too long for git on Windows. Probe scripts and saved output go to the
   scratchpad.
3. For each break it runs `python tools/playbook/gov_tag.py --fixture --plant <plant>` in the clone, broken and
   then restored, and compares the exit and the output with each row's two fields, printing `ok` or `FAIL`.
   That is the test the module's self-test makes, without running the self-test.
4. It deletes the clone and commits the record, the ledger and the status.

The pass makes two commits because a seen-red line names the commit its break was staged over, and the two new
plants are in no commit before `T`.

### The record

Its head is `**Serves:** log TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-3` and
`**Caused-by:** TOOL-dGradedGrowth-12`. It opens with the sha of `T` and the line saying no suite ran. An
`**Evidences:** TOOL-dGradedGrowth-3` block holds B1 to B4, and an `**Evidences:** TOOL-dGradedGrowth-12` block
holds B5 to B7. Each line follows the seen-red grammar of `memory/HYGIENE.md`, with the leg
`tags positional selftest`, red and green both `T`, and a break text that opens with the plant's name. Beneath
each sit the rows that failed, what they printed restored, and the controls.

The record says what it does not show: the rows were read off each plant's own run, so it does not show that
the leg reaches them. The bar's run of the leg at the close shows that.

### Files touched (estimate)

- `tools/playbook/gov_tag.py`
- `tools/playbook/positional.py`
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-12-seen-red.md`
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-12-1-acceptance-ledger.md`
- `memory/builds/dGradedGrowth/spec/2026-12-20-spec-TOOL-dGradedGrowth-12.md`, for its status
- `memory/builds/dGradedGrowth/README.md` and `memory/LIVE.md`, re-rendered for the status
- the generated records table, and no authored line, of
  `memory/builds/dGradedGrowth/spec/2026-12-20-spec-TOOL-dGradedGrowth-3.md`, re-rendered for the record's
  `Serves` line

### Alternatives rejected

- Adding the carriage return to `positional-forked-before`. Its three checks share one exit, so the break would
  fail rows that say nothing about a line count.
- A corrupt index for the failed grep. Every git call of the check reads the index, so another reader refuses
  first and the raise is never reached.
- A patched `subprocess.run` returning 128. It works, and it would prove the rule for an invented answer where
  git gives a real one.
- Turning the two `positional-handed` seen-red lines into plain bullets. The leg would read as owed until the
  arms are observed, and this unit observes them.

## 5. Acceptance criteria

- **AC1** — When `python tools/playbook/gov_tag.py --fixture --plant positional-forked-return` runs, it exits 0
  and prints one `positional — grandfathered:` line naming the planted record at line 2, the number `git grep`
  gives the citation.
  Red when: `read_grandfathered` reads the file in text mode, and the check exits 1 with the citation
  `unlisted`.
- **AC2** — When `python tools/playbook/gov_tag.py --fixture --plant positional-grep-fails` runs, it exits 2 and
  prints `the section reader refused: git grep failed:` and `tags: refused · git grep failed:`.
  Red when: the raise in `read_git_grep` is removed, and the plant exits 0; or `read_positional` alone swallows
  it, and the first text is gone.
- **AC3** — When `grep -cE '^positional-(forked-return|grep-fails)[|]' tools/playbook/positional.py` runs, it
  prints 3, and each of those rows' exit and text is what its plant's run gives.
  Red when: a plant has no row, so the leg never runs it.
  figure: PINNED, the three rows of "The rows".
- **AC4** — When `grep -E '^- seen-red — .tags positional selftest.'` reads the record of S3, it finds one line
  per row of the break table, and each of `positional-line-break`, `positional-handed-listed`,
  `positional-no-roles`, `positional-forked-return` and `positional-grep-fails` is named by at least one. Under
  each line the rows that failed are the rows the table names.
  Red when: a plant has no line, or a row the table names stayed `ok` under its break.
- **AC5** — When `python tools/memory-tree/seen_red.py --build dGradedGrowth` runs over the tree holding the
  record, it does not exit 2 and prints no refused line.
  Red when: a seen-red line is out of grammar, which exits 2 naming the record and the line.
- **AC6** — When `git diff T~1 -- tools/playbook` runs at the pass's last commit, with `T` the pass's first, it
  moves `PLANTS`, `run_positional_plant` and `SELFTEST_ROWS` and nothing else, and `%TEMP%/gg12` does not
  exist.
  Red when: a staged break was written into the worktree and not the clone.

## 6. Gates

The close runs these, and no pass runs them:

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `positional (the citation check alone)` · `tags positional selftest` · `tags (the resolver's checks)` · `policy fixtures` · `record-kinds` · `record causes (causes and orphans over the legacy population)` · `recall floor` · `recall floor arms`

New arm: tools/playbook/positional.py · covers AC1 AC3 · the `positional-forked-return` plant and its row; red with the read in `read_grandfathered` put back to text mode · none
New arm: tools/playbook/positional.py · covers AC2 AC3 · the `positional-grep-fails` plant and its two rows; red with the raise in `read_git_grep` removed, the first row red too where `read_positional` swallows it · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-20 · initial draft from `2026-12-20-prompt-TOOL-dGradedGrowth-10-spec-brief`, unit 12.

## 9. Reuse audit

- The seam is `tools/playbook/gov_tag.py#run_positional_plant` with `tools/playbook/gov_tag.py#write_forked_record`,
  which already builds a record on a branch forked before the check, and
  `tools/playbook/positional.py#SELFTEST_ROWS`, which runs any plant it names. The record follows
  `2026-12-20-build-TOOL-dGradedGrowth-5-seen-red`. The build's one scout record,
  `2026-12-20-build-TOOL-dGradedGrowth-1-reuse-scout.md`, covers unit 1 and looked at no plant, so this answer
  comes from reading `gov_tag.py`. `git grep -n 'grep.threads' -- tools` finds nothing, so that setting is new
  here, and it needs no helper.
- Recall terms used: `positional plant git-grep refusal grandfathered carriage-return splitlines seen-red
  New-arm selftest rows staged break blame`. The query returned the review, the brief and the records of
  `TOOL-dGradedGrowth-3`, and no earlier plant of either kind.

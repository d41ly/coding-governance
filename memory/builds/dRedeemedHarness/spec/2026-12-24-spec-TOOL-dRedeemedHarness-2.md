# TOOL-dRedeemedHarness-2 — the shipped unattended kit passes its own gate's code checks

**Status:** CLOSED · rev-3 · 2026-12-25 · node d · Tier-2 · base ecaffd7a · streams tooling · order 2 · closes TOOL-aLevelledCopy-22 TOOL-dGroundRules-102 TOOL-dGroundRules-103 TOOL-dGroundRules-104 TOOL-dGroundRules-105 TOOL-dGroundRules-106 TOOL-dGroundRules-107 TOOL-dHomedResolver-6 TOOL-dHomedResolver-7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dRedeemedHarness-2-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dRedeemedHarness-2-acceptance-ledger.md) | journal | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-10.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-10.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-7.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-7.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-8.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-8.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-9.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-9.md) | deviation | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-2-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-2-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-2-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-2-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-2-leg-line-revision.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-2-leg-line-revision.md) | research | TOOL-dRedeemedHarness-6 |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md) | research | TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md) | diff-review | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |

<!-- /gen:spec-records -->

## 1. Goal

The kit gate reds on the kit that ships it, in checks 16, 26, 28, 39 and 52, and every suite whose fixture
is a copy of that kit inherits the reds. After this unit each finding is settled at its cause: the checks
that misread the source read it right, and the driver, the library and the carriers say what they do.

## 2. Scope (IN)

- **S1** — Check 16 reads its Definition-of-Done items from the table headed `Item`, `Checked by`,
  `Asserts` alone. Observed by AC1.
- **S2** — Check 26's parser scan leaves out the words of a `GIT` call, so git's own `--verify` is no
  parser flag. Observed by AC2.
- **S3** — The driver's `--claims` arm names `--with-key` itself and refuses any other word. Observed by
  AC3.
- **S4** — `--quiesce` and `--unlease` join `VERBS_INLINE`, and each gains a row in the suite's
  `PARITY_ROWS`. Observed by AC4.
- **S5** — The verb carrier gains an entry for `--restart-prompt`, and the Skill's fenced verb list a line
  for each of `--restart-prompt`, `--request-publish`, `--quiesce` and `--unlease`. Both renders follow.
  Observed by AC4.
- **S6** — The Skill's size row rises to the new render's measure, on the terms its file states. Observed
  by AC4.
- **S7** — The four reads of a commit in the change feed's block carry the replace-ref pin, in the
  canonical copy and its six inline copies. The driver's one message that check 28 reads as a git call is
  reworded. Observed by AC5.
- **S8** — `print_restart_prompt` joins check 39's allow-list, with its reason beside it. Observed by AC6.
- **S9** — Check 52 grades the arms of the claim table alone, and all of them: a `case` nested in an arm
  neither adds arms nor ends the table. Observed by AC7.
- **S10** — `remove_announcements`, in the gate suite and in the cross-component suite, also filters check
  2's announcement. Observed by AC8.
- **S11** — The gate suite derives the driver's verbs from its header lines, and its typed flag list goes.
  Observed by AC9.
- **S12** — The driver suite passes `--any-status` and `--deadline`, each to the verb that takes it.
  Observed by AC2 and AC10.
- **S13** — The gate suite's arm for an empty raw population also routes the library's four pinned reads
  through the wrapper. Observed by AC5.

## 3. Non-goals (OUT)

- The gate's record findings, checks 2, 6 and 24. They are TOOL-dRedeemedHarness-3's, and the kit gate's
  own ask closes on both units.
- No check is loosened. S1, S2 and S9 correct what a check reads; S9 makes check 52 grade more arms than
  it does now.
- No join between the protocol's table of withheld classes and the driver's `WITHHELD_CLASSES`. No finding
  asks for one.
- Driver arms whose expected text moved, the usage line of `--path-tokens` among them, which are
  TOOL-dRedeemedHarness-7's.
- No change to the mail functions `write_mail_post` and `derive_message_id`. S12 only calls the verb.
- No kit version bump; the lander mints it.

### Edges

- **consumes-from** `TOOL-dRedeemedHarness-1` — fixtures that resolve the slug grammar. Without them the
  gate exits 2 in most of the shards before it reaches the checks this unit clears

## 4. Design

### The findings, each with its verdict

Read from the held run's kit gate log at `1142b3cb26` and from the code at the base.

| Check | The finding | What is wrong | The fix |
|---|---|---|---|
| 16 | five withheld classes in the item table | the check: it matches rows of any protocol table | S1 |
| 26 | `--verify` parsed, not documented | the check: the word is git's, in the `--feed` arm's `GIT rev-parse` | S2 |
| 26 | `--with-key` documented, not parsed | the driver: the arm passes its second word on unread | S3 |
| 26 | `--restart-prompt` has no carrier entry; it and `--request-publish` have no Skill line | the carriers | S5 |
| 26 | `--any-status` and `--deadline` on no suite line | the suite | S12 |
| 28 | four library reads with no pin | the library's inlined block | S7 |
| 28 | a driver `echo` | the message: it puts `git diff` straight after a bracket, where the check reads a command | S7 |
| 39 | `print_restart_prompt` reads the recorded phase | the allow-list | S8 |
| 52 | claim mode `draw` | the check: it reads the arms of a nested `case` as the table's | S9 |

The gate shards hold three more reds that are the kit's and not a fixture's.

- Check 2 announces its bounds on every run and says in its own comment that it does. The two suites'
  filters drop checks 23, 45 and 46 only, so every arm that wants silence reds (S10).
- The verb-population arm of shard 1 subtracts a typed list of flags from the driver's `case` arms. The
  list is behind the driver by more than twenty flags, and under them two real verbs hide: `--quiesce` and
  `--unlease` have header lines, carrier entries and dispatch arms, and are in neither verb declaration
  nor the Skill (S4, S5, S11).
- One arm of shard 8 empties the population of raw git reads and expects check 28 to say so. The pinned
  reads S7 leaves in the library count in that population, so the arm must empty them too (S13).

The remaining shard failures follow an exit 2 at `load_slug_class`, a missing `commit_trailers.py`, or one
of the lines above in an exact-output comparison. That is a reading of the logs, not a run: the held job is
what proves it.

### The checks

**Check 16.** `pdod` is read from the block that opens at the line `| Item | Checked by | Asserts |` and
ends at the first line that is no table row. A reworded header empties the block, and the refusal for an
empty extraction, already there, fires. Tried over the shipped protocol, the block holds 13 items (DERIVED)
and equals `DOD_CORE`'s names.

**Check 26.** `read_argv_flags` drops, on each line it reads, every run from the word `GIT` to the next
`;`, `|` or `&` before it matches flags. Tried over the driver, the parsed set loses `--verify` and nothing
else.

**Check 39.** `--restart-prompt` is read by the node tick, which takes no network, so it must read the
phase as recorded. That is the reason `print_liveness` and `print_wake` are on the list, and it goes in the
comment beside theirs.

**Check 52.** Inside the table the scan keeps a depth. A line opening with `case` that holds no `esac`
raises it; a line opening with `esac` lowers it, or ends the table at depth 0. Arms are read at depth 0
only. Today the nested `esac` ends the table early, so the check grades 9 arms and leaves the rest unread.
Tried over the driver, the new scan reads 24 (both DERIVED by the check's own report line), and every mode
and class they name is declared.

### The driver and the library

`--claims` keeps its two forms. Its arm becomes a `case` on its second word: empty or `--with-key` calls
`print_claims`, and any other word prints
`claims — not read · --claims takes --with-key or nothing, not <word>` and exits 2. No caller in the tree
passes another word. The verb carrier's `--claims` entry says so.

The four pinned lines are in `add_feed_event`, `derive_record_events`, `add_record_events` and
`derive_feed_events` of `tools/lib/gov-feed.sh`, each a bare `git` that names a commit. Each gains
`-c core.useReplaceRefs=false` directly after `git`. The block is byte-identical in six other files, the
kickoff engine's `skills/session-kickoff/manifest-check.sh` among them, and the resolver leg's parity table
reds a copy that drifts, so all seven move in one commit and hash alike. The library's `GIT` wrapper cannot
be used there, because the other carriers do not define it.

The message becomes `holds a change: git diff --cached exited <n>, so no commit was attempted`, and the
driver suite's assertion of the old bracket moves with it.

### The Skill's size row

The render measured 11490 bytes before the four lines and 11628 after them (PINNED 2026-12-25), against a
row of 11495. The four lines add 138 bytes (PINNED, counted from the text below), so the render passes the
row, and the row becomes 11628.

```
unattended.sh --restart-prompt <slug>
unattended.sh --request-publish <key>
unattended.sh --quiesce <slug>
unattended.sh --unlease <slug>
```

`tools/template-size-limits.txt` lets a mandated run raise a measured-file row under four conditions, and
every earlier movement of this row is the same case. The pass writes the `RAISED` comment and sets the row
to the measure it takes, with no headroom. The matching row of `memory/DECISIONS.md` is a shared record, so
the main loop commits it before the pass.

### The suites

`check-unattended.test.sh`'s verb arm reads the first flag of each `#   unattended.sh --<verb>` header line,
less `--help`, and asks that each is in a verb declaration, in the Skill template and in the driver's
`case` arms. Flags need no list: check 26 already joins every parsed flag to a header line. The floor under
the population is set to the count the pass reads.

### Inventory

None minted: no function, file, flag, key or check. `--quiesce` and `--unlease` are existing verbs that
join an existing declaration.

### Files touched (estimate)

- `tools/unattended/check-unattended.sh`
- `tools/unattended/check-unattended.test.sh`
- `tools/unattended/cross-component.test.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/lib-unattended.sh`
- `tools/unattended/SKILL.template.md`
- `tools/unattended/VERBS.template.md`
- `.claude/skills/unattended/SKILL.md`, rendered
- `memory/guides/UNATTENDED-VERBS.md`, rendered
- `tools/lib/gov-feed.sh`
- `tools/memory-tree/gov-claim.sh`
- `tools/push-main.sh`
- `tools/run-gates/post-merge.sh`
- `tools/runtime/bindings.sh`
- `tools/template-size-limits.txt`
- `skills/session-kickoff/manifest-check.sh`
- `memory/guides/SESSION-KICKOFF.md`

The seventh carrier is on the kickoff manifest's `watch:` line, so the pass commit re-stamps `last-audit` in
`memory/guides/SESSION-KICKOFF.md`, delta none.

### Alternatives rejected

- **Exempting verbs no agent calls from the Skill join.** `--restart-prompt` is the node tick's. An exempt
  list would loosen check 26, and `--wake`, `--beat` and `--request-draw` are in the Skill already.
- **Trimming the Skill to stay under its row.** The comments on the list's lines hold fewer bytes than the
  four lines add, and each says when a verb is local or off.
- **Respelling the driver's `GIT rev-parse --verify` with another command.** It would clear today's red and
  leave the check to misread the next git option.
- **Adding `draw` to `CLAIM_MODES`.** It is an act and no caller passes it as a mode, so the declaration
  would hold a member nothing uses, and the arms after the nested `case` would stay ungraded.
- **Seeding the bounds kits so check 2 stays silent.** It announces its source whichever one it reads.

## 5. Production-readiness checklist

- security — the pins stop a repo-local replace ref from changing which commit the feed records. No new
  input and no wider write.
- perf / scale — N/A — two text scans change shape and no process is added.
- error / empty / loading states — a reworded table header and a claim table that is not found each keep
  their existing named refusal.
- observability — check 52's report line prints the arms it graded, so the wider reading is visible.
- risks — the feed's block has seven carriers, one of them the lander. The change is one option per line and
  the parity leg compares the copies. A session building mail fixes in the driver may touch near lines;
  they are reconciled at landing.
- testing — the arms of §7 and the probes of §6. The gate shards, the cross-component suite and driver
  shards 1, 2 and 8 run on the daily held job or on the owner's typed opt-in.
- migration — N/A — no stored shape changes.
- user docs — the verb carrier is the page for `--claims` and `--restart-prompt`, and both renders move
  with their templates. No page under `help/` names the forms that change.

## 6. Acceptance criteria

Below, the fixture is the scratch tree TOOL-dRedeemedHarness-1's AC6 builds from the cross-component
suite's setup, holding this unit's files. The kit gate's script answers exit 77 to an agent with no opt-in
typed by the owner, in the fixture too, so no pass can start it. In AC1, AC2, AC5, AC6, AC7 and AC8 each
check's own lines are therefore cut from the changed script and run over the fixture's kit copy, with every
staged break, and AC8's whole run is owed. No suite is started.

- **AC1** — When `check-unattended.sh --only core` runs in the fixture, no line holds `names an item the
  driver does not carry`. When a row for `invented-item` is added to the item table of both protocol
  copies, that line returns and names it.
  Red when: the read takes rows from every table, and the five withheld classes are named.
  - `cost:` minutes on node d; one run serves AC1 and AC2.
- **AC2** — In the same run no line holds `check 26 FAILED`, with the driver suite's file copied beside the
  driver. When `[--frobnicate]` is added to a header line of the copied driver, check 26 names
  `--frobnicate`.
  Red when: `--any-status` or `--deadline` is on no line of the suite, or the scan drops parser flags with
  git's.
- **AC3** — When `unattended.sh --claims --frob` runs in the fixture it exits 2 and prints `claims — not
  read`, and `unattended.sh --claims --with-key` exits 0.
  Red when: the word is passed on unread and the first form exits 0.
- **AC4** — When each member of `VERBS_SLUG` and `VERBS_INLINE` is looked up with `grep -F`, the Skill
  template holds `unattended.sh <verb> ` and the verb carrier an entry line for it, and both declarations
  together hold every first flag of the driver's header lines but `--help`. The rendered carrier equals
  its template by `cmp`, and `tr -d '\r' < .claude/skills/unattended/SKILL.md | wc -c` equals the row in
  `tools/template-size-limits.txt`.
  Red when: `--quiesce` is left out of `VERBS_INLINE`, as it is today.
  - `figure:` the byte count is DERIVED at the observation.
- **AC5** — When `check-unattended.sh --only 28` runs in the fixture it exits 0. When one pin is taken out
  of the copied `lib-unattended.sh`, it reds and names that line. When every pinned read of the copied
  library and of `check-playbook.sh` is routed through `GIT`, it prints that the raw arm graded nothing.
  The block between the `gov_feed_sh` markers is identical by `cmp` in all seven carriers.
  Red when: a carrier keeps the old line, or the library's reads still count after the last step.
- **AC6** — When `check-unattended.sh --only 39` runs in the fixture it exits 0. When
  `print_restart_prompt` is taken off the copied allow-list, it names that function.
  Red when: the driver's call is outside the list, as it is today.
- **AC7** — When `check-unattended.sh --only 52` runs in the fixture it exits 0, and with
  `GOV_UNATTENDED_REPORT=1` its report counts more arms than the 9 it counts today. When an arm
  `scratch:same)` is added to the copied driver after the arm `lease:foreign-terminal)`, it names claim
  mode `scratch`.
  Red when: the nested `esac` ends the table, so the added arm is never read.
- **AC8** — When the whole `check-unattended.sh` runs in the fixture, before and after its first
  preflight, it exits 0 and its output through `remove_announcements`, lifted out of the
  cross-component suite, is empty. The same function lifted out of the gate suite leaves nothing either,
  and keeps a line opening `UNATTENDED check 2 FAILED`.
  Red when: the filter lacks check 2's shape, and the announcement is what is left.
  - `cost:` two runs of the leg over a small tree, minutes each on node d.
- **AC9** — When the verb-population block is lifted out of the gate suite and run with
  `HERE` set to the kit, it prints no `FAIL`. With `--quiesce` taken out of the copied driver's
  `VERBS_INLINE`, it names `--quiesce(refusal)`.
  Red when: the population is the `case` arms less a typed list, and it names flags as verbs.
- **AC10** — When `unattended.sh --path-tokens --files-touched --any-status HEAD <spec>` runs over a
  tracked CLOSED spec, it prints the spec's declared paths, and without `--any-status` it prints nothing.
  When `unattended.sh --mail post` is given `--deadline soon`, it exits 2 and prints `--deadline takes a
  UTC stamp`.
  Red when: either flag is no longer parsed, and the call prints its form line instead.

Each ask this unit closes, eight gate shards and the cross-component suite, closes when its suite is green
on the daily held job at the default branch's tip. This unit owes the run of those nine suites and of
driver shards 1, 2 and 8.

## 7. Gates

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `unattended skill wiring` · `unattended skill size` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `install-prefix (shipped surface)` · `check-wiring self-test` · `routed-commits selftest` · `runtime bindings fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test` · `policy fixtures` · `record door fixtures` · `govkit selftest`

The legs that guard `skills/session-kickoff/manifest-check.sh`, the feed block's seventh carrier, are owed at
the close beside these.

New arm: `tools/unattended/check-unattended.test.sh` · covers AC7 · a `scratch:same)` arm added after the nested `case` of the fixture's driver · shard 7's assertion floor, by two
New arm: `tools/unattended/check-unattended.test.sh` · covers AC5 · the empty raw population, moved: it also routes the library's pinned reads through the wrapper · none
New arm: `tools/unattended/check-unattended.test.sh` · covers AC9 · the verb population, moved to the header lines; red at the base on `--quiesce` and `--unlease` · shard 1's assertion floor, by the denied-flag assertions that go
New arm: `tools/unattended/unattended.test.sh` · covers AC10 · a CLOSED copy of the `--path-tokens` arm's spec, read with and without `--any-status` · shard 1's assertion floor, by two
New arm: `tools/unattended/unattended.test.sh` · covers AC10 · `--mail post` with a malformed and with a well-formed `--deadline`, the second read back from the message · shard 8's assertion floor, by two
New arm: `tools/unattended/unattended.test.sh` · covers AC3 · `--claims` with a word it does not take · shard 8's assertion floor, by one
New arm: `tools/unattended/unattended.test.sh` · covers AC4 · parity rows for `--quiesce tRun` and `--unlease tRun` · the parity table's own count, which is derived

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · §7 names the leg `govkit selftest`, whose guard covers
  `tools/push-main.sh`, per
  `2026-12-24-prompt-TOOL-dRedeemedHarness-2-leg-line-revision`.
- rev-3 · 2026-12-25 · §2 S7 · §4 The driver and the library, The Skill's size row, Files touched (estimate)
  · §5 risks · §6 · §7 · folds
  `2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-7`,
  `2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-8`,
  `2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-9` and
  `2026-12-25-build-TOOL-dRedeemedHarness-2-deviation-10`: the feed block has a seventh carrier, whose watch
  line owes a re-stamp, the Skill's render is the size measured at the pass, and the kit gate's checks are
  observed on their own lines. No status, criterion label or criterion number moves.

## 10. Reuse audit

Every seam is in place already: `read_argv_flags`, the refusal check 16 prints for an empty item table,
`PHASE_RECORDED_FNS`, check 52's own `awk` pass, the parity table of the resolver leg and the raise terms
of the size limits file. No existing seam fits a new helper, and none is written: the evidence is that each
finding of §4 is settled by an edit to the line that made it.

Recall terms used: `check 26 verb carrier flag arm check 28 replace-ref pin GIT wrapper check 39 allow-list
check 52 claim mode CLAIM_MODES DoD table gov_feed_sh`

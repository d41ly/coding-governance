**Serves:** diff-review TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

# aLeanOrder — Tier-2 diff review of TOOL-aLeanOrder-1, round 3

*2026-12-27. Subject: the fix pass of closing review round 2. The code is `read_run_start`, `check_utc_stamp` and the `owner-question` verb in `tools/roles/handoff.py`, the Scope line of `CLOSING_TEXT` there, arms 41 and 79 in `tools/roles/adopt-roles.test.sh`, and one passage each in `tools/roles/README.md` and `help/roles.md`. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 2 spec documents. By design: the caller's byDesign. Checklist: 43 items, acquired by the harness from the diff, each assigned to exactly one of 3 lenses: correctness 15, seams 14, verification 14.*

**Range reviewed: `a54ce73d6448fd7671796237a8c9517f1707be48...785b7bdf7f46d6d3098f9f39f550be3b4070f572`**

**Round: 3.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER. One raw finding is HIGH, and it shares its item with a MEDIUM one.

Fix H1 first: the verb's new answer is the intended one, but the owner fixture of the runtime kit still expects the old one, so its gate leg should go red on this commit.

On the three questions the review was asked:

- **Does each fix cure its finding and its class?** Not in two places. The cure for round 2's H1 reaches only a caller that passes `--build`, and two role texts do not (M1). The cure for its M4 runs the printed command but accepts a wrong one (M3). The verb's own help was not brought along (L1). No confirmed finding names the other cures.
- **Can the derived run start report a present owner as away?** No confirmed finding shows a case where it does. The owner in H1's fixture reads as away because the planted turn is older than the planted lease, which is the intended answer. `read_run_start` says in its docstring that it does not check whether a run whose record still reads live is running.
- **Can a new case pass over a broken program or text?** Yes, in two places: `leased` and `idle` pass with the `--session` argument dropped (M2), and `asks` passes over a wrong kind or build (M3).

This was a light run of three lenses. The security and intent lenses did not run, so this is not a full review. The verdict rests on source reading and the skeptics' small probes. The synthesis ran no gate and no suite. This is round 3 of at most 3, and the round line below reads NON-CONVERGENT.

## Review shape

Intensity light, raw 7, confirmed 7, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 5 items, 0 BLOCKER, 1 HIGH, 3 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 7 findings, 0 BLOCKER, 1 HIGH, 4 MEDIUM, 2 LOW.
Every finding keeps its binding grade.

Run integrity: lenses 3/3 returned, 0 DIED.
Skeptic batches 4/4 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates.
Fixes on confirmed findings: 6 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY (it cures the cited instance and leaves its class standing), 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 3, from high to medium).
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.
The security and intent classes were swept only through the checklist shares of the three lenses that ran.

Twins: none, since no finding was refuted.

## Items

Each address is pinned to the file's blob at the reviewed sha. The spec is `memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md`.

### H1 — The runtime kit's owner fixture still expects the answer the verb used to give

**HIGH** · findings 1 (high), 3 (medium) · `tools/roles/handoff.py@769ba738:4658`

**What is wrong.** With `--build` and no `--since`, `owner-question` now takes the run's start from that build's `RUN.md`. `run_ask` (`tools/runtime/owner_items.py@4d0f973d:520`) calls it exactly that way, and its fixture was not updated.

- Every fixture world holds a live run of the asking session, whose lease is 2026-12-15 (`tools/runtime/owner_fixture.py@7e44dced:115`).
- The owner's turn is stamped 2026-01-01, eleven months before that lease (`tools/runtime/owner_fixture.py@7e44dced:250`).

So the owner the fixture means as attending now reads as away.

**Consequence.** Three checks should fail, and with them the leg `runtime owner fixtures`, whose guard holds `{prefix}/roles/`:

- `run_case_question` (`tools/runtime/owner_fixture.py@7e44dced:471`) under `best-effort-recorded`: "attended raises one" gets no item.
- The same case: "no transcript raises one, the owner read as attending" gets no item.
- `run_case_question_no_policy` (`tools/runtime/owner_fixture.py@7e44dced:502`): the owner is away and no policy kit answers, so the verb exits 2 where the check wants an item.

The `park-*` and `stop-run` cases still pass, but for an owner read as away, so their "attended" label no longer tests attendance. The spec's Files touched and Gates and the fix brief do not name this fixture.

Finding 1's skeptic reproduced the first two answers with the fixture's own files. The third was read from source, and nobody ran the leg. The verb's new answer is the intended one. Finding 3 is MEDIUM because the harm is a stale fixture that fails loudly, and no wrong result ships.

**Fix (both judged SOUND).** Update `tools/runtime/owner_fixture.py` in this unit.

- Put the attended turn after the planted lease, or move the lease before 2026-01-01T00:05:00Z.
- Give the unread-transcript and no-policy cases a build with no live run of this session: a HELD phase, which `write_run_facts` can already plant, or another session.
- Add the case inside a run: `ask` over a live run whose launching turn is older than the lease raises nothing.
- Add the fixture to the spec's files touched and its leg to the spec's gates.

Finding 1's skeptic tried the moved lease and the HELD phase, and both give the wanted answers.

**Left-shift gate.** The leg `runtime owner fixtures` exists and catches this. The main loop runs its `question-*` cases, first seeing them red at the reviewed sha.

### M1 — Two role texts still ask the question without the build

**MEDIUM** · finding 4 (medium) · `tools/roles/handoff.py@769ba738:4658`

**What is wrong.** The run's start is derived only where `--build` is passed. The builder's role text (`tools/roles/agents/gov-builder.agent.md@0c1ba5ed:38`) and the spec writer's (`tools/roles/agents/gov-spec-writer.agent.md@af51ca45:55`) say `handoff.py owner-question --kind fork`. Their rendered files repeat it (`.claude/agents/gov-builder.md@14a25dd7:111`, `.claude/agents/gov-spec-writer.md@7009e02f:338`).

The diff did not touch these lines. The gap is still this fix's, because round 2's H1 named both texts, the fix brief says they get the right answer from the door, and the spec says every other caller does.

**Consequence.** A builder that meets a fork, or a spec writer whose order is not over an unfilled scaffold, counts the prompt that launched the run as the owner attending. It holds a fork the run would resolve. That is round 2's H1 on these two paths, and it costs a lap.

Both probes confirm that the bare form applies no window. The finder saw it answer `owner` and the form with `--build` answer `resolve`. The skeptic, at a later moment, saw both answer `owner`.

**Fix (judged SOUND).** Add `--build <slug>` to the command in both role sources and render the agent files again.

**Left-shift gate.** A check in the leg `roles adopter self-test` that every `owner-question` command in `tools/roles/agents/*.agent.md` carries `--build`. It is red on today's text. The planner's `owner-question` is an outcome word and not a command, so the check must not count it.

### M2 — No case asks the door about a session other than its own

**MEDIUM** · finding 6 (medium) · `tools/roles/adopt-roles.test.sh@05a23233:2814`

**What is wrong.** The spec's rule is that the asking session is `--session`, else this process's own. AC12's command is `owner-question --kind fork --build <slug> --session <sid>`. In arm 41, `ask_run` never passes `--session`, and the asking session always comes from `CLAUDE_CODE_SESSION_ID`. The one `owner-question` row that has `--session`, at line 2771, has no `--build`, so it never reaches the helper's rule.

**Consequence.** Only the second half of the rule is checked. If `a.session` were dropped from the call at `tools/roles/handoff.py@769ba738:4658`, `leased` and `idle` would stay green, as read from source. Then a caller that names the run's session from another process would get no window, which is round 2's H1 again. A question about another session would be given this process's window. The shipped code is correct today, so this is a gap in coverage only.

**Fix (judged SOUND).** Add two rows.

- In `leased`, with only the launching turn planted: `ask_run("--session", sid)` with `CLAUDE_CODE_SESSION_ID` empty or another id, expecting `gone`. `ask_run` must forward that environment value to `door`.
- In `idle`: a record that names the process's own session, asked with `--session` naming another session that has a planted transcript, expecting no window.

**Left-shift gate.** Those two rows, in the leg `roles adopter self-test`, seen red with `a.session` dropped from the `read_run_start` call.

### M3 — Arm 79's `asks` case passes over a command with the wrong kind or build

**MEDIUM** · finding 7 (medium) · `tools/roles/adopt-roles.test.sh@05a23233:6783`

**What is wrong.** The case runs the command the Open questions line prints and requires only exit 0 and a line shaped `<answer> · <source>`. Every declared kind and any build string give that. The finder ran `ratification`, `fork` and `owner-write` with a build that does not exist, and the skeptic repeated it: each exits 0 with a matching line. Only an undeclared kind exits 2. AC9 and the arm's comment (line 6614) both list a wrong kind as a red condition.

**Consequence.** Two breaks of the text would ship green.

- With `--kind ratification` or `--kind owner-write` the door always answers `owner`, so the writer leaves every fork open.
- With the unit id in place of the slug, the helper finds no `RUN.md`, and the launching prompt again counts as the owner attending.

The shipped text is correct today (`tools/roles/handoff.py@769ba738:607`), so this is a gap in coverage only.

**Fix (judged SOUND).** Also compare the arguments with what the order owes: `asked and asked[2].split() == ["owner-question", "--kind", "fork", "--build", "tFix"]`. Keep the run, for the exit code and the shape of the line.

**Left-shift gate.** That comparison, in the leg `roles adopter self-test`, seen red with `--kind ratification` and with `%(slug)s` replaced by `%(unit)s` in the Open questions line.

### L1 — The verb's own help still describes the old behaviour

**LOW** · findings 2 (low), 5 (low) · `tools/roles/handoff.py@769ba738:4432`

**What is wrong.** The help for `--build` says only that it names the build whose attendance override is read. The help for `--since` names no default. Since this diff, `--build` also gives the default start, from that build's `RUN.md`. The help for `--session` is stale in the same way: it says whose turns are read, and not that this session must hold the run.

**Consequence.** A reader of `owner-question --help` does not learn that `--build` alone can turn `owner` into `resolve`. This is text only, and `tools/roles/README.md` and `help/roles.md` do state the rule.

**Fix.** Finding 2's fix was judged INSTANCE-ONLY, so the skeptic's class-level fix stands here. Extend all three strings:

- `--build`: "... and whose live run, where the session asked about holds it, gives the default --since"
- `--session`: "the session whose turns are read and whose run --build may name, default this one"
- `--since`: "... default the lease-utc of the --build run that session holds, else none"

Finding 2's own proposal cures the two cited strings alone, and its "this session" is wrong for a call that passes `--session`. Finding 5's fix was judged SOUND for the same two strings, but it uses the same words and leaves `--session` as it is, so the text above covers it.

**Left-shift gate.** No leg can tell that a help string is incomplete. The checklist class `amendment-leaves-its-other-half-standing` holds it, with one question for the reviewer: when a flag gains an effect, does the help of every flag that takes part say so?

review-shape kind=diff-review round=3 intensity=light at=synth raw=7 confirmed=7 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=4 low=2 agents=8 out-tokens=72609 trigger=owed shape=- efforts=- role-sha=-
review-round round=3 limit=3 prior=2,1 count=1 state=NON-CONVERGENT

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/roles/handoff.py@769ba738:4658 | high | high | confirmed | Reproduced with the fixture's own World class and files at 785b7bdf, without running the gate leg. RUN_STATE is phase RUNNING, session SID, lease 2026-12-15, and the owner's turn is stamped 2026-01-01T00:05Z. `owner-question --kind fork --build fxOwn` under best-effort-recorded answered `resolve · away: attendance=unattended, no owner turn since 2026-12-15T00:00:00Z` for 'please hold that'. With no transcript it answered `resolve · away: unread since ...`. run_ask (tools/runtime/owner_items.py@4d0f973d:520-527) passes --build and no --since, so it prints 'not raised'. The checks 'attended raises one' and 'no transcript raises one' therefore fail. By reading derive_attended and resolve_owner_question: with no policy kit and a start given, the owner is away, the policy value is None, and the verb raises RolesError with exit 2. So the question-no-policy check fails too. At the base the start was None and those three cases attended. The diff does not touch owner_fixture.py, and the leg's guard includes {prefix}/roles/. The park-* and stop-run cases still raise an item, but now for an owner read as away, so their 'attended' label no longer tests attendance. The product behaviour itself is intended; the defect is the stale fixture of a direct caller. Fix: I ran `ask` through the fixture with the lease moved to 2025-12-15, and the attended turn raised an item while the wake turn did not. With phase HELD, the missing-transcript case raised an item again. Both parts of the proposed fix work, and no other fixture was found that calls the verb with a build and expects the old answer. | sound | - | gate:runtime owner fixtures |
| 2 | correctness | tools/roles/handoff.py@769ba738:4432 | low | low | confirmed | Read at tools/roles/handoff.py@769ba738:4432-4434. `--build` help says only 'the build whose attendance override is read; the policy value without it', and `--since` help names no default. Both strings are unchanged from the base, but this diff made them incomplete: line 4658 now uses `a.since or read_run_start(root, a.build, a.session)`. My probe showed --build alone giving `resolve` over a live run. Help text only, no effect on behaviour. On the fix: it covers the two cited strings but says the run is held by 'this session'. read_run_start compares the record with the `--session` value when one is given, so that wording is wrong for such a call. The `--session` help, 'whose turns are read', is stale in the same way and is left standing. | instance | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 3 | seams | tools/roles/handoff.py@769ba738:4658 | high | medium | confirmed | Judged from source; the fixture is a suite, so it was not run. run_ask (tools/runtime/owner_items.py@4d0f973d:520) calls the door with --build and no --since. The fixture's RUN_STATE has phase RUNNING, lease-utc 2026-12-15T00:00:00Z and session SID, and World sets CLAUDE_CODE_SESSION_ID=SID, so read_run_start now returns that lease. write_turns stamps the owner turn 2026-01-01T00:05:00Z, before the lease. derive_attended only counts an owner turn later than since, so the 'attended' ask reads away. Under best-effort-recorded that is resolve, no item is posted, m is None and the check fails. With write_turns(None) and since set, derive_attended returns 'away: unread since', so the 'no transcript raises one' check fails too. With no policy kit, the unread posture no longer returns early, the wake turn reads away, and resolve_owner_question raises for the absent kit, so the ask exits 2 where the check wants 0. At the base, since was None and all three cases attended. The diff does not touch owner_fixture.py, and the leg 'runtime owner fixtures' runs it with roles/ in its guard, so it goes red. Graded medium: the product answer is the intended one, and the harm is a stale fixture that fails loudly and blocks the bar, not a wrong result shipped. The fix covers all three failing cases. A search of tools/ found no other fixture that calls owner_items.py ask, and write_run_facts can already plant a HELD phase. | sound | - | gate:runtime owner fixtures |
| 4 | seams | tools/roles/handoff.py@769ba738:4658 | medium | medium | confirmed | tools/roles/agents/gov-builder.agent.md@0c1ba5ed:38 and tools/roles/agents/gov-spec-writer.agent.md@af51ca45:55, and their rendered files at lines 111 and 338, say `handoff.py owner-question --kind fork` with no --build. read_run_start returns None when build is falsy, so no window applies there and derive_attended takes the newest turn alone, the launching prompt included. The role lines are unchanged from the base. I still judge it in scope as a defect of this fix: round 2's H1 named these two role texts among the places asking the bare question and chose the door-side fix so that they would ask with the window. The fix brief says the role texts get the right answer from one place, and the spec text this diff adds says every other caller does. Neither holds for these two. My probe with this run's session: without --build it printed `owner · unread: runlog.py passed its 10 s bound`, no window; with --build aLeanOrder it printed `owner · owner-turn queued at 2026-12-27T00:03:00Z`, the windowed form. Both answered owner in my run, so I saw the missing window but not the finder's differing answers. The effect is contained: a fork is held that the run would resolve, which costs a lap. The fix changes both sources and their renders, and its check covers every role source. The planner's `owner-question` is an outcome word, not a command, so it needs no flag. | sound | - | class:invariant-held-on-one-admission-path |
| 5 | seams | tools/roles/handoff.py@769ba738:4432 | low | low | confirmed | At tools/roles/handoff.py@769ba738:4432-4434 the --build and --since help strings are the same as at the base (4399, 4401). The verb at 4658 now calls read_run_start(root, a.build, a.session) when --since is absent, so --build alone can supply the run's start. Neither help string says so. The diff made the text incomplete. It is help text only, and the README passage does state the rule. The fix amends both strings that describe the changed behaviour. | sound | - | class:amendment-leaves-its-other-half-standing |
| 6 | verification | tools/roles/adopt-roles.test.sh@05a23233:2814 | medium | medium | confirmed | In arm 41, ask_run calls door(*fork, '--build', 'tFix', *more). Its only extra argument anywhere is --since, and door's env always sets CLAUDE_CODE_SESSION_ID=sid. The only owner-question row with --session is in the 'turns' case and has no --build, so read_run_start returns None there. Judged from source, not run: dropping a.session from the call at tools/roles/handoff.py@769ba738:4658 falls back to the same sid in every 'leased' and 'idle' row, so all of them stay green. AC12's own command names --session <sid>, so that half of the rule is unchecked. The shipped code is correct today, so the effect is contained to the test gap. The proposed rows cover both directions. With the argument dropped, the first gives a typed owner turn instead of 'gone', and the second gives a window where none is owed. The fix also names the env forwarding ask_run needs and the second planted transcript. | sound | criterion-asserts-what-its-own-command-cannot-show | class:observed-by-claim-no-arm-discharges |
| 7 | verification | tools/roles/adopt-roles.test.sh@05a23233:6783 | medium | medium | confirmed | Read and re-run. The `asks` case (tools/roles/adopt-roles.test.sh@05a23233:6781-6783) extracts whatever arguments the Open questions line prints, and requires only exit 0 and a line matching `[a-z-]+ · \S.*`. I ran the door in this repo with `--build TOOL-nonsense-1`. The kinds `ratification`, `fork` and `owner-write` each exit 0 and print `owner · unread: ...`, which matches. Only the undeclared kind `bogus` exits 2. So a declared but wrong kind, or a wrong build value, passes. No other case in arm 79 reads the kind or slug of that command: `placed` checks only that the script file exists, and arm 41 types its own arguments. AC9 lists 'a wrong `--kind` value' as a red condition, and the arm's comment lists 'a wrong kind', so the case covers less than it states. A wrong slug makes `read_run_start` return None, which silently loses the derived run start. The case is new in this diff and is not on the by-design list. The shipped text is correct today (tools/roles/handoff.py@769ba738:607 prints `--kind fork --build %(slug)s`), so this is a regression gap in a test and not a live wrong result: medium. The fix is sound: `asked[2]` is exactly `owner-question --kind fork --build tFix` in the fixture, so the comparison passes now and goes red on a wrong kind, a wrong or missing build, or an extra flag. The kept run still covers exit code and output shape, and the `asked and` guard handles a missing command. | sound | printed-command-fails-as-spelled | class:comment-claims-a-check-the-case-does-not-run |

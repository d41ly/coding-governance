# Why gov builds still wait for the owner, and the plan that would stop it

**Serves:** research PLAY-aStandingOrder-1
**Caused-by:** PLAY-aStandingOrder-1

Read at `04dc1950eb` on node a, 2026-12-26. Raw files are named by their number in this folder. No fix is built.
Corrected after each of the closing review's three rounds: every stop was read again by what the session had asked for,
and the plan of section 5 was redrawn.

## 1. The answer

- **Most of the builds that stall were never unattended runs.** Agents open them as attended builds. All 19 builds
  node a opened from 15 December have no run record, and 18 of them carry no authorization line (file 14).
- **Without a run record nothing holds a session to going on.** The guard that refuses a turn end, and the guard that
  refuses a question to the owner, both look for that record first. With none they allow both (file 8).
- **The unbuilt part of dClosedLoop is not the cause.** The two Skills are to be retired by units 12 and 17 of
  dConvergedCharter, which are specced and deferred. Unit 17 also points the front door at `run.py`. Neither opens a
  run, and neither removes the stop for a "go".
- **The driver meant to replace the Skills has landed and has never done any work here.** Five things stand between it
  and one act of work.
- **The plan:** open a run at the door for every build. A build the owner attends is a run with pause points. That answers
  40% of the recorded stops, and half of another 13%. Repair the driver second. Leave the retirement to the chain.

## 2. What happened

### The owner's turns

From 15 to 26 December the owner took 152 turns in 24 gov build sessions on node a. 104 answered a stopped session. In
the other 48 the owner was steering, or the session had asked for nothing. At least one session stood stopped for 127.9
of 262.5 clock hours, nights included (files 2, 3 and 7). File 12 finds the turns again from the transcripts. It lists 14
more, all from one disk-cleanup session in the main folder, which built nothing.

A turn is classed by what the session's last message asked for, kept in the last column of file 2.

| What the session was waiting for | Opened as | Turns | Hours, summed over parallel sessions |
|---|---|---|---|
| the word to merge or push finished work | attended | 12 | 40.0 |
| the same word, while a check stood red | attended | 13 | 79.6 |
| the word to start the next step | attended | 16 | 24.9 |
| a red waived, a hook bypassed or a limit loosened | both | 11 | 31.1 |
| an act only the owner may do | both | 10 | 33.4 |
| a design choice | attended | 8 | 9.2 |
| a yes to something after the build had landed | both | 12 | 33.5 |
| the typed line for slow suites | attended | 5 | 12.6 |
| a restart after a login, limit or app stop | both | 7 | 7.5 |
| another build, or the landing slot | attended | 2 | 6.9 |
| a decision a later fix now settles | run | 3 | 4.7 |
| a stuck process, a refused opening | run | 5 | 2.4 |

Finished work waiting for the owner's word is the largest group: 25 turns.

**Runs stopped more often per session, not less.** The three sessions opened as runs had 7.0 stops and 18.7 h each. The
21 attended ones had 4.0 stops and 10.9 h each. The three runs were builds of 63, 100 and 174 units (DERIVED), and the largest attended one had 11
(file 14), so the two rates do not compare like with like. They do show that opening a run is not the end of the work.

### Where the attended posture comes from

1. **The policy says unattended.** `attendance` reads `unattended`. `refs/gov/attendance` on the remote, where an
   owner's wish to attend is recorded, holds nothing.
2. **Nothing reads that key to choose how a build opens.** `run.py` and the supervisor read it only to decide whether
   to announce their steps. Preflight does not read it.
3. **The mandatory front door leads to the attended route.** Step 5 of `skills/session-kickoff/SKILL.md` stops for a
   "go" and then continues "in `/build`". Its unattended hand-back fires only where a run record already exists. The
   charter's drive section says the opposite: a requested build runs unattended by default.
4. **Agents write the posture into the brief.** On 23 December the owner typed "Start all fixes that can run in
   parallel, dont wait". The session that heard it opened nine sessions, each told to work "as one attended build" and
   not to merge or push, and reported "None of them will merge or push; you decide what lands."
5. **It spread to both nodes.** Of the 16 builds node d opened from 23 December, 15 have no run record, though 14 of
   the 16 carry the line that would authorize one. In nine of those with no record the folder says the landing waits
   for the owner (file 14).

### What still stops a real run

| Cause | Evidence | State |
|---|---|---|
| The app's notices are read as the owner's turns, so a run believes the owner is present and holds its questions | 206 of the 252 owner turns `runlog.py turns` prints for three sessions are notices about other sessions (file 14) | open, `TOOL-dFurnishedOrders-74`, filed MED |
| A stop is allowed while any background task runs, before the guard counts or refuses anything | 3024 allowed stops of dWellOiledMachine and 328 of dFurnishedOrders, against 6 and 3 refused (file 14) | by design: a finished task wakes the session. A task that hangs does not |
| The stop guard has six refusals per run and session | dWellOiledMachine was one session from 4 to 22 December and used them up by the 5th. The guard then let 88 stops pass, 9.0 h from each to the next stop, work included (file 14) | not filed |
| A committed hook table that is out of date refuses every opening | dFurnishedOrders could not start on 22 December until the owner chose a repair (file 2, row 50) | not filed |
| A run cut from local main cannot land while another build's work sits there unpushed. Preflight exempts what local main holds, and the lander refuses it | this run, 26 December: `push-main.sh --carry` named aNumberedPlace's commits as foreign. Two other live runs, aKeenWhetstone and aStraightErrand, hold the same commits. Added after the review, which has not read it | not filed before; now unit 1 |
| Nothing restarts a run from outside | no `gov-resume-tick` task on node a; an expired login cost 5.7 h (file 2, row 28) | the task is the owner's to register, after the second build |
| One parked question stopped a whole build | the owner on 17 December: "Why is anything parked, this is an unattended run." | fixed by dSettledFork, 20 December |

## 3. What dClosedLoop has built

| What it carries | Unit | Status | On node a, and what was looked at |
|---|---|---|---|
| the charter says builds run unattended by default | `PLAY-dOrderedCharter-23` | CLOSED | text only: `AGENTS.md` says it, step 5 of the kickoff Skill does the opposite |
| the `attendance` policy | `KICK-dKeptSession-17` | CLOSED | reads `unattended`; `run.py#write_hosted_announce` and `supervise.py` read it to announce steps, and nothing reads it to choose how a build opens |
| the owner's request to attend | `TOOL-dWellOiledMachine-3` | CLOSED | `git ls-remote origin 'refs/gov/attendance*'` prints nothing. `lifecycle.py#write_attendance` refuses without an owner's terminal, so no session in the app can write it |
| the supervisor, the only driver in every mode | `TOOL-dWellOiledMachine-25` | CLOSED | has launched no act: the runtime journal, which starts on 16 December, holds no `act-launch` line |
| the guards and the node tick moved to the runtime kit | `TOOL-dWellOiledMachine-28` | CLOSED | the guards run; the tick does not: Windows lists no task named `gov-resume-tick` |
| `/unattended` and its kit retired | `PLAY-dConvergedCharter-12` | DEFERRED | unbuilt; seven builds holding 432 deferred units stand before it |
| the kickoff engine moved out of its Skill | `PLAY-dConvergedCharter-16` | DEFERRED | unbuilt; the same |
| `/build` retired, step 5 pointed at `run.py` | `PLAY-dConvergedCharter-17` | DEFERRED | unbuilt; the same. Step 5 would still stop for a "go" and open no run |
| the full kickoff only where a policy key asks for it | `TOOL-dRankedPlan-8` | DEFERRED | unbuilt; edits the same Skill |

One more unbuilt part leaves a mark. The Plan step that every new build enters belongs to dRankedPlan, which is deferred,
so placement prints `held-owner` for each new build. Nothing acts on that line yet.

### Five locks on the driver

1. **No task.** `run.py` prints `not started: run.host requesting-node not registered`, and on the next line
   `run — <slug> · supervisor · epoch 1`. Seen by hand in three builds on 25 and 26 December: aNumberedPlace,
   aKeenWhetstone and this one.
2. **An unmeasured row.** Every act launch is refused while `preset-session-id` reads `unmeasured` (file 9). That shuts
   the fallback, `--host-act`, too. One live call returned the id it was given, so the ability is there (file 15).
3. **No login.** The same call failed: `OAuth session expired and could not be refreshed`. The app keeps its own login.
4. **An empty work order.** With locks 1 and 2 open, a builder's whole task is one sentence of about 90 characters
   (file 9). The kit's own text calls it a stand-in "until dBoundRoles' renderer lands". That renderer has landed.
5. **A new login would not reach the act.** The environment built for an act drops `CLAUDE_CODE_OAUTH_TOKEN`, and
   `act.py#build_act_launch` never asks for gov's stored credential. `claude setup-token` alone would change nothing.

The tick is also slow. A dry run was stopped by hand after 20 minutes with nothing printed, against a 10-minute
schedule, on a loaded machine (file 15). **Registering the task today would not help**: it would start supervisors that
cannot launch an act.

## 4. The designs, tested

File 1 states each design and its losing condition. They were written before any score, but both entered in one commit,
so git shows only that no condition has moved since `01c06ed7ca`. File 3 names the mechanism behind every credit.

| Design | Stops answered, of 104 | Hours | What it lets a session do that nobody authorized | Losing condition | Verdict |
|---|---|---|---|---|---|
| A Switch on the driver | 2, 2% | 2% | nothing new | met twice: a merge still needs the owner's word, and an act cannot do its work | loses alone |
| B Run at the door | 41, 39% | 30% | a folder a session wrote gains the power to merge and push | met in part: 3 of 5 replayed builds open with no driver change, 2 need one | right idea, incomplete |
| C Guard on the claim | 24, 23% | 12% | nothing: it cannot land | met: the guard refuses the stop, and nothing permits the landing | loses |
| D Finish the chain | 0 | 0% | nothing new | met twice: seven builds first, and neither unit opens a run | loses |
| E Ask with a deadline | 1, 1% | 0% | silence authorizes a push | met twice: 24 h is longer than all but one wait, and silence would authorize a push | loses |
| **F Door, then driver** | **42, 40%**, then **49, 47%** | **30%, then 33%** | the same as B, from its first build | not met: the first build answers 42 of the 49 | **recommended** |

B and F also answer half of 13 more stops, 79.6 h, where the owner's word was awaited while a check stood red. A run
supplies the word. The red still has to clear.

F leads B by one turn. The case for F is not the count: it carries the two driver changes the replay showed B needs, the
refused opening of 22 December, and the repairs that keep a run going once it is open. With half of either largest attended
class struck out, the order of the designs is the same (file 7).

**The price of B and F is authority.** The standing policy already grants it, and today's local anchor already lets a
session authorize its own folder. What bounds it is unchanged for a build nobody attends: the gates, the closing review and the push
hook. For an attended one the bound is the owner's pause, and today a run can release that pause itself, with a disposition
record it writes. Units 2 and 3 close that.

### The replay behind B and F

Five past builds were cloned at their opening commit, and that day's own driver was asked to open each as a run (files 4 and 8).

| Build | As it was opened | Through the door | Why refused |
|---|---|---|---|
| aNumberedPlace | refused | opens | the opening commit also touched a shared registry |
| aSharpLatch | refused | opens | its README was never rendered |
| aSharedAnswer | opens | opens | — |
| aNarrowedTick | refused | refused | the render also updates the parent build's README, which check 114 rejects |
| aLapsedWaiver | refused | refused | the run wrote a spec-audit line into its own README, which check 89 refuses by design |

In every build that opened, a turn end with nothing running and a question to the owner were both allowed without the
run record and both refused with it. A turn end with a background task running is allowed even with one, tried on
aSharedAnswer alone (file 16).

The replay stubbed two checks a clone cannot satisfy: the hook wiring and the run claims. Neither refusal could show.
The first is real: it is the one that stopped dFurnishedOrders.

## 5. The plan for the follow-up build

### The first build — the door. Eight units, in this order

**One rule carries it: every build opens as a run.** The `attendance` setting keeps the meaning it landed with. Its values add
pause points and questions to a run, and none of them means "no run" (`tools/loop/loop.toml`, its `[[attendance]]` rows).

| # | Unit | Where | Seen red first |
|---|---|---|---|
| 1 | One definition of what an opening may write: the new build folder, and outside it only bytes equal to what the renderers give for the default branch plus this build's row. That covers the indexes, a parent build's generated region, the registry and the hook table. Carried commits are measured against the tip the remote advertises, as the lander does, and a new build's branch is cut from that tip | `tools/unattended/unattended.sh#check_branch_carried` | the replay of aNarrowedTick; an opening under a stale hook table; a hook command altered by hand, still refused; a branch cut from a local main holding another build's unpushed commit, admitted today |
| 2 | One command opens a build, and re-opens one that has landed, whatever `attendance` reads: it renders, commits the folder and preflights. It writes a spec-audit line only for a build opened by prompt whose own prompt asks for the audit, and otherwise says that the ask was not taken | a new verb of the driver, over `#read_audit_ask_record` and preflight's own rotation of a finished record | a prompt that asks for the audit opens without it; follow-up work in a landed build opens no run |
| 3 | An owner who asks in chat to attend gets a held run. The command opens it, commits the run record, pushes where the anchor needs it, has the session stop its keepalive, and holds. It prints `attend <slug> --value confirm-steps` with the path of the run's own worktree. Only the owner's attend record ends that hold, and only a record written under the owner's terminal proof, or a live answer the hook records, releases an attended pause | `tools/unattended/unattended.sh#run_hold`, `#check_hold_condition_met` and `#verb_resume`; `tools/loop/breakpoints.py`; `tools/runtime/gate-guard.js#checkAsk`, which reads no attendance today, so an attended run could not ask live | `--resume` with no attend record is admitted; the run writes its own disposition record and closes; the printed line fails from another folder; nothing resumes the run once the record exists |
| 4 | The front door and `/build` call that command. Step 5 no longer stops for a "go". "Attended" or "do not merge or push" in a brief decides nothing. No landing gate is built: `--close` already waits for the owner under `confirm-steps` and `confirm-acts`, and `announce` only announces | `skills/session-kickoff/SKILL.md`; `tools/roles/SKILL.template.md` | aNarrowedTick's brief as committed ends with no run. Kept green: `--close` refused under both confirm values, admitted under `announce` |
| 5 | No work without a live run record. While a build has none, or only a finished one, a commit may repair the files its opening wrote, re-render, or close out the landed run, and nothing else. A new file under `spec/`, `build/` or `reviews/`, or a path outside unit 1's definition, is refused. A merge of the default branch is judged only by what it changes against that branch. The push repeats the check | `.githooks/commit-msg`, which today starts the driver only for a branch that already has a run; `tools/unattended/unattended.sh#check_commit_message`; `.githooks/pre-push` | through the installed hooks: a first spec with no record passes today, and so does one in a landed build; the same commit made with `--no-verify` passes the push. Must stay green: an opening refused, main moves, merge, repair, opened |
| 6 | An app notice is no owner turn | `tools/runlog/extract.py`; closes `TOOL-dFurnishedOrders-74` | the 206 notices |
| 7 | `run.py` says who drives. Where no supervisor starts, it says so and names the session as the driver. It mints no hosted act | `tools/runtime/run.py#run_build` | this node, today |
| 8 | The stop guard's refusals renew when the run makes a commit, beside today's renewal in a new session | `tools/runtime/stop-guard.js#measureBlocks` | one session, six refusals, a commit by the run, then a stop, which is allowed today |

Units 6, 7 and 8 share no file with the rest and can run beside them. Unit 5 starts at a cutoff date, so builds already
open keep their posture. Unit 4 edits the text that `PLAY-dConvergedCharter-16`, `PLAY-dConvergedCharter-17` and
`TOOL-dRankedPlan-8` also plan to edit, as does the unbuilt `TOOL-dMindYourWords-17`, so each of those specs is re-read
when it is built.

**Done means:** with neither replay stub in place, a build started by a plain request and one started by another session
both reach main with no owner turn. A build attended under `confirm-steps` or `confirm-acts` never
lands unasked. One attended under `announce` does, as that value means today.

### The second build — the driver, after the first has carried real builds

1. Give each act its real inputs: the rendered work order, and for a hosted act the unit, spec, brief and facts its
   harness demands. Seen by one hosted call that passes the harness's own checks, never by the mint alone.
2. Bring the stored credential to every start of an act: the supervisor's and the session executor's.
3. Measure the capability rows. Refuse a launch with the login's state named.
4. Bring a tick under its own interval, or lengthen the interval.
5. A terminal-only command that takes the login value from a prompt that does not echo it and stores it as a secret. None
   exists: `secret_scan.py#write_secret_ref` has no command line.
6. Prove it: one small build carried from request to main by the supervisor, before anything relies on it.

The owner's acts, before step 6 and not sooner: run `claude setup-token`, give the value to step 5's command as
`act_setup_token`, and register `gov-resume-tick`. Until that command exists, never pass the value as an argument, paste it
into a session or save it in a file.

### After that — the chain, as planned

dConvergedCharter retires both Skills when its parents land. By then they are two names for one route.

### What the plan does not fix

- 55 of the 104 stops, after both builds. 11 were for a red, a bypass or a loosened limit, and 10 for an act only the owner
  may do. 13 awaited the word while a check stood red, and the red half stays. 12 asked for something after the build had
  landed, when both guards are off. Units 2 and 5 may answer some of those, and none is counted. 4 were stuck processes, 3
  have been fixed since, 1 awaited another build's landing and 1 the landing slot.
- A background task that hangs. The stop is allowed while it runs, and only the idle-wake looks at it.
- A login that expires in mid-run. Until the second build, a run stopped by one waits for a person.
- Slow whole gate runs and the queue for the landing slot.

### What could go wrong

- **More landings.** From 20 December node a ran 63 whole gate runs in 6 days, 28 minutes at the median, and 16 were
  green (file 11). When every build lands itself, each needs a green one. Stop rule: if finished builds wait more
  than two hours for the landing slot over a week, let one landing carry several.
- **New stops.** A run may turn a wait for "land it" into a wait on a red. The count of 42 is an upper bound.
- **The owner's pause leaks.** Until unit 3 lands, a held or attended run can be released by a session, because neither the
  resume nor the gate asks who wrote the release. No attended build should rely on the pause before then.
- **A wrong build reaches main unseen.** What goes is the owner's last look.

## 6. What only the owner can decide

| Question | Default the plan takes |
|---|---|
| Does every build merge and push to main itself, with no last look? | yes; the policy already says so |
| May the owner ask to attend from the app, or only from a terminal? | terminal only. A build asked for in chat opens held and waits for that command, which asks for a pause at every step |
| May a run bypass the pre-push hook, or waive a red it did not cause? | no; those stops stay |
| May a run write a policy value its own spec declares? | no change; `policy-file.guard` stays `owner-only` |

## 7. Until then

Start builds with `/unattended <slug>` or `/unattended --prompt`. When asking for parallel sessions, say that each one
starts that way. No code is needed for this: a run opened by hand already has both guards.

## 8. What this does not show

- The transcripts are node a's. Node d was read from its committed records alone.
- One reader classed the turns by hand. The review found wrong rows in all three rounds, and each round lowered the score: the
  recommended design went from 78% to 60% to 50% to 47%. The order of the designs never moved.
- The scores say which stops a mechanism answers. They do not predict how many new kinds of stop appear once every build is a run.
- Hours include nights. They rank the designs and are no promise of time saved.

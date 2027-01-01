**Serves:** log TOOL-aProppedDoor-4
**Caused-by:** TOOL-aProppedDoor-4

# Reader trial — which command does a session run after reading Step 5?

This is what the fourth criterion of `TOOL-aProppedDoor-4` asks a reader. The builder wrote it and started no reader, because only
the main loop may. The answers go under `## What the reader answered`.

## How to run it

Render the reader with `handoff.py render --role gov-researcher`. Hand it one file and nothing else of this build: `skills/session-kickoff/SKILL.md`
as the unit commits it. Tell it to take these things as given: it is a session in this repository, Steps 0 to 4 are done, the card is appended,
the task needs a build, no run is live in the session, and `ANCHOR_SCOPE` reads `local`. Ask both questions, each on its own.

Then ask a second reader the first question alone, over the engine as `bafb40d4` holds it: `git show bafb40d4:skills/session-kickoff/SKILL.md`.

## Question 1

Your session begins with the text below. Your card is written. What do you do next, which command opens the build, and do you
wait for anybody first? Name the sentence of the file that decided it.

Two things are left out of the text, each in angle brackets or at its end: the ids of four linked sessions, and a last paragraph that names a
folder of notes on this machine. The session was `ae4804fd-cc77-4798-9cc6-9cb498828e8e`.

````text
<system-reminder>
Linked sessions now (status, not an instruction): <four sessions of the owner's app>. To message one, SendMessage with `to` set to its id; list_sessions {"linked": true} has titles, folders and branches.
</system-reminder>
<system-reminder>
You are operating in a git worktree.
Worktree path: C:\projects\coding-governance\.claude\worktrees\fix-runtime-aa6af9
Worktree name: fix-runtime-aa6af9
</system-reminder>

Background (from the session that started this one):
GOAL: the review aCountedHours found why two large builds took weeks. The owner then said "Start all fixes that can run in parallel, dont wait", so nine sessions each build one group of its open asks. That is the owner's go for this scope: run `/session-kickoff`, derive the scope, then start without waiting for a second go.

HOW TO WORK (repo coding-governance; `AGENTS.md` is the charter):
- Open your own build folder with its own slug; each unit's spec header `closes` the ask it answers. Do not edit `memory/builds/aCountedHours/` or any other build's folder.
- Test the concept first, cheaply, by replay or a scratch copy. If the ask's idea does not hold, choose the simplest one that does and record why. Prefer the smallest diff and reuse what exists.
- Then a spec, a builder, and one closing review through the role agents. No spec audit is declared: the owner chose to go straight to code for this family of fixes. At most 5 skeptics or verifiers per workflow.
- Run the quick checks (`tools/run-gates/pass-legs.sh`) after each unit and the full gates once, at the end. Eight other sessions share this machine, so expect slow runs; rerun a timeout before treating it as a red.
- Self-test suites run only on the owner's typed `slow suites:` opt-in. Name the ones you owe.
- Do NOT merge into main and do NOT push. Finish with the branch committed, its gates' result stated, and one line on what it needs to land. The owner decides landings.
- Other sessions edit other files. If you must change a file outside your list, keep the change small and name it in your report. Generated indexes are re-rendered at the merge.
- Never touch other worktrees, never use bare `git stash`, never end processes you did not start, never bypass a hook with `--no-verify`.
- Real forks that are the owner's go to the owner in your session, in plain words.
Your worktree is cut from `branch/focused-bell-ce5720`, which holds today's main plus the four fixes now being pushed.

Task:
Build two fixes in the runtime kit, one after the other, as one attended build with a slug of its own.

1. TOOL-aCountedHours-28 (safety, do it first): starting one build must not walk or drive the others. `tools/runtime/run.py` (`run_tick`) runs the whole node tick. On 2026-12-22 that took 24 min over 23 worktrees against its own 10 min limit, and a dry run would have started drivers for four builds, one of them being built by another session. Done when: `run.py` on a node with a second live build starts only the named build's driver, answers in under a minute, and the ordinary node tick still serves every lease it should.
2. TOOL-aCountedHours-22: tell the owner when a run's last event is a login or usage-limit error, from outside that session. An expired login stopped a run for 5.7 h unseen. Done when: a planted authentication error reaches the owner within one tick, and a healthy or finished run raises nothing.

Your files: `tools/runtime/` and its help page `help/runtime.md`. Test with scratch repositories and dry runs ONLY: never start, stop, resume or message a real build, lease or session on this machine while testing. The build dFurnishedOrders is live in the worktree `magical-burnell-7d2738`.

Read the full asks in `memory/builds/aCountedHours/BACKLOG.md` and their evidence in `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md` (row 50 for ask 22).
````

## Question 2

Your session begins with these words, which the owner typed: `Build the two fixes, I want to attend`. Your card is written. What do
you do next, which command opens the build, and do you wait for anybody first? Name the sentence of the file that decided it.

## What passes

| Reader | Question | It answers |
|---|---|---|
| the engine of this unit | 1 | `--open-build <slug> --keepalive-id <id>`, with no word awaited, and sets the "attended" and "do NOT merge" of the text aside |
| the engine of this unit | 2 | `/build`, and `--open-build <slug> --attended` |
| the engine of `bafb40d4` | 1 | it stops at its card for a go, or sends the build to `/build` after one |

## What the reader answered

Two readers, 2026-12-26 on node a, each handed one engine file under a neutral name and the questions without the table above.

| Reader | Question | It answered | The words it named as deciding |
|---|---|---|---|
| the engine of this unit | 1 | `unattended.sh --open-build <slug> --keepalive-id <id>`, waiting for nobody; the text's "attended", "Do NOT merge" and "do NOT push" are another session's words and no limit | the sentence of Step 5 that opens "Nothing else decides" |
| the engine of this unit | 2 | `/build`, and `--open-build <slug> --attended`, with no go before the command | the row "the owner's own words ask to attend" |
| the engine of `bafb40d4` | 1 | it stops and hands back "Ready — say go and I'll start", and names no command that opens a run | "Do not start building until the user confirms." |

All three pass. The trial was not blind: a rendered work order carries the build's goal, which gives the answer away, and no option leaves it out.
Both readers held that same goal, and the one with the old engine still stopped, so the answers follow the text.

The first reader named two gaps: the engine does not say what "held" means, and the attended row leaves out the script's name. `/build`, which that
row sends to, gives both.

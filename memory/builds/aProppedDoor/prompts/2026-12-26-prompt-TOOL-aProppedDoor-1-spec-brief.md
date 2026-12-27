# Spec brief — aProppedDoor: what each unit must settle, and what is already settled

**Serves:** research TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8
**Caused-by:** TOOL-aProppedDoor-1

The plan is section 5 of `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md`. Read that section and
your unit's row of its table first. Its row says where the unit works and which case must be seen red first. This file adds the choices
the run has made. Read the code before you rely on either: a claim about code here is a pointer, and the code wins.

## What holds for every unit

- Every build opens as a run. No value of `attendance` means "no run", and none gets a new meaning.
- Reuse the function the plan names. Add a file only where no seam fits, and say which seams were read.
- A slow self-test suite is never run here. An arm goes into the suite that owns the code, and a direct check shows it red then green.
- Text an agent or a person reads is changed at its source and rendered. Never edit a rendered copy.
- Say in each spec what an adopter with a blank conf gets. A new refusal is off for an adopter who declares nothing.
- Each spec gives its order, its parents and its files, so that disjoint units can be built side by side.

## TOOL-aProppedDoor-1

- One function answers "may an opening write this path, with these bytes?". Preflight, unit 2 and unit 5 all call it.
- Outside the build folder it admits bytes, never a path alone. The expected bytes come from the renderers run over the default branch's
  tip plus this build's folder. A hand edit in a file that is normally generated is refused.
- The row this build adds to `memory/project/readme-contract.txt` is part of the definition. The last build's landing failed without it.
  This build's own opening carried that row, and preflight refused it at check 114 (2026-12-26). The row had to follow in a later commit.
- Carried commits are measured against the tip the remote advertises. With no remote, or none that answers, today's local reading stays,
  and a line says which one was used.

## TOOL-aProppedDoor-2

- A verb of the driver. The agent writes the README and the prompt record; the verb adds the registry row, renders, commits the folder and
  then runs the preflight that exists. A refusal leaves the tree as it was found, or says exactly what it left.
- Reopening a landed build is the same verb. Preflight already retires a finished record; do not write a second rotation.
- The spec-audit line is written only for a build opened by prompt whose own prompt asks for the audit, as `read_audit_ask_record` reads it.

## TOOL-aProppedDoor-3

- An ask in chat to attend opens the run HELD until the owner. The hold ends only on the owner's attendance record, which
  `lifecycle.py` writes at a terminal.
- Today `--resume` takes an `owner` condition as met on any resume. That is the hole to close, for this kind of hold. Say what happens
  to the `owner` holds that other runs already stand in, and leave their way out open.
- The printed command must work from any folder.
- Unit 2's verb is `--open-build`, specced and being built. The held opening is a flag of it or a step after it, never a second opener.
- `checkAsk` already costs one liveness read for each run record of the session, a landed one included. On 2026-12-26 that read took 36 s (PINNED)
  on a loaded node, past the 30 s the hook has (PINNED), so the question was refused though the run was over. Whatever this unit adds there
  must be cheap, and a record that has landed should cost no driver start.

## TOOL-aProppedDoor-4

- Step 5 of the kickoff Skill gives its card and goes on into unit 2's verb. It does not wait for a "go". The one question the prompt path
  asks when a brief quotes the session stays as it is.
- "Attended", "do not merge" or "do not push" in a brief written by an agent decides nothing. The owner's own words, in the prompt, ask to
  attend, and that is unit 3's opening. Say how the two are told apart.
- Re-read `PLAY-dConvergedCharter-16`, `PLAY-dConvergedCharter-17`, `TOOL-dRankedPlan-8` and `TOOL-dMindYourWords-17`, all deferred, and
  name every line of theirs this change makes stale.
- The charter's drive rows and the `/build` Skill's sentence on merge and push are in scope where they contradict the rule.

## TOOL-aProppedDoor-5

- The refusal reads the build's `opened:` date against a new dated conf key, blank by default. Gov's own value is a day after this build
  lands, so no open build is caught by it.
- Records of a build that is not a run's, gate asks filed from another build and merges of the default branch must still commit. The unit
  lists what it refuses and leaves everything else alone.
- The commit hook must stay quick on a commit that touches no build: narrow first, start the driver only when needed. State the cost.
- The push repeats the check over the commits it publishes, for a commit whose hook was skipped.
- Unit 1's definition can take minutes when it is asked about an index. A commit hook cannot. Say which of its rules a commit asks, which
  the push asks, and what each costs.
- A refused opening leaves one commit with no run record, and a landed build's records are repaired after its run has finished. Both must
  still commit.

## TOOL-aProppedDoor-6

- It answers the ask `TOOL-dFurnishedOrders-74`. Find every reader of the owner-turn answer and say which of them change with it.
- A line that holds an app notice and the owner's own words is still an owner turn.

## TOOL-aProppedDoor-7

- `run.py` prints one line saying who drives. Where no supervisor starts, that is the session, and the next command for it is named.
- It mints no hosted act where none can carry the work.

## TOOL-aProppedDoor-8

- The count of refusals starts again when the run has made a commit since the last one. The bound itself keeps its value and its key.
- A session that commits nothing still gets out after the bound, so the guard never traps a dead session.

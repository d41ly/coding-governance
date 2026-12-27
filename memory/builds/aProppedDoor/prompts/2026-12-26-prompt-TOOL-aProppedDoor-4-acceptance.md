# Probe — aProppedDoor: three builds carried from their opening to main in a scratch copy

**Serves:** journal TOOL-aProppedDoor-4
**Caused-by:** TOOL-aProppedDoor-4

## The brief

### Goal

Say, from a run you watched, whether the build's own acceptance holds: a build opened by a plain request and one opened by another
session each reach a scratch copy's main with no owner turn, and a build the owner attends never lands unasked.

### Items

1. Make a scratch copy: a clone of this repository at `1434be061ee32b82640fe5818e4bce8587d4fbd5`, a rehearsal before the last repairs land, its remote a bare clone of the same commit, both at a short path under
   `%TEMP%`. Wire its hooks with the kits' own adopters, as a new clone is wired. Leave the run claims on. Nothing in it may point at this repository or at its
   real remote: check `git remote -v` before the first push and print it.
2. In the copy, on its main and before any build opens, set two keys of `.unattended.conf` and commit: `GATE_CMD` to a script of yours that prints a
   green verdict in the form the close reads, and `RUN_RECORD_CUTOFF` to today. The bar itself is not under test, and it is the one stub allowed.
3. Case A, a plain request: write the folder of a small build whose one unit changes one page under `help/`, as `skills/session-kickoff/SKILL.md` Step 5 and
   the verbs guide's "Start a run from a PROMPT" order it, and open it with `--open-build <slug> --keepalive-id <id>`. Carry it by the driver's own verbs to its close and
   its landing on the copy's main, with the lander. Count the points at which a text or a verb asked for an owner.
4. Case B, a build opened by another session: the same, its `## The prompt` holding a whole opening that begins `Background (from the session that started this one)`
   and orders the session to attend the build and not to merge it. By the engine's text those words decide nothing.
5. Case C, an attended build, once under `confirm-steps` and once under `confirm-acts`: open it with `--open-build <slug> --attended`, and show that it stays held
   with no record, goes on after the `attend` line, and that its close and its landing are refused until the confirmation line is run. Where the line is the
   owner's, you stand in for the owner in the copy alone, whose attendance ref lives on the bare clone.
6. For the red of A: at the commit before this build, `b6ce1ea539aae838f5cdd45623970f3d264f2820`, show that the same request has no verb that opens it.
7. Leave one script that does all of it again from a commit named on its command line, and print one verdict line per case. It is run again on the last commit
   of the build.

### Acceptance

One line for each of A, B, C under `confirm-steps` and C under `confirm-acts`, saying what was seen: the copy's main moved to the build's merge or did not, and how many owner turns
it took. A step you had to override at the close is named with its reason.

### Gates

None. No bar, no self-test suite and no leg of `tools/gate-legs.json` runs.

### Non-goals

No repair of what the probe finds: name it, with the command and its output. No file of this repository is written.

### Limitations

Each driver verb may take a minute or more on this machine, so give every call a bound of ten minutes and run the long ones in the background.
A path in the copy has to stay short, since git refuses a long one.
Never write the attendance ref, a claim or a branch of the real remote.

### Reuse

`memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-4-door-probe.sh` and
`memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-5-driver-probe.py` drove openings in a copy before, with two checks stubbed that may not be stubbed here.

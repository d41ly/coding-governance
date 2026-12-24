# Landed door: what specs 26, 27 and 28 state of the attendance read and the driver's question reader

**Serves:** research TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28
**Caused-by:** TOOL-dFurnishedOrders-16

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 26, 27 and 28 against the tree after unit 16 landed in it, and found the rows below.

## The brief

### Goal

Correct the specs of three units that build one after another on unit 16's code, `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-26.md`, `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-27.md` and `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-28.md`, against what that unit built, eight rows:

- `signature` (26 S1, S3; 28 S1): the specs give `derive_attended(root, session=None, since=None)` and a door taking `--kind`, `--session` and `--since`. The landed function takes `build` as well, and the landed door `--build`.
- `last-line` (26 S1, S2, AC3): the window needs the time of every event. The landed `derive_attended` reads the last line `runlog.py turns` prints, through its inner `run_posture_reader`, which returns that line alone. The verb prints whole seconds, so an owner turn in the same second as `since`, later by a fraction, prints as equal to it. It prints a stamp it formatted itself, so no event of it fails to parse.
- `unit-16-text` (26 Goal and section 3; 26, 27 and 28 on the unbuilt parent): spec 16 now says that an unattended run reads attended until its first keepalive fire and names unit 26 for the window. Unit 16 is CLOSED, so what these specs say of its false paragraph, its Rollout and its being unbuilt is stale.
- `helper` (27 S1, section 4, F1): the driver already asks the door through one function, `tools/unattended/unattended.sh#read_owner_question`, which takes the kind and the slug, passes `--build` and answers in `OQ_VALUE` and `OQ_SOURCE`. S1 says such a function becomes the helper, while the inventory mints `read_owner_door` with other arguments and another output.
- `callers` (27 Goal, S2, section 4, AC2): that function has four callers, not two: `verb_dispatch`'s FORKED case, the gated exit of `check_phase_gates`, `verb_park` and `render_park_clause`. The last two decide whether a run may record its pick, so without the window a pick is refused from a run's launch to its first keepalive.
- `notice` (27 S3): S3 prints a `no run window` line before the door's answer. `render_park_clause` prints a remedy on its stdout, so a line printed there by the function would enter the remedy.
- `one-except` (28 S1, S2, AC1): the landed function catches an unreadable posture and an unreadable turn in one `except`, both answering attended. Unit 28 changes the turn's answer alone, and unit 33 takes the posture's. S2's cause of a line outside the grammar is not tested by the landed code, and a source has its absolute paths replaced by `<path>`.
- `bound` (28 S3, F2): the landed readers of the posture and of the turns share one bound, `ATTENDANCE_BOUND`. S3 gives the turns read its own and does not say what becomes of the shared one, which unit 34 later takes up for the posture.

### Items

1. Check each row against the code at commit `7472e071f8` before you edit, with `git show 7472e071f8:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. For `last-line`, state how `derive_attended` reads the events after `since` from what the verb prints, and which side of the window an event of the same second falls on. The turn that launched the run must read as before it. Keep the unparsed count of 26 S2 only as far as a line of the verb can show it, and leave to unit 37 S10 the `untimed` line it adds.
3. For `helper` and `callers`, extend `read_owner_question` and mint no second function. Unit 37's S20 and S22 name `read_owner_door`: leave that spec alone and name the stale word in your return. State where the run's session and `lease-utc` are read from, for each of the four callers.
4. For `notice`, state the stream and the caller, so that no remedy and no answer line carries it.
5. For `one-except`, state which half of the function answers what, so that units 33 and 34 find the posture half unchanged. The kit absent, the read refused, the bound passed and the missing transcript each keep a cause of their own.
6. For `bound`, the main loop timed the landed verb on a transcript of a long run, over fifty megabytes, and it answered in under two seconds, so the figure of S3 stands.
7. Read every other claim of the three specs against that commit and correct what it contradicts. Cite by symbol, not by line.
8. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in that spec's section 8.
9. One rev bump and one revision-log line per spec. The status word stays as it is, and so do criterion labels and numbers. Add no new criterion; a criterion's text follows the row it observes.
10. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay.
11. Edit the three spec files only, commit nothing and render no index: the main loop does both.
12. Another agent may be folding records into spec 16 in this same tree, so read that spec's landed text at the commit of item 1.
13. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected in each spec it names or returned under `refused`, no section of the three specs still states what a corrected row replaced, the three specs agree with each other on the function, the door and the driver's reader, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no spec but the three.

### Limitations

Items 11 and 12.

# Landed posture: what specs 33 and 34 still owe over the presence check their parents left

**Serves:** research TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34
**Caused-by:** TOOL-dFurnishedOrders-33

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 33 and 34 against the tree after units 16, 26, 27 and 28 landed in it, and found the rows below.

## The brief

### Goal

Correct the specs of the two units that decide a posture the run cannot read, `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-33.md` and `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-34.md`, against the code their parents landed, seven rows:

- `reader` (33 goal, S2, AC1, F3; 34 goal, S1, S2, section 4 "The posture read, after this unit", AC1, AC2, F3): both specs read the posture through `breakpoints.py list` and its `attendance —` line. The landed `tools/roles/roles_lib.py#derive_attended` calls no such verb. With a `build` it runs the runtime kit's `lifecycle.py attendance --build=<build>` through its inner `run_posture_reader`; with none, or no runtime kit, it calls `read_policy_setting`; and it takes the value's members from the loop kit by `load_loop_lib` and `loop_lib.read_attendance`. `tools/loop/breakpoints.py` is in the tree, so 33's claim that it is absent is false.
- `signature` (33 S1, AC1; 34 AC1): the landed function takes `session`, `build` and `since`, and unit 29 adds `transcripts` last before either unit builds.
- `row` (33 S1, S2, section 4 table, AC1, AC2): at the commit of item 1 an unreadable posture answers attended before any turn is read, with `since` or without. State the change over that code: where the turn half is entered, and what each source reads when the posture's value is unknown.
- `both-unread` (33 S1, section 4 table): the table's last row covers a posture and turns that are both unreadable, and no text says which cause the source names.
- `causes` (34 S1, S3, AC1): the landed runner already names a non-zero exit, a passed bound, a process that did not start and an empty answer beside a stderr line, and the function names an absent policy kit, a refused key read and a value with no loop row. Say which causes are held, which are left, and what the pass owes for a held one.
- `bound` (34 S2, F1, AC2): the posture read is bounded by `ATTENDANCE_BOUND`, which unit 28 left to it alone. The verb it runs reads the build's override from the remote, and three calls on this node each took under five seconds. State the bound and the fate of that constant.
- `versions` (33 and 34, section 4 Rollout): a pass moves no kit version line, since the lander mints them all at the landing.

### Items

1. Check each row against the code at commit `241db4ba74` before you edit, with `git show 241db4ba74:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. State each scope item as what is left to build over that commit. An item the landed code already holds keeps its label and says the pass owes its observation alone.
3. For `row`, keep 33 F1's pick, that inside a window the turns decide, and keep the answer without `since`.
4. For `bound`, decide by the build method's M3 rung order. A bound shorter than the verb takes on a slow remote reads a readable posture as unread, so weigh that against a hung dispatch, and write the pick as a fork record in 34's section 8.
5. Read every other claim of the two specs against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the `New arm:` lines and section 10. Cite by symbol, not by line. Each criterion's fixture stands on the read the landed code runs.
6. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in that spec's section 8.
7. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes.
8. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay.
9. Edit the two spec files only, commit nothing and render no index: the main loop does both.
10. Units TOOL-dFurnishedOrders-29 and TOOL-dFurnishedOrders-30 build in this same tree, so their uncommitted files are not the landed state: read the code at the commit of item 1, and their specs for what they add.
11. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected in each spec it names or returned under `refused`, every scope item of both specs says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no spec but the two.

### Limitations

Items 9 and 10.

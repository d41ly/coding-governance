# Landed parents: what spec 16 states of the owner-question door, the breakpoint list and the placement block

**Serves:** research TOOL-dFurnishedOrders-16
**Caused-by:** TOOL-dFurnishedOrders-15

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read spec 16 against the tree before opening the unit and found the rows below.

## The brief

### Goal

Correct `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-16.md` against what is landed in the code, nine rows:

- `spellers`: S3 names three tracked files that spell `--attended`. The runtime kit spells it too: `tools/runtime/owner_items.py#run_ask` passes it to the door, its `raise` and `ask` verbs take it, `tools/runtime/owner_fixture.py` drives it and `help/runtime.md` documents it. Retiring the door's flag as S3 stands makes that `ask` exit with a refusal.
- `answer-line`: S3 has the door print `<answer> · <source>`. `run_ask` compares the door's whole output with the bare word `resolve` and raises an owner item for anything else, so every resolved question would be raised.
- `park-readers`: S4 speaks of the FORKED case alone, but `tools/unattended/unattended.sh#read_owner_question` also answers `verb_park` and `render_park_clause`, which refuse a pick unless the answer is `resolve`. With attendance derived inside the door, a run whose newest turn is the owner's gets `owner` there as well. S4 does not say so.
- `list-build`: S1 reads the attendance members from `python tools/loop/breakpoints.py list`, which requires `--build`, and neither `derive_attended` nor the door has a build. That verb also takes the build's own attendance override into account, prints the line as `breakpoints: attendance · <value> · adds <members> …`, not as `attendance —`, and prints it only where the value adds a member. S1, AC1, AC6 and section 4 follow the old form.
- `reenters`: S10 is landed. `tools/loop/placement.py` holds the `reenters` key, `check_reenters_item` and a `--reenters` flag on `place`, and writes the line only where a caller passes an item, a block without it reading `none`.
- `late-door`: S8 places a record by `place --late <record>` alone, while the landed `place` parser requires `--request`. S8 does not say how the two forms share one verb.
- `release`: S5, S8, S9 and section 4 release a held fork or gate through `check_owner_disposition`. The landed function reads the build's exhausted-budget ending and nothing of an item.
- `key-name`: S8 calls `request_content_key`. The landed function is `tools/loop/request.py#derive_request_content_key`, which takes text and refuses a text empty once normalised.
- `cites`: S1, S2, S7, sections 4, 8 and 10 cite code by line, and the lines have moved. F6 and the Edges say every parent is unbuilt.

### Items

1. Check each row against the code at commit `f64c917c92` before you edit, with `git show f64c917c92:<path>`. Where the row is wrong, leave its text and return it under `refused` with the line that shows it.
2. For `spellers` and `answer-line`, state what happens to each reader of the door and to `owner_items.py`'s own `--attended`, so no landed caller breaks and no caller can say the owner attends or is away at the door. Name the files this adds to Files touched, and the legs of section 7 they trip.
3. For `park-readers`, state what `--park` admits while the owner attends, and why. A pick the owner did not make, recorded while the owner attends, must not read as the owner's.
4. For `list-build`, name the landed reader the members come from and what a build's override does to the answer. An unreadable posture still holds the item.
5. For `release`, name the landed route that ends each hold, or mark the part no landed route ends as what it is. Claim no mechanism the code does not have.
6. For `reenters`, `late-door` and `key-name`, S10 states what is reused and what this unit still adds, and mints nothing the code already holds.
7. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in section 8.
8. Read every other claim of S1 to S11 against that commit, and correct what it contradicts. Cite by symbol, not by line.
9. One rev bump and one revision-log line. The status word stays as it is, and so do criterion labels and numbers. Add no new criterion; a criterion's text follows the row it observes.
10. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay.
11. Edit the one spec file only, commit nothing and render no index: the main loop does both.
12. Another unit may be building in this same tree, so an uncommitted file is not the landed state.
13. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, no section of the spec still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for the spec.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no other spec.

### Limitations

Items 9 to 13.

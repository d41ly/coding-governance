**Serves:** journal TOOL-dWellOiledMachine-91
**Caused-by:** TOOL-dWellOiledMachine-81

# Brief: spec 91 aligned to unit 81 as built, before its pass

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

TOOL-dWellOiledMachine-81 is built and CLOSED at `b6713dd31`, from its rev-6. Spec 91 was written against 81's
rev-1, and four of its statements no longer hold at HEAD. The main loop found them before dispatching 91 and
resolved each by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority, so that 91's builder
does not hand the unit back.

1. **Key grammar.** S3, the §4 Inventory and AC6 mint the stall line key `limit-record`, and S3 names 81's key
   `payload-keys`. The runtime journal admits only keys matching `tools/runtime/journal.py#_KEY_RE`, which has no
   hyphen, and `write_journal_line` refuses any other key, so the recorder would lose every stall line. Unit 81
   built its key as `payload_keys`. The key is spelled `limit_record`, and 81's is cited as `payload_keys`.
2. **A frozen spec.** S4 bumps spec 81's rev and rewrites its AC1 and AC2, §4 Files touched lists spec 81, and
   AC7 greps spec 81. Spec 81 is CLOSED, and a CLOSED spec is frozen (principle.p19), so 91 may not edit it. Under
   91's freshness test, 81's AC1 and AC2 as written call `extractResetUtc` on the real clock and read the fixture
   as stale. 91 therefore owns the standing observation of those two criteria: the `stall-recorder.test.sh` cases
   observing 81 AC1 and AC2 pass S4's clock as the second argument. 91 states in its own §4 that 81's AC1 and AC2
   text is superseded by those cases. S4's rev bump and AC7 are dropped, and spec 81 leaves Files touched.
3. **The fixture plant.** `tools/runtime/supervise.py#run_stall_recorder` writes the planted API-error record
   that 81 S5 added. That record carries `sessionId` and no `timestamp`. S1's age test parses the record's
   `timestamp`, so the plant would read `stale`, and 81 AC5 (`python tools/runtime/supervise.py --fixture --plant
   limit`) and 65's hold would stop firing. The planted record gains a `timestamp` in the transcript's own form,
   the hook clock's present, so S1 accepts it. `tools/runtime/supervise.py` joins Files touched, for
   `run_stall_recorder` alone, and an acceptance criterion runs that fixture and sees it pass.
4. **Stale citations.** S2 cites `tools/unattended/run-lease.js:206` by line, and S4's Readers line says the
   fixture and `extractResetUtc` are unbuilt at HEAD. Line cites move to `path#symbol` or blob-pinned lines, and the
   Readers line names the built files.

### Items

1. S3, the §4 Inventory row and AC6 spell the new key `limit_record`, and S3 cites 81's built `payload_keys`. Say
   that both keys obey the journal's key grammar, citing `tools/runtime/journal.py#_KEY_RE`.
2. Drop S4's rev bump of spec 81 and AC7, and drop spec 81 from §4 Files touched. S4 keeps the fixture's dated
   API-error line and the test cases' clock. §4's Evidence says that 81's AC1 and AC2 text, frozen at CLOSED, is
   superseded for the standing observation by those test cases.
3. Add an item for `tools/runtime/supervise.py#run_stall_recorder`: its planted record gains a `timestamp` at the
   moment it is written, in the form the fixture's line carries. Add Files touched `tools/runtime/supervise.py:
   run_stall_recorder alone`, and an acceptance criterion: `python tools/runtime/supervise.py --fixture --plant
   limit` ends `supervise: PASS — 0 failed`, its stall line's `reset=` being the planted instant and its
   `limit_record=` reading `last`.
4. Move line cites to `path#symbol` or blob-pinned lines. Bring the Readers lines up to date with 81 as built at
   `b6713dd31`. Read each cited file at HEAD.
5. Bump to rev-5, dated 2026-12-16. Keep the status as it is, and record the revision in §9 with a citation of this
   brief.

### Acceptance

The following checks pass over spec 91:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-91.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "limit-record\|payload-keys" <that path>` prints only §9's revision line, if anything.
- `grep -n "spec-TOOL-dWellOiledMachine-81" <that path>` prints no Files touched row and no acceptance criterion.
- `grep -n "supervise.py" <that path>` prints the new item, its Files touched row and its criterion.

### Gates

The spec-token checker and hygiene check 12, over spec 91. No code is written, and no suite runs.

### Non-goals

- No code, and no change to the journal's key grammar.
- No edit to any other spec: spec 81 and spec 65 are CLOSED and frozen.
- S1's freshness test and S2's outputs stand as written, apart from the renamed key.
- §8 stays with no open questions; the forks above are resolved, and their resolution is recorded in §9.

### Limitations

Write only spec 91, at `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-91.md`.

### Reuse

Spec 81's rev-5 and rev-6 are the shape to follow: a fork the main loop resolved under M3, the affected items
rewritten in place, and the revision recorded in §9 citing its brief.

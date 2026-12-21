**Serves:** journal TOOL-dWellOiledMachine-32
**Caused-by:** TOOL-dWellOiledMachine-32

# Brief: dWellOiledMachine's build run amends specs 32, 51 and 53 after unit 32's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 32's builder handed its spec back unbuilt (run wf_1592fa1c-739). S7 and AC5 name the act record's fields
`Work-Order`, `Tokens-In` and `Tokens-Out`, which `tools/memory-tree/build_records.py#FIELD_KEY` refuses and
`#FIELD` cannot read, so no act record can be written through the door. Specs 51 and 53 consume the same
spellings. S10 and §4 Migration also miss two rules of `tools/runlog/record.py`: `RECORD_SCHEMA`'s forbidden
`uuid` pattern, which `#scan_forbidden` applies to every line, and the exact heading and Data-section lists
`#check_record_lines` and `#check_record_data` compare. Amend the three specs so unit 32 builds from its own text
and 51 and 53 consume what it writes.

### Items

1. Spec 32: rename the act record's fields inside `FIELD_KEY`'s grammar, the spelling the landed `Out-tokens`
   field of the shape-run kind follows, for example `Work-order`, `Tokens-in` and `Tokens-out`, in S7, §4
   Inventory, the record-kind row's `fields`, AC5 and every other place the spec names them. Decided by
   `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`: renaming keeps the landed parent's grammar and every typed reader of it unchanged, where
   widening `FIELD_KEY` would change a shared grammar no Scope line names.
2. Specs 51 and 53: rename every consumed spelling of those fields to the same names, and nothing else.
3. Spec 32, S10 and §4 Migration: name the narrowing of the forbidden `uuid` rule that lets the Acts session
   column pass under `trace.identity = session`, its file, and an acceptance criterion that observes both the
   admitted column and a UUID still refused elsewhere in the record.
4. Spec 32: put the `Acts` table and its capped-total fact under a section `RECORD_SCHEMA` already lists, named
   in S10 and Migration, so no landed run record turns red; or, if a new heading is unavoidable, name the
   schema change and the migration of every landed record as a mechanism with its own files and acceptance.
5. Each spec amended: bump the revision once, leave the status word as it stands, and add one revision-log line
   naming the sections moved and this brief by its file stem.
6. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number; pin every
   figure with (PINNED 2026-12-07) or DERIVED.
7. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` over each, and leave both printing no
   finding.

### Acceptance

Spec 32 reads one revision higher with field names `FIELD_KEY` admits, S10 and Migration naming the uuid
narrowing and the section the Acts table goes in, each with an acceptance criterion; specs 51 and 53 each read one
revision higher with the same field names; both commands under Gates print no finding over each.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, per spec. No merge bar or suite: the bar
runs once, at the close.

### Non-goals

No code. No spec but 32, 51 and 53. No change to their designs beyond the defects named here.

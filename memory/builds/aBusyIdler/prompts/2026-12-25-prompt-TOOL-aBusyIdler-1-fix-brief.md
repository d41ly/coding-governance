# Fix brief — aBusyIdler unit 1: one answer on how a unit with nothing left closes

**Serves:** research TOOL-aBusyIdler-1
**Caused-by:** TOOL-aBusyIdler-1

## The prompt

> Fix what the closing review confirms

## The brief

### Goal
Every text that says how a unit is committed and closed gives the answer of the new close rule, the rule names each step a gate
demands, and it carries the bound its own design set.

### Items
The source is memory/builds/aBusyIdler/reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md, items 1, 2 and 3. Its "Fix" paragraphs are the work.
1. Item 1: the verbs template says "Five cases stand beside it" and holds the case, and so does `help/deviation-close.md`. M6 of the
   method template excepts the unit with nothing left, and the M2 pointer says that the records commit is untrailed.
2. Item 2: the close bullet and `help/parallel-passes.md` say that where the closing commit holds a deviation record, the same commit
   moves the spec one rev and adds the revision-log line that names the record, by `build_records.py fold` or by the spec writer. They
   name the hand-off value the record carries. Read `tools/memory-tree/deviation_join.py#read_unfolded_records` first, and say what is true of it.
3. Item 3: the comparison bullet and the help page carry the bound. One comparison takes the whole remaining set. A later one reads
   only the units that were corrected or whose named paths moved since the last compared sha, and with none of either the earlier
   record stands.
4. Render both guides and the agent types again with the kits' own commands, and re-stamp `last-audit` of the kickoff manifest.

### Acceptance
- `grep -rn "Four cases stand" help memory/guides tools` finds nothing, and each of the three copies of the list holds the case.
- `memory/guides/BUILD-METHOD.md` stays at or under 31744 bytes (PINNED 2026-12-25), and each guide equals its template's render.
- On a scratch fixture, or by calling `read_unfolded_records` directly, a close with one `spec-to-code` record and no rev bump is
  named, and the same close with the fold is not.

### Gates
`build-method size` · `docs` · `unattended skill wiring` · `kit/dogfood doc parity` · `writing practice (records and units)`

### Non-goals
- Any code change, any new gate or arm, and a rewrite of the lists into one owner page.

### Limitations
- The spec's table of checks and its M6 sentence are corrected after this pass by the spec writer. Leave a deviation record for each.

### Reuse
The close bullet and the case list as they stand in `tools/unattended/VERBS.template.md`, section "While it runs".

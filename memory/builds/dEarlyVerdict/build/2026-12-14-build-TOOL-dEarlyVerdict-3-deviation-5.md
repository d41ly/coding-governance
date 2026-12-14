# TOOL-dEarlyVerdict-3 deviation 5 — the citation form drops the whitespace run before a match, line breaks included

**Serves:** deviation TOOL-dEarlyVerdict-3

- **Departs from:** `TOOL-dEarlyVerdict-3@rev-1` [§4 The normal form]
- **Hand-off:** spec-to-code
- **Before:** step 1 removes each CITATION_FORM match with the run of spaces and tabs before it
- **After:** step 1 removes each CITATION_FORM match with the whole whitespace run before it, line breaks included (\s*), then step 2 squeezes as written
- **Cause:** builder discovery
- **Reason:** under spaces and tabs alone the line break before a wrapped citation stays and squeezes to a space before the closing full stop, so the cite-only plant's text reads 'the table is 12 rows .' against '12 rows.' (PINNED, 2026-12-14), material, so AC3 (cite-only exits 0) cannot hold with §4 as written; taking line breaks too differs from the written form only where a dropped match is followed directly by a non-space character
- **Evidence:** tools/memory-tree/deviation_join.py#CITATION_FORM; a probe of the spaces-and-tabs reading over S3's first two lines printed '- **risks** — the table is 12 rows.' and '- **risks** — the table is 12 rows .' (PINNED, 2026-12-14), unequal
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-3
- **Made-by:** lease-dEarlyVerdict

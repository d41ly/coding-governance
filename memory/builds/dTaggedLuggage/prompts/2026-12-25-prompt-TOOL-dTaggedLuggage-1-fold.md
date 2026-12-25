# Brief: the unit's one deviation record, folded into spec rev-2 before the close

**Serves:** research TOOL-dTaggedLuggage-1
**Caused-by:** TOOL-dTaggedLuggage-1

## The prompt

> Done means: a build holding a written role-metrics file passes memory hygiene, a dated markdown record with no Serves line still fails it, the new test was seen failing on the old code, and the merge bar is green apart from reds main already has.

Those are the words of the session that started this one. The bar over 5538c29770 was red on the unfolded record.

## The brief

### Goal

FOLD: memory/builds/dTaggedLuggage/build/2026-12-25-build-TOOL-dTaggedLuggage-1-deviation-1.md departs from section 4 of
the spec at rev-1. `build_records.py fold` routed it to the spec writer, since its hand-off is `spec-to-code`. Fold it
into the CLOSED spec as rev-2.

### Items

1. In section 4, Files touched holds two more lines: the unit's own spec, for the rendered `gen:spec-records` region
   alone, and `memory/LIVE.md`, the index generator's live view. The record's `After` gives the wording's substance.
2. The status header moves to rev-2 and keeps its date 2026-12-25 and its word CLOSED. Section 9 gains one line that
   names the record by its file stem, 2026-12-25-build-TOOL-dTaggedLuggage-1-deviation-1.
3. No other text of the spec moves, and no criterion changes (TOOL-dTaggedLuggage-1).

### Acceptance

1. The spec's header reads rev-2 and CLOSED, section 9 names the stem, and `check-spec-tokens.py --run-checks` over the
   spec exits 0. The diff touches the header, Files touched and section 9 alone.

### Gates

roles catalogue · roles render wiring · roles render selftest · spec tokens · writing practice · memory hygiene · lexicon naming predicates · the full bar at the push boundary; the roles adopter self-test only on the owner's typed `slow suites:`, else named owed.

### Non-goals

Any edit to check 21, `extract_graded_rows`, `RECORD_UNDATED_ARTIFACTS`, the grandfather registry or the bindings parse. An undated name for the file. A markdown metrics file. The metrics' columns, classes and counts. The value ledger of dCalibratedLens. The files and branch of build dRedeemedHarness.

### Limitations

No held self-test suite runs without the owner's typed `slow suites:`; an arm is observed as a slice, the suite's prologue plus that one arm. A shipped kit edit is Tier-2. No merge and no push without the owner's explicit ask. No kit version is minted here: the lander mints it. Another live branch holds a metrics file whose first two lines were typed by hand in the form item 1 names, so the writer accepts that file as its own.

### Reuse

The seam is `write_agent_ledger` in `tools/roles/handoff.py`, which writes and re-derives the same two lines unprefixed, over the ids of `resolve_build_ledger`, which both writers call. The reader needs no change: `BIND_RE` in `tools/memory-tree/tree_lib.py` already admits a comment marker before `**Serves:**`, and `memory/HYGIENE.md` says the marker is there so a non-markdown record can carry the line. TOOL-dTotalRecall-51 fixed the cause line's form for such a record: it wears its Serves line's prefix. The arm extends arm 67 of `tools/roles/adopt-roles.test.sh`, which compares the file's exact bytes. Prior records: TOOL-dFurnishedOrders-10 (the file), TOOL-aRepatriatedFork-10 S3 (the undated exemption, structural and by the owner's ruling independent of a date), TOOL-dTotalRecall-36 S3 (the ledger's cause line). Recall terms: role-metrics write_role_metrics agent ledger Serves line BIND_RE comment prefix check 21 bindings undated artifact tsv.

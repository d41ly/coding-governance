---
name: record-address-trusted-over-its-file-name
description: a writer acts on the unit a record's address field names instead of the unit its file name names, so a record listed for one unit rewrites another unit's file
kind: class
universal: false
cause: logic
language: python
platform: any
from: 2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1#1
---

# The record's address trusted over its file name

## Symptom

A verb is handed records that a caller listed by file name, `<date>-build-<unit>-deviation-<n>`, for
one unit. The verb reads the unit from a field inside the record, its `Departs from` address, and
writes the file of whatever unit that field names. A record of one unit that departs from another
unit's revision rewrites the other unit's spec, a CLOSED one included, and the caller's commit,
which names only its own unit's spec, stages nothing while the other file is left modified.

## Why

Two fields each name a unit, and they agree in the common case, so the writer reads the one nearest
to hand. The record grammar admits an address naming another unit, another build's unit, a build
slug or a clause, so the disagreeing case is legal and does occur in the tree. Nothing compares the
two, and the caller that listed the records by file name assumes the writer acts on that same unit.

## Where it bit

dQuickFold's closing diff review, round 1, id 1: `write_spec_fold` in
`tools/memory-tree/build_records.py` took the unit only from `ADDRESS_REV` on the `Departs from`
address. A record named for `TOOL-dBoundRoles-54` departs from `TOOL-dBoundRoles-49`, and ten or more
such records exist. TOOL-dQuickFold-5 made the file-name unit the one the verb acts on and routed
every other address to the spec writer.

## The rule

**Act on the identity the caller selected by, and treat any other identity a record carries as a
reference to route, never as a target to write.** Where a record carries two names for its subject,
compare them before writing, and send a disagreement to the actor whose job it is to judge it.

## Gate

The `cross-unit` case of `python tools/memory-tree/build_records.py --fixture --plant fold`: a
record named `TOOL-tFold-1` departing from `TOOL-tFold-2@rev-4`, with a `TOOL-tFold-2` spec present,
must exit 1 with `the spec writer folds it` and change neither spec. Gated by
`tools/memory-tree/check-memory-hygiene.test.sh`, the `memory-hygiene self-test` leg's suite, which
runs that plant and hits its `PASS fold refusals` line.

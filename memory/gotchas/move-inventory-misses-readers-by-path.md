---
name: move-inventory-misses-readers-by-path
description: a move's consumer inventory lists the modules that import the moved names and misses everything that reaches them by path, a scan set, a fixture copy, a template copied into adopters or a glob over descriptors, so the move passes its own checks and strands those readers
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-10-18-review-PLAY-dClosedLoop-1-design-audit#H4, 2026-10-18-review-PLAY-dClosedLoop-1-design-audit#M9, 2026-10-18-review-PLAY-dClosedLoop-1-design-audit#M16
---

# A move's inventory misses the readers that reach it by path

## Symptom

A design moves a module, a set of names or a descriptor, and lists its consumers by searching for imports. Readers
that reach the moved thing by path never appear:
- a gate's hand-listed scan set;
- a fixture that copies the file;
- a template copied into every adopter;
- a glob such as `*/kit.toml`.

After the move, the gate scans the old file and prints clean, and the fixture stops supplying what its subject
imports. An adopter's gate breaks on update. A new descriptor joins a population it was never meant for.

## Where it bit

dClosedLoop's whole-design audit, 2026-10-18
(`memory/builds/dClosedLoop/reviews/2026-10-18-review-PLAY-dClosedLoop-1-design-audit.md`, H4, M9 and M16):
- the id grammar's move left the verdict-epoch gate, since retired, scanning `extract.py`;
- the `map_lib` move named no consumer;
- a `kit.toml` for gov's internal lib would join every kit glob.

## The fix

- Build the inventory by path as well as by import: a search for the file's name, scan sets, fixture copies, adopter
  templates, and every glob the new or moved file matches.
- Re-point or re-export in the move's own unit, and prove a scan set's change with a staged break in the moved file.
- Related: `retirement-inventory-misses-readers-by-value`.

## Gate

No machine gate holds this class. The documented check is the fix's inventory by path as well as by import,
and a staged break in the moved file that every changed scan set must catch.

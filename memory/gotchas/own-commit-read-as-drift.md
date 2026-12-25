---
name: own-commit-read-as-drift
description: a staleness measure counts every change since a record was written, the change the record itself ordered among them
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1#5
---

# A unit's own commit is read as drift

## Symptom

A record is measured against what moved since it was written. The work the record ordered is part of what moved, so
the record reads as stale because it was carried out. Whoever acts next on finished work is told to stop.

## The instance

The closing review of units 25 to 27, round 1, item H3: `render_spec_drift` in `tools/roles/handoff.py` listed each
unit's own build commit under the commits since its spec, and a file the spec ordered deleted as gone. The prompt writer
is told to refuse on that block.

## The fix

Tell the record's own commits apart from the others, and give the measure only to a reader that acts before the work
is done.

## Gating

The drift cases of the `roles render selftest` leg hold the instance. The class has no machine gate: whose change a
commit is takes the record's own identity.

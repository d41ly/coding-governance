---
name: project-fact-homed-in-a-kit-owned-file
description: the only place for a project's own setting is a file a kit installed, so following the page turns the receipt check red and the next update takes the setting away
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1#H6
---

# A project's own fact with no home but a kit's file

## Symptom

A page tells a project to add a row, and the program it names writes that row into a file the kit installed. The receipt grades that
file by its bytes, so the project's own bar turns red. An update of the kit replaces it, and the row is gone. In the repository the
kit comes from nothing shows, because there the file is the project's own.

The tell to hand a reviewer: **in an installed project, who owns the file this verb writes, and what does the next update do to it?**

## Where it bit

The closing review of build `dShippedRelease`, area C, round 1, H6. A release needs a verify adapter and the kits ship none.
`help/release.md` sent the project to `adapters.py new`, which appended the row to the runtime kit's installed `points.toml`. No
reader looked anywhere else. Imported CI jobs already had a home of the project's own, `.governance/ci-imports.toml`.

## The fix

- Give each kind of row a project adds a file of the project's own, and have every reader read both.
- Refuse a name that both files hold.
- Prove it in an installed target: add the row, run the receipt check, take an update, and read the row again.

## The check

No machine gate covers the class. This record is the checklist entry, and a reviewer asks the question above of a diff that
has a verb or a page write into an installed kit's file.

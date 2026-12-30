---
name: partial-listing-read-as-complete
description: a list that is cut at a page or still filling is read as whole, so a row that is missing is taken for a fact and the reader goes on to an older answer
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1#B1, 2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1#H3
---

# A partial listing read as the whole list

## Symptom

A reader asks a host for a list and concludes something from a row that is not in it. The list was one page of several, or its
subject was still being filled: a job that waits for another is no row yet. The missing row reads as "it did not run", and the
reader goes on to a fallback, such as the commit before, whose answer is a good one about something else.

The tell to hand a reviewer: **what does this reader conclude from a row that is absent, and what shows that the list had ended?**

## Where it bit

The closing review of build `dShippedRelease`, area C, round 1, twice in the reader of an imported CI verdict.

- B1. `tools/integrations/ci_import.py#read_job_conclusion` skipped a run whose jobs did not name the imported one, and never read
  whether the run had ended. A run in progress, one just queued and one that failed at its start each read as the parent commit's
  green, and the merge bar passed on it.
- H3. `tools/integrations/ci_import.py#read_job_runs` took the first hundred runs and dropped the host's own total.

## The fix

- Read the state of the thing listed before a missing row means anything. Not ended is an answer of its own.
- Read page after page until the rows are as many as the host's own total, and refuse where they are not, as
  `tools/run-gates/remote_verdict.py#read_listing` does.
- Plant the list that is short, and the one that is still filling.

## The check

No machine gate covers the class. This record is the checklist entry, and a reviewer asks the question above of a diff that
reads a list from a host.

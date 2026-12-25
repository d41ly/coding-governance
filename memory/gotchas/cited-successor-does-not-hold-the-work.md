---
name: cited-successor-does-not-hold-the-work
description: a closing row or a retired spec names another id as the owner of what is left, and that id's own scope leaves the work out, so live work ends with no owner and a record that says it has one
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-24-review-TOOL-aMendedLedger-1-diff-review-round1#1, 2026-12-24-review-TOOL-aMendedLedger-1-diff-review-round1#2, 2026-12-24-review-TOOL-aMendedLedger-1-diff-review-round1#4, 2026-12-24-review-TOOL-aMendedLedger-1-diff-review-round1#5, 2026-12-24-review-TOOL-aMendedLedger-1-diff-review-round1#7
---

# The cited successor does not hold the work

## Symptom

A build is retired or an ask is closed, and the record says who owns the rest: "superseded by", "owned by",
"carried by". The id exists and its title is about the same thing, so every reader and every gate accepts it. Its
scope and its non-goals say otherwise. The work is then live, unowned and recorded as owned, which is worse than an
open ask, because nobody will file it again.

## Where it bit

The retirement of seven builds from the live list, 2026-12-24
(memory/builds/aMendedLedger/reviews/2026-12-24-review-TOOL-aMendedLedger-1-diff-review-round1.md). Three times in one
commit:

- DEPL-aFerriedDossier-3 closed with the absolute `gov_source` owned by DEPL-dShippedRelease-48, an ask about a
  receipt whose value is relative. The real owner of one half was a deferred spec, whose non-goals name the other half.
- KICK-aScoutedSeam-1 was retired as covered by a check that runs in unattended runs only. Its main subject was an
  attended kickoff.
- DEPL-aScoutedSeam-1 was retired as superseded because the successor takes a `--host` flag. Nothing resolves a host
  or passes the flag, and that resolution was the unit's main goal.

## Cause

The successor is found by searching for the topic, and the search stops at the title. A title says what an id is
about. Only its accept line, its scope items and its non-goals say what it holds.

## The fix

**Checklist line: before a row or a header names a successor, read that id's accept line, its scope and its non-goals,
and list every part of the closed work that none of them covers.**

**Checklist line: a retirement walks the retired spec's scope items one by one and gives each a successor or the words
"no owner".** A part with no owner that is still wrong in the product gets an ask in the same commit.

## Detection

No machine gate. A leg can tell that an id resolves, and not whether its scope holds a described piece of work.

## The anchors

The taken set is `memory/builds/`, where closing rows, retired specs and build READMEs live.

## Related

- It coexists-with `observed-by-claim-no-arm-discharges`: both leave a citation that resolves and does not hold what
  is claimed of it. There the cited thing is a test arm, and a staged break shows the gap. Here it is another unit's
  scope, and only reading that scope shows it.

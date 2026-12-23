---
slug: dSettledAccounts
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-23
ids:
status: OPEN
authorized-by: slug
asks: TOOL-aBriskPreflight-18 TOOL-aCarriedStop-4 TOOL-aCarriedStop-8 TOOL-aLevelledCopy-12..13 TOOL-aLevelledCopy-19 TOOL-aLevelledCopy-24 TOOL-aSightedSkeptic-11 TOOL-aTetheredBrood-29 TOOL-aTetheredBrood-33 TOOL-aTetheredBrood-37 TOOL-aTrimmedHook-17 DEPL-dBlankedReceipt-8..10 TOOL-dBoundRoles-100 TOOL-dBoundRoles-104 TOOL-dBoundRoles-109 PLAY-dClosedLoop-1004 TOOL-dGroundRules-101 TOOL-dHeldStamp-3..4 TOOL-dLinkedLibrary-103 TOOL-dOwnedPocket-3 TOOL-dQuietDisk-42..44 TOOL-dQuietDisk-47 TOOL-dQuietDisk-50..51 TOOL-dRemeasuredRender-3..4 TOOL-dSummedRow-4..5 TOOL-dSweptBranches-25 TOOL-dWellOiledMachine-1014
caused-by: 10265848-7d30-40ab-8845-677dd5846b5d
---

# dSettledAccounts — 36 BLOCKER and HIGH asks closed at their evidence

## The problem this build exists to solve
A review on 2026-12-23 at `e0f261ed` found 134 open BLOCKER and HIGH asks, and 36 of them no longer hold:
the leg each names runs green, the held suite each names is green on the daily held job (remote-ci.yml run
51049694464 at `dcfa9270`), or the work each asks for has landed. Every view and every kickoff still
counts them as live.

## Expected improvements
- Each of the 36 asks carries one CLOSED row in this build's `BACKLOG.md`, naming the commit its evidence reads.
- The open BLOCKER list names TOOL-dEasedEffort-3 alone.

## Detriments if this is not built
- Two inherited BLOCKERs that are green keep being re-attributed at every close.
- The held-red backlog keeps 23 asks whose suites pass, hiding the 78 that do not.

## Out of scope, on the record
- The 89 asks that still apply belong to six hand-off builds started on 2026-12-23.
- TOOL-aDietedBar-3 and -4 are units of the open build aDietedBar, so that build closes them.
- TOOL-aTetheredBrood-34..36, TOOL-dBoundRoles-106..108 and TOOL-dTrueNorth-105 stay open. Their suites
  left the held job at `49e8d0c543`, when TOOL-dWellOiledMachine-28 moved the four test files into
  `tools/runtime/`, and no leg has run them since. Their red is unobserved, not cured.
- The run records of dWellOiledMachine (VERIFYING) and dTotalRecall (HELD) stay as they are, although their
  witnesses are on `origin/main`. Each build's lease is held under `refs/gov/leases/<slug>/build`.
  `--settle dWellOiledMachine` refused at check 101 because liveness reads ELSEWHERE, and the
  dTotalRecall settle could not write its claim across sessions. Node a works dTotalRecall.

## Build-level rules
- Scaffolded from the `asks:` key above; the owner's commit of this folder IS the authorization a run asserts.
- This README carries no grant key, so it grants nothing that a spec does not.

## Parked decisions

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-23 · streams deployer+playbook+tooling

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 0 bound to this build, across 0 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: none — every unit id has one.

Ids whose spec moved past its audited revision: none — 0 of 0 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

*No spec under this build declares an `order` verb; the build order is whatever its authored plan states.*
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| open asks | `BACKLOG.md`, 0 open |
| card ref | `refs/gov/builds/dSettledAccounts/card` |
<!-- /gen:build-routes -->

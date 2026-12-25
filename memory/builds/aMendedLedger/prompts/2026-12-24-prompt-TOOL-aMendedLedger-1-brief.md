# Brief — aMendedLedger: the open questions of five built specs marked with what was built

**Serves:** log TOOL-aMendedLedger-1 TOOL-aMendedLedger-3 TOOL-aMendedLedger-6 TOOL-aMendedLedger-7 TOOL-aMendedLedger-8
**Caused-by:** TOOL-aMendedLedger-1

## The prompt

> Run a review of the 'Nothing built at all' list and tell me if any builds still apply to the current state of the product. Retire every outdated build.

## The brief

### Goal

Every unit of aMendedLedger landed in August 2026 while its spec stayed SPECCED. The main loop sets the eight
headers to CLOSED after your edits. Hygiene check 12 then refuses five of them, because a section 8 item has no RESOLVED mark on the line it
opens with. Put the mark on that line, stating what the landed code already does. Nothing is designed or decided here.

### Items

For each spec below: put the mark on the item's opening line, bump the header's rev by one, and add one last line to
section 9: `- rev-<n> · 2026-12-24 · §8 · the resolutions moved onto each item's opening line at closure; no scope or
criterion moved.` The specs sit under `memory/builds/aMendedLedger/spec/`.

1. `2026-08-09-spec-aMendedLedger-1.md`, F1 to F6: each already carries `RESOLVED (<who>, 2026-08-09)` on a later line
   of its own item. Repeat that same attribution on the opening line.
2. `units/2026-08-09-spec-aMendedLedger-3-u2-ledger-retirement.md`, F-U2-1: `RESOLVED (build, 2026-08-09)`, no bump in
   that unit, as recommended. Evidence: `KIT_DRIFT_AUDIT_VERSION` reads 1.0 at f3c48dee1b, the commit that built it.
3. `units/2026-08-09-spec-aMendedLedger-6-u6-doc-truth.md`, F1 and F2: repeat the attribution each already carries.
4. `units/2026-08-09-spec-aMendedLedger-7-u8-keyed-corpus.md`, all `RESOLVED (build, 2026-08-09)`:
   - F1: option (c), the furniture stays. `memory/DECISIONS.md` still carries its four family headings.
   - F2: moot, because F1 took (c).
   - F3: option (a), one combined row, `TOOL-aMendedLedger-7`, appended at 390a87e765. The rotation followed on
     2026-08-10 in its own right.
   - F4: keep and re-ground, as recommended. `_ID_RE`'s comment at 390a87e765 names the row with no anchor separator.
5. `units/2026-08-10-spec-aMendedLedger-8-u9-driver-redesign.md`:
   - F1 to F6: repeat the attribution each already carries.
   - F7, F8 and F9: `RESOLVED (build, 2026-08-10)` in place of the word OPEN in each opening line.
     F7 is option (i): multiplicity is universal, and the id half of `no_new_duplicates` refuses.
     F8 is option (i): `-c merge.conflictStyle=merge` is pinned at the one `git merge-file` call.
     F9 records the corpus fixture as the same as git, and keeps the better-than-git claim for the keyed-edit variant.
     Evidence: `tools/memory-tree/merge-rows.py`'s docstring and call site, and case 23 of
     `tools/memory-tree/merge-rows.test.sh`. Read those three places; where the code says otherwise, write what the
     code does and say so in your return.
     The sentence above F7 that says these forks are open gets one sentence after it: they were settled in the build,
     and the marks were added at closure.

### Acceptance

Every section 8 item of the five specs carries RESOLVED on its opening line, and the diff touches only headers, section 8 and section 9.

### Gates

`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` for each of the five.

### Non-goals

No change to any status cell, scope item, criterion or design text. No edit to the other three specs. No re-pinning of
figures already in these specs. No commit and no staging: the main loop commits.

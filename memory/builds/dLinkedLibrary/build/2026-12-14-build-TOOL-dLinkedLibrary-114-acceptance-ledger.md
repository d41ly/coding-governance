# TOOL-dLinkedLibrary-114 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-114
**Caused-by:** TOOL-dLinkedLibrary-114

No merge bar, no self-test suite and no gate leg ran in this pass but the naming lexicon. Its probes ran on
2026-12-14 in the pass tree cut from `238b7ff9e`, each the unit's own CLI over a scratch fixture repository or
over this tree. The `New arm:` line's failing case, `tools/memory-tree/build_records.py#check_red_fix_seen`
reading a ledger row's status without its head, was staged in the working copy before
`--fixture --plant red-fix-seen` ran: the plant exited 1, its `FAIL` line naming the ledger-`ok`-at-the-base
case read `SEEN`, and the summary check failing beside it. With the head test restored the plant exits 0. The
suite arm in `tools/memory-tree/check-memory-hygiene.test.sh` that calls the plant is OWED to the main loop at
the close, its red observed there by a direct check. Every line marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-114
- AC1 — `red-fix-seen` — `python tools/memory-tree/build_records.py --fixture --plant red-fix-seen` exited 0 printing `build-records: PASS red-fix-seen`; the green-record and ledger-`ok` legs read `SEEN`, the ledger-`fail` leg `RED`, the ledger-`ok`-at-the-base and ledger-`fail`-off-`HEAD` legs `OWED`, the held no-row leg `OWED · held`, and the `seen-early` fix before the base printed no line; with the head test removed it exited 1 on the at-the-base case. OWED: the `memory-hygiene self-test` leg and its new arm's red.
- AC2 — `red-fix seen` — the same plant's exit cases printed exit 1 over the whole range and exit 0 over the all-`SEEN` tail after the `seen-fail` fix, each run's last line the summary, its counts DERIVED from `tools/memory-tree/build_records.py#check_red_fix_seen`. OWED: the `memory-hygiene self-test` leg.
- AC3 — `codebase-map kit selftest` — `python tools/memory-tree/build_records.py seen red-fix --build dLinkedLibrary --base 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1` exited 1 with one line per record and the summary last, every count DERIVED from that summary; the red-fix 22 and red-fix 24 records of that leg read `OWED · held · no green at or after the fix`, since this pass tree holds no gate ledger, so the hand-typed Rerun of red-fix 22 reads `OWED`.
- AC4 — `check_red_fixes_seen` — `grep -n "check_red_fixes_seen\|print_red_fixes_seen" tools/unattended/unattended.sh` shows the call before the `covered` return, the bar-exit-0 return and the `land` return of the `gates-green` arm of `tools/unattended/unattended.sh#dod_met`, and `print_red_fixes_seen` beside `print_selftests_owed` in `tools/unattended/unattended.sh#verb_phase` and `tools/unattended/unattended.sh#print_resume_orientation`; `bash -n tools/unattended/unattended.sh` exited 0. A stubbed probe of the two functions over this tree printed the verb's lines with both remedy lines and returned 1, returned 0 over an empty range, and named the unknown answer for a missing base and an unresolvable one, and the met no-kit state. OWED: the `unattended kit gate` and `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` legs, the kit's suites waived for this build's landing.
- AC5 — `seen red-fix` — `grep -n "seen red-fix" help/red-fix-lane.md tools/govkit/usage.toml` shows the page's command and its states table, and the usage file's comment line heading the `script:{prefix}/memory-tree/build_records.py#seen` row, which is anchored on the page at the fingerprint `python3 tools/govkit/docs_leg.py --fingerprints` printed for it. OWED: the `docs`, `help page commands`, `govkit selftest` and `govkit acceptance matrix` legs.

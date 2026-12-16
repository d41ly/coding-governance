# Brief — aNamedWedge: TOOL-aNamedWedge-2 fix pass over the closing review's S1, V2 and V3

**Serves:** research TOOL-aNamedWedge-2
**Caused-by:** TOOL-aNamedWedge-2

## The prompt

> Detect a wedged process. [...] so a blind sweep names the wedged pid. Also bound the census's `ps -ef` in
> `tools/run-gates/run-gates.sh` `measure_foreign`. [...] each new check has been seen red.

— the starting session's task, relayed 2026-12-16. The closing review of `cbfe5ed8..be2454bcb` (five lenses, one
skeptic batch) confirmed three findings against this unit. S2 was refuted as by design (spec-2 §4 S3 step 5).

## The brief

### Goal

Close the seam the census file opened in the parity harness, and give the probe's target pid and the census file's
truncation a persisted check each.

### Items

1. S1 (medium) · `tools/run-gates/run-gates.sh@be2454bc:4934` with `tools/run-gates/measure_legs.py` `test_foreign_parity`
   (about :2557-2559) — the harness slices `measure_foreign` into a script that sets only `SNAPFILE`,
   `CENSUS_TOKENS` and a `ps` shim, so with `WORK` unset the snapshot lands at `/census.ps`: a stray file at the Git
   Bash root where `/` is writable, a red `measure-legs selftest` where it is not. Give the harness its own private
   work directory as `WORK` (the test's own temp), and assert no `census.ps` is written outside it.
2. V2 (medium) · `tools/process-monitor/selftest.py@be2454bc` (the rc arm `*'/proc/$1/'*)`, about :1921) with
   `tools/process-monitor/owner.py@be2454bc:636` — the probe arm sleeps or runs `:` whatever `$1` is, so a mutant that
   hands `MSYS_PROBE` the winpid keeps AC1 to AC4 green. Log `$1` in the probe arm, hang only for the row-2 pid the rc
   logged, and assert the logged probe pid equals the named pid in the three in-flight cases and is absent in before-row.
3. V3 (medium) · `tools/run-gates/run-gates.sh@be2454bc:4959` and `:4938` — the builtin truncation of
   `$WORK/census.ps` (spec-2 §5's security control) has no persisted arm. Add an evidence arm in the style of the
   sliced `derive_foreign` arm in `tools/run-gates/run-gates.evidence.test.sh`: slice `measure_foreign`, run it with
   real `ps` and with the sleeping stub, and assert after each call that `census.ps` exists and is 0 bytes. Raise (DERIVED)
   `FLOOR_ASSERTIONS` by the assertions added.

### Acceptance

V2's assertion is observed red against a `tail[2]` mutant of `tools/process-monitor/owner.py@3d9ced7d:636` and green on HEAD; V3's arm is observed red
with `tools/run-gates/run-gates.sh@b3c358a1:4959` removed and green on HEAD; S1's harness, run as its leg runs it, writes no `census.ps`
outside its temp and its parity check still holds.

### Gates

measure-legs selftest · process-monitor census selftest (held, owed) · run-gates evidence (held, owed) ·
lexicon naming predicates

### Non-goals

S2's wording (refuted: by design). No change to `measure_foreign`'s behaviour beyond what S1 needs. TOOL-dLinkedLibrary-129
and -130. No new leg.

### Limitations

The write grant is `tools/run-gates/measure_legs.py`, `tools/process-monitor/selftest.py`,
`tools/run-gates/run-gates.evidence.test.sh` and, only if S1 needs it, `tools/run-gates/run-gates.sh`.

### Reuse

The BASH_ENV rc seam of `test_a_hung_shell_read_names_its_msys_pid`; the sliced-function evidence arms already in
`run-gates.evidence.test.sh`; the parity harness's own temp handling.

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: relayed in the starting session's task, which is the go: "Done means: each change follows the repository's spec-first flow through `/session-kickoff`, each new check has been seen red, and the work lands through `tools/push-main.sh`."

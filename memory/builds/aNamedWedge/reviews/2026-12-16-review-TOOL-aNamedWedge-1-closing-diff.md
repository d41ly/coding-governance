**Serves:** diff-review TOOL-aNamedWedge-1 TOOL-aNamedWedge-2
**Caused-by:** TOOL-aNamedWedge-1

# Closing diff review, rounds 1 to 4: aNamedWedge, the awk -v listing ban and the wedged-pid census

**Reviewed range:** `cbfe5ed878d6..7a90e5441`. Round 1 is the closing review of `cbfe5ed8..be2454bcb`. Round 2 re-reviews `be2454bcb..53522fe5c`, round 3 re-reviews `53522fe5c..ab43c0e61` and round 4 re-reviews `ab43c0e61..a77bfc7ec`.

## Verdict: CLEAN WITH FIXES

There are 10 items: 0 BLOCKER, 0 HIGH, 9 MEDIUM and 1 LOW. Each one is fixed inside the range.
They cover 13 confirmed findings.
Two findings were refuted, S2 and G3. They are flagged below and are not in any count or grade.
No finding is unverified.

Residual risk: the awk-listing scalar parser (`AWK_SCALAR` in `tools/gate-lint/sh_hygiene.py`) is an open grammar.
Each of rounds 2, 3 and 4 found another spelling it graded wrongly.
Its known misses are listed in `run_spawn_scan`'s docstring in `tools/gate-lint/sh_hygiene.py`.
Its replacement with a registry is tracked as ask TOOL-aNamedWedge-4 in `memory/builds/aNamedWedge/BACKLOG.md`.

Caveat: 4 of the 5 verify agents were used, one skeptic per round.

Owed: three held suites were not run over the range.
- `shell-hygiene selftest`, at `FLOOR_ASSERTIONS` 197.
- `process-monitor census selftest`.
- `run-gates evidence` (`tools/run-gates/run-gates.evidence.test.sh`), at `FLOOR_ASSERTIONS` 403.

## Review shape

| round | range | lenses | raw | confirmed | refuted | unverified |
|---|---|---|---|---|---|---|
| 1 | `cbfe5ed8..be2454bcb` | 5 | 7 | 6 | 1 (S2) | 0 |
| 2 | `be2454bcb..53522fe5c` | 1 (correctness) | 2 | 2 | 0 | 0 |
| 3 | `53522fe5c..ab43c0e61` | 1 | 3 | 3 | 0 | 0 |
| 4 | `ab43c0e61..a77bfc7ec` | 1 | 3 | 2 | 1 (G3) | 0 |

Totals: 15 raw findings, 13 confirmed, 2 refuted. Precision is 0.87.

Three pairs of confirmed findings describe one defect each, so 13 findings make 10 items:
- V3 and F2 are one item: the census-file truncation had no arm that could fail.
- F1 and F1-b are one item: the walk lent an operand-taking flag's operand to the scalar `-1`.
- F1-c and G1 are one item: a walk refusal could be deleted with the selftest green.

Round 4 closed F1-a and F1-b, with no regression over 37 spellings.
The last fix pass, `7a90e5441`, adds `spawn_cases` rows and nothing else, so it got one self-review as a mechanical change.
`ab43c0e61` also cleared a red on the `shell hygiene (a fork spent on builtin work)` leg.
That red was introduced by the V3 arm in `53522fe5c`: the registry held 15 `cat-file` sites and the scan found 17.

Two findings were regraded:
- S1 was graded high by its finder. The skeptic confirmed it at medium.
- F1-a was graded high by its finder. It was confirmed at medium.

C1 had no grade from its finder. The fix brief carries it as medium.

## Refuted: flagged, not counted

- **S2** (round 1, finder low): `tools/process-monitor/owner.py@be2454bc:636-639`. When a probe refuses without timing out, the refusal reads "not wedged ... the host was slow".
  It was refuted as by design: spec-2 §4 S3 step 5 has a gone pid read as not wedged.
- **G3** (round 4, finder low): in `tools/gate-lint/sh_hygiene.py@a77bfc7e`, git accepts `-n[ \t]+1` at :1028 and head accepts `-n[ \t]*1` at :1025. The docstring spells both `-n 1`.
  It was refuted. It is not a regression, and `git rev-list -n1 HEAD` reads as a site at both `ab43c0e6` and `a77bfc7e`.

## MEDIUM

### M1: the awk-listing scalar exemption was not tied to its command (C1)

- **What and where:** `AWK_SCALAR` in `tools/gate-lint/sh_hygiene.py@be2454bc:1011`. It exempted any substitution holding a `-1`, `-n 1` or `--max-count` token anywhere in it.
- **Consequence:** the BANNED class missed whole listings. `find . -mtime -1`, `find . -size -1k`, `git rev-list --max-count=5000 HEAD`, `git ls-files | tail -1` and `git ls-files | sed -n 1p` each read as no site.
  The docstring at :1180-1182 and spec-1 §4 call the last two false reds instead.
- **Fix:** each scalar form is now tied to its command and value. Head takes `-1`, `-n 1` or `-n1`. Git log and rev-list take `-1`, `-n 1` or `--max-count[= ]1` with no digit after it. `grep -…c`, `wc -l` and `wc -c` are kept.
  Site rows were added for `find -mtime -1` and `rev-list --max-count=5000`.
- **Commit:** `0d6fd8bf6`.
- **Gate:** `shell-hygiene selftest` (`spawn_cases`).

### M2: the awk `-v` option walk had no row for `-F` or an attached `-vNAME=` (V1)

- **What and where:** `read_awk_values` in `tools/gate-lint/sh_hygiene.py@be2454bc:1047`, with `spawn_cases` at :2192-2196. All five awk-listing rows spelled `awk -v t=… 1`.
- **Consequence:** a mutant whose option tuple is `("-v",)` kept every row green. With it, `x=$(git ls-files); awk -F " " -v t="$x" 1` stopped being a site.
- **Fix:** site rows for `awk -F ' ' -v` and for the attached `-vt=`.
- **Commit:** `0d6fd8bf6`.
- **Gate:** `shell-hygiene selftest`.

### M3: the parity harness wrote the census file at the filesystem root (S1; finder high, confirmed medium)

- **What and where:** `tools/run-gates/run-gates.sh@be2454bc:4934`, called from `test_foreign_parity` in `tools/run-gates/measure_legs.py` (:2557-2559). The harness slices `measure_foreign` into a script that sets only `SNAPFILE`, `CENSUS_TOKENS` and a `ps` shim.
  With `WORK` unset, the snapshot path is `/census.ps`.
- **Consequence:** where `/` is read-only, as on non-root Linux CI, the census prints unknown and `measure-legs selftest` goes red.
  Where `/` is writable, a stray `census.ps` is left at the root. On this host that root is the Git install directory.
- **Fix:** the harness passes its own temp directory as `WORK` and asserts that `census.ps` lands there, empty.
- **Commit:** `53522fe5c`.
- **Gate:** `measure-legs selftest`.

### M4: nothing asserted which pid the wedge probe was given (V2)

- **What and where:** `tools/process-monitor/owner.py@be2454bc:636`, with the test's rc arm in `tools/process-monitor/selftest.py@be2454bc:1921`. That arm matched `MSYS_PROBE` by script text and slept or ran `:` whatever `$1` was.
- **Consequence:** a mutant that handed the probe the winpid (`tail[2]`) kept AC1 to AC4 green. The probe could grade the wrong process unseen.
- **Fix:** the probe arm logs `$1` and hangs only for row 2's pid.
  The logged pid must equal the named pid in the three in-flight cases, and it must be absent in the before-row case.
- **Commit:** `53522fe5c`.
- **Gate:** `process-monitor census selftest`.

### M5: the census-file truncation had no arm that could fail (V3, F2)

- **What and where:** `measure_foreign` truncates `$WORK/census.ps` with a builtin at `tools/run-gates/run-gates.sh@be2454bc:4959`, and at :4938 on the unknown path. This is spec-2 §5's security control, because a `ps -ef` line can carry a credential.
  V3: no persisted test held either truncation.
  F2: the arm `53522fe5c` added for the unknown path, at `tools/run-gates/run-gates.evidence.test.sh@53522fe5:1429-1439`, used a `ps-sleep` stub that wrote nothing. So `census.ps` read empty whether or not :4938 ran.
- **Consequence:** deleting either truncation kept the bar green. Credential-bearing process lines could then stay on disk unseen.
  The vacuous arm was also counted in `FLOOR_ASSERTIONS` (401 -> 403).
- **Fix:** `53522fe5c` added the sliced `measure_foreign` evidence arm, which asserts `census.ps` is present and 0 bytes after each call. (DERIVED)
  `ab43c0e61` has the stub print a `ps -ef` header and one row before it hangs, so the sleep arm goes red with :4938 removed.
- **Commits:** `53522fe5c`, `ab43c0e61`.
- **Gate:** `run-gates evidence`.

### M6: the scalar walk lent an operand-taking flag's operand to the scalar `-1` (F1, F1-b)

- **What and where:** `AWK_SCALAR`'s lazy word walk in `tools/gate-lint/sh_hygiene.py@53522fe5:1015-1017`, which was still partial at `ab43c0e6:1017,1019`. It stepped over `-n`, `-c`, `--lines` or `--bytes` as a plain word, so the `-1` after it matched the scalar flag.
- **Consequence:** `head -n -1`, `head -c -1`, `head --lines -1`, `head --bytes -1` and `git log -n -1` all pass through all but the last line or byte, or set no limit. Each read as a scalar reduction.
  A whole listing piped through any of them to `awk -v` graded as a near miss, which is a false green in a BANNED class. The tree has such spellings at `tools/unattended/check-brief-recorded.test.sh@1b0790ee:717` and `tools/unattended/unattended.test.sh@693ba46a:18778`.
- **Fix:** `d443a37d5` made the walk refuse `-n`, `-c` and `--max-count` and added the `head -n -1` site row.
  `a77bfc7ec` gave head its own walk, which refuses `-n`, `-c`, `--lines` and `--bytes`. `head --lines 1` and `head --lines=1` joined head's scalar set.
- **Commits:** `d443a37d5`, `a77bfc7ec`.
- **Gate:** `shell-hygiene selftest`.

### M7: git's combined-diff `-c` stopped the scalar walk, a false red (F1-a; finder high, confirmed medium)

- **What and where:** `tools/gate-lint/sh_hygiene.py@ab43c0e6:1017` with :1019-1021. `d443a37d5`'s walk, which refuses `-c`, was shared by the head arm and the git log/rev-list arm. For git, `-c` is the combined-diff flag and takes no operand.
- **Consequence:** `git log -c -1`, `git log -c --format=%H -1` and `git rev-list -c -1 HEAD` read as listings. At `53522fe5` they had read as scalars.
  So `x=$(git log -c -1 ...); awk -v t="$x"` goes red in a BANNED class, and the class gives no registry escape.
- **Fix:** the walk became a template that each command fills with its own operand-taking flags. The git arm refuses only `-n` and `--max-count`.
  A near-miss row was added for `git log -c -1`.
- **Commit:** `a77bfc7ec`.
- **Gate:** `shell-hygiene selftest`.

### M8: a walk refusal could be deleted with the selftest green (F1-c, G1)

- **What and where:** `spawn_cases` in `tools/gate-lint/sh_hygiene.py`.
  F1-c: at `ab43c0e6:2213` only `head -n -1` had a row, so the `-c` and `--max-count` refusals that the comment at :1015-1016 claims had none.
  G1: at `a77bfc7e`, head's `--bytes` refusal (:1024) and git's `-n` refusal (:1027) had no row among :2215-2229.
- **Consequence:** deleting any of these refusals kept the selftest green. `git ls-files | head -c -1`, `head --bytes -1`, `git log --max-count -1`, `git rev-list --max-count -1 HEAD` and `git log -n -1` would then read as scalars.
- **Fix:** `a77bfc7ec` added site rows for `head -c -1`, `head --lines -1` and `git rev-list --max-count -1 HEAD`, taking `FLOOR_ASSERTIONS` from 190 to 194.
  `7a90e5441` added site rows for `head --bytes -1` and `git log -n -1`. That commit also carries M9's row, for 194 -> 197 in all.
- **Commits:** `a77bfc7ec`, `7a90e5441`.
- **Gate:** `shell-hygiene selftest`.

### M9: head's `--lines 1` scalar form had no row (G2)

- **What and where:** head's scalar set in `tools/gate-lint/sh_hygiene.py@a77bfc7e:1025` accepts `--lines[= \t]1`, as the docstring at :1200 states. No `spawn_cases` row pins it.
- **Consequence:** dropping that form makes `head --lines 1` and `head --lines=1` false reds again, with the selftest green.
- **Fix:** the near-miss row `x=$(git ls-files | head --lines 1); awk -v t="$x" 1`.
- **Commit:** `7a90e5441`.
- **Gate:** `shell-hygiene selftest`.

## LOW

### L1: a listing binding accepted `NAME=` after any word (I1)

- **What and where:** `read_listing_bindings` in `tools/gate-lint/sh_hygiene.py@be2454bc:1031`. Spec-1 §4 allows a binding only at line start, after a separator, or after a `local`, `declare`, `readonly`, `export` or `typeset` lead.
- **Consequence:** `echo x=$(git ls-files); awk -v t="$x" 1` read as a site. That is a false red outside the spec in a BANNED class, and the class has no registry escape.
- **Fix:** a binding is now taken only at line start, after a `; & | ( {` separator, or after one of the five keywords, with or without flags. A near-miss row was added for the `echo` line.
- **Commit:** `0d6fd8bf6`.
- **Gate:** `shell-hygiene selftest`.

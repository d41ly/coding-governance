# TOOL-dIndexedDesign-51 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-51
**Caused-by:** TOOL-dIndexedDesign-51

Every observation is the builder's, on 2026-12-27, node d, at base `89e803a2b5`. The censuses ran in one scratch clone under
`%TEMP%`, checked out at each commit named, and the driver ran from kit copies beside a scratch repository there; no suite, no
slice of one and no gate leg ran. S1 and S2 stood at `fdeaf90599`, the pass commit of TOOL-dIndexedDesign-38, so this pass
writes the notes of S3 and S4 and changes no line of the driver.

**Evidences:** TOOL-dIndexedDesign-51
- AC1 — `git log --format=%H bafb40d45d..89e803a2b5 -- tools/unattended/unattended.sh` — each listed commit is one unit's pass commit,
  and each reads at its own `REFUSAL_CEILINGS` token, by `check-arms.py --emit-floors` of that commit and of this base alike.

  | Commit | Unit | Census and ceiling of the driver |
  |---|---|---|
  | `fdeaf90599` | TOOL-dIndexedDesign-38 | 352 and 352 |
  | `a7454533e9` | TOOL-dIndexedDesign-3 | 352 and 352 |
  | `b53d24c0aa` | TOOL-dIndexedDesign-11 | 352 and 352 |
  | `192c9db481` | TOOL-dIndexedDesign-10 | 352 and 352 |
  | `c46472d3ea` | TOOL-dIndexedDesign-6 | 352 and 352 |
  | `64618f345c` | TOOL-dIndexedDesign-2 | 352 and 352 |
  | `dc2c553075` | TOOL-dIndexedDesign-1 | 352 and 352 |
  | `13ad8a5c35` | TOOL-dIndexedDesign-16 | 352 and 352 |
  | `aed521bae6` | TOOL-dIndexedDesign-9 | 352 and 352 |

  The passes of units 16, 1, 3 and 38 are among them, `--full-history` lists no further commit, and this base reads the same.
- AC2 — `sed -n '/^check_design_exit()/,/^}/p' tools/unattended/unattended.sh | grep -c 'fail [0-9]* "'` — at `fdeaf90599` it prints
  0 over a body the slice does find; with one `fail 49 "` site staged there it prints 1 and the census goes one past its
  ceiling, and the reset clone reads as before. Over a chain build whose committed policy file is invalid, `--dispatch` at
  that commit refuses printing `--dispatch refuses a build pass for a unit not ready to build`, then the clause
  `--design-exit exited 2`; `--phase BUILDING` refuses through its own site with the same clause and the phase unmoved.
  Under a valid file the same dispatch is admitted, so the refusal is the exit's. The driver at this base answers alike.
- AC3 — `grep -n "TOOL-dIndexedDesign-51 S"` — over the ledgers of units 38 and 41 it prints the note of S2 under AC16's
  answer, which the pass of TOOL-dIndexedDesign-38 wrote, and the notes of S3 and S4 under AC1's and AC2's, which this pass
  wrote, each a continuation line.

The arm of `tools/unattended/unattended.test.sh` for AC16 of TOOL-dIndexedDesign-38 asserts the clause naming the exit and
never the composed site's literal run, by reading, so the THIN arms alone still carry it.

Checked against the classes this pass can hit: a reader that finds nothing, by the staged site that moved both readings; and a
list typed beside its source, by deriving the commits from `git log`.

Owed to the close: the legs of the spec's Gates section.

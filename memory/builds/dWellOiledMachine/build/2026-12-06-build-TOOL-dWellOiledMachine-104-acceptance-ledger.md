# TOOL-dWellOiledMachine-104 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-104
**Caused-by:** TOOL-dWellOiledMachine-104

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `f1dfb76f5`. It writes no product path and edits no other spec: by S4
the rev bump of spec 96 was the spec pass's, and it landed at `c5e8c0b12`; spec 96 is CLOSED and stays frozen. This
pass observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` is as the spec's §6 defines it. Every
command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-104
- AC1 — `grep -c "^### Fixture"`, `grep -c "^- \*\*AC8\*\*"` and `grep -c "testing — AC1 to AC8"` over `<spec 96>`
  each printed `1` (PINNED 2026-12-18).
- AC2 — the bash block under `<spec 96>`'s `### Fixture`, cut by `awk` to a scratch file, is byte-identical by `cmp`
  to the block under this spec's §4 `### The fixture`. Run with `bash` from the repository root it printed
  `pass-only 1`, `prefix 1`, `before 0` and `after 1` and exited 0, and no `abb96.*` directory was left under
  `%TEMP%` afterwards (PINNED 2026-12-18).
- AC3 — the spec's `awk` over `<spec 96>`'s §9, flattened with `tr -s '\n ' ' '` and piped to
  `grep -c "TOOL-dWellOiledMachine-104 S1 to S3 (finding 30:"`, printed `1` (PINNED 2026-12-18). That line was
  added by `c5e8c0b12`, and `git merge-base --is-ancestor c5e8c0b12 b243166b8` holds, so the amendment came
  before unit 96's build commit.

Found while probing, folded by M3 with no criterion moved:
- S3 states spec 96's testing line as "AC1 to AC8, and the arm S3 adds to spec 93's §7". At HEAD it reads
  "testing — AC1 to AC8, and the arm in §7." AC1 reads only the `testing — AC1 to AC8` prefix, so it holds. Spec 96 is
  frozen, so its tail stands as written.
- S4 asks that the rev bump's commit subject name this unit and not TOOL-dWellOiledMachine-93. The subject of
  `c5e8c0b12` names "units 102 to 108", a range, and not the literal id. No criterion reads the subject: AC3 reads
  the revision log, by §8 F2. This is recorded here and not in the frozen history.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.

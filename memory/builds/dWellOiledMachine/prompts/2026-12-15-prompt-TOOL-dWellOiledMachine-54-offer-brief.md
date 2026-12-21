**Serves:** journal TOOL-dWellOiledMachine-54
**Caused-by:** TOOL-dWellOiledMachine-54

# Brief: spec 54 reads `offer` as `-` until its verb lands, and names the files its preset check touches

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 54's builder handed the unit back unbuilt on 2026-12-15, with two defects in spec 54 rev-7.

First, §2 S1 reads a lease's `offer` (field 17) through the verb TOOL-dWellOiledMachine-52 §8 F3 asks
dPlacedRequest for. That verb is ask TOOL-dPlacedRequest-112, open in `memory/builds/dPlacedRequest/BACKLOG.md` and
dispositioned KEEP, outside that build's goal. No verb at HEAD prints field 17: `print_claims`,
`print_lease_status` and `print_lease_witness` in `tools/unattended/unattended.sh` each print other fields.

Second, §2 S6 runs `check_role_models` beside `check_repo_presets`, but `tools/policy/policy.py#validate` calls
`check_repo_presets` only for a file with a top-level `presets` table. AC6's planted file has none, so the refusal
fires only if `validate` calls `check_role_models` itself. That puts `tools/policy/policy.py` in this unit, and
§7's New arm already names `tools/policy/check_policy.py`; neither is in §4 Files touched.

The main loop resolved both by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority, on the
precedent the owner set at TOOL-dWellOiledMachine-52 §8 F3 (2026-10-29): the pass builds no read before the verb
lands. This revision restates the spec so that unit 54's builder can build it.

### Items

1. S1 states that until TOOL-dPlacedRequest-112 lands, `discover.py` writes `-` as every row's `offer` and reads no
   lease field past the fifth. It names that ask as the condition that changes it, and it adds no parser of the
   lease commit. S3 item 5 stays as written, a pure filter over the row's `offer`, and is observed on fixture rows
   only. §3 Edges and the §4 example agree with S1: a live read shows `offer` as `-`.
2. S6 names `tools/policy/policy.py#validate` as the call site of `check_role_models`, for every file it
   validates, whether or not the file has a `presets` table. §4 Files touched gains `tools/policy/policy.py` and
   `tools/policy/check_policy.py`, the file §7's New arm already names.
3. S1's parent and dependency reads use a bounded subprocess of the loop kit's `position.py <slug> --json`. They
   read the `interrupts` of kind `dependency`, which carry parent, reach, cause and holds
   (`tools/loop/position.py#derive_interrupts`), and do not import `derive_parent_reach` or
   `derive_dependency_hold`. Name the bound.
4. Any acceptance criterion that observes `offer` on a live read expects `-`. AC rows that exercise an offered row
   plant it in a fixture.
5. Bump the rev to rev-8 and the date to 2026-12-15, keep the status INPROGRESS, and record the revision in §9 with
   a citation of this brief.

### Acceptance

The following checks pass over spec 54:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-54.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "TOOL-dPlacedRequest-112" <that path>` prints S1's condition.
- `grep -n "tools/policy/policy.py" <that path>` prints S6's call site and the §4 row.

### Gates

The spec-token checker and hygiene check 12, over spec 54. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to any other spec.
- No edit to `memory/builds/dPlacedRequest/`. Ask TOOL-dPlacedRequest-112 stands as filed.
- §8's resolved forks are not re-resolved.

### Limitations

Write only spec 54, at `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-54.md`.

### Reuse

Spec 48's rev-9 is the shape to follow: a hand-back resolved by the main loop's M3 decision, the affected items
rewritten in place, and the revision recorded in §9 citing its brief.

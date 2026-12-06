**Serves:** journal TOOL-dWellOiledMachine-965
**Caused-by:** TOOL-dWellOiledMachine-965

# Brief: dWellOiledMachine's build run amends specs 965, 966 and 967 after unit 965's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 965's builder handed its spec back unbuilt (run wf_99dd8a49-735). Its AC1 grep cannot print nothing after a
correct build: the `loadMessages` byte copy S5 and AC6 require carries a non-comment `BLOCKED by` line, and spec 21's
`render_refusal` twin in `tools/roles/handoff.py`, which section 3 leaves unchanged, carries two more. Spec 964 had
the same defect and its rev-2 fixed it by dropping the byte copy before the grep. Specs 966 and 967 move their kits'
texts the same way and copy the same function, so they carry the class too. Amend all three so a builder builds each
from its own text.

### Items

1. Spec 965: restate AC1's command so it drops the `loadMessages` byte copy from `tools/roles/spawn-guard.js` and the
   `render_refusal` twin from `tools/roles/handoff.py` before the grep, by a predicate that still reds on any other
   literal message text left in those sources; give the liveness counts the dropped blocks would match read whole,
   and say in the criterion what the exclusion does not check.
2. Spec 965: re-take section 4's Evidence pin at the current HEAD, or name the twin's lines as spec 21's.
3. Spec 965: the return check's `reason` is the rendered refusal text with its trailing newline stripped, so it ends
   `rule — return-shape` as today's reason does; say so in S3 and keep AC4 as written.
4. Specs 966 and 967: read each one's AC1 against its kit's sources at the current HEAD. Where a byte copy the spec
   requires, or a function the spec leaves unchanged, carries a line the grep matches, restate the grep the same way
   as item 1. Where none does, leave the criterion and say so in the revision log.
5. Each spec amended: bump the revision once, leave the status word as it stands, and add one revision-log line
   naming the sections moved and this brief by its file stem.
6. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number.
7. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` over each, and leave both printing no
   finding.

### Acceptance

Spec 965 reads one revision higher with its AC1 grep excluding only the byte copy and the twin, its Evidence pin
re-taken, and S3 naming the stripped newline; specs 966 and 967 each either carry the same restatement or a log line
saying their grep needs none; both commands under Gates print no finding over each.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, per spec. No merge bar or suite: the bar
runs once, at the close.

### Non-goals

No code. No spec but 965, 966 and 967. No change to their designs beyond the defects named here.

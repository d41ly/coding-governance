**Serves:** journal TOOL-dWellOiledMachine-3
**Caused-by:** TOOL-dWellOiledMachine-3

# Brief: spec 3 keeps the two life stand-ins armed by their witness reader, and asks dDeclaredLoop for the item rows

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 3's builder handed the unit back unbuilt (2026-12-15). §2 S9 removes the `[[stand-in]]` rows for
`item.life.request` and `item.life.close` from `tools/loop/loop.toml` "as TOOL-dDeclaredLoop-13 S8 says". At HEAD
an `item.life.*` tag resolves only through its `[[stand-in]]` row, since `item.life.*` has no `[[item]]` row
(TOOL-dDeclaredLoop-13 S6). With the two rows removed, `tools/loop/loop_table.py#check_transition_tables` refuses
four transition rows, so the `loop transition tables` leg goes red. An `[[item]]` row for either tag is refused by
`tools/loop/loop_lib.py`, because `PROGRAM_SEGMENTS` holds no `life` and there is no `step.life`. Arming them
would change dDeclaredLoop's TOOL-dDeclaredLoop-13 S6 and S8 contract, which no Files-touched entry of spec 3 names.

The main loop resolved the hand-back by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority,
option (a): S9 keeps both `[[stand-in]]` rows, `check_life_witness` lands as their witness reader, and the rows
leave only when dDeclaredLoop admits an `[[item]]` row for the life program. The main loop files that ask as
TOOL-dDeclaredLoop-123 after this revision. Option (b), widening `loop_lib.py` and `loop_table.py` from this unit,
was rejected: it changes another build's landed contract, which option (a) leaves alone at no criterion's cost.

### Items

1. S9 keeps the two `[[stand-in]]` rows in `tools/loop/loop.toml`. `check_life_witness(slug, item)` in
   `lifecycle.py` lands as the witness reader for `item.life.request` and `item.life.close`. The rows leave the
   list only when TOOL-dDeclaredLoop-13 S6 admits an `[[item]]` row for the life program, asked of dDeclaredLoop as
   TOOL-dDeclaredLoop-123. Remove `tools/loop/loop.toml` from §4 Files touched if no other edit there remains, or
   restate what edit there remains.
2. AC8 keeps its `Red when:` as written. If it names the rows leaving, restate that part so it observes the
   witness reader alone.
3. S3's `pause` reaches `run_hold`, which refuses, exit 56, unless it is given `--reaped <live keepalive id>` or
   `--keepalive-unreachable <node>`, and `check_clean` refuses a dirty tree. Say which witness an owner's terminal
   pause passes: `--keepalive-unreachable <this node's fleet tag>`. Name the dirty-tree refusal as the pause's
   refusal.
4. Refresh the stale citations the builder found: `run_hold`, `verb_abort` and `verb_resume` in
   `tools/unattended/unattended.sh` are cited by symbol (`#run_hold`, `#verb_abort`, `#verb_resume`), never by line.
   The transition rows the spec calls T11 and T12 are labelled T4 and T5 in `tools/loop/loop.toml` at HEAD.
5. Record the decision in §8 as a new fork, F5, RESOLVED (agent, 2026-12-15, delegated) to (a), with (b) rejected
   and the ask named.
6. Bump the rev to rev-6 and the date to 2026-12-15, keep the status INPROGRESS, and record the revision in §9 with
   a citation of this brief.

### Acceptance

The following checks pass over spec 3:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-3.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "TOOL-dDeclaredLoop-123" <that path>` prints S9 and F5.

### Gates

The spec-token checker and hygiene check 12, over spec 3. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to any other spec.
- No edit to `memory/builds/dDeclaredLoop/`. The main loop files its ask row after the pass.
- F1 to F4 are not re-resolved.

### Limitations

Write only spec 3, at `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-3.md`. Cite every
line of code by symbol or by a blob-pinned line, never a bare `file:line`, so the positional check stays green.

### Reuse

Spec 48's rev-9 is the shape to follow: a hand-back resolved by the main loop's M3 decision, the affected items
rewritten in place, and the revision recorded in §9 citing its brief.

**Serves:** journal TOOL-dWellOiledMachine-51
**Caused-by:** TOOL-dWellOiledMachine-51

# Brief: spec 51 ends a capped build through unit 990's `--by spend-cap`, and its stale citations move

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 51's builder handed the unit back unbuilt on 2026-12-15, with one blocking defect in spec 51 rev-6.

§2 S5 has `check_spend_cap` run `unattended.sh --exhausted <slug> --by spend-cap`, and says that form is the ask §8
F1 files. That ask was never filed, and `tools/unattended/unattended.sh#run_exhausted` takes only a slug and refuses
with fail 37 unless `budget.py ending` reads `spent`, so AC3 cannot be observed. TOOL-dDeclaredLoop-31, the verb's
owner, is CLOSED. The main loop resolved this by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority
and M4: the ask is filed as TOOL-dDeclaredLoop-124, and the new unit TOOL-dWellOiledMachine-990, ordered before
unit 51, builds the `--by spend-cap` form. This revision restates spec 51 so that its builder can build it on top of
unit 990.

The builder also found three stale citations: `verb_close` is now `tools/unattended/unattended.sh#verb_close`, and
the `build.spend-cap` and `trace.cost` rows of `tools/policy/catalogue.toml` have moved.

### Items

1. S5 calls `--exhausted <slug> --by spend-cap` as unit 990 builds it, and names TOOL-dWellOiledMachine-990 as the
   unit that supplies the form. §8 F1 is re-resolved to name unit 990 and ask TOOL-dDeclaredLoop-124 in place of
   the unfiled ask. §3 Non-goals still says the endings are TOOL-dDeclaredLoop-31's, called and never re-specced.
2. The status header gains the dependency on unit 990 in whatever form the template gives a sibling ordered first.
3. Every citation of `unattended.sh` by line becomes a `path#symbol` citation, and every citation of
   `tools/policy/catalogue.toml` by line names its row key, so neither goes stale again.
4. Bump the rev to rev-7 and the date to 2026-12-15, keep the status INPROGRESS, and record the revision in §9 with
   a citation of this brief.

### Acceptance

The following checks pass over spec 51:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-51.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "TOOL-dWellOiledMachine-990" <that path>` prints S5's call and §8 F1.
- `grep -nE "unattended.sh:[0-9]|catalogue.toml:[0-9]" <that path>` prints nothing.

### Gates

The spec-token checker and hygiene check 12, over spec 51. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to any other spec, spec 990 included: a sibling spec pass writes it.
- No edit to `memory/builds/dDeclaredLoop/`. Ask TOOL-dDeclaredLoop-124 stands as filed.
- §8's other resolved forks are not re-resolved.

### Limitations

Write only spec 51, at `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-51.md`.

### Reuse

Spec 54's rev-8 is the shape to follow: a hand-back resolved by the main loop's M3 decision, the affected items
rewritten in place, and the revision recorded in §9 citing its brief.

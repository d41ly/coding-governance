**Serves:** journal TOOL-dLinkedLibrary-10
**Caused-by:** TOOL-dLinkedLibrary-10

# Revision brief — TOOL-dLinkedLibrary-10, rev-6 for the divergence its second build pass returned

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-10.md` (rev-5) to rev-6 at the run branch's head `0161a1dbd`, so its build pass can build it as written. The build pass of run `wf_d30b47b6-212` committed nothing and returned a DIVERGENCE: a third kind of blob, one whose ledger header parses but names a field set other than the registration's, makes the derivation as written exit 2 over gov's own tree. This is a narrow revision: every S-item, criterion and plant stays as written unless an item below moves it. The status stays `INPROGRESS`.

### Items

- **D1 — a blob whose header parses but differs from the registration's.** S1, section 4 "The derivation" (its grammar row and the parse after `tools/memory-tree/ratchet.py#read_base_rows`) and section 8 F5 sort a blob two ways: pre-ledger where `tools/memory-tree/legacy_ledger.py#parse_header` refuses its first line, else parsed at the registration's current arity. At `0161a1dbd` the seed blob of `memory/project/record-kinds-legacy.txt` at `360b653fd27b` opens `# ledger · record-kinds-legacy · key record path,section · …`, while its registration and working header declare `path,section,check`; parsed at the current arity its rows are malformed, so the module exits 2 on every gov run, the outcome F5 refused option (c) for. Its keys could never match today's keys either. Settle under the delegated mandate, as a new fork or a restatement of F5, how such a blob reads: for example a blob whose first line is not equal to `tools/memory-tree/legacy_ledger.py#render_header` of the registration reads as pre-ledger (`regrammared` at the seed, skipped at the period start), the test `tools/memory-tree/legacy_ledger.py#check_home_readable` already applies; or a parse by the blob's own header; or a refusal kept on purpose. Restate S1, section 4 "The derivation" and "Evidence", F5's claim that its pick shows every armed home within the bound, and add the plant and criterion that hold the case with their PINNED literals (a home whose seed header names a changed field set). Re-derive gov's counts at `0161a1dbd` yourself; the pass's probe read 55 populations in 1.69 s, 27 armed, 22 regrammared, 4 unarmed and 2 absent, with exactly the one blob above refused (DERIVED by run `wf_d30b47b6-212`).
- **D2 — what the pass verified.** The pass prototyped S1 and observed every plant of section 4 "The fixture plants" print its PINNED line; it also confirmed at base the preconditions' symbols, `tools/run-gates/leg_factory.py#PURPOSE_MAX_CHARS`, `tools/run-gates/leg_factory.py#check_enforces`, `leg_factory.py --list`, `feature.memory-tree-hygiene`, the `WHOLE_RUN` array, the AGH8 AC7 and AC8 awk, the `retrofit-heat` reading and the `watch:` list. Keep those plants, their literals, every flag, the leg name and each criterion's text, save what D1 adds. The pass's lexicon checks admitted `derive_progress`, `read_period_start`, `derive_drained`, `parse_blob_rows`, `render_progress_line`, `write_plant_repo`, `run_plant`, `run_selftest`, `derive_retrofit_line` and `read_kit_bounded`.
- Keep the spec under the hygiene size warning: it stood near it at rev-5, so tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List D1, D2 and this brief in the section 9 rev-6 line, with any Edges mirror moved.

### Acceptance

- Unit 10 is at rev-6; its section 9 rev-6 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-10` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs again after this.
- Any spec but unit 10, save an Edges mirror the revision moves, named in the return.

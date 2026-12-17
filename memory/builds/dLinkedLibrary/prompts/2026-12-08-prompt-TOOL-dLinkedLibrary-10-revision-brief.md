**Serves:** journal TOOL-dLinkedLibrary-10
**Caused-by:** TOOL-dLinkedLibrary-10

# Revision brief — TOOL-dLinkedLibrary-10, rev-5 for the divergence its build pass returned

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-10.md` (rev-4) to rev-5 at the run branch's head `5aef448ab`, so its build pass can build it as written. The build pass of run `wf_afd4c0ec-b10` committed nothing and returned a DIVERGENCE: over gov's own tree the derivation as written always exits 2, so the cell can never show progress. This is a narrow revision: every S-item, criterion and plant stays as written unless an item below moves it. The status stays `INPROGRESS`.

### Items

- **D1 — a home seeded in the pre-ledger grammar.** S1 and section 4 "The derivation" read `seeded` from the home's blob at the commit `tools/memory-tree/tree_lib.py#read_adding_commits` names, and refuse with exit 2 on a malformed row in any blob read. The pass probed gov at `5aef448ab`: of the armed homes `read_registrations` and `read_home_state` return, a share were first added in the pre-ledger grammar and regrammared in place later (the pass counted 23 of 49, DERIVED by its probe; re-derive the figure yourself), `memory/project/encoding-posture-sites.txt` at `d50ac91d9af9`, `memory/project/positional-refs.txt` at `60bbf65b21e3` and `memory/project/fork-ceilings.txt` at `d5e7fc27678b` among them, so the module exits 2 on the first. `tools/memory-tree/ratchet.py#check_regrammared_at_base` already treats a blob that does not open with the ledger header as `regrammared at <sha12>`. Settle as a new fork under the delegated mandate what such a home's `seeded` reads (for example the first blob in its history that opens with the header, or a state of its own with its own card form), and whether a period-start blob in that grammar is read as the seed or skipped. Restate S1, section 4 "The derivation" and "Evidence" to the pick, and add the plant and the criterion that hold the case, with their PINNED literals; a pre-ledger blob is never a refusal where a regrammared home is the reason.
- **D2 — the health arms the cell displaces.** `skills/session-kickoff/manifest-check.test.sh` arms AGH8 AC7 and AC8 (TOOL-aGraftedHelix-8) read the `health —` line as the one directly above `## pockets`, `pockets — skipped:` or `recent —`, over `$CWT`, a clone of gov holding the real module. S3 places the `retrofit —` cell exactly there. Name their re-point, `retrofit — ` added to their awk boundary, in S3, section 5 "risks" and the section 7 manifest-check `New arm:` line, beside the memory arms already named.
- **D3 — the foreign-prefix row.** `tools/run-gates/foreign-prefix.gov.test.sh` requires every self-test row to print `foreign-prefix-probe: stopped after 1 arm` or be declared in its `WHOLE_RUN` array. State in S7 which the `retrofit progress selftest` leg takes; a `WHOLE_RUN` row with its reason, as TOOL-dLinkedLibrary-47 added for `adopt program selftest`, joins Files touched with `tools/run-gates/ceiling-evidence.txt` if the ceiling row lands there.
- **D4 — what the pass verified.** The pass built the module to the letter as a probe and observed every plant of section 4 "The fixture plants" print its PINNED line, and the staged red of the first `New arm:` line. Keep those plants, their literals, every flag, the leg name and each criterion's text, save what D1 adds. The pass's lexicon checks admitted `derive_progress`, `derive_retrofit_line` and `read_kit_bounded`.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List D1 to D3 and this brief in the section 9 rev-5 line, with any Edges mirror moved.

### Acceptance

- Unit 10 is at rev-5; its section 9 rev-5 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-10` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs again after this.
- Any spec but unit 10, save an Edges mirror the revision moves, named in the return.

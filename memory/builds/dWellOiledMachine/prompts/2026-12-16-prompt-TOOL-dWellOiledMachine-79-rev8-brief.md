**Serves:** journal TOOL-dWellOiledMachine-79
**Caused-by:** TOOL-dWellOiledMachine-79

# Brief: spec 79 rev-8, the items its first pass could not build, re-specced to the tree

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 79's first pass (commits `894f2c84d` and `35022dc27`) built every item it could. The spec stays INPROGRESS
because some items cannot be built as written. Its acceptance ledger,
`memory/builds/dWellOiledMachine/build/2026-12-16-build-TOOL-dWellOiledMachine-79-acceptance-ledger.md`, lists what
was built. The run builds every roster unit and defers none, so this revision re-specs each remaining item so the
second pass can build it. A decision the tree and the records cannot make is taken by the agent under M3, as below.

### Items

1. **S10.** `--lease fence` fences only `build` (`tools/unattended/unattended.sh`), and the driver is not in
   §4 Files touched. Keep S10 (the M3 decision): add the driver to §4, and spec the `unit` fence and
   `run_build_push`'s use of it against the driver as it stands at HEAD.
2. **S15.** `GOV_HARNESS_TABLES` is defined in `tools/runtime/harness.py`, and govkit reads the runtime kit from its
   own install (`upgrade_steps.resolve_skill_home`). Re-read the finding against the tree:
   - If the finding no longer holds, drop S15 and AC15 and say why in §9.
   - Otherwise, re-spec the plant against the path that holds the table, naming it in §4.
3. **S47.** The door's namespaces are spelled in the `gov_ref_sh` block, which has five byte-identical copies:
   `tools/lib/gov-ref.sh`, `tools/unattended/unattended.sh`, `tools/run-gates/post-merge.sh`, `gov-claim.sh` and
   `bindings.sh`, each at its path at HEAD. List all five in §4, and state that the change lands in every copy,
   with the gate that keeps them identical named in §7.
4. **AC43.** The render is 11495 bytes, at its gated limit row. Check 25 requires the playbook literal
   `there is no machine half`, so 10240 cannot be met. Amend AC43 to the gated limit row the size gate reads,
   naming that row.
5. **Edits to CLOSED specs.** Every rev bump the spec asks of a CLOSED spec is dropped, because a CLOSED spec is
   frozen (P19). This covers S9, S11, S12 (specs 16 and 47), S15 (14), S16 (40), S17 (23), S19, S21, S26, S27,
   S28 (9 and 11), S32, S33, S38 and S46 (10). Each item's own code change stands. The §9 revision line lists the
   dropped sentences, and the correction stays on record in spec 79 itself.
6. **The node salt.** S7 renamed the salt's secret target, so an adopter's salt stored under the old
   `gov-node-salt` target is no longer read: its digests change at the first salted use. Add an item that carries
   the old target to the new one additively, as an upgrade step (the `[core]` practice: data changes additively,
   with defaults and an upgrade step). Name the step and its kit's `[[upgrade]]` row in §4, with a criterion
   that observes an old-target salt read back unchanged.
7. **Stale comments.** `runtime returns block parity` comments in `tools/workflows/*.js` still describe the hold
   S8 replaced. Add the files that carry them to §4, with a criterion that greps them away.
8. Mark which items the first pass built, so the second pass builds only what remains. Bump to rev-8 dated
   2026-12-16, keep the status INPROGRESS, move the base to `35022dc27`, and record the revision in §9 citing
   this brief. Write any fork in §8, resolved under M3 in the mark grammar
   `RESOLVED (agent, 2026-12-16, delegated)`.

### Acceptance

The following checks pass over spec 79:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-79.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-79.md` exits 0.
- `grep -n "takes a rev bump" memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-79.md` prints nothing outside §9.

### Gates

The spec-token checker and hygiene check 12, over spec 79. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to any other spec.
- No change to an item the first pass built, beyond marking it built.

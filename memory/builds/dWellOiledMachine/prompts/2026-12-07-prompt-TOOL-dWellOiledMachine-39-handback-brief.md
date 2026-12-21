**Serves:** journal TOOL-dWellOiledMachine-39
**Caused-by:** TOOL-dWellOiledMachine-39

# Brief: dWellOiledMachine's build run amends spec 39 after its hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 39's builder built and verified its unit, then handed it back uncommitted (run wf_566baf1c-647): the
unattended driver's dispatch check refused the pass's widening because `tools/check-spec-tokens.py` reds spec 39,
whose §4 Files touched names `tools/runtime/bindings.sh`, tripping the guard of the leg `runtime bindings fixtures`
that S10 creates, while §7's leg line does not name it. The builder's pass is saved and will be re-applied, so the
spec must state what that pass needed. Amend spec 39 so its next dispatch declares every path its commit carries
and its text matches the code its pass verified.

### Items

1. §7 Gates: name the leg `runtime bindings fixtures` on the leg line, beside the legs already named.
2. §4 Files touched: add the paths the commit hooks required, each with the reason:
   `memory/guides/SESSION-KICKOFF.md` (the manifest's last-audit re-stamp, since `tools/gate-legs.json` is a watched
   file), `memory/map/features/runtime.md` (the dossier claim of the new gate-legs key), and the codebase map's
   renders `memory/map/generated/inventories.json`, `memory/map/generated/MAP.md`,
   `memory/map/generated/CARDS.md` and `memory/map/generated/symbols.json`.
3. S9 and AC9: name every inline block each carrier holds. `gov_ref_sh` travels with `gov_feed_sh` and
   `health_log_sh`, and `tools/runtime/bindings.sh` also carries the `resolve_python` block; `commit_trailers_py`
   travels with `resolve_kit_dir`, `git_env_leaks_py` and `remove_tree_py`. Parity rows match by marker, so no new
   row is added to the parity table; only the comment naming the carriers changes.
4. AC8: its command uses a slug the lander's slug grammar admits, such as `fxFix`, since `fx` is refused before any
   carry line prints.
5. S9: the runtime kit's descriptor already claims both new files through its `[[files]] include = "**"` row, so S9
   says nothing is added there.
6. §8: record the fork the builder raised. `Gov-Act` is not in `commit_trailers`' floor keys, so an install that
   has the runtime kit and not the playbook kit refuses the key and every landing. Resolve it by the fork rule,
   `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, with its options and the pick,
   and carry the pick into the scope or the non-goals.
7. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
8. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number; pin every figure
   with (PINNED 2026-12-07) or DERIVED.
9. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 39 reads one revision higher with `runtime bindings fixtures` on its §7 leg line, the hook-required paths in
§4 Files touched, S9 and AC9 naming every carried block, AC8 on an admitted slug, the trailer-key fork recorded with
its resolution, and both commands under Gates printing no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 39. No change to its design beyond the defects and the fork named here.

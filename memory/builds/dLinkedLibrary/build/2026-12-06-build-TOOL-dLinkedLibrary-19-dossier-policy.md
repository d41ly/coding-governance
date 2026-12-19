# policy — the dossier's prose, moved from memory/map/features/policy.md

**Serves:** research TOOL-dLinkedLibrary-19
**Caused-by:** TOOL-dLinkedLibrary-19

There was no single answer to "what is this repository's policy" (`gap-spine-06`): owner switches
sat in kit confs, gate environments and a bash `KEY=value` parser copied into several hooks. This
kit is where the answer lives. It lands dark: no consumer reads the file until later dGroundRules
units re-point each one.

## Constraints & why

**The catalogue IS the schema, and it is the design's table row for row.** Every row of the design's
`[policies]` table is one `[[key]]` row, in the table's order, with its name and owner verbatim, so
the acceptance probe can compare the two files directly instead of trusting a hand transcription.

**Deny by default.** A member outside a closed list is refused even where the design admits "or a
registered" member, because no registry exists yet; the row's `registry` keeps the design's words
for the build that adds one. Admitting any string would loosen every such key before a registry
could vouch for it.

**File keys are segment tuples.** A quoted TOML segment such as `budgets."AGENTS.md"` carries a
dot, so a joined-string compare would split it. An exact name outranks a placeholder.

**The summary list only shrinks, against the landed revision.** A row with no summary or usage
must be listed, and `lists --check` also reds a row the list at the compare base did not carry, so
a new undocumented key cannot be waved through by listing it beside itself. The compare base is the
map kit's rule, copied because a kit may not import a sibling: no fetched remote ref is no base, and
a list absent at the base is no comparison rather than an empty one.

**Every arm prints its population, and zero is red.** An arm that read nothing cannot pass, and the
fixture asserts each planted break reds NAMING the planted key, so a red for another reason is
`WRONG`, not a pass.

**The mirror is read from the landed blob, pinned by blob ids.** A hook reads
`.governance/policy.json` only through `policy-mirror.js`, from the landed revision's blob, and only
while the recorded blob ids of the policy file and the catalogue match that revision; a hand-edited
working-tree mirror changes nothing a hook enforces. Every landing regenerates it.

**Kit paths are derived, never spelled.** The fixture places its copy at the kit's own path in its
repository, read from git, because a literal kit segment is wrong at any other install prefix.

## Shared seams

- `resolve_remote` — the remote ladder, inlined byte-identically from `tools/lib/resolve_remote.py`
  and held to it by the resolve-python parity arm.
- `resolve_compare_base` — the map kit's compare base, copied rule for rule because a kit may not
  import a sibling.
- `resolve_read` over one `read_revision` read — the reader's one composition of the resolution
  order and the invalid-file branch; `resolve` and `render_mirror` both call it.
- `ARMS` and `CASES` in `check_policy.py` — the seams the later dGroundRules units fill with their
  arms and fixture cases.

## Gaps

- The value check reads one key at a time: a cross-key rule the design states in prose, such as a
  round count held at or below `review.max-rounds`, is its owning build's to check.
- Names the design spells as a value and as a table at once, such as `leases` and
  `leases.granularity`, cannot both be written to one TOML file; their owning builds decide how.

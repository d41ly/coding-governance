# Brief: unit 178, an offer loads code from gov's own kits alone

**Serves:** journal DEPL-dShippedRelease-178
**Caused-by:** DEPL-dShippedRelease-16

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26, whose mandate is the build README at BASE.

## The brief

### Goal

The closing diff review's round 1 confirmed a BLOCKER, item B1 of `memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md`. The build method's diff-exit rule promotes a BLOCKER to a unit of its own whose mechanism closes it. This unit is it. An unattended offer imports and runs a Python module that the adopter's own playbook kit names, on gov's machine and with the owner's rights.

### Items

1. Write spec `DEPL-dShippedRelease-178`, a new file of the build's `spec/` folder dated 2026-12-30, ordered directly after the last unit of the build, Tier-2, status SPECCED, base `3b68c1862b`. Follow the header shape of `DEPL-dShippedRelease-144`, a unit added to this build by a review.
2. Its one mechanism: under an offer, `REPORT_PROGRAM` of `tools/govkit/offer.py` loads extractor and `rows` modules from gov's own playbook kit alone. The adopter's `namespaces.toml` and `kinds.toml` are read as data, and a `rows` value is admitted only where gov's own registry holds it, because a module name can carry a path and a pinned directory alone does not close the class. Read `read_offer_composition`, `tools/playbook/overlay_rows.py#load_extractors`, `tools/playbook/tag_index.py#resolve_extractor_module` and every other place where that program opens a file of the adopter's tree, at HEAD.
3. State what an offer prints for an adopter whose own row names a module gov's registry does not hold: the composition is said to be unread for it, by name, and the offer still goes on or becomes an `order`. Decide which, with the reason.
4. Acceptance: a canary case in `offer.py` over a tree with kinds and an overlay, whose `namespaces.toml` names a module beside it that writes a canary, and a second one whose `rows` value carries a path. Neither canary exists after an offer, and an adopter whose registry matches gov's still gets its composition line.
5. `derive_offer_census` walks each module `REPORT_PROGRAM` imports, so a later import of adopter code goes red, and the guard of the leg `offer selftest` names the playbook kit.

### Acceptance

- The spec is written with status SPECCED, and each `[section.scope]` item is observed by a criterion that is false on today's tree.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no suite runs.

### Non-goals

- No edit to any CLOSED spec, and no edit to `tools/`, `help/` or a record.
- Findings H1 to L3 of the same review, which fix passes take. One of them, over `DEPL-dShippedRelease-78`, changes `derive_offer_disposition` and the offer's report in this same file, and lands first.
- Confining the process an offer starts, by a sandbox or another user: the mechanism here is that no adopter code is loaded.

### Limitations

- Write that one spec alone. Do not commit: the main loop commits it with its records.
- Section 8 holds no open question. A fork is resolved there with its reason.
- Section 7 declares each new arm on a `New arm:` line and names each leg the written paths trip.
- A spec states no bare figure: pin it with a commit sha or the word PINNED on its line.

### Reuse

The canary cases `offer.py` already holds, `build_step_env` for the environment, and the allow-list `resolve_extractor_module` gives gov's own registry.

---
slug: aPortableWarden
node: a
opened: 2026-07-13
streams: tooling
roster: TOOL
ids: TOOL-aPortableWarden-1
status: WONTDO
---

# aPortableWarden — the worktree-guards kit (parked spec)

A spec that was sitting STAGED and uncommitted in the primary tree when the flatten landed. It was
preserved and moved into `builds/<slug>/`; its content is untouched. The `status:` key is authored
because the spec predates `SPEC_FORMAT_CUTOFF` and carries no parseable status header, so nothing is
derivable — see `memory/HYGIENE.md` check 9.

Retired unbuilt on 2026-12-24, on the owner's request. The push-main kit ships `.githooks/pre-commit` with the
primary-tree branch guard, and `check-wiring.sh --fix` installs the hooks out of the tree and sets
`core.hooksPath`. Two parts have no successor: the `new-stream` bootstrap script, which
`WIRE-INTO-PROJECT.md` leaves to the adopter, and the `post-checkout` alarm.

<!-- roster:units -->

*No unit is planned beyond this build's tracked specs.*

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** WONTDO · 0 unit(s) · node a · opened 2026-07-13 · streams tooling
ids TOOL-aPortableWarden-1

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 0 bound to this build, across 1 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: none — every unit id has one.

Ids whose spec moved past its audited revision: none — 0 of 0 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

*No spec under this build declares an `order` verb; the build order is whatever its authored plan states.*
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| card ref | `refs/gov/builds/aPortableWarden/card` |
<!-- /gen:build-routes -->
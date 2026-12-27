# TOOL-dIndexedDesign-3 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-3
**Caused-by:** TOOL-dIndexedDesign-3

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `6f74c84af4` with the pass's edits in
place. The driver criteria ran through a probe of the builder's own, a scratch repository with a bare remote and one
build, which ran the lines this pass adds to `unattended.test.sh`; every assertion held.

**Evidences:** TOOL-dIndexedDesign-3
- AC1 — `unattended.sh --preflight` over a prompt-mode build — `owed` committed on the pushed run branch alone printed
  `not owed (opt-in)`; landed on the default branch, `opted in by policy review.design: owed`. `read_design_review` with an
  empty revision printed the `review.design unread` line and answered `opt-in`.
  Note, TOOL-dIndexedDesign-38 S3: `check_spec_audit_declared` reads the same opt-in in the same order for a Design exit under `with-spec-audit`.
- AC2 — `unattended.sh --close` after `owed` landed past the pinned BASE — `specs-audited — not owed: the spec audit is
  opt-in`, and no check 53.
- AC3 — `unattended.sh --preflight` over a default branch whose one policy file is invalid TOML — check 55 naming
  `review.design` and the `breakpoints: refused` line; with the key unset, and with no file, `not owed (opt-in)`.
- AC4 — `unattended.sh --preflight` over a `spec-audit:` README, prompt mode on the second anchor and slug mode on the
  local one — both check 89 texts name `review.design` in `.governance/policy.toml` beside the two older routes.
- AC5 — `handoff.py stage-efforts` over a copy of the kits with the key `max` — `max` for `specFinder`, `skeptic` and
  `synthesis` in `spec-review` and `spec-write`, the house levels elsewhere and in all of `closing-review`; with
  `roles.effort.spec-review.skeptic` at `low` beside it, `skeptic` read `low`.
- AC6 — the same copy, no key — `stage-efforts spec-write` printed the bytes the resolver of `6f74c84af4` prints there;
  `turbo` exited 1 naming the key and `low medium high xhigh max`, and `low` exited 1 naming the floor.
- AC7 — the three `grep -c` counts — the effort literal once, the opt-in literal once, `"policy"` in the unattended kit's
  `requires`; `check_policy.scan_reader_keys` holds both keys.
- AC8 — `grep -c` over the roles README, the verbs template, its render and the policy page — each names
  `review.design.effort`, the page says `default-branch side`, and the render equals its template.
- AC9 — `python tools/loop/breakpoints.py --fixture --plant list-pinned-rev` — held: at the pinned revision no spec audit
  is listed and the `three-gates` owner gates are, at the landed one both. `unattended.sh --plan` printed the same
  breakpoint lines before and after the landing.

Staged breaks the builder saw red over driver copies: `--rev=HEAD` in `read_design_review`, `derive_conf_rev` printing BASE
for a `run-branch`, the `--rev` dropped, the list sites passing none, and the driver and the resolver of `6f74c84af4`.

Owed to the close: the legs of the spec's Gates section, the RED-first reading of the three `New arm:` lines, and the
closing of ask TOOL-dIndexedDesign-21, which S8 answers.

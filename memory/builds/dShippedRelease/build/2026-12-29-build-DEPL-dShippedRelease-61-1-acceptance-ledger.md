# DEPL-dShippedRelease-61 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-61
**Caused-by:** DEPL-dShippedRelease-61

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon. AC1 and AC2
were seen by one case of the receipt step's own fixture, which clones a scratch gov under the temp folder, tags it there and pushes
nothing. The arm of the deployer suite was called alone, as a function.

**Evidences:** DEPL-dShippedRelease-61
- AC1 — `python receipt_schema_5.py --fixture --case tagged-clone` — the clone's HEAD is one commit past an annotated tag. With
  `GOVKIT_INSTALL_FROM` unset, `apply` exits 2, names the tag and the variable, and leaves the target clean. The same run with a bogus
  value in the caller's environment reads the same, since the case takes the variable out for its own children.
- AC2 — `--case tagged-clone` — with `GOVKIT_INSTALL_FROM=any-commit` the same `apply` exits 0 over a target whose committed policy
  says `release-tag`, prints the `by GOVKIT_INSTALL_FROM` line once, and the receipt holds `install_from` `any-commit` and no release. The
  value `any` exits 2, and the whole message is asserted.
- AC3 — `git grep -c GOVKIT_INSTALL_FROM` — each harness S2 names prints at least 1, and so does `codex_targets.py`, the one harness
  the census of section 4 adds.

**The harnesses over a tagged gov.** A scratch clone of this repository took this change as an untagged commit past a planted tag, the state
every landing is in after the first cut. There `matrix.run`, `docs_leg.run_page_commands` over the two pages S2 names and the policy
kit's `adopter-fresh-target` case installed, and none left the variable in the process that called it. `stale_edges.py --plant order`,
`codex_targets.py --case trust-unchanged` and `upgrade_steps.py fixture rollback-update --plant read-only` build a gov of their own, with
no tag, and still install. The apply line of `adopt-run-gates.test.sh`, run by hand, wrote its files and then queued behind other bars of
this machine for its own runner, so that run was stopped and its exit was not read. `upgrade_walk.py` was compiled and not run.

**Seen red.** With the assignment cut, `matrix.run` exits 2 with the refusal, and both pages of `docs_leg.py` red.
`check_install_override` fails on the environment of its own process where `main` did not set the variable.

**Ask DEPL-dShippedRelease-170.** `arm_reader_coverage` over this tree reads `release.env.<environment>.engine`, `.verify` and `.production`,
and reports no finding. A planted `release.env.<environment>.bogus` does not read, and nor does `.production` once its one call is cut.
The case `reader-template` holds a template whose third key no call reads, and it reds on that key alone. With `scan_template_keys` made to
answer nothing, the case is wrong.

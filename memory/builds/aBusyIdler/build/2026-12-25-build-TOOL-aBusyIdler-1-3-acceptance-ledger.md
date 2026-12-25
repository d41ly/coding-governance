**Serves:** log TOOL-aBusyIdler-1
**Caused-by:** TOOL-aBusyIdler-1

# Acceptance ledger — TOOL-aBusyIdler-1, the fix pass after round 2 of the closing review

Node `a`, 2026-12-25. Observed by the builder over `0fd336a3c7` and this pass's changes, before its commit. It
answers the two criteria whose text this pass moved. The other seven stand on the first two ledgers: the verb
does not change, and the one change to code is a case of its fixture.

**Evidences:** TOOL-aBusyIdler-1

- AC1 — `cmp` — it found `memory/guides/UNATTENDED-VERBS.md` equal to `tools/unattended/VERBS.template.md`, after
  `adopt-unattended.sh` rendered it. The `grep` found three lines, 1520, 1535 and 1563, all in the section
  "While it runs".
- AC3 — `grep -n -A 20 "A unit with nothing left to build" help/parallel-passes.md` — the section still names the
  acceptance ledger, the missing `Pass:` trailer and the record surface.

## The acceptance of the fix brief

A direct probe called `write_spec_fold` and `read_unfolded_records` over a scratch spec at rev-1, outside this
repository, with one `spec-to-code` record and one `spec-revised` record of additive risk:

| Call | Exit | The spec | What `read_unfolded_records` names after it |
|---|---|---|---|
| both records in one call | 1 | as it was | the `spec-to-code` record |
| the `spec-revised` record alone, first | 0 | moved to rev-2 | nothing, though the other record is not folded |
| then both records | 2 | as it was | nothing |

- The template, its render and `help/parallel-passes.md` state the set rule, each in no more bytes than before. A
  search for `spec-to-code`, `Hand-off` and "folded by" over the Markdown files of `help`, `memory/guides` and `tools`
  finds no text that sends each record to a folder by its own line.
- No case of `check_fold_plant` passed one record of each hand-off in one call. The case
  `spec-writer, one of each hand-off` is new: it asks for exit 1, the `spec-to-code` record named, and every spec as
  it was.
- The same call was made on a copy of the module that routes only where every record is declined. It exited 0 and moved
  the spec, so the new case is red there. The probe made the call of the case, and did not run the case itself.
- Owed to the main loop, because a builder runs no gate and no suite: the case inside `--fixture --plant fold`, which the
  `memory hygiene` self-test calls, and the legs `docs`, `unattended skill wiring` and `kit/dogfood doc parity`.

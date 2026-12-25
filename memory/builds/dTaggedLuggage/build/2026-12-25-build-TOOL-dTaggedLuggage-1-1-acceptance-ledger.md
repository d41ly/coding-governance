# TOOL-dTaggedLuggage-1 — acceptance ledger

**Serves:** log TOOL-dTaggedLuggage-1
**Caused-by:** TOOL-dTaggedLuggage-1

One builder pass over `a0e3134caf` on 2026-12-25, node d. No merge bar, self-test suite or gate leg ran in it but the
naming lexicon. Each probe was cut from the spec's section 6 as it stands and run from the repository root, first with
the writer of `0561beeb` in place and then with the unit's.

**Evidences:** TOOL-dTaggedLuggage-1
- AC1 — `gen_build_index.py --print-bindings` — first reading only. Red: with the base writer in place both the `base`
  and the `unit` reading named `2026-12-25-build-TOOL-dUncutBrief-1-role-metrics.tsv` with
  `no Serves line in the first 12 unfenced lines`. Green: `base` still named it, `unit` named nothing, and `note` named
  the Markdown note alone. `git status --porcelain` read the same before and after. OWED to the main loop: the
  `READ=check` reading, which runs `check-memory-hygiene.sh --only 21`.
- AC2 — `write_role_metrics` — red: `red ['fresh', 'older', 'no-columns', 'empty', 'grown', 'aside']`. Green: `ok []`.
- AC3 — `write_agent_ledger` — red: `red 65 [] False`. Green: `ok 65 [] True`, so no ledger's byte or note moved.
- AC4 — `python -B - tools/roles/adopt-roles.test.sh tools/roles/handoff.py` — red, with `WRITER` a copy of the base
  writer under arm 67 as changed: `held 1`, `rows 0`, `two 1`, `unread 1`. Green: all four at 1.
- AC5 — `grep -n 'Serves' tools/roles/README.md help/roles.md` — red: no hit sat in either page's metrics paragraph.
  Green: one hit in each, and both paragraphs say that the file opens with the two lines and is committed as written.

**The new arm.** Arm 30, `check_metrics_file_arm`, was called alone in process, outside the self-test: eight
assertions, none failing with the unit's writer, and `fresh`, `older`, `no-columns`, `empty`, `grown` and `aside`
failing with the base writer. Its red and green under `render_agents.py --selftest`, and the seen-red record, are owed
to the main loop. The roles adopter self-test was not run and stays owed to the owner's typed `slow suites:`.

**The fix pass.** One builder pass over `230807b3c6` on 2026-12-25 answers M1 and M2 of the round-1 closing review.
`check_metrics_file_arm` gained the cases `causeless`, `body-binding` and `serveless` over the metrics writer, and
`ledger-fresh`, `ledger-grown`, `ledger-causeless` and `ledger-serveless` over `write_agent_ledger`. `handoff.py` did not
change. The arm was called alone, in process, over a patched copy of `handoff.py` held in memory. With the writers as they
stand no case fails. Every break below failed no case of the arm as it stood before the pass.

| Break staged in memory | Written for | Cases red |
|---|---|---|
| the cause insertion suppressed where a Serves line exists | `causeless` | `causeless`, `ledger-causeless` |
| the whole text handed to `set_binding_lines` by the metrics writer | `body-binding` | `body-binding` |
| a cause line inserted whenever the Serves line is absent | `serveless` | `serveless` |
| `text = old` in the ledger writer | `ledger-grown` | `ledger-grown`, `ledger-causeless`, `ledger-serveless` |
| an empty string for the ledger's new head | `ledger-fresh` | `ledger-fresh` |
| the `# ` prefix forced inside `set_binding_lines` | the four ledger cases | those four |

With the writers of `0561beeb` the cases red are `fresh`, `older`, `no-columns`, `empty`, `grown`, `aside`, `causeless`,
`body-binding`, `serveless` and `ledger-serveless`. The run of `render_agents.py --selftest` over the changed arm is owed
to the main loop.

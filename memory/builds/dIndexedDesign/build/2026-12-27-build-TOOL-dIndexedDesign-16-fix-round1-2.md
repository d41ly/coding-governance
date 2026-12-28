# TOOL-dIndexedDesign-16 — the closing review's round 1, what the two halves left: the observations

**Serves:** log TOOL-dIndexedDesign-16
**Caused-by:** TOOL-dIndexedDesign-16

Every observation is the builder's, on 2026-12-27, node d, over this pass's tree at base `f5f799a069`. No suite and no gate leg ran.
The spawn-idiom scan is a leg, which a role agent may not run, so its verdict over the two files is the main loop's to take.

- **The repeated character** — `tools/unattended/check-playbook.test.sh` sets it once by `printf -v`, and the substitution over
  `printf` is gone. The two spellings gave one string.
- **`render_set_identity`** — `tools/unattended/lib-unattended.sh#render_set_identity` trims in the shell and hands `sort` its lines, so no
  variable is piped. Its output and its exit code equalled the parent's over a table of lists, empty, blank, unsorted, spaced, with a
  carriage return and with a glob, in the C locale and in another.
- **The planner prompt** — `unit.harness.plan-streams.planner.p2` says one `foreign` line per other build, with its overlaps and the
  unacknowledged ones counted, which is what `tools/memory-tree/plan_streams.py#run_context` prints. Read against that function.
- **The carriers' comment** — `tools/lib/resolve-python.test.sh` names `design_lib.py` too. The rows `run_bounded_py` and
  `run_tree_kill_py` find that file by its markers, and each of its two blocks equalled its canonical through the suite's own
  extractor, `tools/lib/region.sh#print_block`.
- **M5, the promoted blocker** — the audited hand-out names each unbuilt unit a promoted blocker is about and who took the blocker,
  orders its spec bumped and lists it in the reading. The bump's line cites the audit's record beside the promoted unit, since
  `tools/memory-tree/design_lib.py#check_audit_fold` takes a revision for the audit's own by that citation. With no `disposal`
  declared, the hand-out says to read the units from the report. The `CV16` group of `tools/workflows/unattended-build.test.sh` was cut
  out and run alone: green over the tree, red over the parent's render on each row that asks for a bump. The row of a built unit,
  whose spec is frozen, went red with that one test taken out. Recorded as deviation 680.

Each template's render was compared with it: `render_playbook.py --render-scope messages` for the prompt, and the token substitution,
first shown to reproduce the parent's two renders from their templates.

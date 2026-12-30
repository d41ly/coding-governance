# DEPL-dShippedRelease-144 deviation 1360 — the path fold asks for the toplevel, and off Windows keeps the case of a path with no drive

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-6` [2 S14, S15 and S28, 6 AC8 and AC9, 4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** `derive_report_path` takes two arguments, the copy is made after the shape test, and each refusal prints its bare text.
- **After:** It takes the toplevel as a third, which a relative `base_dir` is taken from. The bytes are judged where they stand and copied once every check let them by, and a filing that raises takes the copy away. Each line goes on with the path, and the one of the shape test names the folder to use. The two platforms are planted by `os.name` in one table.
- **Cause:** builder discovery
- **Reason:** A copy of a report that is then refused would stay in the reviews folder with nothing to dispose it. The function asks no disk, so the toplevel has to be given.
- **Evidence:** `tools/loop/deploy_items.py#derive_report_path`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written

# TOOL-dWellOiledMachine-1 leg-tail 6 — every held leg is budgeted, every budget row resolves failed in run unattended-179788218809434812073-633

**Serves:** leg-tail TOOL-dWellOiledMachine-1

- **Leg:** every held leg is budgeted, every budget row resolves
- **Hash:** 201f1c5c486d2bb6489e945114e6f90e6a627fc3
- **Run:** unattended-179788218809434812073-633
- **Sha:** 21039b2d18e5bff92f57d0f17a1b0b520c481415
- **Cause:** run:dWellOiledMachine

```
# run-gates | leg every held leg is budgeted, every budget row resolves | exit 1
run-selftests: a loop-kit row's plants=<n> token does not match the plants its module runs — re-price the row over every plant, then set the token:
  row 'loop position fixtures' carries plants=49, and tools/loop/position.py's PLANTS holds 51 plant(s) once imported, the count its self-test runs
  plant tokens graded 22 row(s), 1 finding(s)
```

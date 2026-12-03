# TOOL-aLoweredFloor-12 widen 3 — shell-role widened

**Serves:** widen TOOL-aLoweredFloor-12

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.sh`, `.githooks/pre-push.test.sh`
- **Reason:** the owner's answer of 2026-12-03, 'Widen both', to widening the two rows left red after unit 12: run-gates.sh measures 3939 (3894 at the build base d6688718, row 3802; unit 12 moved 33 lines to Python and what remains is process control or main's) and .githooks/pre-push.test.sh measures 2666 (2665 at the base, row 2623; 42 lines are main's and 1 is unit 12's fixture copy of pass_legs.py), both DERIVED by sh_hygiene.py --shell-role --measure at 8052a851; each row is set to its measured count
- **Caused-by:** TOOL-aLoweredFloor-12

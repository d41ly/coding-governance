# Spec brief — TOOL-aForeignRunner-1: a cause this clone cannot know is not judged, and is said

**Serves:** research TOOL-aForeignRunner-1
**Caused-by:** TOOL-aForeignRunner-1

Evidence: `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-1-causes.md`. A claim about code here is a pointer: the code wins. Tier-2, one mechanism.

## Settled

- The seam is `check_cause_target` and its three grading callers in `tools/memory-tree/record_causes.py`: `check_causes`, `read_drained_roots` and `derive_reached`'s `check_native_root`.
- A native cause (`CAUSE_NATIVES`: `intake-key`, `act`, `session`) that the resolver prints resolves, as today, in any clone.
- One it does not print is a red only where this clone could know: it holds at least one `<git-common-dir>/gov/session-bindings/*.md` whose `node:` line reads the build's node, the first letter of the slug of the build whose README, claim or record names the cause. One rule for all three classes.
- Anywhere else the cause is NOT JUDGED: no `causes` red, and it roots what it caused in the orphan walk, so no orphan follows from it. `--check` prints one line per such cause, naming the file, the class and the id, and one count line that prints at zero too. The count line says why: this clone holds no session binding of node `<x>`.
- An id no class's pattern matches stays red everywhere, and so does a README that names no cause.
- The record door (`build_records.py`, which calls `check_cause_target` when it writes) stays strict: a writer names a cause it can resolve.
- The refusal's present words stay for the red.

## To settle in the spec

- How the unjudged answer travels from `check_cause_target` to the graders without the door seeing it.
- The arms: plants in `record_causes.py --fixture`, beside `made-by-not-local`, and their asserts in `check-memory-hygiene.test.sh`. At least: no binding of the build's node, green with the line and the count; a binding of the node without the session, red; another node's bindings alone, green with the line; a malformed id, red in every case; the README's records no orphans where it is unjudged.
- The module docstring, the kit README and any help page that states the rule.

## Not in this unit

`check_act_binding`, which grades `Made-by` through the runtime kit, and any fetch.

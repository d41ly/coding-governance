# Fix brief: two names and one folder of unit 25's step fixture

**Serves:** research DEPL-dShippedRelease-25
**Caused-by:** DEPL-dShippedRelease-25

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs over `171fbb84a1` name both items.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-25`, which is built at `bb7da1b35c` and merged into the run's branch: repair the two findings below in one commit, and nothing else of the spec.

### Items

1. **`lexicon naming predicates` is red, two names over its pin.** `commit` and `commit_target` in `tools/govkit/steps/receipt_schema_5.py` lead with a word the declared verbs do not hold. Rename each with a verb `python tools/lexicon/lexicon.py --suggest <name> --as py.function` accepts, at its definition and every call. The pin in `.lexicon.conf` stays where it is.
2. **`install-prefix (shipped surface)` is red, one spelling.** `build_old_receipt` in the same file writes `"prefix": "tools"`. A shipped file, a fixture included, spells no tool root: take the value from the fixture's own constant or from the folder the module resolves, as its other cases do. Read the whole file, and whatever else this unit added under `tools/`, for a second.

### Acceptance

- `python tools/lexicon/lexicon.py --offenders` names no function of `tools/govkit/steps/receipt_schema_5.py`.
- `git grep -n '"tools"' tools/govkit/steps/receipt_schema_5.py` prints nothing.
- The step's fixture cases that call what you changed hold, run one at a time, and the receipt written by the older engine still walks up, back to its own bytes, and up again.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`. Where a hook refuses you a checker, say its verdict is owed and do not work around it.

### Non-goals

No other unit, no spec edit, no push, no merge. `.governance/install.json` stays as it is.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-25`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- A record states no bare figure: pin it with a commit sha or the word PINNED on its line.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.

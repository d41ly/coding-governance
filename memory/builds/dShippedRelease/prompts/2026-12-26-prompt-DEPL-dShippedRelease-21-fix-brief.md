# Fix brief: unit 21's two pass-leg reds

**Serves:** research DEPL-dShippedRelease-21
**Caused-by:** DEPL-dShippedRelease-21

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs over `9e86647ec9` name the findings below.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-21`, which is built at `9e86647ec9`: repair the two findings below in one commit, and nothing else of the spec.

### Items

1. **The leg `docs` is red.** `entry:govkit` and `entry:lib` are anchored on no page under `help/`. Anchor both where `help/kits.md` states what a not-installable entry is, in the anchor grammar the other entries use, with the sentence a reader needs. Do not list them in `memory/project/docs-undocumented.txt`.
2. **The leg `shell hygiene (a loop fed by a command substitution)` is red.** `tools/lib/resolve-python.test.sh` holds one more loop fed by a here-string over a variable set from a command substitution than its registry row declares. Rewrite the loop this unit added in the form the check asks for. Do not raise the row.

### Acceptance

A probe that calls the docs scan's own function over the changed page finds both anchors, and the scan of the changed suite finds the count its row declares. The rewritten loop's arm still reads red on its staged break and green without it, its lines run alone.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, and no kit's `adopt-*.sh --check`.

### Non-goals

No other unit, no spec edit, no push, no merge. `.governance/install.json` stays as it is. The shell-role rows are the main loop's: leave `memory/project/shell-role.txt` alone.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-21`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.

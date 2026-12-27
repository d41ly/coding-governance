# Second fix brief: the lost-race arm's loop reads a file

**Serves:** research DEPL-dShippedRelease-56
**Caused-by:** DEPL-dShippedRelease-56

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs over `8c412ffc4e` name the finding below.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-56`, whose first fix is `e09b2acf97` on the run's branch: repair the one finding below in one commit, and nothing else.

### Items

1. **`shell hygiene (a loop fed by a command substitution)` is red, one site.** In `tools/lib/resolve-python.test.sh`, the arm that grades how `write_gov_ref` reads a lost race feeds its `while read` loop from the heredoc `LINES`, inside the command substitution that fills `gl_got`. Write the ten status lines to a scratch file under the arm's own directory `$gl` first, and feed the loop from that file. Keep the ten lines, their order and the expected string as they are, `$ref` still expanding to the ref under test. Add no row to a registry.

### Acceptance

- The arm's own text, run outside the suite, prints the ten exits it expects on the canonical block and on the inlined copy.
- The scan behind that leg, called on that one file, names no site there, or its verdict is said to be owed.
- The file's code lines do not grow by more than two.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`.

### Non-goals

No other file, no spec edit, no push, no merge. The size rows are the main loop's.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-56`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.

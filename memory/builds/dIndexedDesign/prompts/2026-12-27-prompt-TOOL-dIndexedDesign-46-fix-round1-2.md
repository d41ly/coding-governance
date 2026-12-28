# Fix pass — dIndexedDesign: the closing review's round 1, the red its pass legs found

**Serves:** research TOOL-dIndexedDesign-46
**Caused-by:** TOOL-dIndexedDesign-46

## The brief

### Goal

Repair the one red the pass legs found over this unit's half of the round's fix pass.

### Items

1. The `install-prefix (shipped surface)` leg reds on two lines of `tools/check-spec-tokens.test.sh`, the `bd_said=` and `bd_want=` assignments of the new `--bundle` block. Each spells a kit path of the scratch repository as a literal. Derive both from a variable holding the scratch tool root, so no line spells a kit path, and keep what the arm asserts.

### Acceptance

- The `install-prefix (shipped surface)` leg's own command, whose argv `tools/gate-legs.json` holds, exits 0.
- The block, cut out and run alone, is green, and red with `derive_tag_bundles` returning no lines.
- Record the observations in a new record of the build's `build/` folder, bound `log TOOL-dIndexedDesign-46`.

### Gates

The naming check by the builder. No bar, no gate leg and no `*.test.sh` suite: a new arm of a suite is run alone, cut out. The pass legs run after the commit.

### Non-goals

Nothing the review or this brief does not name. No spec edit but the status flip in your own commit, no push, no merge, no kit version line, no `BACKLOG.md`.

### Limitations

- Write only under the declared write set. A gov-spec-writer edits specs of this build in the run's own tree meanwhile, so leave every spec but this unit's status header alone.
- Leave `memory/project/shell-role.txt` alone: name each shell file you grew with its measured count, and the main loop widens the rows once.
- The commit subject names `TOOL-dIndexedDesign-46` and no other unit id, and the message ends with `Pass: TOOL-dIndexedDesign-46`, the `Gov-Session:` line, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A departure from the review's Fix text takes a deviation record; its number starts at 690.
- No loop in a shell file is fed by a here-string or heredoc over a command substitution, or over a variable assigned from one; a literal backtick is set by `printf -v`.
- A record states no bare figure: leave it out, or pin it on its line with a `path#symbol` or a unit id.

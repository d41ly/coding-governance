# TOOL-cFencedWalk-7 — the declared GATE_CMD is parsed, never sourced, by one reader the hook and post-merge share, and only once the runner resolves

**Status:** INPROGRESS · rev-2 · 2026-12-22 · node c · Tier-2 · base 512c937f · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-14-build-TOOL-cFencedWalk-1-1-acceptance-ledger.md](../build/2026-10-14-build-TOOL-cFencedWalk-1-1-acceptance-ledger.md) | journal | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-8 |
| [2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md](../build/2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md) | journal | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-8 |
| [2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md](../prompts/2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md) | research | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-8 |
| [2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md](../reviews/2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md) | diff-review | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-8 |

<!-- /gen:spec-records -->

## 1. Goal

The closing review of `TOOL-cFencedWalk-1..4` (round 1, H1, M1, M2) found that the declared-bar
default `TOOL-cFencedWalk-2` added evals a pushed commit's `.unattended.conf` before the hook
refuses a push of a commit that is not checked out. It also found that the hook's eval and
post-merge's key reader pick different bars on malformed lines, and that the default is assigned
even when the runner it is compared with never resolved. One parser, byte-identical in both
scripts, now reads the declaration, and nothing evaluates the file.

## 2. Scope (IN)

- **S1** — `read_declared_gate_cmd <conf text>`, carried byte-identical by `.githooks/pre-push` and
  `tools/run-gates/post-merge.sh` between `# >>> read_declared_gate_cmd` and
  `# <<< read_declared_gate_cmd` markers. It sets `DG_CMD` to the last `GATE_CMD=` value and returns 0.
  A value is admitted in exactly three shapes: a double-quoted string holding no `$`, backtick,
  backslash or `"`; a single-quoted string; or one unquoted word of `[A-Za-z0-9_./:-]`. A trailing
  ` # comment` is dropped first. The function returns 1 with `DG_WHY` naming the line for any other
  `GATE_CMD=` value, for a line naming `GATE_CMD` in another shape, and for a line that sources
  another file (`.` or `source`). An admitted line reads the same value sourcing would give it.
  Observed by AC1 and AC2.
  **Readers:**
  by name: READER NOT IN TREE until `TOOL-cFencedWalk-2` is built on this branch, which adds the
  first one: `.githooks/pre-push` `read_declared_bar`, which now calls the parser and no longer evals; `check_bar_command`'s declared arm and the default-bar block, its two callers;
  `tools/run-gates/post-merge.sh`'s default block, whose own shape loop and `read_policy_key` call
  for `GATE_CMD` it replaces.
  by value: the unattended driver, which still sources `.unattended.conf` and must read the same
  value for every line the parser admits (AC2).
- **S2** — The hook refuses the push (`bar-refused`) when the parser refuses the declaration, from
  the default block and from the declared arm alike. `post-merge.sh` refuses with exit 2. Observed by
  AC1 and AC3.
- **S3** — The default block runs only when the runner resolved (`[ -n "$GATE_RUNNER" ]`), so a
  declaration naming the runner cannot be mistaken for another bar when `GATE_RUNNER` is empty, and
  the "resolved nowhere" refusal still fires. Observed by AC4.

## 3. Non-goals (OUT)

- No change to which values `check_bar_command` admits beyond the shape refusal: the runner or the
  declared value, tracked and unmodified.
- The block is not moved below the head-mismatch refusal: with no eval, reading a commit that is not
  checked out runs nothing.
- The unattended driver keeps sourcing the file; it is the kit that owns that conf.
- No merge to main and no push without the owner's ask.

### Edges

none

## 4. Design

The parser walks the conf text line by line through a here-string, as `read_policy_key` already
does, and decides each line by shape before it extracts anything. Refusal is the default for any
line that names the key and is not a plain assignment. That is what makes "the two readers differ
only by refusing" true by construction: there is one reader. The third reader, the driver's
`source`, agrees on every admitted shape, which AC2 checks line by line against a corpus. The copy
in `post-merge.sh` exists because the hook ships verbatim and sources no kit; a parity arm compares
the two marked regions byte for byte.

### Files touched (estimate)

- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `tools/run-gates/post-merge.sh`
- `tools/run-gates/run-gates.evidence.test.sh`

### Alternatives rejected

- Moving the default block below the head-mismatch refusal and keeping the eval (review H1's first
  fix). The block would stop running a stranger's conf, but `check_bar_command`'s declared arm would
  still eval HEAD's, and M1's divergence would stand.
- Two different strict readers. That keeps the two-answers class open, which is what M1 is.

## 5. Production-readiness checklist

- security — removes an eval of repository content from the hook; no new input surface.
- perf / scale — one `git show` per read, as before.
- error / empty / loading states — an absent file and an empty `GATE_CMD=` read as no declaration; every
  unparsed shape refuses by name.
- observability — each refusal prints the line it could not apply.
- risks — an adopter whose `GATE_CMD` line has an exotic shape now gets a refusal at push; the
  message names the line and the three admitted shapes.
- testing — AC1 to AC4, each observed red first.
- migration — N/A: gov's, nc's and inCMS's declarations are all the plain double-quoted shape.
- user docs — the gate-env comment and the post-merge README paragraph name the admitted shapes.

## 6. Acceptance criteria

- **AC1** — When the hook suite pushes, with `GOV_GATE_CMD` unset, a commit that is not checked out
  and whose `.unattended.conf` line would write a sentinel file if evaluated, the push is refused and
  no sentinel exists. An unquoted `GATE_CMD=bash x.sh` declaration is refused as a shape the reader
  does not apply.
  Red when: `read_declared_bar` evals the file again (the sentinel appears; observed against the
  pre-unit hook first).
- **AC2** — When the hook suite feeds a corpus of conf lines to the hook's parser, every admitted line
  gives the value a subshell sourcing it gives, every refused line is one of the refused shapes, and
  the marked parser regions of the hook and `post-merge.sh` are byte-identical.
  Red when: the two copies differ, or a shape is admitted with a value sourcing would not give.
- **AC3** — When `post-merge.sh` runs on a sha whose `.unattended.conf` carries `GATE_CMD=bash bar.sh`
  or `GATE_CMD= "bash bar.sh"` or a line sourcing another file, it exits 2 naming the line; with
  `GATE_CMD="bash bar.sh" # the bar` it runs that bar.
  Red when: post-merge applies the unquoted line (observed against `512c937f` first).
- **AC4** — When the hook suite pushes from a fixture whose kit root resolves and whose runner does not,
  with a declaration naming the runner and `GOV_GATE_CMD` unset, the push is refused with "resolved
  nowhere under the kit root".
  Red when: the runner guard is dropped from the default block.

## 7. Gates

`pre-push self-test` · `pre-push bar self-test` · `push-main self-test` · `pre-push run-log line` · `run-gates canary` · `run-gates evidence` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `govkit selftest` · `run-gates gov canary` · `measure-legs selftest`

New arm: .githooks/pre-push.test.sh · covers AC1 AC2 AC4 · a non-HEAD push with a sentinel-writing conf, a conf-line corpus, an unresolved runner · none
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC3 · post-merge on three refused shapes and one commented one · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-13 · initial draft, promoted from the closing review of TOOL-cFencedWalk-1..4, round 1: H1, M1 (ids 2, 9, 11) and M2 (id 6).
- rev-2 · 2026-12-22 · S1's readers say that `read_declared_bar` arrives with TOOL-cFencedWalk-2, which main never received; the port onto dcfa9270 builds both.

## 10. Reuse audit

The seam is `read_policy_key`, byte-identical in the hook and in `post-merge.sh` already. The new
parser sits beside it in both and takes its comment and trim rules, plus the shape decision
post-merge's loop made. The parity arm is the shape `resolve_prefix_token`'s byte-identity gate
takes; the recall query is the one `TOOL-cFencedWalk-2` recorded.

`reuse_lookup.py "parse a declared conf key without sourcing the file"` named only conf-reader
token neighbours (`load_conf`, `read_conf`, `parse_conf`) in other kits, none of which reads a
shell conf without sourcing; the seam is the hook's own `read_policy_key`.

Recall terms used: "why does the pre-push hook default to the kit runner instead of the declared
GATE_CMD" --terms "GOV_GATE_CMD GATE_CMD declared bar pre-push default runner attribution OWN
green-at-R scratch worktree untracked INHERITED_RED"

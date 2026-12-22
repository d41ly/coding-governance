# TOOL-cFencedWalk-2 — an unset GOV_GATE_CMD defaults to the GATE_CMD the pushed tip declares, at the hook and at the post-merge bar

**Status:** INPROGRESS · rev-2 · 2026-12-22 · node c · Tier-2 · base 2b852f5f · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-14-build-TOOL-cFencedWalk-1-1-acceptance-ledger.md](../build/2026-10-14-build-TOOL-cFencedWalk-1-1-acceptance-ledger.md) | journal | TOOL-cFencedWalk-1 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md](../build/2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md) | journal | TOOL-cFencedWalk-1 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-10-13-prompt-TOOL-cFencedWalk-1-brief.md](../prompts/2026-10-13-prompt-TOOL-cFencedWalk-1-brief.md) | research | TOOL-cFencedWalk-1 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 |
| [2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md](../prompts/2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md) | research | TOOL-cFencedWalk-1 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-10-13-review-TOOL-cFencedWalk-1-2-3-4-diff-review-round1.md](../reviews/2026-10-13-review-TOOL-cFencedWalk-1-2-3-4-diff-review-round1.md) | diff-review | TOOL-cFencedWalk-1 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 |
| [2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md](../reviews/2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md) | diff-review | TOOL-cFencedWalk-1 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |

<!-- /gen:spec-records -->

## 1. Goal

`.githooks/pre-push` runs `${GOV_GATE_CMD:-bash $GATE_RUNNER}`, so a repository whose
`.unattended.conf` declares its bar as `GATE_CMD` still gets the bare runner at every push that does
not restate it. nc declares its `unattended-bar.sh`, which carries the argv appends govkit
withholds from emitted rows. On 2026-10-13 a plain push graded shell hygiene with no registry and
redded one leg, while the declared bar went green on every leg. An unset `GOV_GATE_CMD` now defaults to the
declared `GATE_CMD` at the pushed tip, vetted exactly as a set one is. `tools/run-gates/post-merge.sh`
answers the same question the same way, so both readers choose one bar.

## 2. Scope (IN)

- **S1** — One reader, `read_declared_bar <sha>`, in `.githooks/pre-push`: the `GATE_CMD` that
  `.unattended.conf` at `<sha>` declares. It reads the file in a subshell with an inherited
  `GATE_CMD` unset, as `check_bar_command`'s declared arm already does. That arm calls it instead of
  its inline copy. Observed by AC1.
- **S2** — On a default-branch push, once the kit root and `main_local` are known and before the
  default runner's reviewed-file check, an unset `GOV_GATE_CMD` takes the declared value when it is
  non-empty and differs from `bash $GATE_RUNNER`. The hook prints
  `pre-push: bar — GOV_GATE_CMD is unset, so the bar is the GATE_CMD .unattended.conf declares at
  <sha8>: '<value>'`. From there the value is vetted by `check_bar_command … declared` and recorded
  as any set value is. A declared value equal to the runner, an empty one and an absent file each
  leave the default runner in place, unchanged. Observed by AC1 and AC2.
  **Readers:**
  by name: `.githooks/pre-push` (the bar line, the default-runner refusals keyed on an unset
  `GOV_GATE_CMD`, the reviewed-file check, `bar_record`); `.githooks/pre_push_bar_selftest.py` arm 0;
  `.githooks/gate-env.sh`'s `GOV_GATE_CMD` comment; the post-merge paragraph of
  `tools/run-gates/README.md`.
  by value: `--decide`, which decides for the hook's bar and so for the declared one now.
- **S3** — `tools/run-gates/post-merge.sh` applies the same default: no `GOV_GATE_CMD` in the gate-env
  file at `<sha>`, and a `GATE_CMD` that `.unattended.conf` there declares and that differs from the
  default runner, makes that `GATE_CMD` the bar, through `check_bar_value`. It reads the file with
  `read_policy_key` and never sources it, as it reads gate-env. A line naming `GATE_CMD` in any
  other shape is refused, the way it already refuses such a `GOV_GATE_CMD` line, so the two readers
  cannot disagree silently. Observed by AC3.
- **S4** — The docs say it: `.githooks/gate-env.sh`'s `GOV_GATE_CMD` comment, the post-merge paragraph
  of `tools/run-gates/README.md`, and `post-merge.sh`'s header. Observed by AC4.

## 3. Non-goals (OUT)

- No argv-append seam for emitted gate-legs rows.
- No change to what `check_bar_command` admits: the declared value is still the only admissible bar
  other than the runner.
- No change to the branch bar `GOV_BRANCH_GATE_CMD`.
- No change to nc. Its next `govkit update` takes the hook. Its attended pushes then run its
  unattended bar, which leaves out egress gate 10 by design. nc can set `GOV_GATE_CMD`
  in its gate-env.sh to override that. Owner, at kickoff.

### Edges

none

## 4. Design

The default is a value, not a second path. Once it is assigned, every later line that reads
`GOV_GATE_CMD` sees a set bar, and the declared rule already admits it. So the refusals,
`bar_record`, the stamp candidacy and the run log follow without edits. It is assigned after the
kit root resolves, because the comparison with `bash $GATE_RUNNER` needs the runner. It is also
before the reviewed-file check, which applies only to the default runner. A tip declaring its
runner's own spelling keeps the runner, so gov's own pushes are unchanged.

The hook evaluates `.unattended.conf` in a subshell, as the unattended driver sources it.
`post-merge.sh` never sources, so it reads with `read_policy_key` and refuses a shape that key reader
would miss. The two readers can then differ only by refusing, never by choosing different bars.

### Files touched (estimate)

- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `.githooks/pre_push_bar_selftest.py`
- `.githooks/gate-env.sh`
- `tools/run-gates/post-merge.sh`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/README.md`

### Alternatives rejected

- A notice line naming the gate-env seam and no default. The owner chose the default at kickoff.
- An argv-append seam for emitted rows, so the bare runner grades nc's registry. That is a larger
  contract change, so it is not this build.

## 5. Production-readiness checklist

- security — no widening: the default can only be the value `check_bar_command`'s declared arm
  already admits, vetted by the same checks (tracked, unmodified, executed word, declared).
- perf / scale — one `git show` per default-branch push.
- error / empty / loading states — an absent conf, an empty `GATE_CMD` and one equal to the runner
  each keep the runner (S2); post-merge refuses an unreadable shape (S3).
- observability — the bar line names the default and the sha it was read at.
- risks — an adopter whose `GATE_CMD` is narrower than its runner now pushes on the narrower bar. For
  nc that drops gate 10, accepted by the owner. The bar line names it on every push.
- testing — AC1 to AC3, each observed red first.
- migration — N/A: no stored state.
- user docs — S4.

## 6. Acceptance criteria

- **AC1** — When the bar self-test's fixture is pushed with no `GOV_GATE_CMD`, first with no
  `.unattended.conf` and then with its tracked GREEN unattended bar declared as `GATE_CMD`, the first
  push is blocked by the default RED runner and the second runs the declared GREEN bar, lands, and
  names it on the decision line.
  Red when: the default is removed (the second push reads `DEFAULT BAR RAN - RED`, observed against
  BASE first).
- **AC2** — When the hook suite's fixture declares a tracked RED bar in `.unattended.conf` and pushes
  with `GOV_GATE_CMD` unset, the push is blocked by that bar and prints the `pre-push: bar —` line.
  Declaring an untracked script instead is refused, naming it.
  Red when: the default is removed (the push runs the runner instead).
- **AC3** — When `post-merge.sh` runs on a sha whose `.unattended.conf` declares a tracked bar and whose
  gate-env names no `GOV_GATE_CMD`, that bar runs. A conf line naming `GATE_CMD` in another shape is
  refused.
  Red when: post-merge keeps the runner as its only default.
- **AC4** — When `git grep -n "GATE_CMD" -- .githooks/gate-env.sh tools/run-gates/README.md
  tools/run-gates/post-merge.sh` runs, each states the default.
  Red when: any still says an unset `GOV_GATE_CMD` means the runner.

## 7. Gates

`pre-push self-test` · `pre-push bar self-test` · `push-main self-test` · `pre-push run-log line` · `run-gates canary` · `run-gates evidence` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `govkit selftest` · `run-gates gov canary` · `measure-legs selftest`

New arm: .githooks/pre_push_bar_selftest.py · covers AC1 · arm 0 split into the undeclared control and the declared default · none
New arm: .githooks/pre-push.test.sh · covers AC2 · a declared tracked RED bar pushed with GOV_GATE_CMD unset · none
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC3 · a sha declaring a tracked bar only in .unattended.conf · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-13 · initial draft.
- rev-2 · 2026-12-22 · the port onto dcfa9270 lands the default with TOOL-cFencedWalk-7's parser as its reader, so S1's subshell read and S3's `read_policy_key` read never reach main.

## 10. Reuse audit

The reader exists, inline in `check_bar_command`'s declared arm (`.githooks/pre-push` ~1013); S1 lifts
it to a function both call. Post-merge's reader is its own `read_policy_key`, byte-identical to the
hook's, and its shape refusal is the loop it already runs over gate-env. `reuse_lookup.py "read the
declared GATE_CMD from .unattended.conf at a sha"` named only conf-reader token neighbours in other
kits (`load_conf`, `read_conf`), none of which reads a blob at a sha. Recall returned
`TOOL-aRepatriatedFork-5` (the declared rule), `TOOL-aFrugalTurnstile-1` and `-13` (a runner stamp
is no candidate for another bar; `--decide` decides for the hook's bar), and the D7 design
for `post-merge.sh`.

Recall terms used: "why does the pre-push hook default to the kit runner instead of the declared
GATE_CMD" --terms "GOV_GATE_CMD GATE_CMD declared bar pre-push default runner attribution OWN
green-at-R scratch worktree untracked INHERITED_RED"

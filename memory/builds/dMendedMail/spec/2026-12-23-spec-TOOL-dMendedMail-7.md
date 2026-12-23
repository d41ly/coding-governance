# TOOL-dMendedMail-7 — the guard fixtures' conflicting merges run under the fixture git identity

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 1 · closes TOOL-dTrackedAtlas-14

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-7-deviation-1.md](../build/2026-12-23-build-TOOL-dMendedMail-7-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedMail-7-deviation-2.md](../build/2026-12-23-build-TOOL-dMendedMail-7-deviation-2.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-7-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-7-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-7-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-7-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-7-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-7-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-7-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-7-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-7-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-7-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-7-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-7-6-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

Five guard plants run a `git merge` they expect to exit 1, and they run it through `read_git`, which
passes git no identity. On a host with no git identity, the CI runner's case, git refuses the merge
with exit 128 before merging, and each plant ends `not run` with exit 2. The fixture's shared git
seam in `tools/loop/loop_witness.py` gains a non-raising twin of `run_fixture_git` under the same
pinned identity, and the five merges call it, so the plants hold on any host.

## 2. Scope (IN)

- **S1** — `tools/loop/loop_witness.py` holds the four `-c` pairs `run_fixture_git` passes git in
  one module tuple, `FIXTURE_GIT_CONFIG`, and `run_fixture_git` spreads that tuple in place of its
  literal pairs. Its argv, cwd, env, decoding, `check=True` and return value are otherwise
  unchanged. Observed by AC3.
- **S2** — `tools/loop/loop_witness.py` gains `read_fixture_git(repo, *args)`. It runs
  `git *FIXTURE_GIT_CONFIG *args` with `cwd=repo`, `env=read_clean_env()` and the same UTF-8
  decoding as `run_fixture_git`, without `check`, and returns `(exit, stdout stripped)`, the shape
  `read_git` returns. It sits beside `run_fixture_git` under the plants banner. Observed by AC2.
- **S3** — `tools/loop/guard.py` calls `read_fixture_git` at its five
  `read_git(top, "merge", ...)` sites, each argument list unchanged, and its `loop_witness`
  import line gains the name. `read_git` stays imported for the guard's own product reads.
  Observed by AC1 and AC3.

## 3. Non-goals (OUT)

- Any change to `read_git` or `read_clean_env`. Both serve product paths too: the driver commits of
  `tools/loop/budget.py#record_draw` and `tools/loop/claim.py#write_claim_scaffold` run through
  `read_git`, and a fixture identity there would mask a host that cannot commit.
- `GIT_AUTHOR_*` and `GIT_COMMITTER_*` exported for a whole suite or a whole plant. The same
  argument closed that option in TOOL-aMendedFleet-100: it hides the next fixture that relies on
  the host.
- Folding the repository-config identity loops of `write_transition_plant`, `composition.py`,
  `probe.py` and `claim.py` into a factory. Each already pins an identity, none is red, and their
  plants are other units' or out of this build.
- A gate that runs the loop fixtures under an empty global git config. It would catch the class on
  every node rather than on the held CI job alone, and it is a separate mechanism. It is recorded
  below as unchecked.
- A new suite arm. The five plants are already rows of `python tools/loop/guard.py --selftest`.
- A page under `help/`. The change is internal to fixtures and moves no user-facing behaviour.

### Edges

none

## 4. Design

### Evidence

Read at `e0f261ed`. `tools/loop/guard.py` is blob `9d4565fad2f0` and `tools/loop/loop_witness.py`
is blob `4cd8d0281307`, both unchanged at `e63f57de`.

- `tools/loop/loop_witness.py#run_fixture_git` passes `-c user.name=fx`,
  `-c user.email=fx@example.invalid`, `-c commit.gpgsign=false` and `-c core.autocrlf=false` on
  every call, with `check=True` (`tools/loop/loop_witness.py@4cd8d0281307:436`). It is the
  fixture's identity seam, and it pins config pairs rather than `GIT_AUTHOR_*` and
  `GIT_COMMITTER_*`.
- `tools/loop/loop_witness.py#read_git` runs `git -C <repo> <args>` under `read_clean_env()` and
  returns the exit, with no `-c` pair (`tools/loop/loop_witness.py@4cd8d0281307:261`).
- A plant that expects a merge to exit 1 cannot use `run_fixture_git`, whose `check=True` raises on
  that exit, so it calls `read_git` and loses the identity. The five such sites are
  `tools/loop/guard.py@9d4565fad2f0:923` for `owner-only-live`,
  `tools/loop/guard.py@9d4565fad2f0:1105` for `push-merge-conflict-elsewhere`,
  `tools/loop/guard.py@9d4565fad2f0:1164` for `push-merge-resurrect-deleted-policy-conflict-elsewhere`,
  `tools/loop/guard.py@9d4565fad2f0:1186` for `push-merge-conflict-pick`, and
  `tools/loop/guard.py@9d4565fad2f0:1298` for `push-merge-unrelated-histories`. Every other merge
  in the file calls `run_fixture_git`.
- `tools/loop/guard.py#run_fixture` catches the `OSError` each site raises on an exit other than 1,
  prints `not run: <message>` and returns 2 (`tools/loop/guard.py@9d4565fad2f0:1516`).
- `git merge --no-ff --no-commit` in a scratch repository with a conflicting side, run with
  `GIT_CONFIG_GLOBAL` naming an empty file and `GIT_CONFIG_NOSYSTEM=1`, prints `Committer identity
  unknown` and exits 128 with the working tree untouched. Observed on node d, git 2.54.0.windows.1,
  2026-12-23.
- Each of the five plants run alone under that empty config at `e63f57de` exits 2 and prints
  `not run: the <...> merge exited 128, not 1`. That is AC1's declared RED.

### The class

The candidate predicate is a `read_git` call whose git subcommand writes a commit or a merge, run
over `tools/` with `grep -nE 'read_git\([^)]*"(merge|commit|rebase|cherry-pick|revert|am|tag|stash|pull)"'`.
Beyond the five guard sites it prints eight lines. Five are reads that write nothing: the two
`check-attr merge` calls in `tools/loop/budget.py`, the `stash list` call in
`tools/branch-reconcile/branch_reconcile.py`, and two `git log` calls whose `r["commit"]` subscript
the pattern matches, at `tools/loop/loop_transition.py@548c1061a17c:714` and
`tools/loop/position.py@b2a0028fabea:1018`. The other three write, and none is in this class:

| Site | Why it is not this defect |
|---|---|
| `tools/loop/budget.py@255b7cc0e70b:1700` | a fixture merge in `run_budget_plant`, whose repository `write_transition_plant` gives a repository identity (`tools/loop/loop_transition.py@548c1061a17c:1422`) |
| `tools/loop/budget.py@255b7cc0e70b:645` | product code, `record_draw`'s driver commit |
| `tools/loop/claim.py@d1f131332ae4:274` | product code, `write_claim_scaffold`'s driver commit |

So the class is exactly the population, and the seam is placed where every loop fixture already
imports its git primitives.

### Mechanism

`FIXTURE_GIT_CONFIG` is the one place the fixture identity is typed. `run_fixture_git` and
`read_fixture_git` differ only in `check=True` and in returning stdout alone against
`(exit, stdout)`. A plant that expects a non-zero exit takes `read_fixture_git`, and one that
expects success keeps `run_fixture_git`. No product path changes, because neither function is
called outside a plant.

A scratch probe on node d at `e63f57de` wrapped `guard.read_git` to prepend the four `-c` pairs to
a `merge` call, then ran each plant under the empty config. All five printed `all held`, with the
exits AC1 owes. So the plants' scenario subprocesses need no identity, and the merge is the only
call the fix must reach.

### Alternatives rejected

- **A repository identity written by `write_guard_plant`**, as `write_transition_plant` does. It
  adds another hand copy of the repository-config loop, and the plant already reaches git through
  `run_fixture_git` for every other call.
- **A `try` around `run_fixture_git` catching `CalledProcessError` at each site.** That is five
  copies of one catch, and the exit it reads is the error's attribute, not a return.
- **Pinning the identity in `read_git` or `read_clean_env`.** Both serve product paths, as the
  first non-goal says.

### What this does not check

- That no other fixture relies on the host's identity. AC1 runs these five plants alone. A future
  fixture git call that commits without an identity stays green on every node that has one and
  reds only on the held CI job, as these did.
- That the budget plant's merge holds on the runner. Its identity comes from the repository config
  that `write_transition_plant` writes, and no criterion here runs that plant.
- That the next daily held job is green. The brief owes that at the build's close, not this unit.

### Inventory

| Identifier | Kind | Cell |
|---|---|---|
| `FIXTURE_GIT_CONFIG` | constant in `tools/loop/loop_witness.py` | none, no cell grades it |
| `read_fixture_git` | function in `tools/loop/loop_witness.py` | `py.function snake`, verb `read` |

### Files touched (estimate)

- `tools/loop/loop_witness.py`
- `tools/loop/guard.py`
- `memory/map/generated/symbols.json`, written by its generator, with the one row of
  `read_fixture_git`

## 5. Acceptance criteria

- **AC1** — When `EMPTY=$(mktemp)` is followed by
  `GIT_CONFIG_GLOBAL="$EMPTY" GIT_CONFIG_NOSYSTEM=1 python tools/loop/guard.py --fixture --plant <case>`
  for each `<case>` run alone, its last line ends `· all held` and it exits as owed:
  `owner-only-live` 1, `push-merge-conflict-pick` 0, `push-merge-conflict-elsewhere` 1,
  `push-merge-resurrect-deleted-policy-conflict-elsewhere` 1 and `push-merge-unrelated-histories` 1.
  Red when: any of the five merges reaches git without the fixture identity. Declared RED before
  the change: at `e63f57de` each case exits 2 and prints
  `not run: the <...> merge exited 128, not 1`, observed on node d on 2026-12-23.
  figure: the owed exits are PINNED from the owed map of `run_selftest` in `tools/loop/guard.py`
  at blob `9d4565fad2f0`, where a case the map does not list owes 0.
- **AC2** — When `GIT_CONFIG_GLOBAL="$EMPTY" GIT_CONFIG_NOSYSTEM=1 python -c "import sys, tempfile; sys.path.insert(0, 'tools/loop'); import loop_witness as w; d = tempfile.mkdtemp(); w.run_fixture_git(d, 'init', '-q'); print(w.read_fixture_git(d, 'var', 'GIT_COMMITTER_IDENT')[0], w.read_fixture_git(d, 'rev-parse', '--verify', '--quiet', 'absent')[0])"`
  runs, with `EMPTY` the empty file of AC1, it prints `0 1` and raises nothing.
  Red when: `read_fixture_git` drops the identity, so `git var` exits 128, or keeps `check=True`,
  so the second call raises.
- **AC3** — When `grep -c 'read_git(top, "merge"' tools/loop/guard.py` runs it prints `0`, when
  `grep -c 'read_fixture_git(top, "merge"' tools/loop/guard.py` runs it prints `5`, and when
  `grep -c 'user.name=fx' tools/loop/loop_witness.py` runs it prints `1`.
  Red when: a guard merge site still calls `read_git`, or the identity pairs are typed a second time
  in `tools/loop/loop_witness.py`. At `e63f57de` the three print `5`, `0` and `1`.
  figure: the count 5 is PINNED from the sites read at `tools/loop/guard.py` blob `9d4565fad2f0`.

## 6. Gates

`memory hygiene` · `lexicon naming predicates` · `line length` · `recall floor` · `recall floor arms`

The guard join over Files touched owes `recall floor` and `recall floor arms`, from the regenerated
`symbols.json` under `memory/`.

The suites these files feed are `loop guard fixtures` and `loop computed witness`. They are held
suites, run only on the owner's typed `slow suites:` line and named OWED at the close otherwise.
AC1 runs the guard suite's five red rows one at a time and is the pass's observation.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 · §6 · folds `2026-12-23-build-TOOL-dMendedMail-7-deviation-1`, the class
  grep's count of eight lines beyond the guard sites, five of them reads, and
  `2026-12-23-build-TOOL-dMendedMail-7-deviation-2`, Files touched naming the regenerated
  `symbols.json` and §6 the two legs its guard join then owes.

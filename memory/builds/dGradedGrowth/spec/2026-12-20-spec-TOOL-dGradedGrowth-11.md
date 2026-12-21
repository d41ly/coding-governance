# TOOL-dGradedGrowth-11 — a role file the receipt records as the adopter's has its growth graded, and the base is read from this repository whatever git environment is inherited

**Status:** CLOSED · rev-1 · 2026-12-20 · node d · Tier-1 · base 5de5f342 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dGradedGrowth-11-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dGradedGrowth-11-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dGradedGrowth-11-seen-red.md](../build/2026-12-20-build-TOOL-dGradedGrowth-11-seen-red.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-5 |
| [2026-12-20-build-TOOL-dGradedGrowth-11-widen-3.md](../build/2026-12-20-build-TOOL-dGradedGrowth-11-widen-3.md) | widen | — |
| [2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md](../build/2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-17 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-10-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-10-spec-brief.md) | research | TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-12 |
| [2026-12-20-review-TOOL-dGradedGrowth-10-closing-diff-review-round2.md](../reviews/2026-12-20-review-TOOL-dGradedGrowth-10-closing-diff-review-round2.md) | diff-review | TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-12 |

<!-- /gen:spec-records -->

## 1. Goal

R5's growth rule in `tools/roles/check_roles.py` calls a role source kit-owned whenever its bytes match the
hash in its receipt row. The deployer also records the hash of bytes the adopter wrote, so an adopter's own
role file stops being graded. The same rule reads its base through whatever `GIT_DIR` it inherits, so it can
ask another repository. This unit closes M1 of
`2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1`, and the git-environment difference that
`2026-12-20-build-TOOL-dGradedGrowth-1-reuse-scout` named.

## 2. Scope (IN)

- **S1** — `check_source_owned` answers "" (owned) where a receipt row for the source has the role
  `adopter-owned` or the evidence `unattributed`. It asks before it compares any hash. Observed by AC1 and
  AC2.
- **S2** — Both halves of the base read answer from the repository at the root: the git calls of
  `read_base_source` run without the inherited `GIT_` variables, and R5 calls `resolve_compare_base` inside the
  policy kit's `run_without_git_env`. Observed by AC3.
- **S3** — The case that stays ungraded is written down: a local edit that the adoption itself recorded as
  gov's. It stands beside the merged update in the growth comment of `check_roles`, in `tools/roles/README.md`
  and in `help/size-caps.md`. Each of the three, and R5's entry in the module docstring, also says which rows
  make a file the adopter's. Observed by AC4.
- **S4** — Arm 55 of `tools/roles/adopt-roles.test.sh` gains the cases `owned`, `unattributed`, `pinned` and
  `git-dir`. `FLOOR_ASSERTIONS` rises by four, with a comment line naming this unit. NOT OBSERVED by a
  criterion as a suite: the main loop sees each case red and then green at the close. AC1 to AC3 observe the
  same outcomes directly.
- **S5** — The suite's row in `memory/project/shell-role.txt` rises to the measured count, with this unit's own
  widen record, in this pass. Observed by AC5.

## 3. Non-goals (OUT)

- Ownership inferred by comparing a row's `gov_oid` with its `oid`. The review rejected it, and section 4 shows
  what it breaks.
- A change to the seven `growth not graded` reasons, their order, or the defect's wording.
- A change to what the receipt holds or who writes it. `tools/govkit/` is not this build's to edit.
- One shared reader of the receipt for every kit. `TOOL-dGradedGrowth-14` asks for it.
- The other git calls of the roles kit, and the instruction units' reader in
  `tools/playbook/instruction_units.py#run_git`. That reader inherits `GIT_DIR` too. Under a foreign one it
  reads no unit, and R9 then reports each declared `checklist` and `orientation` tag as naming none. It is a
  false red and not a missed one, and it sits in a file this build may not write, so the main loop files it as
  an ask.
- An edit to the closed spec of `TOOL-dGradedGrowth-1`.

## 4. Design

Every line of code below was read at `aa695bc2`, the run branch's tip on 2026-12-20, since units 1 and 2 of this
build moved these files after the base.

### Who wrote the bytes a row records

| Row | Whose bytes the hash is over | Can an update re-stamp it with gov's growth? | Verdict when the bytes match |
|---|---|---|---|
| role `adopter-owned` | the adopter's, from `tools/govkit/govkit.py#build_owned_row` | no, `update` writes it in neither direction | owned, graded |
| evidence `unattributed` | the adopter's, since no gov vintage explains them | no, `update` skips the row (`tools/govkit/govkit.py@2af8aa14:11179`) | owned, graded |
| evidence `vintage-match`, or a row an install or update wrote | gov's | yes | kit-owned, not graded |
| evidence `pinned`, or a row a merge re-stamped | gov's with the adopter's edit in it | yes (`tools/govkit/govkit.py@2af8aa14:12286`) | kit-owned, not graded |

The first two rows are safe to grade because nothing gov does can grow the file under them. The fourth is not:
its next update brings gov's growth in, and grading it would red an adopter for that. A `pinned` row with a local
edit has a `gov_oid` that differs from its `oid` after every update, so a test on that difference grades exactly
this row. That is the fault `TOOL-dGradedGrowth-1` removed.

### The ownership test

The body of `check_source_owned` from `held` to its `if not held` becomes:

```python
    rows = [row for row in rows if isinstance(row, dict) and row.get("path") == rel]
    if any(row.get("role") == "adopter-owned" or row.get("evidence") == "unattributed" for row in rows):
        return ""
    held = {row["sha256"] for row in rows if isinstance(row.get("sha256"), str)}
```

The refusal for no hash, the three line-ending forms and the last `return ""` stay as they are. An owned row
with no hash is graded too, since the hash was never what made it the adopter's. The docstring names the two
fields.

### The base read

`read_base_source`'s inner `run_git` passes
`env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")}`, the spelling `check_tracked_path` uses
in the same file.

That alone is not enough. `tools/policy/policy.py#resolve_compare_base` is a canonical block copied byte for
byte into each kit, and it runs git with the inherited environment. Under another repository's `GIT_DIR` it
answers with that repository's base. The policy kit already holds the door for this,
`tools/policy/policy.py#run_without_git_env`, and wraps its own calls of the block in it. R5 does the same. The
one-line `read_base` in `check_roles` becomes a cached function of the same name:

```python
    @functools.cache
    def read_base():
        """The compare base, read from this repository whatever git environment is inherited."""
        policy = sys.modules["budgets"].policy
        with policy.run_without_git_env():
            return policy.resolve_compare_base(root)
```

It stays lazy and is still read once per run. Every policy kit that reaches this branch holds the door: the
branch calls `render_warn_marker`, which that kit gained on 2026-11-20, after the door of 2026-10-24.

### What was measured

A candidate of this design ran on 2026-12-20 over a scratch repository with gov-spec-writer grown past its
budget, beside the code at `aa695bc2` and copies of the candidate with one thing changed.

| State | Today | This design | With one thing changed |
|---|---|---|---|
| row `adopter-owned`, its hash matching | exit 0, kit-owned | exit 1, `grew from` | role test cut: exit 0, kit-owned |
| row `unattributed`, its hash matching | exit 0, kit-owned | exit 1, `grew from` | evidence test cut: exit 0, kit-owned |
| row `pinned`, `gov_oid` and `oid` apart | exit 0, kit-owned | the same | the rejected `gov_oid` test added: exit 1, `grew from` |
| `GIT_DIR` naming an empty repository | not graded, `no remote to compare against` | `grew from` | either half left inheriting: not graded |
| `GIT_DIR` naming a clone of the same origin | `grew from` | `grew from` | either half left inheriting: still `grew from` |

The last row is a trap for the arm. Arm 55 already holds such a clone, its `outside` case's twin, and a case
pointing at that clone could never fail. The exit code is no witness either: the R9 defects that section 3 names
make a run under a foreign `GIT_DIR` exit 1 on any code, so the case reads the R5 line.

### The arm

The four cases join the Python program of arm 55, each printing `<case> <0|1>` as its siblings do.
`render_receipt` takes extra row fields, and `grade` takes extra environment variables for the checker's run. All
four use the body `grown`, and the three receipts record its hash.

| Case | Staged state | Asserted |
|---|---|---|
| `owned` | an adopter receipt, the row's role `adopter-owned` and evidence `declared` | one R5 defect, `grew from` |
| `unattributed` | the row's role `engine` and evidence `unattributed` | one R5 defect, `grew from` |
| `pinned` | the row's evidence `pinned`, its `gov_oid` and `oid` two different values | the kit-owned reason, exit 0 |
| `git-dir` | the `source` receipt, and `GIT_DIR` naming a repository the case makes with `git init` | one R5 defect, `grew from` |

`owned`, `unattributed` and `pinned` follow `edited`. `git-dir` runs before `no-remote`, which stays last because
it blinds every later case. The string the arm compares `_a55` with grows by four. The comment above the program
says which cases are red on which break, and the header's "WHAT IT DOES NOT CHECK" gains the case of S3.

### What this does not check

Stated in the growth comment, the README and the help page, beside the merged update that is there today:

- A local edit that the adoption recorded as gov's. Two ways lead there: the file was adopted with `--pin`, or
  adopted while the edit was unstaged, since the row's hash reads the working copy and its vintage the index
  (`tools/govkit/govkit.py@2af8aa14:14153`). The file reads as kit-owned until its next edit, as a merged update
  does.

Stated in the growth comment alone:

- An inherited `GIT_CONFIG_` variable still reaches `resolve_compare_base`, since the policy kit's door takes out
  the variables that name a repository and not those that set a value.

### Files touched (estimate)

- `tools/roles/check_roles.py`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/README.md`
- `help/size-caps.md`
- `memory/project/shell-role.txt`, the row of `tools/roles/adopt-roles.test.sh`
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-11-widen-3.md`, the widen record, its
  last number the ratchet tool's to pick
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-11-1-acceptance-ledger.md`
- `memory/builds/dGradedGrowth/spec/2026-12-20-spec-TOOL-dGradedGrowth-11.md`, for its status
- `memory/builds/dGradedGrowth/README.md` and `memory/LIVE.md`, re-rendered for the status

No file of the codebase map moves: its symbol list holds top-level names, and this unit adds none. The nested
`read_base` carries a docstring, so `memory/project/code-purpose-pending.txt` gains no row. The suite's row holds
exactly its code lines, 2741 (PINNED, measured 2026-12-20 at `aa695bc2`), so any added line needs the widen. The
new count is DERIVED from the suite as the pass leaves it. The added lines hold no `$(…)`, no pipe from a
variable and no `$(cat …)`, so no row of `memory/project/spawn-idiom-sites.txt` moves.

### Alternatives rejected

- Unsetting the `GIT_` variables once for the whole checker. The class
  `inherited-git-dir-pins-the-work-tree-to-the-cwd` says never to: it would hide the same leak in every other
  reader, and a commit-time run would lose the index it was handed.
- An `env` argument on `resolve_compare_base`. The block is canonical, and every kit's copy would move for it.
- A test on `evidence` being `vintage-match` before a row counts as gov's. A row an install wrote carries other
  evidence or none, so every ordinary adopter's role would read as its own.

## 5. Acceptance criteria

`FX` is a scratch repository built as arm 55 builds its own: the roles and policy kits with the kits they read,
a committed `"mode": "source"` receipt, `enforce = "warn"`, and `main` pushed to a bare `origin` and fetched. It
lives at `%TEMP%/gg11`, and every write to it names an absolute path, because the write guard reads a relative
one against this repository. `C` is `python -B FX/tools/roles/check_roles.py --root FX`, the unit's copy of the
checker over the fixture. In each criterion `gov-spec-writer.agent.md` is grown past its budget since the base.
Each restores what it staged.

- **AC1** — When `C` runs under an adopter receipt whose row for the role records the grown bytes' hash with
  `"role": "adopter-owned"`, it exits 1 with one R5 defect carrying `grew from` and no `BUDGET WARN` line for the
  role. With `"role": "engine"` and `"evidence": "unattributed"` it does the same.
  Red when: the hash is compared first, as on today's code, which exits 0 with `kit-owned source`.
- **AC2** — When `C` runs with the same row reading `"evidence": "pinned"` and a `gov_oid` that differs from its
  `oid`, it exits 0 and the warn line carries `growth not graded: kit-owned source`.
  Red when: ownership is inferred from `gov_oid` against `oid`, which exits 1 with `grew from`.
- **AC3** — When `C` runs under the `source` receipt with `GIT_DIR` naming an empty repository outside `FX`, it
  prints the R5 line it prints without that variable, with the same two sizes and the same base sha.
  Red when: either half of the base read inherits the variable. Today's code prints
  `no remote to compare against`; with only `read_base_source` inheriting, the warn line says
  `git ls-tree failed at the base`.
  fixture: the other repository must hold neither a remote nor the base's objects. A clone of `origin` passes on
  every broken copy.
- **AC4** — When `git grep -n 'unattributed' -- tools/roles/check_roles.py tools/roles/README.md help/size-caps.md`
  is read, each file names `adopter-owned` and `unattributed` rows as the adopter's, and `git grep -n -e '--pin'`
  over the same three files finds the ungraded case beside the merged update in each.
  Red when: a page still says that only bytes differing from the recorded ones make a file the adopter's.
- **AC5** — When `python tools/gate-lint/sh_hygiene.py --shell-role --measure` runs, the count it prints for
  the roles kit's suite equals that suite's row in `memory/project/shell-role.txt`, and the row names this unit's
  widen record.
  Red when: the row keeps the old count, or rises above the measured one.
  figure: DERIVED, from the suite as the pass leaves it.

## 6. Gates

The close runs these, and no pass runs them:

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `roles catalogue` · `roles adopter self-test` · `policy fixtures` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `docs` · `codebase-map coverage + freshness` · `record-kinds` · `recall floor` · `recall floor arms`

New arm: tools/roles/adopt-roles.test.sh · covers AC1 · the `owned` case; red on today's code, and with the `adopter-owned` test cut from `check_source_owned` · FLOOR_ASSERTIONS +1
New arm: tools/roles/adopt-roles.test.sh · covers AC1 · the `unattributed` case; red on today's code, and with the `unattributed` test cut · FLOOR_ASSERTIONS +1
New arm: tools/roles/adopt-roles.test.sh · covers AC2 · the `pinned` case; green on today's code, red with a `gov_oid` against `oid` test added to the ownership line · FLOOR_ASSERTIONS +1
New arm: tools/roles/adopt-roles.test.sh · covers AC3 · the `git-dir` case; red on today's code, and with either half of the base read left inheriting · FLOOR_ASSERTIONS +1

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-20 · initial draft from `2026-12-20-prompt-TOOL-dGradedGrowth-10-spec-brief`, unit 11.

## 9. Reuse audit

- The seams are `tools/roles/check_roles.py#check_source_owned` and
  `tools/roles/check_roles.py#read_base_source`, extended in place, and
  `tools/policy/policy.py#run_without_git_env`, the door the policy kit uses around the same canonical block. The
  scout's record `2026-12-20-build-TOOL-dGradedGrowth-1-reuse-scout` lists the other readers of the receipt and
  finds none a straight swap. The class `inherited-git-dir-pins-the-work-tree-to-the-cwd`, under "The state-read
  form", describes the leak S2 closes; its gate does not read Python, so the `git-dir` case is the guard here.
- Recall terms used: `install receipt adopter-owned unattributed evidence growth rule role-body compare base
  GIT_DIR leaked git environment GIT_ENV_LEAKS`. The query returned `TOOL-dGradedGrowth-1`, and
  `TOOL-cMendedVintage-7`, which made the receipt leg report `unattributed` rows. No record says whose growth such
  a row is. No open ask over the files touched concerns R5.

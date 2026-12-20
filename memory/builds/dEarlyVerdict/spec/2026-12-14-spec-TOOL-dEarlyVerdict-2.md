# TOOL-dEarlyVerdict-2 — pre-commit refuses a staged material edit to a CLOSED or WONTDO spec of a cutoff build that moves no header revision and has no deviation record departing from it

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 527e0c25 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-build-TOOL-dEarlyVerdict-2-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-2-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-2.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-2.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-3.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-3.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-4.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-4.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-2-red-fix-1.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-2-red-fix-1.md) | red-fix | — |
| [2026-12-19-build-TOOL-dEarlyVerdict-2-reuse-scout.md](../build/2026-12-19-build-TOOL-dEarlyVerdict-2-reuse-scout.md) | research | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 TOOL-dEarlyVerdict-10 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md) | research | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-2-fold.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-2-fold.md) | research | — |
| [2026-12-19-prompt-TOOL-dEarlyVerdict-2-1-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dEarlyVerdict-2-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dEarlyVerdict-2-2-reuse-scout.md](../prompts/2026-12-19-prompt-TOOL-dEarlyVerdict-2-2-reuse-scout.md) | log | — |
| [2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md) | diff-review | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |

<!-- /gen:spec-records -->

## 1. Goal

In dFreeFlow a CLOSED spec's figures were re-pinned in place with no rev bump and no record. The
deviation join's cutoff arm read that edit as an unrecorded revision only at the push range, and the
fix cost a deviation record and a fold. This unit asks the cutoff arm's question of the commit that
stages such an edit, so it is refused while the remedy is one rev bump or one record in the same
commit. It moves the verdict earlier and never widens what the push refuses.

## 2. Scope (IN)

- **S1** — A staged verb, `deviation_join.py --staged`, and its function
  `check_staged_specs(root, conf, index)`. For each spec the index changes, it refuses the edit when
  all of these hold, tested in this order: the spec is CLOSED or WONTDO at HEAD; the index moves no
  header revision; the edit is material by `check_material`; the spec's build is a cutoff build; and
  no deviation record in the index departs from `<unit>@rev-<N>`, N being HEAD's header revision.
  Exit 0 admitted, 1 refused, 2 nothing measured. Observed by AC1, AC2, AC3, AC4 and AC5.
- **S2** — A cutoff build is what the join's cutoff arm reads: `read_join_state` armed,
  `read_cutoff_builds` naming the spec's build, and the build absent from the Build column of
  `DESIGN_VIEW`. NOT OBSERVED for the chain-build exclusion by a criterion: no chain build of this
  tree is opened on or after `DEVIATION_BUILDS_CUTOFF`, so only the New arm's fixture plants one.
  The cutoff half is observed by AC5.
- **S3** — A block in `.githooks/pre-commit` that runs the verb only when a staged name matches
  `^memory/builds/[^/]+/spec/.+\.md$`, a shell test before any python starts. Exit 2 prints one line
  and lets the commit through; every exit but 0 and 2 refuses it. Observed by AC6 and AC7.
- **S4** — The added wall time, measured by AC8 and recorded in the unit's acceptance ledger.
  Observed by AC8.
- **S5** — The docs: a section of `help/deviation-close.md`, the `deviation_join.py` row of
  `tools/memory-tree/README.md`, and the module's docstring name the staged verb. Observed by AC9.

## 3. Non-goals (OUT)

- No change to the join's population, its two revision arms, its records or the host's exit. The
  push still refuses a rev-bumped edit of a frozen spec that no record joins; this unit leaves that
  case to the push.
- No refusal of a chain build's edit. The host runs the chain's `report` value, so the push never
  refuses one, and the commit does not either.
- No refusal of a spec of a build opened before `DEVIATION_BUILDS_CUTOFF`. The push does not refuse
  one, and the brief's Non-goals forbid widening that.
- No first-pass reading. Finding a unit's first pass reads the whole history, past the cost rule, so
  the frozen status stands in for "after its first pass"; §4 states where the two differ.
- The citation-only exemption is `TOOL-dEarlyVerdict-3`'s. This unit reads `check_material` as it
  stands when built.
- No edit under `tools/roles/`, `tools/hooks/scratch-guard.js`, `tools/memory-tree/build_records.py`,
  `tools/workflows/`, `skills/session-kickoff/`, `tools/run-gates/`, `tools/unattended/` or
  `tools/push-main.sh`.

### Edges

- **consumes-from** `TOOL-dEarlyVerdict-1` — the `index` keyword of `routed_commits.run_git` and
  `read_blob_batch`, through which the verb reads the index the hook was handed. Without it the verb
  reads the default index under `git commit -a`.
- **hands-off** `TOOL-dEarlyVerdict-3` — a citation-only edit, which reaches this verb through
  `check_material` once that unit lands.

## 4. Design

### Where the code was read

Every citation was read at BASE `527e0c25`.

| Fact | Where |
|---|---|
| A revision is material when its text differs once its status line and generated regions are stripped | `tools/memory-tree/deviation_join.py#check_material` |
| The strip is the unattended kit's `GEN_REGION_AWK`, read from its library and never copied | `tools/memory-tree/deviation_join.py#read_gen_region_awk` |
| The audit-fold exemption is never asked of a CLOSED or WONTDO spec | `tools/memory-tree/deviation_join.py@6d1fff4c:797` |
| A revision member is addressed `<unit>@rev-<the header rev before the commit>` | `tools/memory-tree/deviation_join.py@6d1fff4c:803` |
| A member joins the record whose `Departs from` address equals its own | `tools/memory-tree/deviation_join.py#derive_joins` |
| A record's address is its `**Departs from:**` value, the bracketed sections cut | `tools/memory-tree/deviation_join.py@6d1fff4c:329` |
| The cutoff builds are the READMEs whose `opened:` is on or after `DEVIATION_BUILDS_CUTOFF` | `tools/memory-tree/deviation_join.py#read_cutoff_builds` |
| A cutoff build that is a chain build is dropped from the cutoff population | `tools/memory-tree/deviation_join.py#read_population` |
| The key rule: off, armed, or nothing measured | `tools/memory-tree/deviation_join.py#read_join_state` |
| The host's exit counts the WHOLE half's unjoined cutoff members | `tools/memory-tree/deviation_join.py#read_host_lines` |
| The header's token and `rev-N` | `tools/memory-tree/tree_lib.py@c9a2a7e8:636` |
| The hook reads the staged names once, from the index it was handed | `.githooks/pre-commit@2f5585c7:224` |
| The hook's python resolution and its announced skip | `.githooks/pre-commit@2f5585c7:229`, `.githooks/pre-commit@2f5585c7:202` |

### The verb (S1, S2)

`--staged` joins `main`'s flags and takes none of `--fixture`, `--range` or `--host`. `index` is
`os.environ.get("GIT_INDEX_FILE")`, a relative value resolved against the repository top. The conf
is `routed_commits.load_conf(root)`.

1. List the specs the index changes: `git diff --cached --name-only --no-renames -z
   --diff-filter=M`, with `index`, kept where `design_lib.build_spec_file_re(memory_root)` matches.
   An added or deleted path is no edit of a frozen spec. With none, print the summary and exit 0.
2. Read `HEAD:<path>` and `:<path>` for each in one `routed_commits.read_blob_batch(..., index=index)`.
3. Keep a spec whose HEAD header token, `read_header_token(head, HDR_RE)`, is `CLOSED` or `WONTDO`.
4. Admit it where `read_header_rev` differs between HEAD and the index: a moved header is a
   revision the push reads, and the push grades it.
5. Admit it where `check_material(head, staged)` is False: a status-line flip, as the build's own
   close writes, and a generated region's render are not material.
6. Only now, once per run: `read_join_state(root, conf)`. Off prints the summary with `join off` and
   admits every candidate. The build is the slug after `<memory_root>/builds/`. Admit it where
   `read_cutoff_builds(root, conf, [<its README path>], memory_root)` does not name it, or where
   `read_design_view` over `DESIGN_VIEW` lists it as a chain build.
7. The unit is the first unfenced H1 of the HEAD text whose first token is
   `<FAMILY>-<letters and digits>-<n>`, the families read by `routed_commits.extract_families(conf)`.
   The verb binds no slug grammar, so a spec defining no unit by this match is admitted with a line
   saying the join reads no member of it. List the index's records with `git ls-files -z` over
   `:(glob)<memory_root>/builds/<build>/build/*-build-<unit>-deviation-*.md`, with `index`, read each
   from `:<path>` in one batch, and admit the spec where a record's address is `<unit>@rev-<N>`. The
   address is `derive_record_address` over the record's first `**Departs from:**` field, read with
   `build_records.FIELD` and no grade; `read_record` keys its own address through the same
   `derive_record_address`, so the verb and the join apply one rule. A malformed record still cites,
   as the join still joins it.
8. Otherwise refuse it.

Each refused spec prints one line:

```
deviation: REFUSED — <path> is <token> at HEAD, rev-<N>, and this commit changes it materially with
its header revision unmoved and no deviation record in the index departing from <unit>@rev-<N>:
move the header to rev-<N+1> with its revision-log line, or add the record
```

The run ends with `deviation: staged · <k> spec(s) · <f> frozen · <a> admitted · <r> refused`, and
an admitted frozen spec prints one line naming the step that admitted it. A `Refusal` or `Unmeasured`
prints its line and exits 2.

**Cutoff build, not "after its first pass".** The join's member is a revision that is no ancestor of
the unit's first pass. The verb reads the frozen status instead. The two differ for a frozen unit
with no pass commit, a records-only unit, which the verb refuses and the push would not. The remedy
is the same rev bump or record.

**No slug grammar.** `tree_lib.parse_spec_h1` and `read_record` each bind the slug grammar, whose
first use runs three `policy.py get` processes (`tools/memory-tree/id_grammar.py#read_slug_policy`).
With them AC1's command read a median of 2212 ms on node d, past AC8's bound, and without them a
median of 524 ms (PINNED, 2026-12-14, the readings of
`2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-2`). The looser match can refuse a spec whose H1 slug
the grammar refuses, where the push reads no unit; the remedy is the same rev bump or record.

**Index, not "the staged set".** A record already committed and departing from `<unit>@rev-<N>`
joins the member at the push, so the verb reads every record in the index. Reading only the staged
paths would refuse what the push admits.

### The hook (S3)

A block after the memory hygiene block and before the derived legs:

```bash
# THE FROZEN SPEC, at the commit that edits it (TOOL-dEarlyVerdict-2). The deviation join's cutoff
# question over the index; a commit staging no spec starts no python.
# WHAT IT DOES NOT CHECK: a chain build, a build opened before the cutoff, and a moved header with
# no record; the push grades the last.
if read_hook_staged | grep -qE '^memory/builds/[^/]+/spec/.+\.md$'; then
```

Inside it, `resolve_kit_gate memory-tree deviation_join.py` finds the module, and a miss is
`print_kit_miss "frozen-spec edit" memory-tree deviation_join.py`. A launcher that does not resolve
prints one SKIPPED line. The verb runs under `with_hook_index`, and its exit is read by
`.githooks/pre-commit#fs_rc`. Exit 0 leaves `rc`. Exit 2 prints `pre-commit: frozen-spec edit leg
could not run (exit 2); the push still grades it` and leaves `rc`. Every other exit sets `rc=1`: a
module that crashes on import, or a launcher killed by a signal, exits with another code, and deny by
default refuses it rather than reading it as admitted.

### Cost (S4)

A commit staging no spec pays one `grep` over names the hook already holds. A commit staging a spec
pays a python start and the module's import, 228 ms on node d at BASE (PINNED, 2026-12-14,
`python -c "import deviation_join"` timed by `date +%s%N`), one `diff --cached` and one
`cat-file --batch`. Every git call here is `routed_commits.run_git` with `index`.
A frozen spec moved materially with no header move also pays one strip, the key rule's `cat-file -e`
and one `ls-files` with its batch. It pays no slug grammar's policy reads, because the unit and each
record's address are read with no grammar bound. AC8 measures the frozen path.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `check_staged_specs` | function | the lexicon's `py.function` cell (`--suggest`: OK) |
| `derive_record_address` | function, the address rule `read_record` and the verb share | the lexicon's `py.function` cell (`--suggest`: OK) |
| `--staged` | flag of `deviation_join.py` | none |
| `frozen-spec edit` | the hook's leg label in its skip lines | none |

### Files touched (estimate)

- `tools/memory-tree/deviation_join.py`
- `.githooks/pre-commit`
- `.githooks/pre-commit.test.sh`
- `tools/memory-tree/README.md`
- `help/deviation-close.md`

The kit README's view rule counts `deviation_join.py` among the as-built view's inputs, so the pass
commit runs `gen_build_index.py --write` and stages the view only where its bytes moved. The verb
changes no rendered text, so the view is expected unmoved.

### Alternatives rejected

- **A leg row with `precommit` in the leg manifest.** The derived legs run through the run-gates
  kit, a sibling session's, and the manifest is not in this build's write set.
- **Read the staged paths only for the record.** A committed record departing from the same address
  joins at the push, so staged-only would refuse what the push admits.
- **Refuse every frozen spec edit, any build.** The push refuses none outside the cutoff builds, and
  the brief's Non-goals keep this item to moving a verdict.
- **Find the unit's first pass.** It reads the whole log, past one second on this tree.

## 5. Production-readiness checklist

- **security** — The verb reads the index and HEAD and writes nothing. A spec path is matched by the
  kit's spec predicate before it is read.
- **perf / scale** — Constant in the history's size: the staged specs and one build's records.
- **error / empty / loading states** — No staged spec prints the summary with zeros. An unborn HEAD
  admits every spec as unfrozen. A refused conf or design key is exit 2, which the hook prints and lets
  through.
- **observability** — One `deviation:` line per frozen spec and the summary line.
- **risks** — The frozen status stands in for a first pass, so a records-only unit's frozen spec is
  refused where the push is silent; the line names the remedy.
- **testing** — The New arms in §7, each seen red before the change.
- **migration** — None. A build opened before the cutoff reads as it did.
- **user docs** — `help/deviation-close.md`, the kit README and the module docstring (S5).

## 6. Acceptance criteria

The commands run from the worktree root, with these names set:

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
S=memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md
T=<the run's scratch directory, outside the repository>/idx
```

Each criterion first runs `GIT_INDEX_FILE=$T git read-tree HEAD`, then stages each named blob with
`git hash-object -w --stdin` and `GIT_INDEX_FILE=$T git update-index --cacheinfo 100644,<blob>,<path>`,
then runs `GIT_INDEX_FILE=$T "$PY" tools/memory-tree/deviation_join.py --staged`. The edited text is
`git show HEAD:<path>` through the `sed` named. The working tree and the real index are not touched.

- **AC1** — When `$S` is staged through `sed 's/of 8660 (PINNED/of 8661 (PINNED/'`, a changed
  figure, the verb exits 1 and prints `deviation: REFUSED —` naming `$S` and `TOOL-dFreeFlow-3@rev-5`.
  Red when: it exits 0, or exits 2 on an unknown flag as at BASE.
  fixture: `$S` is CLOSED at rev-5 at BASE and dFreeFlow opened on 2026-12-14, the cutoff's date.
- **AC2** — When `$S` is staged through the same `sed` plus `s/· rev-5 ·/· rev-6 ·/`, the verb
  exits 0.
  Red when: a moved header is refused.
- **AC3** — When AC1's blob is staged with a record at the deviation-99 path of TOOL-dFreeFlow-3
  in dFreeFlow's build folder, holding `**Serves:** deviation TOOL-dFreeFlow-3` and
  `- **Departs from:** TOOL-dFreeFlow-3@rev-5 [§5]`, the verb exits 0. With the record departing
  from `TOOL-dFreeFlow-3@rev-4`, it exits 1.
  Red when: a record departing from another revision admits the edit, or the index's record is not read.
- **AC4** — When `$S` is staged through `sed 's/· 2026-12-14 · node d/· 2026-12-15 · node d/'`, a
  status-line edit, the verb exits 0. When it is staged with one row of its `gen:spec-records` region
  changed, it exits 0.
  Red when: a status flip or a generated region's render is refused.
- **AC5** — When `memory/builds/aKeptRoute/spec/2026-12-02-spec-KICK-aKeptRoute-1.md`, CLOSED in a
  build opened 2026-12-02, is staged with one word of its §1 changed, the verb exits 0 and its line
  names the build as no cutoff build. When a new spec path under dFreeFlow's spec folder is added in
  the index, the verb exits 0.
  Red when: a build the push never refuses is refused at the commit.
- **AC6** — When a throwaway repository wires a copy of `.githooks/pre-commit` through
  `core.hooksPath` and holds no kit, a commit staging a spec path under its build `tB` prints a
  `frozen-spec edit` SKIPPED line naming `deviation_join.py`, and a commit staging only `README.md`
  prints no such line.
  Red when: the base hook prints no line for the spec path, or the README commit prints one.
- **AC7** — When the same repository commits a stand-in under `tools/memory-tree` named
  `deviation_join.py` that exits 1, the tracked resolver from `tools/lib`, and `.githooks/gate-env.sh`
  holding `GOV_KITROOT=tools`, the rung that reaches a kit under `tools/`, a commit staging a spec
  path is refused. With the stand-in exiting 2, the commit lands and prints `could not run (exit 2)`.
  Red when: exit 2 refuses the commit, or exit 1 lets it through.
- **AC8** — When AC1's command runs five times, timed by `date +%s%N`, the median is under 1000 ms.
  The builder records the five readings and the node in the acceptance ledger line for AC8.
  Red when: the median reaches 1000 ms.
  figure: DERIVED at observation time; the bound is the brief's cost rule.
- **AC9** — When `grep -n -- "--staged" help/deviation-close.md tools/memory-tree/README.md
  tools/memory-tree/deviation_join.py` runs, each file holds a line naming the staged verb and the
  `pre-commit` hook.
  Red when: a page does not say a frozen spec's edit is refused at the commit.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `routed-commits selftest` · `branch-guard self-test` · `policy fixtures` · `docs`

New arm: `.githooks/pre-commit.test.sh` · covers AC6 AC7 · a throwaway repository staging a spec path and a README, with no kit and then with stand-ins exiting 1 and 2; its failing case is the block deleted from the hook · the suite's recorded count, where one is declared
New arm: `tools/memory-tree/deviation_join.py` · covers AC1 AC2 AC3 AC4 AC5 · its `--selftest`, which `routed_commits.py --selftest` runs, gains an arm over a fixture with a cutoff build, a chain build and a CLOSED spec in each, and a temporary index per case; its failing case is the `--staged` flag absent · none

The suites are run directly by the main loop at the close, and the routed-commits suite, which is
slow, only on the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, from the brief's item 2 and the framing of
  `2026-12-14-prompt-TOOL-dEarlyVerdict-1-5-spec-writer`, grounded at `527e0c25`.
- rev-2 · 2026-12-14 · §4 · S1 · AC8 · folds `2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-2`
  (stricter): step 7 reads the unit by the first unfenced H1 whose first token is an id and a
  record's address by `derive_record_address` over its first `**Departs from:**` field, binding no slug
  grammar, whose policy reads broke AC8's bound; Cost drops the grammar and the front-matter import,
  and the Inventory gains `derive_record_address`.
- rev-2 · 2026-12-14 · §6 AC7 · folds `2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-3`
  (editorial): the AC7 fixture also commits `.githooks/gate-env.sh` holding `GOV_KITROOT=tools`, so
  the hook reaches its stand-in under `tools/memory-tree`.
- rev-2 · 2026-12-14 · §4 · S3 · folds `2026-12-14-build-TOOL-dEarlyVerdict-2-deviation-4`
  (stricter): the hook's frozen-spec block leaves `rc` on exit 0 and 2 and sets `rc=1` on every other
  exit, not on exit 1 alone.

## 10. Reuse audit

The seams extended: `tools/memory-tree/deviation_join.py#check_material` and its strip, unchanged;
`#read_cutoff_builds`, `#read_join_state` and `#read_record`, the cutoff arm's own readers; the
address rule of `#derive_joins`; `tools/memory-tree/design_lib.py#read_design_view` and
`#build_spec_file_re`; `tools/memory-tree/tree_lib.py#parse_spec_h1`; and the hook's own
`read_hook_staged`, `resolve_kit_gate`, `print_kit_miss`, `resolve_hook_python` and
`with_hook_index`. `reuse_lookup.py "refuse a staged edit to a closed spec at commit"` ranked
`parse_spec_h1`, `read_commits` and name-stem helpers; none refuses a staged spec edit. The unattended
kit's `check_gen_region_only` answers a narrower question, gen regions only, and lives in a sibling's
kit. The recall probe found the cutoff arm's origin, `TOOL-dFreeFlow-2`, and the frozen-spec rule of
`TOOL-dFoldedAudit-15`, both read here and not changed.

Recall terms used: commit-msg pre-commit Red-fix trailer leg manifest frozen CLOSED spec deviation join citation re-pin lander mint routed-commits

# TOOL-dHeldStamp-1 — a re-render keeps the base's stamp on a row a merge dropped

**Status:** CLOSED · rev-1 · 2026-12-22 · node d · Tier-2 · base f3807716 · streams tooling · order 1 · ratified 2026-12-22

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-dHeldStamp-1-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-1-acceptance-ledger.md) | journal | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-disposition-1.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-disposition-1.md) | disposition | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-flake-1.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-flake-1.md) | flake | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-flake-2.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-flake-2.md) | flake | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-flake-3.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-flake-3.md) | flake | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-1.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-2.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-3.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-3.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-4.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-4.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-red-fix-1.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-red-fix-1.md) | red-fix | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-reuse-scout.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-reuse-scout.md) | research | — |
| [2026-12-22-build-TOOL-dHeldStamp-1-runlog-b126ebce.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-runlog-b126ebce.md) | log | TOOL-dHeldStamp-2 |
| [2026-12-22-prompt-TOOL-dHeldStamp-1-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-1-2-orienter.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-2-orienter.md) | log | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-1-3-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-3-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-1-4-reuse-scout.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-4-reuse-scout.md) | log | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-1-brief.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-brief.md) | research | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-1-spec-brief.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-spec-brief.md) | research | — |
| [2026-12-22-review-TOOL-dHeldStamp-1-closing-diff-round1.md](../reviews/2026-12-22-review-TOOL-dHeldStamp-1-closing-diff-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

A merge of main into a build branch, or `push-main.sh --prepare`, that touches no function leaves that
function's row in `memory/project/code-purpose-pending.txt` with its sha unchanged. Today the landing's
re-render stamps HEAD's sha on every row the working file lacks, so `ratchet (seed laundering)` reds on
rows nobody changed. This unit makes `tools/playbook/positional.py#write_list` give such a row the
values the compare base holds for it, and stamp HEAD's sha only on a key the base lacks.

## 2. Scope (IN)

- **S1** — `tools/playbook/positional.py#write_list` gives a key the working file lacks the count, sha
  and disposition that the rows at `resolve_compare_base`'s sha hold for it. Only a key that base lacks
  is written with the count 1, HEAD's sha and `seeded`. A held row keeps its own values, as today. The
  base is read once per call, and only when some key is not held. Observed by AC1, AC2, AC3 and AC5.
- **S2** — With no base, no home at the base, a base home that does not parse, or a rename read that
  fails, the writer falls back to today's HEAD stamp and refuses nothing new. Observed by AC4.
- **S3** — One new function, `tools/playbook/positional.py#read_base_list`, reads the base through
  `tools/memory-tree/ratchet.py#read_base_rows`, so the writer and the seed-laundering leg read one base
  one way. Observed by AC5.
- **S4** — A plant `held` in `tools/playbook/code_enrich.py#PLANTS`, with its check
  `check_held`, reproduces the defect in a scratch repository. It goes red on today's writer. Observed
  by AC1, AC2, AC3 and AC4.
- **S5** — A real-tree observation: a row deleted from the working pending list returns with its
  committed values. Observed by AC6.
- **S6** — The docs: the docstring of `write_list`, and the `code_enrich.py` paragraph of
  `tools/playbook/README.md`. `help/code.md` states no stamp rule, so it is not edited. Observed by AC7.

## 3. Non-goals (OUT)

- No change to `tools/memory-tree/ratchet.py`, its seed-laundering logic included. This unit calls
  `read_base_rows` and edits nothing in that file.
- No edit to the inlined block of `tools/memory-tree/legacy_ledger.py`. It is byte-identical across
  three kits under a parity gate.
- No change to the pending list's `merge=ours` attribute in `.gitattributes`, or to any other
  registry's merge driver or count rule. That includes the `merge=rows` count rule behind dLeanLanding's
  `spawn-idiom-sites.txt` repair.
- No repair of rows already re-dated on other branches.
- No change to `tools/playbook/adopt_instructions.py#write_list_counts` or
  `tools/memory-tree/gen_build_index.py#add_contract_row`.
- No new gate leg and no edit to `tools/gate-legs.json`. The arm joins an existing plant set (§8 F1).
- No new parameter on `write_list`. Its other callers inherit the rule unchanged in signature.

### Edges

none

## 4. Design

### Current code

`write_list` (`tools/playbook/positional.py@e758c5a4:161`) reads the working file's rows as `held`. It
sorts the keys of `rows`, and reads HEAD's sha through `LL.read_head_sha` only when some key is not
held. Its last line writes every key through `LL.write_rows`:

```python
LL.write_rows(root, reg, {k: held[k][:2] if k in held else (1, (sha, "seeded")) for k in keys})
```

That line is `tools/playbook/positional.py@e758c5a4:180`. A key the working file lacks gets HEAD's sha,
whatever the base holds for it.

`resolve_compare_base` (`tools/lib/compare_base.py#resolve_compare_base`, inlined into the ledger
factory) answers the merge-base of HEAD and `<remote>/<branch>` where that is a proper ancestor of HEAD,
else the remote tip. `--prepare` checks out main's tip R detached and commits its merge with
`git merge --no-ff` (`tools/push-main.sh@a9970088:2026`) before it calls `run_regen`
(`tools/push-main.sh@a9970088:2085`). So at the landing's render HEAD is the merge, R is a proper
ancestor of it, and the base is R, which holds the rows the branch's `merge=ours` copy dropped.

`ratchet.py#run_seed_laundering` reads the base with `read_base_rows(root, reg, sha, why)` and reds
`re-dated` where a surviving key's sha differs from the base's. `read_base_rows`
(`tools/memory-tree/ratchet.py#read_base_rows`) returns `(None, why)` for no sha, no home at the base,
or a home that does not parse. Otherwise it returns the rows, each `site` row re-keyed through
`LL.read_renames`. `read_renames` raises ValueError when its `git diff` fails, and
`LL._derive_rekeyed_rows` raises ValueError on a rename collision.

### Mechanism

`positional.py` gains one function, placed beside `write_list`:

```python
def read_base_list(root, reg) -> dict:
    """The rows of `reg`'s home at the compare base the seed-laundering leg grades against, each key to
    its (count, values, ...) as the ledger factory reads them; {} where no base resolves, the base holds
    no home, its rows do not parse, or a rename read fails."""
    load_ledger()
    import ratchet
    try:
        rows, _why = ratchet.read_base_rows(root, reg, *ratchet.LL.resolve_compare_base(root))
    except ValueError:
        return {}
    return rows or {}
```

`write_list` calls it once, inside the existing `if any(k not in held for k in keys):` block, after the
HEAD sha is read. Its last line becomes a three-way choice per key:

```python
LL.write_rows(root, reg, {k: held[k][:2] if k in held else base[k][:2] if k in base
                          else (1, (sha, "seeded")) for k in keys})
```

`base` is `{}` when every key is held, so a call with nothing new reads no base, as the HEAD sha read
already behaves. The HEAD-sha refusal keeps its place and its text, so the writer refuses exactly what
it refused before. A probe on 2026-12-22 (PINNED) confirmed that `import ratchet` after `load_ledger()`
binds `ratchet.LL` to the same module object `load_ledger()` returns.

The new docstring of `write_list` states the rule: a held row keeps its count, sha and disposition; a
row the list lacks takes the values the compare base holds for its key; only a key the base lacks is
written with the count 1, HEAD's sha and `seeded`; with no readable base every new key takes HEAD's sha.

### The plant

`check_held(root)` joins `PLANTS` under the key `held`. `run_plant` builds its scratch repository as for
every plant. The check carries a docstring, so it adds no row to the pending list. For its duration
`os.environ` lacks `GOV_REMOTE`, `GOV_DEFAULT_BRANCH` and every `GIT_*` key, restored on exit, because
`run_verb` runs `run_population_write` in process and `resolve_remote` reads that environment. Commits go
through `gov_tag.write_commit`, and git calls through `gov_tag.run_git`.

| Step | State staged | Arm row and its assertion |
|---|---|---|
| 1 | the plant commit C0, no remote | `no base`: after `run_population_write`, `a.py::g` and `s.sh::bare` read count 1, C0 and `seeded`, exit 0 |
| 2 | the list, and `a.py` gaining a function `h` with no docstring, committed together as M1; the list re-rendered and committed as C2 | none; `h` now carries M1 at C2 |
| 3 | `remote add fx ../no-remote`, `update-ref refs/remotes/fx/main C2` | none |
| 4 | on C2: the list without `h`'s row, as `merge=ours` leaves it; `g`'s row given M1's sha; `a.py` gains `k` with no docstring; committed as C3 | none |
| 5 | `run_population_write` | `main's row`: `h` reads 1, M1, `seeded` · `new key`: `k` reads 1, C3, `seeded` · `held row`: `g` reads 1, M1, `seeded`; `bare` reads 1, C0, `seeded` |
| 6 | `h`'s row removed again; `update-ref refs/remotes/fx/main C0`, a base holding no list | `no home`: `h` reads 1, C3, `seeded`, exit 0 |

Step 4 models the drop as a commit on top of main's tip rather than as a merge commit. Both shapes give
the same base, because in both main's tip is a proper ancestor of HEAD, so `resolve_compare_base`
answers that tip. Each row compares full shas read by `git rev-parse`, never a literal.

| Row | Staged break that turns it red |
|---|---|
| `main's row` | line 180's old comprehension restored, so `h` reads C3 |
| `new key` | a key the base lacks given the base's values or no row, for example `base.get(k, held.get(k))` |
| `held row` | `base` consulted before `held`, so `g` reads C0 |
| `no base` | `read_base_list` raising on a None from `read_base_rows`, so the render exits 2 |
| `no home` | the same break as `no base`, or `rows or {}` turned into a refusal |

The staged break the main loop observes at the close is the first: the old comprehension restored at
`write_list`'s last line.

### What this does not check

- A base home that does not parse, and a rename read that fails. They return through the same `{}`
  branch as `no home`, and no plant stages them.
- A render run while a merge is in progress, before the merge commits. HEAD is then the branch tip, the
  base is the fork point, and a row main added after the fork still takes HEAD's sha. `--prepare`
  commits its merge before it renders, so the landing is covered.
- Whether the base's values are right. The writer copies what the ratchet will compare against.
- The other callers of `write_list`: `tools/playbook/positional.py` itself, `tools/playbook/gov_tag.py`
  and `tools/playbook/writing_practice.py`. They inherit the rule, and their own fixtures, which hold no
  remote, keep reading no base.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `read_base_list` | Python function | `lexicon naming predicates` |
| `check_held` | Python function | `lexicon naming predicates` |
| `held` | `PLANTS` key and `--fixture --plant` choice | ungraded: no naming cell declares plant keys |

`python tools/lexicon/lexicon.py --suggest <name> --as py.function` printed `OK` for both functions on
2026-12-22.

### Migration

None. A row the working list holds is written as today. Rows already re-dated on other branches are not
repaired (§3).

### Files touched (estimate)

- `tools/playbook/positional.py`
- `tools/playbook/code_enrich.py`
- `tools/playbook/README.md`
- `memory/map/generated/symbols.json`, re-rendered by `gen_map.py --write`, since both new functions are
  symbols of the map

### Alternatives rejected

- Writing the base read in `positional.py` from the factory's primitives. It would be a third copy of
  the chain `ratchet.py#read_base_rows` and `legacy_ledger.py#compare_to_base` already hold, and it could
  drift from the read the ratchet grades against.
- Calling `legacy_ledger.py#compare_to_base`. It judges rows by direction and returns findings, not the
  base's rows.
- Changing the pending list's merge driver. It is out of scope (§3), and the render would still stamp
  HEAD on any row a merge dropped in another registry written through `write_list`.

## 5. Production-readiness checklist

- **security** — No new write path. The writer reads one more blob at a resolved sha through the
  factory's `_run_git`, which passes an argv and never a shell string.
- **perf / scale** — One `git show` and one `git diff -M --name-status` per call that has a new key. On
  gov's tree the base read took under a tenth of a second on 2026-12-22 (PINNED). A call whose keys are
  all held pays nothing.
- **error / empty / loading states** — Each base failure is `{}`, and the writer falls back to HEAD's
  sha. A missing HEAD sha still refuses with today's text.
- **observability** — Unchanged: the writer prints nothing, and the ratchet leg reports any row it
  re-dates.
- **risks** — Every caller of `write_list` now gives a dropped row the base's values. That is the value
  the ratchet compares against, so no caller can newly red the ratchet. In a repository with no remote
  nothing changes.
- **testing** — The plant `held`, five arm rows, each with its staged break in §4, and the real-tree
  probe of AC6.
- **migration** — None.
- **user docs** — `help/code.md` states no stamp rule; `tools/playbook/README.md` gains one sentence.

## 6. Acceptance criteria

`P` is `python tools/playbook/code_enrich.py --fixture --plant held`, which runs the plant over its own
scratch repository and prints one `arm` line per row. It runs in seconds and needs no remote of gov.

- **AC1** — When `P` runs, the line `arm ok    code-enrich held main's row` prints: the row main added
  after the fork, missing from the branch's list, carries main's stamp M1 and `seeded`.
  Red when: `write_list`'s last line is the old comprehension, so the line reads FAIL with C3.
- **AC2** — When `P` runs, `arm ok    code-enrich held new key` prints: a key the base lacks carries
  the count 1, HEAD's sha C3 and `seeded`.
  Red when: a key the base lacks takes another row's values or is not written.
- **AC3** — When `P` runs, `arm ok    code-enrich held held row` prints: a held row whose sha differs
  from the base's keeps its own sha, and an untouched held row keeps the plant commit's.
  Red when: `base` is consulted before `held`.
- **AC4** — When `P` runs, `arm ok    code-enrich held no base` and `arm ok    code-enrich held no
  home` print, and `P` exits 0: with no remote, and with a base that holds no list, every new key
  takes HEAD's sha and the render refuses nothing.
  Red when: `read_base_list` refuses on a None from `read_base_rows`.
- **AC5** — When `git grep -n "read_base_list(" -- tools/playbook/positional.py` runs, it prints the
  definition and exactly one call besides it, and that call sits inside `write_list`'s
  `if any(k not in held for k in keys):` block.
  Red when: the base is read on every call, or twice.
- **AC6** — When the row of the definition `main` in `tools/memory-tree/ratchet.py`, which the base
  holds with the same values, is deleted from the working `memory/project/code-purpose-pending.txt`
  and `python tools/playbook/code_enrich.py --write` runs,
  `git diff --exit-code -- memory/project/code-purpose-pending.txt` exits 0.
  Red when: the old writer runs, so the row returns with HEAD's sha and the diff shows it.
  fixture: the worktree's `refs/remotes/origin/main` and a pending list current at HEAD, both held
  today; restore with `git checkout -- memory/project/code-purpose-pending.txt`.
- **AC7** — When `git grep -n "compare base" -- tools/playbook/README.md tools/playbook/positional.py`
  runs, it prints the `code_enrich.py` paragraph of the README and the docstring of `write_list`, each
  saying a row the list lacks takes the values the compare base holds for its key.
  Red when: a page still says every new row is written with HEAD's sha.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `playbook render selftest` · `tags positional selftest` · `ratchet (seed laundering)` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `govkit selftest` · `policy fixtures`

The close runs the push bar under `GATE_JOBS=1` once, after the unit is terminal, with
`ratchet (seed laundering)` among its legs, and lands through `tools/push-main.sh` with the hook on.
`playbook render selftest` is a kit leg the plain bar holds, so the plant runs at the bar only on the
owner's typed opt-in. The main loop observes the arm RED and GREEN by `P` directly.

New arm: tools/playbook/code_enrich.py plant held · covers AC1 AC2 AC3 AC4 · write_list's last line restored to the old comprehension, which reds the main's row line · none

## 8. Open questions

- **F1 — Where does the arm live, given that neither candidate leg runs on the plain bar?**
  The brief places it beside `code_enrich.py`'s plants or `positional.py`'s fixtures, whichever leg
  runs on the bar. Read in `tools/gate-legs.json` on 2026-12-22, both `playbook render selftest` and
  `tags positional selftest` are chunk `selftests`, which `run-gates.sh#derive_hold_source` holds
  unless `GATE_SELFTESTS` asks for it.
  - (a) A plant in `code_enrich.py#PLANTS`. It drives `run_population_write`, the real entry, and runs
    alone as `--fixture --plant held` in seconds.
  - (b) A row of `positional.py#run_selftest`. Its rows drive `gov_tag.py --fixture --plant
    positional-*` over other populations, none with a remote or a re-render of a generated list.
  - (c) A new repository leg that runs on every plain bar. That is a second mechanism (M2) and an edit
    to `tools/gate-legs.json`, which §3 excludes.

  Recommendation: (a). It exercises the path the landing takes, and the direct command is the
  observation the close makes.
  RESOLVED (agent, 2026-12-22, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft from `2026-12-22-prompt-TOOL-dHeldStamp-1-spec-brief`, unit 1.

## 10. Reuse audit

The seam is `tools/playbook/positional.py#write_list`, extended in place, per the reuse scout's record
`2026-12-22-build-TOOL-dHeldStamp-1-reuse-scout.md` (house index `f3807716`). The base read reuses
`tools/memory-tree/ratchet.py#read_base_rows` rather than a third copy of the chain, because it is the
read `run_seed_laundering` grades against and it returns `(None, why)` for exactly the brief's fallback
set. `ratchet.py` imports cleanly from `positional.py` once `load_ledger()` has put memory-tree on the
path, and it is part of the memory-tree kit an adopter installs. The test reuses
`tools/playbook/code_enrich.py#run_plant` and `PLANTS`, and the two-line remote idiom of
`tools/memory-tree/ratchet.py#write_fixture_repo`. `positional.py#run_selftest` was considered and
rejected for the test (§8 F1). The scout's claims were checked against source on 2026-12-22 and agree.

Recall terms used: `merge=ours generated ledger code-purpose-pending stamp HEAD sha seeded write_list seed laundering re-dated`.

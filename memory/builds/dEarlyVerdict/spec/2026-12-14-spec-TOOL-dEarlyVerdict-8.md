# TOOL-dEarlyVerdict-8 — routed-commits admits the lander's id-less mint commit by a `Gov-Mint:` trailer the lander writes, and waives the one landed mint that lacks it

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 527e0c25 · streams tooling · order 8

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 |
| [2026-12-14-build-TOOL-dEarlyVerdict-8-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-8-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-8-deviation-12.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-8-deviation-12.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-8-deviation-13.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-8-deviation-13.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-8-deviation-14.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-8-deviation-14.md) | deviation | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-10 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md) | research | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-8-fold.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-8-fold.md) | research | — |
| [2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md) | diff-review | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 |

<!-- /gen:spec-records -->

## 1. Goal

The attended lander commits its kit-version mint under the subject `mint: kit versions onto
<remote>/<branch> at <sha8>`, naming the newest unit its range attributes, with `Pass: none`. Where
no unit resolves, the mint names none, and routed-commits reds it as `no unit id`; c9e179d5 on main
is such a mint, so the WHOLE half reds main's own history, which remote CI grades. This unit gives
the lander a trailer of its own, `Gov-Mint:`, and admits an id-less mint that carries it, in both
halves. It waives c9e179d5 by name, and files the lander's half as an ask.

## 2. Scope (IN)

- **S1** — The key `Gov-Mint` registered as a `[[trailer]]` row of `tools/playbook/edges.toml`, a
  row with no `type`, beside `Red-fix` and `Commit-Checked`. Its value is the full sha of the tip
  the mint was minted onto. Observed by AC1.
- **S2** — `read_routed_commits` in `tools/memory-tree/routed_commits.py` reads `MINT_TRAILER`
  beside `Pass` and `Red-fix` where the trailer key table registers it, and sets each record's
  `mint` to its values, else to an empty list. The history store's bucket shape check compares the
  trailer keys with those read. Observed by AC2 and AC5.
- **S3** — `check_lander_mint(c)` and its branch in `check_routed_commits`: a graded commit naming
  no unit, not a lane candidate, is admitted when its subject is an id-less mint subject, its `Pass:`
  values read `none` alone, and its one `Gov-Mint:` value is a full sha whose first eight characters
  are the subject's `<sha8>`. Both halves read it, and each summary line counts it. Observed by AC2,
  AC3 and AC4.
- **S4** — c9e179d5 listed in `ROUTED_COMMIT_WAIVED`, its reason appended to the key's comment, and
  the kickoff manifest's `last-audit` re-stamped in the same commit. Observed by AC6.
- **S5** — An ask in this build's `BACKLOG.md`, filed through the record door, for the lander to
  write the trailer, and a `KEEP · TOOL-dEarlyVerdict-9` row beside it naming `tools/push-main.sh` as
  a sibling session's file. This unit is the build's last, so its CLOSED header finishes the build;
  the build index's V10 verdict refuses a finished build holding an ask that derives OPEN with no
  status row, and KEEP is the row that answers V10 and derives no status, so the ask stays live past
  the close. Observed by AC7.
- **S6** — The docs: `help/tags.md` lists the key among the value-only keys, and the
  `routed_commits.py` row of `tools/memory-tree/README.md` names the admission. Observed by AC8.

## 3. Non-goals (OUT)

- No edit of `tools/push-main.sh`. It is a sibling session's file, and S5's ask carries its half.
- No admission for the lander's `steps: gov first` and `regen: generated outputs` commits, which
  are id-less in the same case. The brief names the mint alone; the ask may name them as a follow-up.
- No admission for 469e1649, `records(TOOL-aHostedFleet-1)`, whose unit has no spec. It is another
  class and stays red.
- No edit of `FLOOR_KEYS` or of the trailer reader. The reader is one byte-identical block in three
  kits, one of them a sibling session's. Under the floor the key is unregistered and the admission is
  off, so an id-less mint reds as it does at BASE.
- No change to the lane, its limits, or the waiver rule: `ROUTED_COMMIT_WAIVED` is still read in
  WHOLE alone.
- No edit under `tools/roles/`, `tools/hooks/scratch-guard.js`, `tools/memory-tree/build_records.py`,
  `tools/workflows/`, `skills/session-kickoff/`, `tools/run-gates/`, `tools/unattended/` or
  `tools/push-main.sh`.

### Edges

- **hands-off** external — the lander, `tools/push-main.sh`, writes `Gov-Mint: <full sha>` in the
  mint commit's last paragraph beside `Pass: none`, through the ask S5 files.

## 4. Design

### Where the code was read

Every citation was read at BASE `527e0c25`.

| Fact | Where |
|---|---|
| The attended mint's subject and its `Pass: none` paragraph | `tools/push-main.sh@a9970088:2328` |
| Its unit is the range's newest, and none where nothing resolves | `tools/push-main.sh#read_mint_unit` |
| c9e179d5's message: the bare subject, a blank line, `Pass: none` | `git log -1 --format=%B c9e179d5` |
| The reader reads the requested keys and refuses one the table does not register | `tools/memory-tree/commit_trailers.py#read_commits` |
| The table is the playbook kit's `edges.toml`, else the floor keys | `tools/memory-tree/commit_trailers.py#read_key_table` |
| The value-only rows, `Red-fix` and `Commit-Checked` among them | `tools/playbook/edges.toml@5b6635b8:341`, `tools/playbook/edges.toml@5b6635b8:345` |
| The log pass requests `Pass` and `Red-fix` | `tools/memory-tree/routed_commits.py@4fc2ee0d:357` |
| A cached bucket must hold exactly those two trailer keys | `tools/memory-tree/routed_commits.py@4fc2ee0d:381` |
| The store's key includes the table's bytes | `tools/memory-tree/routed_commits.py@4fc2ee0d:405` |
| A unit-less commit is a lane candidate, else `names no unit` | `tools/memory-tree/routed_commits.py@4fc2ee0d:684`, `tools/memory-tree/routed_commits.py@4fc2ee0d:686` |
| The summary line and its optional `red-fix` count | `tools/memory-tree/routed_commits.py@4fc2ee0d:752` |
| The bare mint arm: an id-less mint reds `no unit id` | `tools/memory-tree/routed_commits.py@4fc2ee0d:1173` |
| The waiver list and its derivation comment | `.memory-tree.conf@cc643290:15`, `.memory-tree.conf@cc643290:30` |

### The key (S1)

```toml
[[trailer]]
key = "Gov-Mint"           # value: the full sha of the tip a mint was minted onto, written by the lander, read by the routed-commit gate
```

The row sits after `Commit-Checked`'s. It carries no `type`, so the commit adapter passes over it
and no edge is read from it.

### The read (S2)

```python
MINT_TRAILER = "Gov-Mint"
MINT_SUBJECT = re.compile(r"mint: kit versions onto \S+ at ([0-9a-f]{8})")
```

`read_routed_commits` computes its key tuple once per call: `("Pass", RED_FIX_TRAILER)`, plus
`MINT_TRAILER` where `read_key_table()` registers it. `read_logged_commits` requests that tuple;
`derive_routed_record` sets `c["mint"] = c["trailers"].get(MINT_TRAILER, [])` less blank values;
`parse_bucket` compares `set(row["trailers"])` with the tuple's set. The store's key already holds
the table's bytes and this file's, so a bucket written before the change misses and is re-read.

### The admission (S3)

```python
def check_lander_mint(c) -> bool:
    """True when `c` is the lander's id-less mint (TOOL-dEarlyVerdict-8): its subject is
    `MINT_SUBJECT` whole, its `Pass:` values are the token `none` alone, and its one `Gov-Mint:`
    value is 40 lowercase hex opening with the subject's sha8.
    WHAT IT DOES NOT CHECK: that the lander wrote the commit, that the sha names the tip it minted
    onto, or what the commit changes; a hand-written commit spelling all three passes."""
```

The `Pass:` test is `derive_tokens(" ".join(c["trailers"]["Pass"])) == ["none"]`, the reader's one
token rule, imported from `commit_trailers` beside `derive_attribution`. In `check_routed_commits`, one branch follows the lane-candidate branch:
`elif not ids and check_lander_mint(c): mint_n += 1`. A mint carrying a `Red-fix:` trailer stays a
lane candidate. Each population's summary gains ` · <n> lander mint(s)` after the red-fix count,
where `n` is not zero. The admission reads no waiver, so it holds in RANGE.

### The waiver (S4)

`ROUTED_COMMIT_WAIVED` gains `c9e179d518d2`. The comment above it gains one clause: the attended
lander's id-less mint `c9e179d5` of 2026-12-06, committed before the lander wrote the `Gov-Mint:`
trailer (`TOOL-dEarlyVerdict-8`). The key's derivation rule, "list exactly the shas it names under
FAILED", would also list 469e1649. This unit adds c9e179d5 alone, because 469e1649 is another
class, and the clause says so. `.memory-tree.conf` is on the kickoff manifest's `watch:` line, so the
commit also re-stamps `memory/guides/SESSION-KICKOFF.md`'s `last-audit`.

### The ask (S5)

```bash
python tools/memory-tree/gov_record.py new ask --build dEarlyVerdict --family TOOL \
  --text "the attended lander, tools/push-main.sh, writes Gov-Mint: <full sha of the tip it minted onto> in the mint commit's last paragraph, beside Pass: none, so routed-commits admits an id-less mint (TOOL-dEarlyVerdict-8)" \
  --sev MED "an id-less mint reds the routed-commits leg in WHOLE until the lander writes the trailer" \
  --clause accept "a lander run whose range attributes no unit commits a mint whose git log -1 --format=%B ends in a paragraph holding Pass: none and Gov-Mint: <40 hex>, and routed_commits.py admits it"
```

The two trailer lines go in one `-m` value, `$'Pass: none\nGov-Mint: '"$mt"`, so both sit in the
last paragraph git reads as the trailer block. The `--text` names `tools/push-main.sh`, so the row
it writes is the one AC7's grep finds. The ask is filed as TOOL-dEarlyVerdict-9, and its id is
recorded in the pass commit's message.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `Gov-Mint` | trailer key, a `[[trailer]]` row | the trailer reader's registration |
| `MINT_TRAILER`, `MINT_SUBJECT` | constants | none |
| `check_lander_mint` | function | the lexicon's `py.function` cell (`--suggest`: OK) |
| `lander mint(s)` | summary field | none |

### Files touched (estimate)

- `tools/memory-tree/routed_commits.py`
- `tools/playbook/edges.toml`
- `.memory-tree.conf`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp
- this build's BACKLOG.md, created by the ask the door writes, with its KEEP row
- `help/tags.md`
- `tools/memory-tree/README.md`
- `memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-8-1-acceptance-ledger.md`,
  the log record memory hygiene's acceptance-ledger check wants evidencing AC1 to AC8 of a CLOSED
  unit, declared by `--dispatch`
- `memory/map/generated/symbols.json`, regenerated because the codebase-map freshness test reads it
  stale for the new `check_lander_mint`, declared by `--dispatch`

### Alternatives rejected

- **Reuse `Gov-Act:`.** It declares a `made-by` edge to an act id, and the DEFERRED
  `TOOL-dWellOiledMachine-33` plans the lander's commits to carry `Gov-Session:` and no `Gov-Act:`.
- **Admit the subject alone.** The subject is the lander's spelling and anyone's; the trailer is a
  second, deliberate mark, and its sha ties it to the subject.
- **Add the key to `FLOOR_KEYS`.** The canonical copy and the unattended kit's copy must move with
  it, and the second is a sibling session's.
- **Name the unit in every mint.** That is the lander's `read_mint_unit`, and it names none exactly
  where no unit resolves.

## 5. Production-readiness checklist

- **security** — The admission widens what the leg admits by one shape, which a hand-written commit
  can spell. The shape needs the exact subject, `Pass: none` and a matching sha, and
  `check_lander_mint`'s docstring names what it does not check.
- **perf / scale** — One more format field in the one log pass; no spawn.
- **error / empty / loading states** — An unregistered key leaves the admission off, and the leg
  reads as at BASE. A blank or malformed value admits nothing.
- **observability** — The summary's `lander mint(s)` count.
- **risks** — The history store's buckets all miss once, at the first run after the change, and are
  re-read and re-written by the log pass.
- **testing** — The New arm in §7, seen red before the change.
- **migration** — None for history: c9e179d5 is waived by name, and every other mint names a unit.
- **user docs** — `help/tags.md` and the kit README (S6).

## 6. Acceptance criteria

The commands run from the worktree root, with `PY` set by `. tools/lib/resolve-python.sh &&
PY=$(resolve_python)`. A probe is `"$PY" -c` with `tools/memory-tree` on `sys.path`, importing
`routed_commits`, with `resolve_store` replaced by the store-off stand-in `run_selftest` uses. Its
fixture is `build_fixture` and `set_fixture_conf` over the bare-mint arm's four commits, its mint's
subject `mint: kit versions onto upstream/main at 1234abcd`, and `M` a 40-hex value opening
`1234abcd`.

- **AC1** — When a probe imports `commit_trailers` from `tools/memory-tree` and reads
  `read_key_table()[0]`, it holds `Gov-Mint`.
  Red when: the row is absent and the reader refuses the key.
- **AC2** — When the fixture's mint carries `Pass: none` and `Gov-Mint: M` in its last paragraph,
  `check_routed_commits` with `GATE_PUSH_BASE` unset exits 0 and its summary carries `1 lander
  mint(s)`. With `GATE_PUSH_BASE` at the spec commit, the RANGE line carries it too.
  Red when: the mint reds `no unit id`, as at BASE.
- **AC3** — When the mint carries `Pass: none` alone, the run exits 1 and names it `no unit id`.
  With `Gov-Mint:` opening another sha8, or holding a value that is not 40 hex, it exits 1.
  Red when: an id-less commit without a matching trailer is admitted.
- **AC4** — When the mint's subject is `chore: versions` with both trailers, or its `Pass:` reads a
  unit id that no spec defines, the run exits 1.
  Red when: the trailer admits a commit that is not the lander's mint shape.
- **AC5** — When the probe sets `routed_commits.read_key_table` to return the floor keys, AC2's mint
  exits 1 naming `no unit id`, and no `ValueError` is raised.
  Red when: an unregistered key is requested, so the reader refuses the log.
- **AC6** — When `grep -c "c9e179d518d2" .memory-tree.conf` runs it prints 1, and
  `"$PY" tools/memory-tree/routed_commits.py` with `GATE_PUSH_BASE` unset names no `c9e179d5` line
  under its FAILED list.
  Red when: c9e179d5 is still listed, or the waiver is stale.
  cost: one WHOLE run of the leg over this history, minutes on a cold store.
- **AC7** — When `grep -n Gov-Mint BACKLOG.md` runs in this build's folder, one ask row names
  `tools/push-main.sh`'s mint and carries an `accept` clause.
  Red when: no ask carries the lander's half.
- **AC8** — When `grep -n "Gov-Mint" help/tags.md tools/memory-tree/README.md` runs, each file
  holds a line naming the key and the lander's mint.
  Red when: a page omits the key.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `routed-commits selftest` · `policy fixtures` · `recall floor` · `recall floor arms` · `kit/dogfood doc parity` · `straggler-guard arms` · `transition-audit arms` · `docs`

New arm: `tools/memory-tree/routed_commits.py` · covers AC2 AC3 AC4 AC5 · its `--selftest` gains an arm beside the bare-mint arm, a mint with and without `Gov-Mint:`, with a mismatched sha, under the floor keys, in WHOLE and in RANGE; its failing case is the `check_lander_mint` branch deleted · the suite's recorded count, where one is declared

The suite is run directly by the main loop at the close, and, being slow, only on the owner's typed
opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, from the brief's item 8 and the framing of
  `2026-12-14-prompt-TOOL-dEarlyVerdict-1-5-spec-writer`, grounded at `527e0c25`.
- rev-2 · 2026-12-14 · §4 The ask · S5 · AC7 · folds `2026-12-14-build-TOOL-dEarlyVerdict-8-deviation-12`
  (editorial): the ask's `--text` opens "the attended lander, tools/push-main.sh, writes Gov-Mint:",
  so the row names the lander's file as AC7 grades; filed as TOOL-dEarlyVerdict-9.
- rev-2 · 2026-12-14 · §2 S5 · folds `2026-12-14-build-TOOL-dEarlyVerdict-8-deviation-13`
  (additive): BACKLOG.md also carries `KEEP · TOOL-dEarlyVerdict-9`, so the closed build's open ask
  answers V10 and stays live past the close.
- rev-2 · 2026-12-14 · §4 Files touched · folds `2026-12-14-build-TOOL-dEarlyVerdict-8-deviation-14`
  (additive): the list gains the unit's acceptance ledger and the regenerated
  `memory/map/generated/symbols.json`, each declared by `--dispatch`.

## 10. Reuse audit

The seams extended: `tools/memory-tree/routed_commits.py#read_routed_commits`'s one log pass and its
store, `#check_routed_commits`'s attribution branches, and the trailer key table
`tools/playbook/edges.toml` through `tools/memory-tree/commit_trailers.py#read_key_table`, whose
value-only rows are the registered form for a key with no edge. `derive_tokens` is the reader's one
token rule. `reuse_lookup.py "exempt the lander mint commit from the routed commit check"` ranked
`check`, `write_commit`, `build_commit` and other name-stem helpers; none admits a commit by a
trailer. The lane's admission of a unit-less commit by its `Red-fix:` trailer is the precedent this
follows. The recall probe found `TOOL-aRoutedQuill-3`, which made the mint name its unit, and the
DEFERRED `TOOL-dWellOiledMachine-33`, whose `Gov-*` trailers on the lander this does not take.

Recall terms used: commit-msg pre-commit Red-fix trailer leg manifest frozen CLOSED spec deviation join citation re-pin lander mint routed-commits

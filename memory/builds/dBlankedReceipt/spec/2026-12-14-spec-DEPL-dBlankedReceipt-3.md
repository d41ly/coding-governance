# DEPL-dBlankedReceipt-3 — the `gate_leg` key sets in `DESCRIPTOR_KEYS` cover every key the runner reads, joined to its own catalogs by a selftest arm

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 85bb5374 · streams deployer · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-DEPL-dBlankedReceipt-3-1-acceptance-ledger.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-3-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-3-deviation-7.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-3-deviation-7.md) | deviation | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2 DEPL-dBlankedReceipt-4 DEPL-dBlankedReceipt-5 DEPL-dBlankedReceipt-6 |
| [2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2 DEPL-dBlankedReceipt-4 DEPL-dBlankedReceipt-5 DEPL-dBlankedReceipt-6 |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-3-1-prompt-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-3-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-3-2-spec-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-3-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-3-3-prompt-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-3-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-3-4-spec-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-3-4-spec-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-3-fold.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-3-fold.md) | research | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-3-promotion-brief.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-3-promotion-brief.md) | research | — |
| [2026-12-14-review-DEPL-dBlankedReceipt-3-closing-diff-round2.md](../reviews/2026-12-14-review-DEPL-dBlankedReceipt-3-closing-diff-round2.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

`DESCRIPTOR_KEYS` types the four `gate_leg` key sets from the keys the tree uses today. Those sets
are narrower than what the leg factory reads, so selfcheck arm 3e refuses a supported key such as
`reads = { paths = [...] }` and tells the author to delete it. This unit declares those sets to
cover every key the factory admits. A `govkit selftest` arm joins every reader's own key catalog to
`DESCRIPTOR_KEYS`, so the two cannot drift apart unseen again. It closes H1 of the closing diff review,
round 1, and owns the brief's D6 and T4.

## 2. Scope (IN)

- **S1** — The `gate_leg` and `gate_leg.gov` tables of `DESCRIPTOR_KEYS` declare every `LEG_KEYS`
  member except `pass_leg`. The row table also declares `gov`, `unguarded_why`, `history_depth` and
  `red_after_land`, and the `gov` table declares none of these four. The factory's share of both
  tables is spelled once, as `LEG_RENDERED_KEYS`. Observed by AC1.
- **S2** — The `gate_leg.reads` and `gate_leg.gov.reads` tables both declare `READ_CLASSES` plus
  `paths`, spelled once as `LEG_READ_MEMBERS`. Observed by AC1 and AC6.
- **S3** — `CATALOG_JOINS` in `tools/govkit/selftest.py`, nine rows. Each row names one reader
  catalog, where it is read, the tables `DESCRIPTOR_KEYS` must declare it for, and the keys it
  excludes, each with its reason. Observed by AC2, AC3 and AC4.
- **S4** — `load_catalog_module` and `read_catalog_keys`, which load a catalog from the tree and
  return its keys. Observed by AC2 and AC5.
- **S5** — `derive_catalog_gaps`, which returns one finding per catalog key that `DESCRIPTOR_KEYS`
  does not declare for a table, and one per catalog that does not load, joins nothing, or excludes a
  key it does not hold. Observed by AC2, AC3, AC4 and AC5.
- **S6** — The selftest arm `check_descriptor_catalog_arms`, called from `main` after
  `check_descriptor_key_arms`. Its call is observed by AC8. Its arms are NOT OBSERVED by a criterion
  of this pass: they re-observe AC2, AC4, AC5 and AC6 inside the suite, are declared under §7, and the
  main loop observes them RED then GREEN at the close.
- **S7** — The `govkit selftest` leg's guard in `tools/govkit/registry.toml` gains the four catalog
  files outside `tools/govkit/` that the join reads, and `tools/gate-legs.json` is re-rendered.
  Observed by AC7.
- **S8** — The descriptor-authoring paragraph of `WIRE-INTO-PROJECT.md` gains one sentence: a table
  whose reader keeps its own key catalog is joined to it by `govkit selftest`, so a key added to such
  a catalog is declared in `DESCRIPTOR_KEYS` in the same change. Observed by AC9.

## 3. Non-goals (OUT)

- The other four items of the same review, M1, L1, L2 and L3: arm 3e's absent-kit skip, its unarmed
  `continue`, its comment on keys built from tuples, and spec 2's owed writers grep. Those belong to
  the build's unit 4, DEPL-dBlankedReceipt-4. This unit changes neither `check_descriptor_keys` nor
  its finding texts.
- Any change to the leg factory, the runner's canary, or any reader catalog. The join reads them and
  writes nothing.
- The reverse join, a key `DESCRIPTOR_KEYS` declares that no catalog holds. `gov`, `unguarded_why`,
  `history_depth` and `red_after_land` are legitimately such keys, and unit 2's reader check, its
  S4, already grades each one's citation.
- Descriptor tables whose reader keeps no key catalog. Their typed sets stay graded by arm 3e's walk
  and the reader check alone.
- The registry's `[[exempt_leg]]` rows, which are not descriptor tables.
- A hand bump of the govkit version. See §4, Rollout.
- Any write into an adopter repository.

### Edges

- **consumes-from** external — DEPL-dBlankedReceipt-2, CLOSED and landed at `09ecc844`:
  `DESCRIPTOR_KEYS`, `check_descriptor_keys`, selfcheck arm 3e, and the gov copy that
  `check_descriptor_key_arms` runs in. Without them this unit has no declaration to widen and no arm
  to join. That spec is CLOSED, so it cannot carry the reciprocal hands-off line.

## 4. Design

### The defect, measured at `85bb5374`

The four tables, as `tools/govkit/govkit.py@47261ce7:3913`-`3921` declares them:

| Table | Declared |
|---|---|
| `gate_leg` | `argv`, `ceiling`, `doc_reads`, `enforces`, `gov`, `guard`, `name`, `pack`, `purpose`, `reads`, `stage`, `subject`, `tag`, `tests`, `unguarded_why`, plus `history_depth`, `precommit` and `red_after_land` cited at `govkit.py` |
| `gate_leg.gov` | `argv`, `ceiling`, `chunk`, `guard`, `reads`, `signature`, plus `precommit` cited at `govkit.py` |
| `gate_leg.reads` | `base`, `history`, `remote` |
| `gate_leg.gov.reads` | `base`, `clock`, `history` |

The leg factory reads more than this:

- `tools/run-gates/leg_factory.py#render_rows` copies onto gov's manifest row every key of a
  declaration's row, and of its `[gate_leg.gov]` table, that is a member of `LEG_KEYS`.
  `LEG_KEYS` is read from the canary line `tools/run-gates/run-gates.test.sh@f010fc0e:424` by
  `tools/run-gates/leg_factory.py#read_leg_keys`. A `pass_leg` on either side is refused, because
  `pass_legs.py` derives it at the render.
- `tools/run-gates/leg_factory.py#check_declarations` grades `reads` on both sides against
  `READ_CLASSES` plus `paths` (`tools/run-gates/leg_factory.py@718872c3:604`). `reads.paths` is the
  supported TOOL-aLoweredFloor-7 member.
- `KEY_ORDER` (`tools/run-gates/leg_factory.py@718872c3:221`) is `LEG_KEYS` less `precommit`.

The keys the factory reads and `DESCRIPTOR_KEYS` does not declare, PINNED on 2026-12-14 at
`85bb5374` by a probe that imported both modules:

| Table | Missing |
|---|---|
| `gate_leg` | `chunk`, `impure`, `level`, `scope_of`, `signature` |
| `gate_leg.gov` | `doc_reads`, `enforces`, `impure`, `level`, `name`, `pack`, `purpose`, `scope_of`, `stage`, `subject`, `tag`, `tests` |
| `gate_leg.reads` | `clock`, `paths` |
| `gate_leg.gov.reads` | `paths`, `remote` |

The same probe planted `reads = { paths = ["{kit}/"] }` on the row and in the `[gate_leg.gov]` table
of the drift-audit kit's `drift-audit wiring` leg, in memory. `check_descriptor_keys` named
`undeclared key 'paths'` in both `reads` tables, while `render_rows` and `check_declarations`
returned nothing for that leg. Gov is green today only because no descriptor spells any missing key.

### Data model

Two constants sit directly above `DESCRIPTOR_KEYS` in `tools/govkit/govkit.py`. Their keys are
SPELLED BARE, as the rows of `DESCRIPTOR_KEYS` are:

```python
#: The LEG_KEYS members the leg factory renders from a [[gate_leg]] declaration onto gov's manifest
#: row, from the row or from its [gate_leg.gov] table: every member but `pass_leg`, which pass_legs.py
#: derives and the factory refuses on a declaration, and `precommit`, which govkit.py reads.
#: govkit selftest's catalog join reds when the factory's KEY_ORDER or LEG_KEYS holds a member that
#: neither table declares (DEPL-dBlankedReceipt-3).
LEG_RENDERED_KEYS = ("argv ceiling chunk doc_reads enforces guard impure level name pack purpose "
                     "reads scope_of signature stage subject tag tests")
#: Every member a leg's `reads` table admits, on the row or under [gate_leg.gov]: the leg factory's
#: READ_CLASSES, and `paths`, the one member that is no class (TOOL-aLoweredFloor-7).
LEG_READ_MEMBERS = "base clock history paths remote"
```

The four rows of `DESCRIPTOR_KEYS` become:

| Table | Reader `tools/run-gates/leg_factory.py` | Reader `tools/govkit/govkit.py` |
|---|---|---|
| `gate_leg` | `LEG_RENDERED_KEYS`, `gov`, `unguarded_why` | `history_depth`, `precommit`, `red_after_land` |
| `gate_leg.gov` | `LEG_RENDERED_KEYS` | `precommit` |
| `gate_leg.reads` | `LEG_READ_MEMBERS` | none |
| `gate_leg.gov.reads` | `LEG_READ_MEMBERS` | none |

`gov` and `unguarded_why` are read by the factory from the row only
(`tools/run-gates/leg_factory.py#read_declarations`, `tools/run-gates/leg_factory.py#check_declarations`).
`history_depth` and `red_after_land` are read by govkit from the row only. Under `[gate_leg.gov]` the
factory names each of the four as `no member of LEG_KEYS`, so the `gov` table declares none of them.

Every key the factory is cited for is spelled in quotes in `leg_factory.py`: each `LEG_RENDERED_KEYS`
member in `KEY_ORDER`, each read class in `READ_CLASSES`, and `paths`, `gov` and `unguarded_why` at
their reads. So the reader check of unit 2 passes the new citations. `precommit` stays cited at
`govkit.py`, because `leg_factory.py` never spells it in quotes.

### Which catalogs, and the predicate that found them

The brief names the leg factory's catalogs and the three tuples already used to build tables. The
class is wider: any declared tuple a reader keeps for a descriptor table's keys is a second spelling
of that table. The predicate was a grep for module constants named `*KEYS`, `*FIELDS`, `*CLASSES` or
`*ORDER` over the eleven files `DESCRIPTOR_KEYS` cites, plus the `LEG_KEYS` line of the canary. Each
hit was read and kept only if it lists the keys of a descriptor table:

| Catalog | Where it is read | Tables |
|---|---|---|
| `FORK_RULE_KEYS` | govkit's own module | `files` |
| `OUTCOME_PROBE_KEYS` | govkit's own module, its keys | `outcome.probe` |
| `OBSERVED_KEYS` | govkit's own module (`tools/govkit/govkit.py@47261ce7:6281`) | `gate_runner_seed` |
| `STEP_KEYS` | govkit's `upgrade_steps` module | `upgrade` |
| `KEY_ORDER` | `tools/run-gates/leg_factory.py` | `gate_leg`, `gate_leg.gov` |
| `LEG_KEYS` | `tools/run-gates/leg_factory.py`, through its `read_leg_keys` | `gate_leg`, `gate_leg.gov` |
| `READ_CLASSES` | `tools/run-gates/leg_factory.py` | `gate_leg.reads`, `gate_leg.gov.reads` |
| `DRIVE_FIELDS` | `tools/playbook/render_playbook.py` | `drive` |
| `LEDGER_FIELDS` | `tools/lib/legacy_ledger.py` | `ledger` |

`KEY_ORDER` and `LEG_KEYS` each exclude `pass_leg`, with the reason that `pass_legs.py` derives it and
the factory refuses it on a declaration. No other row excludes a key.

The predicate's other hits are not descriptor key sets. They are `POLICY_KEYS`, `ROLLBACK_FIELDS`,
`CONTRIB_CLASSES`, the `upgrade_steps` refusal tables and `NODE_KEYS`, which is `fleet.toml`'s. Today
three rows join green against their hand-typed tables: `OBSERVED_KEYS`, `DRIVE_FIELDS` and
`LEDGER_FIELDS`. Each is still a second spelling, and so each is joined.

### The join

In `tools/govkit/selftest.py`, beside the arm:

- **`load_catalog_module(root, where)`** returns a module. `where` is `govkit`, which answers
  `govkit_module()`, or `govkit.upgrade_steps`, which answers that module's `upgrade_steps`. Any other
  value is a `{prefix}` path. It is resolved through `resolve_prefix_token` against the tool root `PFX`
  names, and the file is loaded by `importlib.util.spec_from_file_location` under the module name
  `catalog_<stem>`, with its own directory first on `sys.path`. `sys.path` is restored afterwards, the
  pattern of
  `tools/govkit/govkit.py#derive_kit_attestations`. govkit is never loaded a second time, for the
  reason `govkit_module`'s docstring gives.
- **`read_catalog_keys(root, where, name) -> set[str]`** returns a catalog's keys. A catalog named
  `LEG_KEYS` is read through the loaded module's `read_leg_keys(root, <tool root>)`, the one reader of
  the canary line. Every other name is read as a module attribute. A tuple, list or set gives its
  members, and a dict gives its keys. A missing file, a missing attribute, or any other value raises
  `LookupError` naming why.
- **`derive_catalog_gaps(root, declared, joins=CATALOG_JOINS) -> tuple[list[str], int]`** returns the
  findings, in row order, and the number of joined pairs. A pair is one catalog key, excluded keys
  taken out, against one of its row's tables. `declared` is passed in rather than read from the
  module, so a staged break hands it a modified copy and never mutates the module's table.

The finding texts, which the criteria grep. `<where>` prints the row's `where` as spelled:

```text
catalog <name> (<where>) holds '<key>', and DESCRIPTOR_KEYS does not declare it for table <table> — arm 3e would refuse a key its reader reads and tell the author to remove it. Declare it there with its reader
catalog <name> (<where>) does not load: <reason>
catalog <name> (<where>) joins no key — it is empty, or every key it holds is excluded
catalog <name> (<where>) excludes '<key>', which it does not hold — the exclusion is stale
```

A catalog that does not load is a finding, never a skip. The join runs over gov's own tree only,
where every catalog is present, so there is no absent-kit case to excuse.

### The selftest arm

`check_descriptor_catalog_arms(gcopy, run_selfcheck)` follows `check_descriptor_key_arms`, the
staged-break pattern, and runs in the same gov copy `main` builds for it:

1. LIVENESS: `derive_catalog_gaps(GOV_ROOT, gk.DESCRIPTOR_KEYS)` returns no finding and a pair count
   above zero.
2. For each row and each of its tables, the first catalog key in sorted order, excluded keys taken
   out, is deleted from a deep copy of the table in `gk.DESCRIPTOR_KEYS`. The join over that copy
   names the key and the table, and at least one finding names the row's catalog. The join over an
   unmodified copy names nothing.
3. Each of the join's own refusals: an exclusion naming a key the catalog lacks, a catalog name the
   module lacks, a file that does not exist, and a row whose every key is excluded. Each prints its
   finding once.
4. In the gov copy, `reads = { paths = ["{kit}/"] }` is planted as a row line directly after
   `name = "drift-audit wiring"`, and as the first line of the `[gate_leg.gov]` table that follows
   it, in the drift-audit kit's `kit.toml`. The path is spelled through `KIT_NAMES["drift-audit"]`.
   A LIVENESS check asserts both replacements matched. Then:
   - `run_selfcheck(gcopy)` exits 0, and its output carries no `undeclared key` line.
   - In process, the copy's leg factory, loaded by `load_catalog_module(gcopy, ...)`, runs
     `read_declarations(gcopy, gk)`, `render_rows` and `check_declarations`. They return no finding
     naming `drift-audit wiring`.
   - Two controls show each half can fire. With `history = "h"` added to the planted `gov` table, the
     factory names the leg `beside history`. With `paths` removed from `gk.DESCRIPTOR_KEYS
     ["gate_leg.reads"]`, under the keep-and-restore pattern `check_descriptor_key_arms` uses,
     `check_descriptor_keys` over the copy's planted descriptor names
     `table gate_leg.reads: undeclared key 'paths'`.
   - The file is restored and `run_selfcheck(gcopy)` exits 0.

### The guard

The `govkit selftest` leg is the registry's `[[exempt_leg]]` row at
`tools/govkit/registry.toml@b0cc14e8:846`. Its guard names `tools/govkit/`, so the join already
runs when `DESCRIPTOR_KEYS` moves. It does not run when only a catalog moves, yet a catalog move is the
drift this join exists to catch. The runner reuses a leg's verdict while nothing its guard names has
moved. So the four catalog files outside `tools/govkit/` join the guard, each spelled through the
`{prefix}` token as the guard's other entries are: `tools/run-gates/leg_factory.py`,
`tools/run-gates/run-gates.test.sh`, `tools/playbook/render_playbook.py` and
`tools/lib/legacy_ledger.py`. `tools/gate-legs.json` is
re-rendered by `leg_factory.py --write`. The leg is held, so the widening adds runs only under the held
self-tests.

### What the join does not check

- That a declared key's cited reader reads it from that table. That is unit 2's floor, unchanged.
- The reverse direction, a declared key that no catalog holds.
- A reader that keeps no catalog. That table's typed set is graded only by arm 3e and the reader
  check.
- A catalog not in `CATALOG_JOINS`. A new reader catalog joins only when someone adds its row. The
  predicate above is how this unit found its nine rows, and nothing re-runs it.
- A commit that moves a catalog outside the leg's guard, which S7 closes for today's four files only.
- Whether an exclusion's reason is true. The stale-exclusion finding grades membership only.

### Rollout

The govkit version is not hand-bumped. Unit 2 moved it to 1.15, and `origin/main` held 1.14 on 2026-12-14, so
1.15 is unreleased. The lander mints the bump that dates this unit's move, `govkit.py mint`, as
`tools/govkit/govkit.py#cmd_epoch` states: "a branch owes none". One release then carries units 2, 3
and 4 together. This unit lands before unit 4, `order 3`, because both edit `DESCRIPTOR_KEYS`, its
comment and `selftest.py`.

### Inventory

| Minted | Kind | Cell |
|---|---|---|
| `LEG_RENDERED_KEYS`, `LEG_READ_MEMBERS` | constants in `tools/govkit/govkit.py` | none declared for constants |
| `CATALOG_JOINS` | constant in `tools/govkit/selftest.py` | none declared for constants |
| `load_catalog_module` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by `tools/lexicon/lexicon.py --suggest` |
| `read_catalog_keys` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by the same |
| `derive_catalog_gaps` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by the same |
| `check_descriptor_catalog_arms` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by the same |

### Alternatives rejected

- **Build the `gate_leg` sets in govkit by importing the leg factory.** `DESCRIPTOR_KEYS` is built at
  import, and govkit loads in scratch govs and adopter trees that carry no `run-gates` kit. The leg
  factory imports this kit's `regen` at load. Spec 2 rejected the same coupling for `DRIVE_FIELDS`
  and `LEDGER_FIELDS`.
- **The join as a selfcheck arm, run on every bar.** Selfcheck runs over the scratch govs selftest
  builds, which hold no leg factory. It would need an absent-catalog skip, which is the class M1 of
  the same review names. The selftest join runs over gov's full tree, where a missing catalog is a
  finding.
- **One shared catalog module that both the factory and govkit import.** `LEG_KEYS` lives in a shell
  canary that the runner reads too. Moving it edits the run-gates kit and its version for a join a
  selftest can make.
- **A `reads` set built from `READ_CLASSES` alone.** `paths` is a supported member that is no class.
  The factory grades it separately at `tools/run-gates/leg_factory.py@718872c3:608`.

### Files touched (estimate)

- `tools/govkit/govkit.py`: S1 and S2
- `tools/govkit/selftest.py`: S3 to S6
- `tools/govkit/registry.toml`: S7
- `tools/gate-legs.json`: S7, re-rendered by `leg_factory.py --write`
- `memory/guides/SESSION-KICKOFF.md`: its `watch:` line names `tools/gate-legs.json`, so its
  `last-audit` stamp moves in the same commit
- `WIRE-INTO-PROJECT.md`: S8

## 5. Production-readiness checklist

- security — no new write path or surface. The join reads gov's own files, and the arm writes only
  inside the scratch gov copy and restores what it plants.
- perf / scale — the join loads three modules and joins 112 pairs, PINNED on 2026-12-14 at
  `85bb5374` by the probe in §4 and DERIVED at the run by AC2. That takes milliseconds. The arm adds
  two `selfcheck` runs over the gov copy that `main` already builds. UNVERIFIED: their time against
  the leg's 11750-second ceiling, which the builder measures and records in the acceptance ledger.
- error / empty / loading states — a catalog that does not load, is empty, or has every key excluded
  is a finding, never a pass.
- observability — every finding names the catalog, where it is read, and the key and table it
  concerns.
- risks — loading `render_playbook.py` and `leg_factory.py` into the selftest process leaves their
  sibling modules cached in `sys.modules`. A later arm that imports a module of the same name from a
  scratch tree would get gov's copy. The loader names each module `catalog_<stem>`, and the builder
  confirms no later arm imports `regen`, `product_tests` or `legacy_ledger` by bare name.
- testing — the arm S6 declares, and the probes of §6, each calling the unit's functions directly.
- migration — none. A key newly declared was refused before, so no descriptor that passes today
  stops passing.
- user docs — `WIRE-INTO-PROJECT.md`, S8. `git grep -l gate_leg -- help` printed nothing at
  `85bb5374`, so no `help/` page names a leg key.

## 6. Acceptance criteria

The commands run from the worktree root at the unit's commit, with these names set. `FIX` is a short
directory under `%TEMP%`, outside the worktree.

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
FIX="$TEMP/dbr3"
git worktree add --detach "$FIX/base" 85bb5374
J() { "$PY" - "$@" <<'EOF'
import json, sys
sys.path.insert(0, "tools/govkit")
import selftest as st
gk = st.govkit_module()
declared = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 else gk.DESCRIPTOR_KEYS
found, pairs = st.derive_catalog_gaps(st.GOV_ROOT, declared)
print(*found, sep="\n")
print(f"pairs {pairs}")
EOF
}
```

- **AC1** — When the probe `P1` below runs, it prints `True` six times.
  Red when: a `gate_leg` set stays typed from usage, so the first or second value is False; or a key
  is cited at a reader that never spells it, so the last value is False.

```bash
"$PY" - <<'EOF'
import pathlib, sys
sys.path[:0] = ["tools/govkit", "tools/run-gates"]
import govkit as g, leg_factory as lf
root = pathlib.Path(".").resolve()
D = {t: set(k) for t, k in g.DESCRIPTOR_KEYS.items()}
lk = lf.read_leg_keys(root, g.derive_tool_root(root)) - {"pass_leg"}
own = {"gov", "unguarded_why", "history_depth", "red_after_land"}
descs = g.read_descriptors(root, g.load_registry(root), g.Report())
print(lk <= D["gate_leg"], lk <= D["gate_leg.gov"],
      D["gate_leg.reads"] == D["gate_leg.gov.reads"] == set(lf.READ_CLASSES) | {"paths"},
      own <= D["gate_leg"] and not own & D["gate_leg.gov"],
      "pass_leg" not in D["gate_leg"] | D["gate_leg.gov"],
      g.check_descriptor_keys(root, descs)[0] == [], sep="\n")
EOF
```

- **AC2** — When `J` runs with no argument, it prints no finding and the line `pairs 112`.
  Red when: a catalog the table lacks is read, so a finding prints; or a row's tables are joined as
  one, so the count falls short.
  figure: 112 is DERIVED from `CATALOG_JOINS` at the run, and 112 at writing, PINNED on 2026-12-14 at
  `85bb5374` by the probe in §4.
- **AC3** — When `"$PY" -c` with `sys.path.insert(0, sys.argv[1] + "/tools/govkit")` dumps the base's
  `DESCRIPTOR_KEYS` as JSON from `"$FIX/base"` into `"$FIX/base-dk.json"`, and `J "$FIX/base-dk.json"`
  runs, it prints 36 findings and `pairs 112`. Among them are four lines. One names `catalog LEG_KEYS`,
  `'chunk'` and `for table gate_leg —`. One names `catalog KEY_ORDER`, `'name'` and
  `for table gate_leg.gov —`. One names `catalog READ_CLASSES`, `'clock'` and
  `for table gate_leg.reads —`. One names `catalog READ_CLASSES`, `'remote'` and
  `for table gate_leg.gov.reads —`.
  Red when: the join reads only the brief's three tuple-built tables, so the base declaration passes.
  figure: 36 PINNED on 2026-12-14 at `85bb5374`, the §4 table's 17 `gate_leg` and `gate_leg.gov` keys
  counted once for `KEY_ORDER` and once for `LEG_KEYS`, plus `clock` and `remote`. `paths` is no
  catalog member, so the base's two `paths` misses are AC6's to observe.
  fixture: the base worktree the setup block adds; the tree holds none today.
- **AC4** — When the probe `P4` below runs, it prints one `<catalog> <table> ok` line per pair of a
  `CATALOG_JOINS` row and one of its tables, 12 DERIVED from `CATALOG_JOINS`, and no `MISS`.
  Red when: the join reads one table per catalog, so `KEY_ORDER gate_leg.gov` prints `MISS`; or it
  compares against the module's table instead of `declared`, so every line prints `MISS`.
  figure: 12 is DERIVED from `CATALOG_JOINS` at the run, and 12 at writing: nine rows, three of them
  joined to two tables.

```bash
"$PY" - <<'EOF'
import copy, sys
sys.path.insert(0, "tools/govkit")
import selftest as st
gk = st.govkit_module()
for name, where, tables, excluded in st.CATALOG_JOINS:
    key = sorted(st.read_catalog_keys(st.GOV_ROOT, where, name) - set(excluded))[0]
    for table in tables:
        d = copy.deepcopy(gk.DESCRIPTOR_KEYS)
        del d[table][key]
        found, _ = st.derive_catalog_gaps(st.GOV_ROOT, d)
        ok = (found and all(f"'{key}'" in f and f"for table {table} — " in f for f in found)
              and any(f.startswith(f"catalog {name} ") for f in found))
        print(name, table, "ok" if ok else f"MISS {found}")
EOF
```

- **AC5** — When a `python -` probe calls `st.derive_catalog_gaps(st.GOV_ROOT, gk.DESCRIPTOR_KEYS,
  joins)`, it prints exactly four findings, one per row of `joins`, each the expected text:
  - `KEY_ORDER` at the leg factory's `{prefix}` path, excluding `pass_leg` and `zz_gone`, gives the
    line ending `which it does not hold — the exclusion is stale`, and that line alone. `pass_leg` is
    excluded as `CATALOG_JOINS`' own `KEY_ORDER` row excludes it, because S1 declares it for no
    `gate_leg` table. The S6 arm's `KEY_ORDER` refusal row carries the same two exclusions.
  - `NO_SUCH_KEYS` at the same path gives a line containing `does not load:`.
  - `KEY_ORDER` at the `{prefix}` path of a file named no_such.py beside the leg factory gives a
    line containing `does not load:`.
  - `READ_CLASSES` at the factory's path, with every read class excluded, gives the line ending
    `every key it holds is excluded`.

  Red when: a catalog that does not load is skipped, so its row prints nothing; or an empty join is
  counted as a pass.
- **AC6** — When the probe `P6` below runs, it prints `3e []`, then `lf []`, then a `control` line
  holding one message that contains `reads.paths beside history`. Run with `"$FIX/base"` as the
  working directory, so every relative path in it reads the base, the same probe's `3e` line holds
  two findings:
  `table gate_leg.gov.reads: undeclared key 'paths'` and `table gate_leg.reads: undeclared key 'paths'`.
  `check_descriptor_keys` is the whole of arm 3e, as spec 2's AC6 observed, so this is selfcheck
  accepting the plant. The gov-copy selfcheck run itself is the S6 arm's.
  Red when: `paths` is left out of either `reads` set, so `3e` names it; or the control's leg factory
  half cannot fire, so the control line is empty.
  fixture: the base worktree the setup block adds.

```bash
"$PY" - <<'EOF'
import copy, pathlib, sys
sys.path[:0] = ["tools/govkit", "tools/run-gates"]
import govkit as g, leg_factory as lf
root = pathlib.Path(".").resolve()
descs = g.read_descriptors(root, g.load_registry(root), g.Report())
d, p = descs["drift-audit"]
d2 = copy.deepcopy(d)
leg = next(x for x in d2["gate_leg"] if x["name"] == "drift-audit wiring")
leg["reads"] = {"paths": ["{kit}/"]}
leg["gov"]["reads"] = {"paths": ["{kit}/"]}
print("3e", g.check_descriptor_keys(root, {"drift-audit": (d2, p)})[0])
decls = lf.read_declarations(root, g)
dc = next(x for x in decls if x["name"] == "drift-audit wiring")
dc["base"]["reads"] = {"paths": ["{kit}/"]}
dc["gov"]["reads"] = {"paths": ["{kit}/"]}
def named():
    rows, f1 = lf.render_rows(root, g, decls)
    return [m for _a, n, m in f1 + lf.check_declarations(decls, rows) if n == "drift-audit wiring"]
print("lf", named())
dc["gov"]["reads"] = {"history": "h", "paths": ["{kit}/"]}
print("control", named())
EOF
```

- **AC7** — When a `python -` probe reads `tools/gate-legs.json` and prints the `guard` of the row
  named `govkit selftest`, the list holds the four catalog files §4 "The guard" names, each spelled
  through the `{prefix}` token. And `"$PY" tools/run-gates/leg_factory.py --check` prints its
  `fresh ·` line naming the manifest as what `--write` renders.
  Red when: the registry row moves and the manifest is not re-rendered, so `--check` prints drift;
  or a catalog file stays outside the guard, so a catalog-only commit reuses the leg's verdict.
- **AC8** — When `"$PY" -c` parses govkit's selftest module with `ast` and counts the calls to
  `check_descriptor_catalog_arms` inside the body of its `main`, it prints `1`.
  Red when: the arm is defined and never called, so the suite stays green with the join broken.
- **AC9** — When `grep -n "CATALOG_JOINS" WIRE-INTO-PROJECT.md` runs, it prints one line of the
  descriptor-authoring paragraph, and that line also names `govkit selftest` and `LEG_KEYS`.
  Red when: the runbook tells a kit author only to declare a new key in `DESCRIPTOR_KEYS`, so the
  author who adds a key to a reader's catalog first learns of the join from a red suite.

## 7. Gates

The close runs the plain bar once, after the last unit is terminal. No pass runs it, and no pass runs
a self-test suite: each criterion above is a probe of this unit's own code.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `govkit selfcheck` · `govkit selftest` · `kit epoch (shipped bytes move, the version moves)` · `kit version markers` · `govkit acceptance matrix` · `govkit refusal join` · `govkit runbook parity` · `gate-leg conformance` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `policy fixtures` · `recall floor` · `recall floor arms`

`govkit selfcheck` runs arm 3e over the repository. `govkit runbook parity` reads
`WIRE-INTO-PROJECT.md`. `gate-leg conformance` grades the re-rendered manifest. `govkit selftest`
holds S6 and is a slow suite: its run is owed and warned at the close, and starts only on the owner's
typed opt-in. The last six legs on the line are owed because their guards name
`tools/gate-legs.json`, `tools/govkit/govkit.py` or `memory/guides/SESSION-KICKOFF.md`, which this unit
edits; each self-test among them runs outside any pass.

New arm: tools/govkit/selftest.py · covers AC2 AC4 AC5 AC6 · check_descriptor_catalog_arms joins every CATALOG_JOINS catalog to DESCRIPTOR_KEYS, stages one catalog key deleted from each joined table and each of the join's four refusals, then plants reads = { paths = [...] } on the drift-audit wiring leg's row and gov table in a gov copy, where selfcheck exits 0 and the leg factory names nothing, with a control for each half; red with paths removed from LEG_READ_MEMBERS, or with one LEG_RENDERED_KEYS member removed · none

The main loop observes the arm RED by a direct check. In a scratch copy, `chunk` is removed from
`LEG_RENDERED_KEYS`, and the arm's join names it for both `gate_leg` tables. `paths` is removed from
`LEG_READ_MEMBERS`, and the gov-copy selfcheck names `undeclared key 'paths'`. The arm is GREEN with
both restored.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the promotion brief
  `2026-12-14-prompt-DEPL-dBlankedReceipt-3-promotion-brief`, closing H1 of the review
  `2026-12-14-review-DEPL-dBlankedReceipt-2-closing-diff-round1`, grounded at `85bb5374`. Its Fix and
  Left-shift lines are the design. The join widens past the brief's five catalogs to `OBSERVED_KEYS`,
  `DRIVE_FIELDS` and `LEDGER_FIELDS`, by the predicate section 4 states. The selftest leg's guard gains the
  four catalog files the join reads, so a catalog-only commit runs it.
- rev-2 · 2026-12-14 · fold of the deviation record `2026-12-14-build-DEPL-dBlankedReceipt-3-deviation-7`:
  AC5's stale-exclusion `KEY_ORDER` row, in the probe and in the S6 arm, excludes `pass_leg` beside
  `zz_gone`, as `CATALOG_JOINS`' own `KEY_ORDER` row does, so the row prints the stale line alone and
  the probe's exactly four findings hold.

## 10. Reuse audit

The seams extended, each read at the base: `tools/govkit/govkit.py#DESCRIPTOR_KEYS`, whose four
`gate_leg` rows this unit widens; `tools/govkit/govkit.py#check_descriptor_keys`, arm 3e, unchanged
and called by the new arm's plant; `tools/run-gates/leg_factory.py#read_leg_keys`, the one reader of
the canary's `LEG_KEYS`, called rather than re-parsed; `tools/run-gates/leg_factory.py#render_rows`
and `tools/run-gates/leg_factory.py#check_declarations`, the factory's own acceptance of a
declaration, called in process; `tools/govkit/selftest.py#check_descriptor_key_arms`, the staged-break
pattern, the gov copy and the keep-and-restore of `DESCRIPTOR_KEYS` the new arm follows;
`tools/govkit/selftest.py#govkit_module`, the held engine module; and
`tools/govkit/govkit.py#derive_kit_attestations`, whose by-file load with `sys.path` restored is the
loader's pattern. `python tools/codebase-map/reuse_lookup.py "join a reader's own key catalog to the
declared descriptor key set"` ranked name-stem helpers (`read_text`, `key`, `read_rows`,
`read_catalogue_row`, `read_registrations`), none of which joins two key sets. No existing seam fits
the join itself: no tool in `tools/` compares a reader's key tuple against a declared key table. The
memory-recall query below printed no hit.

Recall terms used: `python tools/memory-recall/query.py "a declared key set joined to the reader's own key catalog so the two spellings cannot drift" --terms "LEG_KEYS KEY_ORDER READ_CLASSES reads.paths DESCRIPTOR_KEYS catalog join parity two readers one config"`

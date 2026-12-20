# TOOL-dWellOiledMachine-974 — `policy.py lists --check|--write <population> --derived <file>`, the shrink list's verb over any registered plain-name population

**Status:** CLOSED · rev-1 · 2026-12-06 · node a · Tier-2 · base 5b27e607 · streams tooling · order 14 · advances TOOL-dWellOiledMachine-62 · closes KICK-dKeptSession-90

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 |
| [2026-12-06-build-TOOL-dWellOiledMachine-974-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-974-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-974-deviation-1617.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-974-deviation-1617.md) | deviation | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-974-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-974-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-974-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-974-2-spec-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-974-adopt-brief.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-974-adopt-brief.md) | journal | TOOL-dWellOiledMachine-2 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

The shrink-only list factory is two functions, `tools/policy/policy.py#check_shrink_list` and
`tools/policy/policy.py#write_shrink_list`, and no verb reaches them for a population outside the
policy kit, so TOOL-dWellOiledMachine-2's `next.py` cannot grade or drain its laggard list as a
subprocess (its §8 F4 and F5). This unit adds that verb as a thin adapter over the two functions,
closing ask KICK-dKeptSession-90.

## 2. Scope (IN)

- **S1** — The arm. `python tools/policy/policy.py lists --check <population> --derived <file>` and
  `python tools/policy/policy.py lists --write <population> --derived <file>`, run in the repository
  to grade, its top read by `git rev-parse --show-toplevel` from the working directory as
  `tools/policy/policy.py#cmd_mirror` reads it. `--check` calls `check_shrink_list` with the derived
  names and prints `policy lists: <population> · <note>`, then `  <name>: <why>` per finding, then
  `policy lists: RED|green · <n> finding(s)`; it exits 1 on any finding and 0 on none. `--write`
  calls `write_shrink_list` and prints `policy lists: wrote <home> · drained <n>: <names|none>`, exit
  0. Observed by AC1, AC2.
- **S2** — The derived file. One `<name> TAB 1` row per derived name, the form a ledger seed prints
  and `lists --derive <population>` already prints (`tools/policy/policy.py#cmd_derive_list`). It is
  read by the factory's own reader, `read_rows(<file>, 1, tail=())`, with the registration's
  verbatim position, as the factory's `compare --measured` reads a measured file
  (`tools/lib/legacy_ledger.py#cmd_compare`). A file that does not read, or a row the reader refuses,
  exits 2 naming it, and nothing is graded or written. Observed by AC3.
- **S3** — The population guard, in the one place every caller routes through. A new
  `read_shrink_registration(repo, kit, population)` returns `(factory, registration)` through
  `tools/policy/policy.py#read_legacy_registration` and raises a `Refusal` naming the population
  where no `[[ledger]]` registration names it, where its `fields` hold more than one field, or where
  its `direction` is not `shrink-only`. `check_shrink_list`, `write_shrink_list` and the arm call it
  in place of their own registration read, so the two functions keep one refusal text. Any refusal
  prints on stderr and exits 2, writing nothing. Observed by AC3.
- **S4** — The usage. `USAGE` and the module docstring's usage lines in `tools/policy/policy.py`
  gain `lists --check|--write <population> --derived <file>`, and `tools/policy/policy.py#main`
  dispatches exactly that five-word form to the arm; every other `lists` form keeps its present
  dispatch. Observed by AC4.
- **S5** — The page. `help/policy.md`, "## How to use it", gains one bullet for the arm: what the
  derived file holds, the exit codes and the populations it refuses, its `usage:` marker re-stamped.
  `tools/policy/README.md` names the two new functions in its module row and the arm under its verbs.
  Observed by AC4.

## 3. Non-goals (OUT)

- Any change to what `check_shrink_list` or `write_shrink_list` compute: the arm passes names in
  and prints what they return.
- `lists --check` and `lists --write` with no population: they keep grading the policy kit's own four
  lists through `tools/policy/policy.py#cmd_lists`, unchanged.
- Serving a population keyed by two or more fields, or one whose direction is `append-only`,
  `declared-set` or `ceiling`. The plain-name functions read the first key field as the name, so a
  write over such a population would drop its rows; S3 refuses it rather than serving it.
- A census rule. The arm grades wherever the working directory's tree reads a registration, and
  does not ask `tools/policy/policy.py#check_legacy_graded`, since a kit's own population is graded
  in an adopter's tree too.
- `next.py`, its laggard population and its registration: TOOL-dWellOiledMachine-2.
- Marking ask KICK-dKeptSession-90's row in dKeptSession's backlog: the main loop does that at the
  close.

### Edges

- **hands-off** `TOOL-dWellOiledMachine-2` — the arm, which its S6 runs as a subprocess from `next.py` to grade and drain the `next-laggards` population; this unit builds no caller
- **consumes-from** external — built: KICK-dKeptSession-69's `tools/policy/policy.py#check_shrink_list`, `tools/policy/policy.py#write_shrink_list` and `tools/policy/policy.py#read_legacy_registration`, and the baseline ledger factory's `read_rows` and `read_registrations` in `tools/lib/legacy_ledger.py`, reached through `tools/policy/policy.py#load_ledger`

## 4. Design

### Evidence

Read at base `5b27e607`.

- `tools/policy/policy.py#main` dispatches `lists` only as `["--check"]` or `["--write"]` to
  `cmd_lists`, and as three words with `--derive` or `--marks` to `cmd_derive_list`; anything else
  prints `USAGE` and exits 2.
- `check_shrink_list(repo, kit, population, derived, unlisted)` and
  `write_shrink_list(repo, kit, population, derived)` each read the registration through
  `read_legacy_registration` and raise `Refusal(population, 0, "no [[ledger]] registration names
  <population>, so the list has no home")` on none. Each keys a derived name as the one-tuple
  `(name,)`, and the write keeps a declared row where `k[0]` is a derived name.
- `read_legacy_registration` finds the registration by `population` over every tracked descriptor
  and the govkit registry, through the factory's `read_registrations`; `kit` only locates the
  factory.
- The callers of the two functions are `check_unnamed_list`, `check_unpurposed_list` and
  `cmd_lists`, all in `tools/policy/policy.py` (`git grep` over `tools` and `skills`). Their two
  populations, `unnamed-keys` and `unpurposed-namespaces`, each register one field and
  `shrink-only` in `tools/govkit/registry.toml`, so S3's guard passes both unchanged.
- The registry also holds one-field populations of other directions, `landed-steps` (`append-only`)
  and `playbook-kit-waivers` (`declared-set`), and two-field ones, `legacy-homes` and
  `dead-path-waivers`. A write through the plain-name drain over `legacy-homes` would keep only rows
  whose `conf` is a derived name, which is the loss S3 refuses.
- `help/policy.md` carries the marker `usage: script:tools/policy/policy.py#lists`, whose
  fingerprint `tools/govkit/docs_leg.py#read_verb_usage` derives from the flags the `lists` usage
  lines state, so the new `--derived` flag moves it.

### The arm

```
cmd_shrink_list(flag, population, derived_path):
  top  = git rev-parse --show-toplevel, from "."        # none: exit 2
  ll, reg = read_shrink_registration(top, KIT, population)   # S3, Refusal: exit 2
  rows, bad = ll.read_rows(derived_path, 1, tail=(), verbatim=<0 where the field is verbatim>)
  # OSError or bad: exit 2 naming the file or ll.render_malformed(bad[0])
  names = [k[0] for k in rows]
  --check: check_shrink_list(top, KIT, population, names, SHRINK_WHY) -> print, exit 1 or 0
  --write: write_shrink_list(top, KIT, population, names)  -> print, exit 0
           # ValueError from the factory's row writer: exit 2, as cmd_lists does
```

`SHRINK_WHY` is the finding text for a derived name the list lacks: `derived, and the list lacks
it: a shrink-only list gains no name`.

### What the arm does not check

- Whether the derived file is a true derivation of anything. The caller owns it.
- Growth under `--write`. The drain never adds a derived name the list lacks and exits 0; the
  following `--check` reds that name.
- The base compare where the factory finds no base. `check_shrink_list` then grades the derivation
  alone and its note says so, which the arm prints.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `lists --check|--write <population> --derived <file>` | CLI arm | `tools/policy/policy.py` |
| `cmd_shrink_list` | function | `tools/policy/policy.py` |
| `read_shrink_registration` | function | `tools/policy/policy.py` |
| `SHRINK_WHY` | constant | `tools/policy/policy.py` |
| `lists-population` | fixture case, run by `run_lists_population` | `tools/policy/check_policy.py` |

Naming cells: `python tools/lexicon/lexicon.py --suggest <name> --as py.function` answered OK for
`cmd_shrink_list`, `read_shrink_registration` and `run_lists_population` at writing time.

### Migration

None. The arm is additive, the two existing populations pass S3's guard, and no file changes shape.

### Files touched (estimate)

- `tools/policy/policy.py` — S1 to S4
- `tools/policy/check_policy.py` — the `lists-population` case and its `CASES` row
- `tools/policy/README.md` — S5
- `help/policy.md` — S5
- `memory/LIVE.md`, `memory/backlog/TOOL.md`, `memory/backlog/KICK.md` and
  `memory/builds/dWellOiledMachine/README.md` — the index renders the close moves, the ask's row
  included

### Alternatives rejected

- **A new verb such as `policy.py shrink-list <kit> <name>`.** Spec 2 §8 F5 rejected the `<kit>`
  argument: the functions find the registration by population alone.
- **The factory's own CLI, `legacy_ledger.py compare <population> --measured <file>`.** It grades
  but has no drain, and reaching it from another kit means a further inline copy (spec 2 §8 F5 (b)).
- **The guard in the arm alone.** It would leave the two functions serving a two-field population to
  any future in-process caller, so it sits in the one registration read they all call.

## 5. Production-readiness checklist

- security — the write path is the factory's `write_rows`, to the registration's declared home and
  no other path; S3 denies every population the plain-name drain cannot serve, by default.
- perf / scale — one registration read for the guard and one in the called function, and one read of
  the derived file.
- error / empty / loading states — an unregistered or unserved population, an absent home, an
  unreadable or malformed derived file, and no repository each exit 2 with a line naming it; an
  empty derived file is a legal derivation of no names.
- observability — `--check` prints the population, the note, each finding and its count.
- risks — a caller handing a stale derived file drains real rows; the file is the caller's (§4).
- testing — AC1 to AC4 and the arm in §7.
- migration — N/A — additive, §4 Migration.
- user docs — `help/policy.md`, S5.

## 6. Acceptance criteria

Each criterion runs from the repository root over this tree, with
`python tools/policy/policy.py lists --derive unpurposed-namespaces > "$TMPDIR/derived.txt"` first.

- **AC1** — When `python tools/policy/policy.py lists --check unpurposed-namespaces --derived
  "$TMPDIR/derived.txt"` runs, it exits 0 and its last line is `policy lists: green · 0
  finding(s)`; `lists --write unpurposed-namespaces --derived "$TMPDIR/derived.txt"` then prints
  `drained 0: none`, exits 0, and `git diff --exit-code memory/project/unpurposed-namespaces.txt`
  exits 0.
  Red when: a registered population graded over its own derivation reads red, or the drain rewrites
  its home.
  fixture: the tree's `unpurposed-namespaces` list, green under the `policy check` leg today.
- **AC2** — When the line `zz-planted<TAB>1<TAB><git rev-parse HEAD><TAB>seeded` is appended to
  `memory/project/unpurposed-namespaces.txt` and `printf 'zz-planted\t1\n'` to a copy of the
  derived file, `lists --check unpurposed-namespaces --derived <the copy>` exits 1 naming
  `zz-planted: added to a shrink-only list above the base`; with the copy's row alone and the home
  restored by `git checkout -- memory/project/unpurposed-namespaces.txt`, it exits 1 naming
  `zz-planted` with `SHRINK_WHY`; and with the home planted, `lists --write unpurposed-namespaces
  --derived "$TMPDIR/derived.txt"` prints `drained 1: zz-planted` and leaves the home byte-identical
  to `HEAD`.
  Red when: a grown list or a new derived name exits 0, or the drain keeps the planted row.
  fixture: the base compare reads `origin/main`, which this tree carries.
- **AC3** — When `lists --check no-such-population --derived "$TMPDIR/derived.txt"` runs, it exits 2
  and its stderr names `no-such-population` and `no [[ledger]] registration names`; when
  `lists --write legacy-homes --derived "$TMPDIR/derived.txt"` and
  `lists --write landed-steps --derived "$TMPDIR/derived.txt"` run, each exits 2 naming its
  population, and `git status --porcelain memory/project` prints nothing; when the derived file holds
  the row `zz-planted<TAB>x`, `--check` exits 2 naming the malformed count.
  Red when: an unregistered population, a two-field or non-shrink population, or a malformed derived
  row is graded or written.
- **AC4** — When `python tools/policy/policy.py lists --check unpurposed-namespaces` runs, it exits 2
  printing a usage line carrying `--derived <file>`; `grep -c -- "--derived <file>" help/policy.md`
  prints 1 or more; and `python tools/policy/policy.py lists --derive unpurposed-namespaces` still
  exits 0.
  Red when: the five-word form is undocumented, or a present `lists` form changes dispatch.

## 7. Gates

`policy fixtures` · `policy check` · `docs` · `help page commands` · `lexicon naming predicates` · `memory hygiene` · `recall floor` · `recall floor arms`

The leg line holds the legs `python tools/check-spec-tokens.py --legs-for <path>...` derives from
§4's paths that are not broad, plus `policy check` for the lists the arm's guard touches, `docs` and
`help page commands` for S5's marker, and the naming and hygiene legs.

New arm: tools/policy/check_policy.py · covers AC1 AC2 AC3 · a case repository from `build_legacy_repo` with the `unpurposed-namespaces` list seeded and pushed as its base, then a name planted above the base, a derived name the list lacks, an unregistered population and a two-field one, each run as `policy.py lists --check|--write <population> --derived <file>` from the case repository · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-06 · initial draft, by the brief 2026-12-06-prompt-TOOL-dWellOiledMachine-974-adopt-brief.

## 10. Reuse audit

The seams extended are KICK-dKeptSession-69's plain-name list functions,
`tools/policy/policy.py#check_shrink_list` and `tools/policy/policy.py#write_shrink_list`, their
registration read `tools/policy/policy.py#read_legacy_registration`, the `lists` verb's dispatch in
`tools/policy/policy.py#main`, and the factory's row reader `read_rows`, which already reads a
measured file for `legacy_ledger.py compare --measured`. The probe
`python tools/codebase-map/reuse_lookup.py "grade or drain a registered shrink-only ledger population's list against a derived names file"`,
run 2026-12-06, ranked `population` (`tools/govkit/refusal_join.py`), `write_fixture_files` and
`read_ledger` (`tools/lib/legacy_ledger.py`); `read_ledger` is the factory's home reader, which
`check_shrink_list` already calls, and none of the others grades a list, so no seam beyond the two
functions and the factory fits. Spec 962 is the precedent for a unit this run added.

Recall terms used: `python tools/codebase-map/reuse_lookup.py "grade or drain a registered
shrink-only ledger population's list against a derived names file"`, its terms: shrink list,
ledger population, registration, derived, drain, lists verb, policy kit, plain-name, check_shrink_list,
write_shrink_list.

# TOOL-aDeferredReader-3 — reader coverage follows a key passed by a JS module constant, a Python name bound to a literal or a joined literal, or a `for` over a tuple of literals

**Status:** INPROGRESS · rev-1 · 2026-11-30 · node a · Tier-2 · base 115895f7 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-29-build-TOOL-aDeferredReader-1-agent-ledger.md](../build/2026-11-29-build-TOOL-aDeferredReader-1-agent-ledger.md) | log | TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 |
| [2026-11-29-build-TOOL-aDeferredReader-3-1-acceptance-ledger.md](../build/2026-11-29-build-TOOL-aDeferredReader-3-1-acceptance-ledger.md) | journal | — |
| [2026-11-29-prompt-TOOL-aDeferredReader-3-1-spec-writer.md](../prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-1-spec-writer.md) | log | — |
| [2026-11-29-prompt-TOOL-aDeferredReader-3-2-builder.md](../prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-2-builder.md) | log | — |
| [2026-11-29-prompt-TOOL-aDeferredReader-3-brief.md](../prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-brief.md) | research | — |
| [2026-11-30-prompt-TOOL-aDeferredReader-3-revision.md](../prompts/2026-11-30-prompt-TOOL-aDeferredReader-3-revision.md) | research | — |
| [2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3.md](../reviews/2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3.md) | diff-review | TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 |

<!-- /gen:spec-records -->

## 1. Goal

`arm_reader_coverage` reds four dBoundRoles keys on `origin/main` whose readers exist. The keys are
`prompts.author`, `roles.effort.<role>`, `roles.effort.<workflow>.<stage>` and
`roles.effort.default`. Each read passes its key through a name that `MODULE_CONSTANT` does not bind.
This unit teaches `scan_reader_keys` three more bindings and widens the by-name row to JavaScript, so
the merged tree's `policy check` reads the four keys as read.

The tier is Tier-2: it changes which keys a live arm grades as read. The landing tree recorded in
`2026-11-28-build-TOOL-aDeferredReader-2-1-acceptance-ledger` (its "landing tree" bullet) exits 1 on
exactly these four findings.

## 2. Scope (IN)

- **S1** — A new module constant `CALL_SUFFIXES = (".py", ".js", ".mjs", ".cjs")` replaces the two
  copies of that tuple in `READER_SHAPES` (`tools/policy/check_policy.py@c33cf66c:684`, `:688`). The
  by-name row (`:697`) reads `CALL_SUFFIXES` in place of `(".py",)`. Its lookbehind also admits a name
  opening right after `).`, so `require(helper).readPolicy(KEY, ...)` is read at `readPolicy`.
  Observed by AC1, AC4 and AC5.
- **S2** — `MODULE_CONSTANT` (`:709`) admits an optional leading `const `, an optional trailing `;`,
  and a trailing `//` comment beside the `#` one. `scan_reader_keys` builds its binding map for every
  file ending in a `CALL_SUFFIXES` suffix, not only `.py` (`:980`). Observed by AC1, AC4 and AC5.
- **S3** — A new pattern `LOCAL_BINDING` binds an indented Python line `name = "text"`, the literal
  free to carry an `f`, `r` or `b` prefix, or `name = "text" + other`. The joined form binds
  `text{other}`. Observed by AC1, AC4 and AC5.
- **S4** — A new pattern `FOR_BINDING` binds the name of a Python `for name in (...):` line to the
  text of each string literal inside the parentheses. Observed by AC1, AC4 and AC5.
- **S5** — `RC_CASES` gains four green sub-cases: `reader-js-constant`, `reader-local`,
  `reader-local-joined` and `reader-for-tuple`. The `local.py` plant leaves `constant-unread`
  (`:4351`), because S3 makes it a reader; `reader-local` carries it instead. §4 gives the plants.
  Observed by AC4, AC5 and AC6.
- **S6** — The comments and docstrings that state the binding are restated: the module docstring
  (`:22`), the by-name row's comment (`:694`), `MODULE_CONSTANT`'s comment (`:707`),
  `scan_reader_keys`' docstring (`:967`) and the `RC_CASES` comment above `reader-constant`
  (`:4342`). Observed by AC7.
- **S7** — The user page and the kit README name each new shape and its over-reach, as §4 "The docs"
  states. Observed by AC7.

## 3. Non-goals (OUT)

- Editing `tools/roles/roles_lib.py`, `tools/roles/spawn-guard.js` or any other reader's code.
- Editing `tools/policy/catalogue.toml`, `tools/policy/presets.toml`,
  `tools/policy/unsummarised-keys.txt` or `tools/policy/unscanned-readers.txt`.
- The deferred disposition, how landed owners are derived, and the landed revision.
- Following a name across files, or through a call's return value.
- Scoping a binding to the function that holds it. §4 "The reach" gives the reason and what it costs.
- A JavaScript `let`, `var`, `export const`, indented `const` or template-literal binding, and a
  JavaScript `for`. No reader in the tree uses one, as AC1's measure shows.
- A list `[...]`, a tuple spanning lines, a join with the name first or with more than one `+`, and
  `+=`.
- Reverting `read_budget_value`'s one-call-per-key shape, which TOOL-dLandedOwners-2 S3 wrote to suit
  the old scan.
- `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` and the `kit-root-threaded`
  bypass.

### Edges

- **consumes-from** external — the four readers, `tools/roles/spawn-guard.js@4178dd37:405` and
  `tools/roles/roles_lib.py@7b862b15:2082`, `:2125`. dBoundRoles landed them on `origin/main`, and this
  branch merged it at `b2f01bffb`. Without that merge AC1 and AC2 have nothing to read.

## 4. Design

### The patterns

```python
CALL_SUFFIXES = (".py", ".js", ".mjs", ".cjs")

# READER_SHAPES row 4, the by-name row: a name not preceded by a word character, `$` or `.`, or
# preceded by `).`
(CALL_SUFFIXES,
 re.compile(r"(?<![\w$])(?<![\w$]\.)(?=[A-Za-z_][\w.]*\((?P<args>[^()\n]*))")),

MODULE_CONSTANT = re.compile(
    r"^(?:const[ \t]+)?([A-Za-z_]\w*)[ \t]*=[ \t]*(['\"])((?:(?!\2)[^\n\\])*)\2[ \t]*;?[ \t]*(?:(?:#|//).*)?$", re.M)
LOCAL_BINDING = re.compile(
    r"^[ \t]+([A-Za-z_]\w*)[ \t]*=[ \t]*(?:[fFrRbB]{1,2})?(['\"])((?:(?!\2)[^\n\\])*)\2"
    r"(?:[ \t]*\+[ \t]*([A-Za-z_]\w*))?[ \t]*(?:#.*)?$", re.M)
FOR_BINDING = re.compile(r"^[ \t]*for[ \t]+([A-Za-z_]\w*)[ \t]+in[ \t]*\(([^()\n]*)\)[ \t]*:", re.M)
```

The old lookbehind `(?<![\w.$])` stays in force for `a.b(`: at `b` the `.` follows a word
character, so the second lookbehind refuses it, and the match at `a` already spans `a.b(`. It now
also admits `"x".join(` at `join`, which reads `join`'s arguments. That is the over-reach every
by-name read already carries.

`const` is legal only at column 0, and Python has no `const`, so the prefix binds nothing in a `.py`
file. The builder writes these patterns with the Edit tool and never through a shell heredoc. The
`heredoc-escape-reaches-the-regex` gotcha is the reason: a heredoc turned `[^\n\\]` into `[^\n\]`
in this spec's own prototype.

### The scan

The binding map of `scan_reader_keys` becomes:

```python
consts = {}  # name -> every text a binding gives it in this file
if f.endswith(CALL_SUFFIXES):
    for m in MODULE_CONSTANT.finditer(text):
        consts.setdefault(m[1], set()).add(m[3])
if f.endswith(".py"):
    for m in LOCAL_BINDING.finditer(text):
        consts.setdefault(m[1], set()).add(m[3] + ("{" + m[4] + "}" if m[4] else ""))
    for m in FOR_BINDING.finditer(text):
        consts.setdefault(m[1], set()).update(t for _q, t in re.findall(r"(['\"])((?:(?!\1)[^\n\\])*)\1", m[2]))
```

The line loop, the comment rule and the `args` read are unchanged. A joined local spells the brief's
form: `"roles.effort." + slot` binds `roles.effort.{slot}`, which `check_key_read` reads as
`roles.effort.<role>` because `{slot}` is one `PATTERN_SEGMENT` run. A `for` tuple's literal keeps
its braces, as row 1 reads an f-string. So `f"roles.effort.{name}.{key}"` reads as
`roles.effort.<workflow>.<stage>`. A literal's prefix sits outside its quotes, so the `findall` skips
it.

### The reach

A binding answers every by-name read in the same file. That includes a read in another function and
a `def` line naming a parameter of the same name. This is the reach `MODULE_CONSTANT` has today, and
brief limitation 2 names the same file as the reach. A per-function reach needs a scope parser. The
scan is a line regex shared by Python and JavaScript, and a Python-only `ast` walk would be a second
scanner beside the one it extends. It would also refuse a file that does not parse.

Measured on the tree at `915b31f13` (PINNED, 2026-11-29), with S1 to S4 as a scratch prototype
outside the repository, the spelled set grew from 13948 to 14404 texts. Of the whole catalogue,
exactly the four dBoundRoles keys moved from unread to read, and no key moved back. The
`check_effort_floor(level, source, root=None)` definition line in `roles_lib.py` is one of the reads
that spells the three `source` texts. AC1 re-derives the four keys.

### What the arm does not check

- That a bound name reaches a reader. A name passed to any call, or named in a `def` line, reads.
- Which binding of a name reaches the call. Every text bound anywhere in the file counts.
- A binding inside a triple-quoted string, which binds as code does.
- Everything §3 lists as not followed. A key read only that way still reds `has no reader`.

### The sub-cases

Each new value has `RC_CASES`' shape `(rows, at_landing, in_tree, plants, red, n)`. Each is
`"CLOSED", "CLOSED"`, wants no red key and grades 1. Each plant is the key's only read, so dropping
its shape turns the case red.

| Sub-case | Rows | `plants` |
|---|---|---|
| `reader-js-constant` | `[(RC_KEY, RC_OWNER)]` | `{"consumer.js": "const KEY = 'fixture.planted'\n\nfunction readValue (root) {\n  return require(helper).readPolicy(KEY, { repo: root }).value\n}\n"}` |
| `reader-local` | `[(RC_KEY, RC_OWNER)]` | `{"consumer.py": 'def read_value():\n    key = "fixture.planted"\n    return resolve(key)\n'}`, the plant `constant-unread` drops |
| `reader-local-joined` | `[("fixture.<name>", RC_OWNER)]` | `{"consumer.py": 'def read_value(name):\n    key = "fixture." + name\n    return resolve(key)\n'}` |
| `reader-for-tuple` | `[(RC_KEY, RC_OWNER)]` | `{"consumer.py": 'def read_value(slot):\n    for key in (f"fixture.{slot}", "fixture.planted"):\n        value = resolve(key)\n        if value is not None:\n            return value\n'}` |

`reader-for-tuple` puts the planted key second, so a binding of only the first literal reds it.
`constant-unread` keeps `consumer.py` and `other.py` and still reds `fixture.planted`. A key bound in
another file stays unread.

### The docs

- `help/policy.md@f778b2a0:307`, the **A reader** bullet, drops "one of three shapes". It names the
  JavaScript `const` passed by name, spelling the example `readPolicy(KEY, { repo })` under
  `const KEY = 'budgets.enforce'`. It names a name bound inside a Python function to the key, or to
  the key's text joined with a name (`source = "roles.effort." + slot` reads `roles.effort.<role>`).
  It names a `for` over a tuple of literals, spelling the example
  `for source in (f"roles.effort.{slot}", "roles.effort.default"):`. It adds one sentence: a name
  bound anywhere in the file counts for every call in that file passing it.
- `tools/policy/README.md@e1b0a89c:459`, the paragraph above the call-shape table, names the same
  forms and drops "a key passed through any other variable reads as unread". The table's
  `JavaScript hook` row adds `readPolicy(KEY, { repo })` under a column-0 `const KEY = '...'`.
- The README's reader-coverage paragraph (`:647`) names the three bindings and `CALL_SUFFIXES`, and
  its "read as unread" list (`:656`) keeps only what §3 still excludes. It states the reach and §4's
  "does not check" list.
- The README's fixture paragraph (`:868`) names the four sub-cases and drops the function-local `key`
  from `constant-unread`. It drops its typed count, "thirteen repositories", which `RC_CASES` already
  exceeds at 16, and says "one repository per case" instead.

### Inventory

| Minted | Kind | Cell |
|---|---|---|
| `CALL_SUFFIXES`, `LOCAL_BINDING`, `FOR_BINDING` | module constants, `tools/policy/check_policy.py` | no declared cell (`py.constant` is undeclared) |
| `reader-js-constant`, `reader-local`, `reader-local-joined`, `reader-for-tuple` | fixture sub-case names | none |

No function is minted, so `memory/map/generated/symbols.json` does not move.

### Files touched (estimate)

- `tools/policy/check_policy.py`
- `tools/policy/README.md`
- `help/policy.md`

### Alternatives rejected

- Editing the readers to pass a column-0 constant, as TOOL-dLandedOwners-2 S3 did to
  `read_budget_value`. The brief's non-goals forbid it, and the owner picked "Extend the scan".
- Listing the four keys in `unscanned-readers.txt`. Their files are scanned, so the arm refuses such
  a row: `give the scan its shape instead`.
- An `ast` walk with per-function scope. §4 "The reach" gives the reason.
- Unanchoring `MODULE_CONSTANT` from column 0. That would make "module constant" name a local, and it
  still would not bind a joined text.

## 5. Production-readiness checklist

- security: N/A — the scan reads tracked files as text and executes nothing it reads.
- perf / scale: two more `finditer` passes per `.py` file and one per JavaScript file. The prototype
  scan took 4.3 s against 2.9 s (PINNED, 2026-11-29, this host).
- error / empty / loading states: a file with no binding adds nothing. A file that does not decode is
  read with `errors="replace"`, as today.
- observability: unchanged. The arm prints the same summary, finding and disposition lines.
- risks: a false pass, a key read as read when no reader passes it. §4 "The reach" bounds it by
  measure, and the help page states it.
- testing: AC4's four sub-cases, AC5's breaks, and AC1's re-derivation over the real tree.
- migration: N/A — no stored data or config changes shape.
- user docs: `help/policy.md` and the kit README, S7 and AC7.

## 6. Acceptance criteria

`$S` is a scratch directory outside the repository. The probes AC1 and AC5 run are the fenced blocks
after the list, saved as `$S/keys.py` and `$S/onecase.py`.

- **AC1** — Run from the built worktree's root,
  `git worktree add -q --detach "$S/base" 915b31f13` makes the base scan. Then
  `python "$S/keys.py" tools/policy > "$S/built.keys"` and
  `python "$S/keys.py" "$S/base/tools/policy" > "$S/base.keys"` each scan the built tree.
  `diff "$S/base.keys" "$S/built.keys"` prints exactly four `>` lines and no `<` line:
  `prompts.author`, `roles.effort.<role>`, `roles.effort.<workflow>.<stage>` and
  `roles.effort.default`. `git worktree remove --force "$S/base"` then cleans up.
  Red when: a shape of S1 to S4 is missing, so a key's line is absent; or a binding over-reaches, so a
  fifth `>` line prints.
  figure: the four keys are PINNED by the brief, and the prototype measured them (2026-11-29).
- **AC2** — On the built tree, which holds `origin/main` at `115895f7a` or later,
  `python tools/policy/check_policy.py > "$S/check.out"` exits 0.
  `grep "arm_reader_coverage · " "$S/check.out"` reads `0 finding(s)`.
  `grep -E "(prompts\.author|roles\.effort\.).* has no reader$" "$S/check.out"` prints nothing.
  Red when: any of the four keys still prints `has no reader`, or another arm reds the run.
  fixture: the merged `origin/main`. The ledger's landing-tree bullet saw exit 1 on these four
  findings alone at `03ef4e6c0`. Whether every other arm is green at `115895f7a` is UNVERIFIED,
  because this writer may not run the leg.
  cost: one full checker run, over its 120 s ceiling on this host.
- **AC3** — `grep -c "every spec carrying it is DEFERRED" "$S/check.out"` over AC2's output prints
  `3`, one line each for `help.atlas`, `memory.map-budget` and `memory.map-overflow`.
  Red when: the scan change reads a dTotalRecall key as read, or the disposition stops printing.
- **AC4** — `python tools/policy/check_policy.py --fixture reader-coverage > "$S/rc.out"` exits 0, and
  `grep -c WRONG "$S/rc.out"` prints `0`.
  `grep -c "^policy-fixture: reader-coverage · case " "$S/rc.out"` prints `len(RC_CASES)`, 20.
  `reader-js-constant`, `reader-local`, `reader-local-joined` and `reader-for-tuple` read `green`, and
  `constant-unread` reads `red`.
  Red when: a plant is not built, so its line reads `not built` or `refused`; or `local.py` stays in
  `constant-unread`, which then reads green and prints WRONG.
  figure: 20 is DERIVED, the 16 cases `RC_CASES` holds at `c33cf66c` plus S5's four.
  cost: about 80 s, from a measured 3.6 s per case (PINNED, 2026-11-29).
- **AC5** — Each break in the table below is staged alone in the built
  `tools/policy/check_policy.py`, uncommitted. Under it, `python "$S/onecase.py" <sub-case>` prints the
  named sub-case's line holding `WRONG` and `has no reader`, then `(1, 1)`. The
  break is then reverted, and the same command prints `(1, 0)`.
  Red when: a sub-case stays green under its break. Its plant then never needs the shape, which is
  the `fixture-passes-by-finding-nothing` class.
  cost: eight runs of a few seconds each.

  | Break | Sub-case that reds |
  |---|---|
  | the by-name row reads `(".py",)` in place of `CALL_SUFFIXES` | `reader-js-constant` |
  | the by-name row's lookbehinds become `(?<![\w.$])` | `reader-js-constant` |
  | `MODULE_CONSTANT` drops `(?:const[ \t]+)?` | `reader-js-constant` |
  | the binding map is built only where `f.endswith(".py")` | `reader-js-constant` |
  | the `LOCAL_BINDING` loop is removed | `reader-local` |
  | `LOCAL_BINDING` drops its `(?:[ \t]*\+[ \t]*([A-Za-z_]\w*))?` group and the splice | `reader-local-joined` |
  | the `FOR_BINDING` loop is removed | `reader-for-tuple` |
  | the `FOR_BINDING` loop binds only the first literal, `re.search` in place of `re.findall` | `reader-for-tuple` |

- **AC6** — Each of these five commands, run alone, exits 0, and `grep -c WRONG` over its output
  prints `0`:
  `python tools/policy/check_policy.py --fixture reader-coverage-declared`,
  `python tools/policy/check_policy.py --fixture reader-coverage-relocated`,
  `python tools/policy/check_policy.py --fixture reader-quoted-pattern`,
  `python tools/policy/check_policy.py --fixture reader-coverage-carried` and
  `python tools/policy/check_policy.py --fixture reader-coverage-deferred`.
  Red when: a widened binding reads a key one of those cases plants as unread, so its red case goes
  green.
  cost: the carried and deferred cases take about 4 minutes each (PINNED in
  `2026-11-28-spec-TOOL-aDeferredReader-2` AC1). The other three are UNVERIFIED.
- **AC7** — `grep -n "for source in (" help/policy.md` prints a line inside the **A reader** bullet, and
  `grep -c "one of three shapes" help/policy.md` prints `0`. `grep -n "const KEY = 'budgets.enforce'" help/policy.md`
  prints a line in that bullet. In `tools/policy/README.md`,
  `grep -n "reader-js-constant\|reader-local-joined\|reader-for-tuple" tools/policy/README.md` prints a
  line in the fixture paragraph. `grep -c "thirteen repositories" tools/policy/README.md` prints `0`.
  `grep -c "a key passed through any other variable reads as unread" tools/policy/README.md` prints
  `0`. `grep -n "LOCAL_BINDING\|FOR_BINDING" tools/policy/check_policy.py` names the module docstring
  or `scan_reader_keys`' docstring, and the patterns' own lines.
  Red when: a doc still states that a function-local variable or a `for` loop reads as unread.

The AC1 probe, `$S/keys.py`, run from the built worktree's root with the kit directory as its
argument. It prints each catalogue key the scan in that kit reads in the tree at `.`:

```python
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import check_policy as cp
rows = cp.policy.load_catalogue(cp.KIT)
names = {str(r["name"]) for r in rows}
spelled = cp.scan_reader_keys(Path("."), cp.KIT)
for key in sorted(names):
    if cp.check_key_read(key, spelled, names):
        print(key)
```

The AC5 probe, `$S/onecase.py`, run from the built worktree's root. It runs `run_reader_coverage`
over the sub-cases it is given:

```python
import sys
sys.path.insert(0, "tools/policy")
import check_policy as cp
cp.init_owned_tempdir()
cp.RC_CASES = {k: cp.RC_CASES[k] for k in sys.argv[1:]}
print(cp.run_reader_coverage("reader-coverage"))
```

## 7. Gates

`policy check` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/policy/check_policy.py RC_CASES · covers AC4 AC5 · the four new sub-cases, each red under its AC5 break run alone, then green restored · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-29 · initial draft.

## 10. Reuse audit

The seam extended is the one the brief names: `READER_SHAPES`' by-name row, `MODULE_CONSTANT`
and the binding map of `scan_reader_keys` in `tools/policy/check_policy.py`. The three new bindings
fill the same map that row already reads, and the joined text reuses the `{name}` splice of the
joined row. The fixture seam is `RC_CASES` with `run_reader_coverage` and
`build_reader_coverage_repo`, unchanged.
`python tools/codebase-map/reuse_lookup.py "bind a variable name to the string literal it is assigned so a scan can follow the name into a call"`
named no binding seam outside the policy kit. Its candidates were `read_bindings` of
`tools/memory-tree/tree_lib.py` and `parse_binding_lines` of `tools/memory-tree/design_lib.py`, both
record-line parsers. Recall returned TOOL-dLandedOwners-2, whose §3 left function locals and
JavaScript constants out because no landed key needed them, and whose S3 rewrote a reader instead of
the scan. `python tools/memory-tree/gotchas.py --for-paths tools/policy/check_policy.py` selected
`fixture-passes-by-finding-nothing`, which AC5 answers, and `heredoc-escape-reaches-the-regex`,
which §4 answers. The work order's reuse block names `design_lib.CARRY` and `derive_landed_builds`.
Those are TOOL-aDeferredReader-2's seams, and this unit does not touch the disposition.

Recall terms used: `--terms "reader-coverage MODULE_CONSTANT READER_SHAPES scan_reader_keys function-local for-loop tuple constant-unread dLandedOwners"`

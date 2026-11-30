# TOOL-aDeferredReader-3 — reader coverage follows a key passed by a JS module constant, a Python name bound to a literal or a joined literal, or a `for` over a tuple of literals

**Status:** CLOSED · rev-2 · 2026-11-30 · node a · Tier-2 · base 115895f7 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-29-build-TOOL-aDeferredReader-1-agent-ledger.md](../build/2026-11-29-build-TOOL-aDeferredReader-1-agent-ledger.md) | log | TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 |
| [2026-11-29-build-TOOL-aDeferredReader-3-1-acceptance-ledger.md](../build/2026-11-29-build-TOOL-aDeferredReader-3-1-acceptance-ledger.md) | journal | — |
| [2026-11-30-build-TOOL-aDeferredReader-3-2-acceptance-ledger.md](../build/2026-11-30-build-TOOL-aDeferredReader-3-2-acceptance-ledger.md) | journal | — |
| [2026-11-29-prompt-TOOL-aDeferredReader-3-1-spec-writer.md](../prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-1-spec-writer.md) | log | — |
| [2026-11-29-prompt-TOOL-aDeferredReader-3-2-builder.md](../prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-2-builder.md) | log | — |
| [2026-11-29-prompt-TOOL-aDeferredReader-3-brief.md](../prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-brief.md) | research | — |
| [2026-11-30-prompt-TOOL-aDeferredReader-3-1-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-aDeferredReader-3-1-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-aDeferredReader-3-2-spec-writer.md](../prompts/2026-11-30-prompt-TOOL-aDeferredReader-3-2-spec-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-aDeferredReader-3-revision.md](../prompts/2026-11-30-prompt-TOOL-aDeferredReader-3-revision.md) | research | — |
| [2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round4.md](../reviews/2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round4.md) | diff-review | TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 |
| [2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round5.md](../reviews/2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round5.md) | diff-review | TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 |
| [2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round6.md](../reviews/2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round6.md) | diff-review | TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 |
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

Rev-2 closes items 2 to 5 of the round-3 review,
`2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3`, CLEAN WITH FIXES. Rev-1 is built at
`2c12297b8`, so rev-2 is a delta on that build. §4 "The rev-2 work" lists it. After it, every clause
the docs state for a reader shape has a check that fails without it, and AC7's greps can go red.

## 2. Scope (IN)

- **S1** — A new module constant `CALL_SUFFIXES = (".py", ".js", ".mjs", ".cjs")` replaces the two
  copies of that tuple in `READER_SHAPES` (`tools/policy/check_policy.py@c33cf66c:684`, `:688`). The
  by-name row (`:697`) reads `CALL_SUFFIXES` in place of `(".py",)`. Its opening is the alternation
  `(?:(?<![\w$.])|(?<=\)\.))`: no word character, `$` or `.` before the name, or exactly `).`. So
  `require(helper).readPolicy(KEY, ...)` is read at `readPolicy`, and `"%s".format(KEY)` is not read
  at `format`. Rev-2 narrows the built pair `(?<![\w$])(?<![\w$]\.)`
  (`tools/policy/check_policy.py@640ee505:702`), which opened after any non-word character followed by
  `.` (round-3 item 2). Observed by AC1, AC4 and AC5.
- **S2** — `MODULE_CONSTANT` (`:709`) admits an optional leading `const `, an optional trailing `;`,
  and a trailing `//` comment beside the `#` one. `scan_reader_keys` builds its binding map for every
  file ending in a `CALL_SUFFIXES` suffix, not only `.py` (`:980`). Rev-2 adds the check that the `;`
  and `//` clauses lacked (round-3 item 3): the sub-case `reader-js-constant-commented` and two AC5
  breaks. Observed by AC1, AC4 and AC5.
- **S3** — A new pattern `LOCAL_BINDING` binds an indented Python line `name = "text"`, the literal
  free to carry an `f`, `r` or `b` prefix, or `name = "text" + other`, a `#` comment free to follow.
  The joined form binds `text{other}`. Rev-2 adds the check that the prefix and comment clauses lacked
  (round-3 item 4): the sub-case `reader-local-prefixed` and two AC5 breaks. Observed by AC1, AC4 and
  AC5.
- **S4** — A new pattern `FOR_BINDING` binds the name of a Python `for name in (...):` line to the
  text of each string literal inside the parentheses. Observed by AC1, AC4 and AC5.
- **S5** — `RC_CASES` gains four green sub-cases: `reader-js-constant`, `reader-local`,
  `reader-local-joined` and `reader-for-tuple`. The `local.py` plant leaves `constant-unread`
  (`:4351`), because S3 makes it a reader; `reader-local` carries it instead. Rev-2 adds two green
  sub-cases, `reader-js-constant-commented` and `reader-local-prefixed`, and a third
  `constant-unread` plant line, `msg = "%s".format(KEY)`. §4 gives the plants. Observed by AC4, AC5
  and AC6.
- **S6** — The comments and docstrings that state the binding are restated: the module docstring
  (`:22`), the by-name row's comment (`:694`), `MODULE_CONSTANT`'s comment (`:707`),
  `scan_reader_keys`' docstring (`:967`) and the `RC_CASES` comment above `reader-constant`
  (`:4342`). Observed by AC7. Rev-2's comment edits, which §4 "The rev-2 work" lists, are NOT
  OBSERVED: a comment moves no outcome, and the diff review reads each beside its regex.
- **S7** — The user page and the kit README name each new shape and its over-reach, as §4 "The docs"
  states. Rev-2 makes their text for `MODULE_CONSTANT` and `LOCAL_BINDING` match the regexes and names
  the new sub-cases, the revision brief's docs entry. Observed by AC7 and AC8.
- **S8** — The gotcha `criterion-asserts-what-its-own-command-cannot-show` gains a symptom, a
  phrase-absence grep over a file whose phrase wraps across a line, with its fix rule and this unit's
  AC7 as where it bit. `memory/gotchas/INDEX.md` is re-rendered (round-3 item 5). Observed by AC9.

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
- Item 1 of the round-3 review, which `TOOL-aDeferredReader-1` revises. Any new reader shape.
- The class homes the round-3 review's left-shift lines name for items 2 to 4,
  `new:regex-wider-than-its-documented-boundary` and `rule-stated-with-no-check-that-fails`. The
  revision brief carries no entry for them.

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
 re.compile(r"(?:(?<![\w$.])|(?<=\)\.))(?=[A-Za-z_][\w.]*\((?P<args>[^()\n]*))")),

MODULE_CONSTANT = re.compile(
    r"^(?:const[ \t]+)?([A-Za-z_]\w*)[ \t]*=[ \t]*(['\"])((?:(?!\2)[^\n\\])*)\2[ \t]*;?[ \t]*(?:(?:#|//).*)?$", re.M)
LOCAL_BINDING = re.compile(
    r"^[ \t]+([A-Za-z_]\w*)[ \t]*=[ \t]*(?:[fFrRbB]{1,2})?(['\"])((?:(?!\2)[^\n\\])*)\2"
    r"(?:[ \t]*\+[ \t]*([A-Za-z_]\w*))?[ \t]*(?:#.*)?$", re.M)
FOR_BINDING = re.compile(r"^[ \t]*for[ \t]+([A-Za-z_]\w*)[ \t]+in[ \t]*\(([^()\n]*)\)[ \t]*:", re.M)
```

The opening's first branch is the base's lookbehind `(?<![\w.$])`, and its second admits exactly
`).`. So `a.b(` opens at `a` only, and the match there already spans `a.b(`. A `.` after any other
character opens nothing: `"%s".format(KEY)`, `", ".join(KEY)` and `a[0].get(KEY)` are not read at the
method. Rev-1's pair `(?<![\w$])(?<![\w$]\.)` read all three, wider than the row's comment
(`tools/policy/check_policy.py@640ee505:697`) and `tools/policy/README.md@4afdc33d:656` state. The
over-reach the base row already carries stays: `print(KEY)` reads as a reader.

Measured on the tree at `55dd940e3` (PINNED, 2026-11-30), with the narrowed opening as a scratch
prototype outside the repository, the spelled set fell from 14404 to 14402 texts. No catalogue key
moved, read or unread, so AC1's four `>` lines stand. A scratch probe of the two patterns over the
three lines above and `require(helper).readPolicy(KEY, ...)` matched as this paragraph states.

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

| `reader-js-constant-commented` (rev-2) | `[(RC_KEY, RC_OWNER)]` | `{"consumer.js": "const KEY = 'fixture.planted'; // the key\n\nfunction readValue (root) {\n  return require(helper).readPolicy(KEY, { repo: root }).value\n}\n"}` |
| `reader-local-prefixed` (rev-2) | `[(RC_KEY, RC_OWNER)]` | `{"consumer.py": 'def read_value():\n    key = r"fixture.planted"  # the key\n    return resolve(key)\n'}` |

`reader-for-tuple` puts the planted key second, so a binding of only the first literal reds it.
`constant-unread` keeps `consumer.py` and `other.py` and still reds `fixture.planted`. A key bound in
another file stays unread.

`reader-js-constant` keeps its plant with no `;` and no comment, the form of the real reader
`tools/roles/spawn-guard.js@4178dd37:405`. `reader-js-constant-commented` is a second plant, not an
edit of the first, so both forms of the optional `;` stay pinned. Its line's only binding is
`const KEY = 'fixture.planted'; // the key`, which binds only through `;?` and the `//` branch.
`reader-local-prefixed`'s only binding is `    key = r"fixture.planted"  # the key`, which binds only
through the prefix group and `(?:#.*)?`.

Rev-2 appends one line to `constant-unread`'s `consumer.py`, after its `print` line:
`msg = "%s".format(KEY)\n`. Under rev-1's opening that line reads `KEY` at `format`, so the case goes
green and prints WRONG. Under rev-2's it reads nothing, and the case reds `fixture.planted` again.
A scratch prototype of the three plants and of each AC5 break printed the outcomes AC4 and AC5 name
(PINNED, 2026-11-30, at `55dd940e3`).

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

Rev-2 makes the binding text match the regexes, in both files:

- `help/policy.md@d8cefdf9:311`, the module-constant item, says the line may end in `;` and a `#` or
  `//` comment. It spells the example `const KEY = 'budgets.enforce'; // the key`.
- `help/policy.md@d8cefdf9:314`, the function-local item, says the literal may carry an `f`, `r` or
  `b` prefix and a `#` comment may follow it. It spells the example
  `key = r"budgets.enforce"  # the key`.
- `tools/policy/README.md@4afdc33d:660`, the `MODULE_CONSTANT` clause, says each form may end in `;`
  and a `#` or `//` comment, spelling `const NAME = 'text'; // a comment`. The `LOCAL_BINDING` clause
  (`:662`) adds the `#` comment beside the prefix, spelling `name = r"text"  # a comment`.
- The README's bound-name opening (`:656-658`) and the row's comment (`check_policy.py@640ee505:697`)
  already state rev-2's opening, so neither is edited. The help page states no opening.
- The README's fixture paragraph (`:881`) names `reader-js-constant-commented` and
  `reader-local-prefixed`, and gives `constant-unread` its third plant, `"%s".format(KEY)`.

### The rev-2 work

The builder starts from rev-1's build at `2c12297b8` and changes only this:

| Item | File | Change |
|---|---|---|
| round-3 item 2 | `tools/policy/check_policy.py` | the by-name row's opening becomes §4's alternation |
| round-3 item 2 | `tools/policy/check_policy.py` | `constant-unread`'s `consumer.py` gains `msg = "%s".format(KEY)\n`, and its comment names that plant |
| round-3 item 3 | `tools/policy/check_policy.py` | `RC_CASES` gains `reader-js-constant-commented` after `reader-js-constant` |
| round-3 item 4 | `tools/policy/check_policy.py` | `RC_CASES` gains `reader-local-prefixed` after `reader-local`, and `LOCAL_BINDING`'s comment names its `#` comment |
| round-3 items 3 and 4 | `tools/policy/check_policy.py` | the `RC_CASES` comment above `reader-js-constant` names the two new sub-cases |
| round-3 item 5 | `memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md`, `memory/gotchas/INDEX.md` | §4 "The gotcha" |
| the docs entry | `help/policy.md`, `tools/policy/README.md` | the bullets above |

Round-3 item 5's other half, AC7 restated, is this spec's own text and owes the builder nothing.

### The gotcha

`memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md@98bf23c8` gains:

- A `## Symptom` bullet whose bold label is `**The phrase wraps across a line.**` It says a
  phrase-absence `grep -c` over a hard-wrapped file prints 0 wherever the phrase wraps, at the base
  as at the build, so the criterion cannot go red.
- A `## Where it bit` paragraph opening "The wrapped phrase bit aDeferredReader at its closing diff
  review, round 3, as item 5." It cites `TOOL-aDeferredReader-3` AC7 at rev-1: both absence greps
  printed 0 at `915b31f13`, and the ledger counted the phrases over joined lines instead.
- A `## The fix` sentence: a phrase-absence grep runs over whitespace-collapsed joined lines, as
  `tr -s ' \n' ' ' < <file> | grep -c "<phrase>"`, and names the base reading that prints 1.
- A `description:` clause, "or a phrase-absence grep that cannot see a phrase wrapped across a line".

Then `python tools/memory-tree/gotchas.py --write` re-renders `memory/gotchas/INDEX.md`.
`ledger-token-wrapped-across-a-line-joins-nothing` is the nearest record. It is about hygiene check
23's per-line token read, a different reader, so the symptom goes where the revision brief puts it.

### Inventory

| Minted | Kind | Cell |
|---|---|---|
| `CALL_SUFFIXES`, `LOCAL_BINDING`, `FOR_BINDING` | module constants, `tools/policy/check_policy.py` | no declared cell (`py.constant` is undeclared) |
| `reader-js-constant`, `reader-local`, `reader-local-joined`, `reader-for-tuple` | fixture sub-case names | none |
| `reader-js-constant-commented`, `reader-local-prefixed` (rev-2) | fixture sub-case names | none |

No function is minted, so `memory/map/generated/symbols.json` does not move.

### Files touched (estimate)

- `tools/policy/check_policy.py`
- `tools/policy/README.md`
- `help/policy.md`
- `memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md` (rev-2)
- `memory/gotchas/INDEX.md` (rev-2, rendered)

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
  scan took 4.3 s against 2.9 s (PINNED, 2026-11-29, this host). Rev-2's two sub-cases add about
  7 s (PINNED, the prototype runs of 2026-11-30, this host) to `--fixture reader-coverage`.
- error / empty / loading states: a file with no binding adds nothing. A file that does not decode is
  read with `errors="replace"`, as today.
- observability: unchanged. The arm prints the same summary, finding and disposition lines.
- risks: a false pass, a key read as read when no reader passes it. §4 "The reach" bounds it by
  measure, and the help page states it.
- testing: AC4's six sub-cases and `constant-unread`'s quote-dot plant, AC5's breaks, and AC1's
  re-derivation over the real tree.
- migration: N/A — no stored data or config changes shape.
- user docs: `help/policy.md` and the kit README, S7, AC7 and AC8.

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
  Rev-2 re-observes it after the narrowed opening: a key the narrowing turns unread drops a `>` line.
  figure: the four keys are PINNED by the brief, and the prototype measured them (2026-11-29). The
  rev-2 prototype measured no key moving (2026-11-30).
- **AC2** — On the built tree, which holds `origin/main` at `115895f7a` or later,
  `python tools/policy/check_policy.py > "$S/check.out"` exits 0.
  `grep "arm_reader_coverage · " "$S/check.out"` reads `0 finding(s)`.
  `grep -E "(prompts\.author|roles\.effort\.).* has no reader$" "$S/check.out"` prints nothing.
  Red when: any of the four keys still prints `has no reader`, or another arm reds the run.
  fixture: the merged `origin/main`. The ledger's landing-tree bullet saw exit 1 on these four
  findings alone at `03ef4e6c0`. Whether every other arm is green at `115895f7a` is UNVERIFIED,
  because this writer may not run the leg.
  cost: one full checker run, over its 120 s ceiling (DERIVED from `tools/gate-legs.json@260c23c1:1600`) on this host.
- **AC3** — `grep -c "every spec carrying it is DEFERRED" "$S/check.out"` over AC2's output prints
  `3`, one line each for `help.atlas`, `memory.map-budget` and `memory.map-overflow`.
  Red when: the scan change reads a dTotalRecall key as read, or the disposition stops printing.
- **AC4** — `python tools/policy/check_policy.py --fixture reader-coverage > "$S/rc.out"` exits 0, and
  `grep -c WRONG "$S/rc.out"` prints `0`.
  `grep -c "^policy-fixture: reader-coverage · case " "$S/rc.out"` prints `len(RC_CASES)`, 22.
  `reader-js-constant`, `reader-js-constant-commented`, `reader-local`, `reader-local-prefixed`,
  `reader-local-joined` and `reader-for-tuple` read `green`, and `constant-unread` reads `red`.
  Red when: a plant is not built, so its line reads `not built` or `refused`; or `local.py` stays in
  `constant-unread`, which then reads green and prints WRONG; or the by-name row keeps rev-1's
  opening, so `constant-unread` reads green on its `"%s".format(KEY)` line and prints WRONG.
  figure: 22 is DERIVED, the 16 cases `RC_CASES` holds at `c33cf66c` plus S5's six.
  cost: about 80 s, from a measured 3.6 s per case (PINNED, 2026-11-29).
- **AC5** — Each break in the table below is staged alone in the built
  `tools/policy/check_policy.py`, uncommitted, and `python "$S/onecase.py" <sub-case>` runs its
  sub-case. Under a break of a green sub-case, the sub-case's line reads `red` and holds `WRONG` and
  `has no reader`, then `(1, 1)` prints. Under the one break of a red sub-case, rev-1's opening
  restored, `constant-unread`'s line reads `green` and holds `WRONG`, then `(1, 1)` prints. That line
  holds no `has no reader`, because a green outcome prints the arm's summary line in its place
  (`tools/policy/check_policy.py@640ee505:4470`). The break is then reverted, and the same
  command prints `(1, 0)`, `constant-unread`'s line then reading `red` with `has no reader`.
  Red when: a sub-case keeps its outcome under its break. Its plant then never needs the shape, which
  is the `fixture-passes-by-finding-nothing` class.
  cost: thirteen runs of a few seconds each.

  | Break | Sub-case it turns |
  |---|---|
  | the by-name row reads `(".py",)` in place of `CALL_SUFFIXES` | `reader-js-constant` |
  | the by-name row's opening becomes `(?<![\w.$])` | `reader-js-constant` |
  | `MODULE_CONSTANT` drops `(?:const[ \t]+)?` | `reader-js-constant` |
  | the binding map is built only where `f.endswith(".py")` | `reader-js-constant` |
  | the `LOCAL_BINDING` loop is removed | `reader-local` |
  | `LOCAL_BINDING` drops its `(?:[ \t]*\+[ \t]*([A-Za-z_]\w*))?` group and the splice | `reader-local-joined` |
  | the `FOR_BINDING` loop is removed | `reader-for-tuple` |
  | the `FOR_BINDING` loop binds only the first literal, `re.search` in place of `re.findall` | `reader-for-tuple` |
  | rev-2: the by-name row's opening is restored to rev-1's `(?<![\w$])(?<![\w$]\.)` | `constant-unread`, red to green |
  | rev-2: `MODULE_CONSTANT` drops `;?` | `reader-js-constant-commented` |
  | rev-2: `MODULE_CONSTANT`'s comment clause drops its `//` branch, `(?:#.*)?` | `reader-js-constant-commented` |
  | rev-2: `LOCAL_BINDING` drops `(?:[fFrRbB]{1,2})?` | `reader-local-prefixed` |
  | rev-2: `LOCAL_BINDING` drops `(?:#.*)?` | `reader-local-prefixed` |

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
- **AC7** — Restated at rev-2, round-3 item 5. `grep -n "for source in (" help/policy.md` prints a
  line inside the **A reader** bullet, and `grep -n "const KEY = 'budgets.enforce'" help/policy.md`
  prints a line in that bullet.
  `grep -n "reader-js-constant\|reader-local-joined\|reader-for-tuple" tools/policy/README.md` prints a
  line in the fixture paragraph. `grep -c "thirteen repositories" tools/policy/README.md` prints `0`.
  `grep -n "LOCAL_BINDING\|FOR_BINDING" tools/policy/check_policy.py` names the module docstring or
  `scan_reader_keys`' docstring, and the patterns' own lines. The two phrase-absence checks run over
  whitespace-collapsed text, because each phrase wraps across a line at the base:
  `tr -s ' \n' ' ' < help/policy.md | grep -c "one of three shapes"` prints `0`, and
  `tr -s ' \n' ' ' < tools/policy/README.md | grep -c "a key passed through any other variable reads as unread"`
  prints `0`. Their base twins, with the `thirteen repositories` count's, are the fenced block
  `$S/base.sh` after the list: `bash "$S/base.sh"` prints `1`, `1` and `1`.
  Red when: a doc restores a sentence stating that a function-local variable or a `for` loop reads as
  unread, so a collapsed count prints `1`; or a base reading prints `0`, so the check has stopped
  seeing the phrase and certifies nothing.
  figure: each `1` at `915b31f13` and `0` at `2c12297b8` is PINNED, measured by the unit-3 acceptance
  ledger and re-measured on 2026-11-30.
- **AC8** — Rev-2's docs, the revision brief's docs entry. Run from the built worktree's root,
  `bash "$S/docs.sh"` prints six lines: `1`, `1`, `1`, `1`, `1` and `2`. The probe is the fenced
  block after the list. It counts §4's four binding examples and `constant-unread`'s third plant over
  whitespace-collapsed text, then the two new sub-case names in the README. The bound-name opening's
  prose is not counted, because rev-2 leaves it as written and AC5's restored-opening row is what
  makes it true.
  Red when: a doc does not spell a form the regexes now pin, so its line prints `0`, as each line
  prints at `2c12297b8`.
- **AC9** — The gotcha, round-3 item 5. Over
  `memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md`,
  `grep -cF "**The phrase wraps across a line.**"` prints `1`, and over its whitespace-collapsed text
  (`tr -s ' \n' ' '`), `grep -c "round 3, as item 5"` and `grep -c "whitespace-collapsed joined lines"`
  each print `1`. `grep -c "phrase-absence grep that cannot see" memory/gotchas/INDEX.md` prints `1`,
  and `python tools/memory-tree/gotchas.py --check` exits 0.
  Red when: a part of §4 "The gotcha" is missing, so its count prints `0`, as each prints at
  `2c12297b8`; or the index is not re-rendered, so the `INDEX.md` count prints `0` and
  `gotchas.py --check` prints `check 17: memory/gotchas/INDEX.md is stale` and exits non-zero
  (`tools/memory-tree/gotchas.py@2f3ca910:612`).

The AC7 base twins, `$S/base.sh`, run from the built worktree's root. Each reads a file as it stood
at `915b31f13`, where the phrase was present:

```sh
git show 915b31f13:help/policy.md | tr -s ' \n' ' ' | grep -c "one of three shapes"
git show 915b31f13:tools/policy/README.md | tr -s ' \n' ' ' | grep -c "a key passed through any other variable reads as unread"
git show 915b31f13:tools/policy/README.md | grep -c "thirteen repositories"
```

The AC8 probe, `$S/docs.sh`, run from the built worktree's root:

```sh
j() { tr -s ' \n' ' ' < "$1"; }
j help/policy.md | grep -cF "const KEY = 'budgets.enforce'; // the key"
j help/policy.md | grep -cF 'key = r"budgets.enforce" # the key'
j tools/policy/README.md | grep -cF "const NAME = 'text'; // a comment"
j tools/policy/README.md | grep -cF 'name = r"text" # a comment'
j tools/policy/README.md | grep -cF '"%s".format(KEY)'
grep -oE "reader-js-constant-commented|reader-local-prefixed" tools/policy/README.md | sort -u | wc -l
```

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

`policy check` · `policy fixtures` · `recall floor` · `recall floor arms` · `memory hygiene`

New arm: tools/policy/check_policy.py RC_CASES · covers AC4 AC5 · the six new sub-cases and `constant-unread`'s quote-dot plant, each turned by its AC5 break run alone, then restored · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-29 · initial draft.
- rev-2 · 2026-11-30 · S1 S2 S3 S5 S6 S7 S8 · §3 §4 §5 §7 §10 · AC1 AC4 AC5 AC7 AC8 AC9 · closes items 2
  to 5 of `2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3`. The by-name opening narrows
  to the alternation its docs state, and `constant-unread` gains the quote-dot plant (item 2).
  `reader-js-constant-commented` and `reader-local-prefixed`, with four AC5 breaks, check the
  `MODULE_CONSTANT` and `LOCAL_BINDING` clauses (items 3 and 4). AC7's absence greps run over
  whitespace-collapsed text with a base reading, and S8 records the class (item 5). AC8 observes the
  docs. AC5's restored-opening row says `WRONG` without `has no reader`, because a red case turned
  green prints the arm's summary line.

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

Rev-2 extends the same seams and mints no new one. The opening is `READER_SHAPES`' by-name row, the
plants are `RC_CASES` rows, and the symptom goes into the existing record
`criterion-asserts-what-its-own-command-cannot-show`, as the review's fix names it.
`ls memory/gotchas` found `ledger-token-wrapped-across-a-line-joins-nothing` and
`a-grep-for-a-word-is-a-presence-probe` as the nearest records. The first is about hygiene check
23's per-line token read, and the second about a presence grep, so neither holds the symptom. A
`tools/memory-recall/query.py` run on "an absence grep over a phrase that wraps across a line
prints 0 at the base" returned no record.

Recall terms used: `--terms "reader-coverage MODULE_CONSTANT READER_SHAPES scan_reader_keys function-local for-loop tuple constant-unread dLandedOwners"`
Rev-2 recall terms used: `--terms "phrase-absence grep wraps line whitespace-collapsed joined lookbehind MODULE_CONSTANT LOCAL_BINDING constant-unread criterion-asserts"`

# TOOL-dGradedGrowth-10 — where the quote reader meets a shape it cannot read with certainty it counts the whole source, every rule it keeps has a row that can fail, and a trap handler is code

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 5de5f342 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dGradedGrowth-10-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dGradedGrowth-10-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dGradedGrowth-10-deviation-10.md](../build/2026-12-20-build-TOOL-dGradedGrowth-10-deviation-10.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-10-deviation-8.md](../build/2026-12-20-build-TOOL-dGradedGrowth-10-deviation-8.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-10-deviation-9.md](../build/2026-12-20-build-TOOL-dGradedGrowth-10-deviation-9.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-17-seen-red.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-seen-red.md) | log | TOOL-dGradedGrowth-17 TOOL-dGradedGrowth-4 |
| [2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md](../build/2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-17 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-10-fold-prompt-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-10-fold-prompt-writer.md) | research | — |
| [2026-12-20-prompt-TOOL-dGradedGrowth-10-fold-spec-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-10-fold-spec-writer.md) | research | — |
| [2026-12-20-prompt-TOOL-dGradedGrowth-10-fold.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-10-fold.md) | research | — |
| [2026-12-20-prompt-TOOL-dGradedGrowth-10-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-10-spec-brief.md) | research | TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 |
| [2026-12-20-review-TOOL-dGradedGrowth-10-closing-diff-review-round2.md](../reviews/2026-12-20-review-TOOL-dGradedGrowth-10-closing-diff-review-round2.md) | diff-review | TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 |

<!-- /gen:spec-records -->

## 1. Goal

`derive_literal_map` in `tools/gate-lint/sh_hygiene.py` guesses at shapes it does not model, finds its
place again by accident, and answers "closed" over a live fork it has hidden. This unit makes the
fallback the rule: a shape the walk cannot read with certainty makes the source count whole. It closes
H1, M2 and L1 of `2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1`.

## 2. Scope (IN)

H1, M2 and L1 all hold in the code at `63f84844`. §4 gives the evidence.

- **S1** — `derive_literal_map` returns `False` as its second value at each shape of §4 "What it
  refuses". The caller then counts every site, and the run prints its `quoting not read` note. Observed
  by AC1, AC2 and AC3.
- **S2** — The backtick context leaves the walk. A backtick substitution holding no quote, no escape and
  no `#` is stepped over as code, and any other is refused. Observed by AC1 and AC3.
- **S3** — `((` and `$((` are arithmetic only where an adjacent `))` closes them. Observed by AC1 and AC2.
- **S4** — The pattern-operator rule and the `((…))` context stay, since tracked sources need them, and
  each gains a row that reds with it cut. Observed by AC2.
- **S5** — The first quoted argument of a command-position `trap` is code for the `$(` classes and for
  `var-pipe`. Observed by AC4.
- **S6** — `quoting_cases` gains the rows of §4 (DERIVED: 44 in its list) and `FLOOR_ASSERTIONS` rises
  from 209 to 253, with a comment line naming this unit. NOT OBSERVED by a criterion as a
  suite: the main loop observes the rows at the close. AC1 to AC4 call the same function on the texts of
  the first 31, and AC6 runs bash on the 13 the build added.
- **S7** — No row of `memory/project/spawn-idiom-sites.txt` moves. Observed by AC5.
- **S8** — The docs: the `--spawn-idioms` section of `tools/gate-lint/README.md`, and the docstrings of
  `derive_literal_map` and `run_spawn_scan`. No page under `help/` describes this scan. Observed by AC7.

## 3. Non-goals (OUT)

- No change to `read_code_lines`, `extract_code` or `extract_heredoc_body`, which four other
  modes share. §4 "What this does not check" says what they hide.
- No edit of a tracked shell source to spare it the refusal.
- No `eval` or `bash -c` reading. A `trap` names its code in one fixed place, and those two do not.
- No line number or shape name in the note. The README lists the shapes.
- No edit of the CLOSED spec of unit 4. Where its §4 differs, this spec is the later one.

### Edges

- **hands-off** external — an ask, filed by the main loop, for the lines `read_code_lines` drops after a
  `<<'TAG'` that stands inside a quoted string (F1)

## 4. Design

### What holds in the code

Probed with `scan_spawn_file` and with bash 5.3.9, 2026-12-20. Each source of H1 returns a near miss with
"closed" while bash runs the call, and so does each `trap` source of L1. With `PATTERN_PARAM` cut, all
eleven rows of `quoting_cases` still pass, as M2 says.

H1 is wider than its four shapes. 212 short sources were run by bash and read by the walk (PINNED,
2026-12-20). The shapes marked "new" below are the ones that list added. Those marked "build" came from
the pass, which compared random short sources with bash 5.3.

### What it refuses

Each is one `return marks, False` in the walk, at the token named.

| Where the walk meets | From | Tracked sources holding it |
|---|---|---|
| a backtick whose text up to the next backtick holds a quote, a backslash or a `#` | H1 | 0 |
| the `)` that closes `((` or `$((` with no second `)` straight after it | H1 | 1 |
| a `#` straight after a `)` | H1 | 0 |
| a `#` straight after an escaped character, unless that is a line continuation behind a blank | new | 0 |
| a single quote in arithmetic, where bash treats the text as double-quoted and runs a `$(` in it | new | 0 |
| `${` followed by a blank, a newline or `\|`, which runs commands | new | 0 |
| `$[`, the old arithmetic | new | 0 |
| a line ending in a backslash inside an unquoted heredoc, which joins the next line to it | new | 0 |
| a heredoc body line that opens with the tag and later holds a `)`, which ends it inside a `$(` | new | 0 |
| a heredoc operator whose word the walk cannot read whole, such as one on the next line | new | 0 |
| the bare word `case` or `esac` where `CASE_LEAD` does not show it is surely the keyword | new, stricter in the build | 0 |
| a `case` with no blank after it, or an `esac` with no open `case` | build | 0 |
| a `trap` handler whose word goes on after its closing quote | new | 0 |
| a heredoc tag written in `$'…'`, or with a backslash inside its quotes | build | 0 |
| a line continuation that joins two characters that are not blanks; inside double quotes, only one behind a `$` | build | 0 |
| a `$$` glued to a `(` or a `{` | build | 0 |
| a `$'…'` in a `${…}` whose operator takes no pattern | build | 0 |

The counts are PINNED, 2026-12-20, over the 200 tracked shell sources. The one source is
`tools/memory-tree/check-memory-hygiene.sh`, whose regex opens `((` at a group. Counted whole, it moves
no registry row and adds no site of a BANNED class. The run prints one note, naming it.

### What it still reads, and why each rule stays

| Rule | What refusing the shape instead would cost (PINNED, 2026-12-20) |
|---|---|
| a single quote in a double-quoted `${…}` quotes after a pattern operator and is ordinary after a default one | 108 of 200 sources counted whole, 8 registry rows up by 47 sites |
| `((…))` as a command is arithmetic | 16 sources counted whole, 1 row up by 2 sites |
| `$((…))` is arithmetic | 143 sources counted whole, ten rows up by 53 sites |
| a backtick substitution with nothing quoted in it | two sources hold one |

A `${…}` inside arithmetic counts as double-quoted too, so a quote in its default is ordinary there.

The rest is read as before, and bash agreed on every source of the list:

- single, double and `$'…'` quotes, and a backslash, in code and in `${…}`, but for the `$'…'` and the
  line continuation the table refuses
- a `$(…)` nested in any of them, with its comments, its `case` patterns and its heredocs
- a comment at the start of a line or after a blank, `;`, `&`, `|` or `(`
- a heredoc with a plain, escaped or `<<-` tag or one in plain quotes, two on one line, or one opened
  before a many-line argument
- a here-string, an extglob, a regex group, an array and a process substitution

One source in the list still hides a call: `a['$(f)']=5`, which "What this does not check" names.

### The walk's changes

- `QUOTE_CODE`'s lookbehind before `#` admits `)`, and the `#` branch decides. `$[` and `$$` join the
  one fragment for `$` openings that the three token sets share.
- `BACKTICK_REST` matches from an opening backtick to the next one over anything but a quote, a
  backslash or a `#`. No match is the refusal, and a match is stepped over with its marks left at 0. The
  `backtick` kind leaves `QUOTE_TOKENS` and the branches that test it.
- An arithmetic frame opens at depth 1. Its closing `)` takes the next character too, which must be `)`.
- `read_lead(stop)` is a nested helper: the text of the logical line before an offset, with line
  continuations joined. The `case` test and the `trap` test both read it, each with its own pattern. It
  carries a docstring, so it owes no row in the pending-purpose list.
- `CASE_LEAD` says where a `case` or an `esac` is surely the keyword. It admits the start of the line, an
  operator that no escape or redirection holds, and a run of keywords behind one. The operators are `;`,
  `&`, `||`, an opening `(` and the `()` of a function, and the `)` that ends a `case` pattern starts a
  line. `in`, any other `)` and an argument that spells a keyword do not count. A doubt here refuses the
  source.
- `COMMAND_LEAD` is the looser test and serves `trap` alone, where a doubt counts a site.
- `HEREDOC_WORD` must end at a blank, an operator or the end of the text, and takes no `$'…'` and no
  backslash inside quotes.

### The trap handler

`TRAP_LEAD` is `COMMAND_LEAD` followed by `trap`, an optional `--` and any unquoted start of the
handler's word. Where the logical line before an opening quote matches it, in code or in a `$(…)`, the
marks of that whole quoted text are 0 once it closes. One mark then serves both tests: a `$(` counts
unless its mark is 1, and a pipe counts only at 0. An escaped `\$(` in a double-quoted handler counts too,
because the shell runs it when the trap fires.

Where the character after the closing quote is none of a blank, a newline, `;`, `&`, `|`, `)` or the end,
the handler goes on in another piece, as in `'…'\''…'`, and the source is refused.

### The rows

Added to `quoting_cases`, whose loop puts the definition of `pure` before each. The main loop runs them
at the close, and the builder's probe reads the same list. The last 13 are the build's. Two hold
rules of the `trap` reading that had no row, and the others hold the shapes it added. One refusal has no
row that reds with it cut: an `esac` with no open `case`.

```python
# the report's sources
("after a comment glued to a subshell", "(true)# it's\nx=$(pure a) # isn't", "pure-fn-subst", True),
("between comments in `((a) …)` subshells", "((echo a) # it's\n)\nx=$(pure a)\n((echo a) # it's\n)", "pure-fn-subst", True),
("between comments in `$((a) …)` subshells", "y=$((echo a) # it's\n)\nx=$(pure a)\ny=$((echo a) # it's\n)", "pure-fn-subst", True),
("between comments in backticks", "y=`echo a # it's\n`\nx=$(pure a)\ny=`echo a # it's\n`", "pure-fn-subst", True),
("between comments that open a backtick text", "y=`# it's\necho a`\nx=$(pure a)\ny=`# it's\necho a`", "pure-fn-subst", True),
("between escaped quotes in backticks", "y=\"`echo \\\"it's\\\"`\"\nx=$(pure a)\ny=\"`echo \\\"it's\\\"`\"", "pure-fn-subst", True),
("between escaped quotes in a `$(…)` in backticks", "y=\"`echo $(echo \\\"it's\\\")`\"\nx=$(pure a)\ny=\"`echo $(echo \\\"it's\\\")`\"", "pure-fn-subst", True),
# rules kept
("after a `#` glued to a `$(…)`", "x=$(true)#$(pure a)", "pure-fn-subst", True),
("after a `#` glued to a `$((…))`", "x=$((1))#$(pure a)", "pure-fn-subst", True),
("after a comment under a continued line", "echo a \\\n# it's\nx='$(pure a)'", "pure-fn-subst", False),
("after a subshell that opens a `$(` in double quotes", "x=\"$((echo a); echo \"it's $(pure a), isn't it\")\"", "pure-fn-subst", True),
("in a quoted pattern operand", "x=\"${y#'$(pure a)'}\"", "pure-fn-subst", False),
("after a shift in `((…))`", "((x=1<<y))\nz='$(pure a)'", "pure-fn-subst", False),
("after a shift in `((…))` whose operand is a later line", "((1<<2))\ny='a\n2\n'; x=$(pure a); z='q' # it's", "pure-fn-subst", True),
# found while specifying
("after a quote in backticks in double quotes", "x=\"`echo '\"'`\"\nz='$(pure a)'", "pure-fn-subst", True),
("after a `#` behind an escaped blank", "echo a\\ #'\n'; x=$(pure a); y='q' # it's", "pure-fn-subst", True),
("in single quotes in arithmetic", "x=$(( '$(pure a)' ))", "pure-fn-subst", True),
("in a quoted default in arithmetic", "(( ${y:-'$(pure a)'} ))", "pure-fn-subst", True),
("between comments in `${ …; }`", "y=${ echo a; # it's\n}\nx=$(pure a)\ny=${ echo a; # it's\n}", "pure-fn-subst", True),
("in single quotes in `$[…]`", "x=$[ 1 + '$(pure a)' ]", "pure-fn-subst", True),
("after a continued heredoc line that reads as the tag", "cat <<EOT\na \\\nEOT\nit's $(pure a), isn't it\nEOT", "pure-fn-subst", True),
("a pipe after a heredoc a `)` ends", "x=$(cat <<EOT\na\nEOT)\nprintf '%s' \"$v\" | grep -q y\n(\nEOT\n)", "var-pipe", True),
("in a heredoc whose tag is on the next line", "cat << \\\nEOT\nit's $(pure a), isn't it\nEOT", "pure-fn-subst", True),
("after a `case` behind `time -p`", "x=\"$(time -p case a in a) echo \"it's\";; esac)\"\ny=$(pure a)\nx=\"$(time -p case a in a) echo \"it's\";; esac)\"", "pure-fn-subst", True),
("after `case` as an argument on a continued line", "x=\"$(echo \\\ncase) it's $(pure a) isn't; esac) \"", "pure-fn-subst", True),
# trap handlers
("in a trap handler", "trap 't=$(date +%s)' EXIT", "epoch-date", True),
("a pipe in a trap handler", "trap 'printf \"%s\" \"$v\" | grep -q y' EXIT", "var-pipe", True),
("escaped in a double-quoted trap handler", 'trap "t=\\$(date +%s)" EXIT', "epoch-date", True),
("in a trap handler whose quoting goes on", "trap 'echo \"it'\\''s\"; x=$(pure a)' EXIT", "pure-fn-subst", True),
("in the second piece of a trap handler", "trap \"echo a;\"'x=$(pure a)' EXIT", "pure-fn-subst", True),
("in quotes behind the word trap", "echo trap '$(pure a)'", "pure-fn-subst", False),
# a word, a tag or a token that only looks whole
("after `case` in a `for` list", "x=\"$(for i in case b; do :; done) it's $(pure a) isn't; esac) \"", "pure-fn-subst", True),
("after `case` behind a keyword that is an argument", "x=\"$(echo then case b) it's $(pure a) isn't; esac) \"", "pure-fn-subst", True),
("after `case` behind a `$(…)`", "x=\"$(echo $(true) case b) it's $(pure a) isn't; esac) \"", "pure-fn-subst", True),
("after `case` behind an escaped `;`", "x=\"$(echo \\; case b) it's $(pure a) isn't; esac) \"", "pure-fn-subst", True),
("after `case` in an array", "x=\"$(a=(case b); echo c) it's $(pure a) isn't; esac)) \"", "pure-fn-subst", True),
("after `case` as a pattern", "x=\"$(case z in\ncase) :;; esac) it's $(pure a) isn't; esac) \"", "pure-fn-subst", True),
("after a heredoc whose tag is in `$'…'`", "cat <<$'EOT'\na\nEOT\nx=$(pure a)\n$EOT", "pure-fn-subst", True),
("after a heredoc whose quoted tag holds a backslash", "cat <<'a\\b'\nq\na\\b\nx=$(pure a)\nab", "pure-fn-subst", True),
("after a `$(` a line continuation splits", "x=\"$\\\n(echo \"it's $(pure a), isn't it\")\"", "pure-fn-subst", True),
("after a `$$` glued to a bracket", "x=\"$$(echo \"it's $(pure a), isn't it\")\"", "pure-fn-subst", True),
("in `$'…'` in a default in a `\"$(…)\"`", "x=\"$(echo ${y:-$'$(pure a)'})\"", "pure-fn-subst", True),
("in a trap handler on a continued line", "trap \\\n  'x=$(pure a)' EXIT", "pure-fn-subst", True),
("in a trap handler that opens unquoted", "trap echo' $(pure a)' EXIT", "pure-fn-subst", True),
```

### What this does not check

- Text a command evaluates later: `eval`, `bash -c`, `PS4`, and an array subscript in
  single quotes, such as `a['$(f)']=5`.
- A `trap` behind `builtin` or `command`, or one whose handler is in a variable.
- A fork spelled with backticks, as before.
- A shell that is not bash, an alias that holds a quote, and a file that mixes line endings.
- What the line readers drop, in a source that closes and in one counted whole. `read_code_lines` takes a
  `<<'TAG'` inside a quoted string for a heredoc. It drops the lines down to the tag, or the rest of the
  file where no line is the tag.
  Today that leaves 5117 `$(` unread in three suites (PINNED, 2026-12-20): the kit suites
  `unattended.test.sh`, `scratch-guard.test.sh` and `gate-guard.test.sh`. It predates this build.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `read_lead` | nested Python function | `lexicon naming predicates` |
| `BACKTICK_REST`, `TRAP_LEAD`, `HANDLER_END`, `CASE_LEAD` | module constants | none |

`python tools/lexicon/lexicon.py --suggest read_lead --as py.function` printed `OK`.

### Migration

An adopter's source that holds a refused shape counts whole again, as it did before unit 4. Its run names
the file, and a count may rise or a quoted `$(date +%s)` may red there. The remedy is to respell the
shape, such as a `$(…)` for a backtick, or to adjust the row. A `$(` or a pipe in a trap handler is a new
site. The README says so, in place of its sentence that no row rises.

### Files touched (estimate)

- `tools/gate-lint/sh_hygiene.py`
- `tools/gate-lint/README.md`
- `memory/builds/dGradedGrowth/spec/2026-12-20-spec-TOOL-dGradedGrowth-10.md`
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-10-1-acceptance-ledger.md`
- `memory/builds/dGradedGrowth/README.md`, its generated regions

No top-level function is added or renamed, so no map file and no pending-purpose row moves.

### Alternatives rejected

- Teaching the walk each shape. Four shapes became twelve in one sitting and more in the build, and
  a rule with no source behind it has nothing to keep it right.
- `)` in the lookbehind with no refusal. It hides the call in `x=$(true)#$(pure a)`, which bash runs.
- Refusing every `#` after an escape. It also refuses `tools/unattended/unattended.test.sh`, the largest
  suite, for one comment under a continued line.
- Refusing a source that holds a quoted `trap` handler. 88 tracked shell files hold one (PINNED,
  2026-12-20).

## 5. Production-readiness checklist

- **security** — No new write path. The scan reads tracked sources as data and runs none.
- **perf / scale** — One walk of the 200 sources took 1.3 s against 0.9 s before (PINNED, 2026-12-20).
  The leg's ceiling is 300 seconds (PINNED, read from `tools/gate-legs.json` 2026-12-20).
- **error / empty / loading states** — A refused source is counted whole and named. An empty source maps
  to nothing.
- **observability** — One note per refused source, in the words it has today.
- **risks** — A further shape may exist. The list above is in this spec so that a reviewer can add to
  it, and the answer to one is another refusal.
- **testing** — The rows of §4 (DERIVED: 44 in its list), 36 red on the code before this unit and 8 red
  with their own rule cut.
- **migration** — See §4 Migration. No row of this repository moves.
- **user docs** — `tools/gate-lint/README.md`; no `help/` page covers the scan.

## 6. Acceptance criteria

`Q` is a `python -B -c` that puts `tools/gate-lint` on `sys.path`, imports `sh_hygiene`, and prints the
site flags `scan_spawn_file` returns for a row of §4 "The rows", after the two function definitions the
selftest puts before each case.

- **AC1** — When `python -B -c` prints the flags for the seven rows under "the report's sources", each
  prints one `True`.
  Red when: the walk reads on past a shape it does not model, as the code at `63f84844` does for all
  seven.
- **AC2** — When `python -B -c` prints the flags for the seven rows under "rules kept", each prints its
  row's value; and with each row's own rule cut from an in-memory copy of `sh_hygiene`, that row prints
  the other value.
  Red when: a rule is dropped, or a row stays green without it.
- **AC3** — When `python -B -c` prints the flags for the eleven rows under "found while specifying", each
  prints one `True`.
  Red when: one refusal is missing, or a `${…}` in arithmetic is read as unquoted.
- **AC4** — When `python -B -c` prints the flags for the six rows under "trap handlers", the five
  handlers each print one `True` and `echo trap '$(pure a)'` prints one `False`.
  Red when: a handler is read as literal text, or the word `trap` as an argument makes code of a string.
- **AC5** — When `python -B -c` runs `scan_spawn_tree` over this tree with the leg's pathspecs, its fourth
  member holds `tools/memory-tree/check-memory-hygiene.sh` alone, `build_spawn_measured` equals the rows
  of `memory/project/spawn-idiom-sites.txt` key by key, and no BANNED class has a site.
  Red when: a refusal reaches a source this spec did not measure, or a row moves.
  figure: each count is DERIVED by the scan at observation.
- **AC6** — When `bash` runs each row that calls `pure`, with a `pure` that writes a line to a file, no
  row whose call runs prints `False` under `python -B -c`.
  Red when: the reader and bash disagree on a row, so the row pins a wrong answer.
  fixture: a scratch file for each source, with `y` unset; bash 5.3 or later, since `${ …; }` is new
  there. The row with a quote in backticks and the one with a `$$` print `True` though nothing runs,
  since a refusal counts all.
- **AC7** — When `git grep -n 'counted whole' -- tools/gate-lint/README.md` runs, the `--spawn-idioms`
  section lists the refused shapes, says a `trap` handler is code, and no longer says that no row rises.
  Red when: an adopter whose file is counted whole cannot find which shape to respell.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `shell hygiene (a fork spent on builtin work)` · `shell-hygiene selftest` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

The self-test leg runs outside any pass.

New arm: tools/gate-lint/sh_hygiene.py · covers AC1 · the seven rows of the report's sources; each red on the code as it stands · FLOOR_ASSERTIONS +7
New arm: tools/gate-lint/sh_hygiene.py · covers AC2 · the seven rows of the rules kept; green on the code as it stands, each red with its own rule cut · FLOOR_ASSERTIONS +7
New arm: tools/gate-lint/sh_hygiene.py · covers AC3 · the eleven rows found while specifying; each red on the code as it stands · FLOOR_ASSERTIONS +11
New arm: tools/gate-lint/sh_hygiene.py · covers AC4 · five handler rows, each red on the code as it stands, and one near miss, red with the command lead cut from `TRAP_LEAD` · FLOOR_ASSERTIONS +6
New arm: tools/gate-lint/sh_hygiene.py · covers AC6 · the rows the build added; each red on the code before this unit · FLOOR_ASSERTIONS +13

## 8. Open questions

- **F1 — Does this unit also repair the lines `read_code_lines` drops after a quoted `<<'TAG'`?**
  - (a) No. An ask carries it, and this spec and the README name the gap.
  - (b) Yes, by reading lines through the map. Four other modes read the same function, the rows of three
    suites would rise, and each rise needs a widen record.

  Recommendation: (a). The flaw predates this build and no finding of the review names it. Option (b) is a
  second mechanism, which `doc.build-method#m2-the-spec-set-decompose-detect-classify-act` refuses in one
  spec.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft from `2026-12-20-prompt-TOOL-dGradedGrowth-10-spec-brief`, unit 10.
- rev-2 · 2026-12-20 · S6 · §4 · §5 · AC6 · §7 · folds
  `2026-12-20-build-TOOL-dGradedGrowth-10-deviation-8` (stricter): `CASE_LEAD` decides where a `case` or
  an `esac` is the keyword, and `COMMAND_LEAD` serves `trap` alone. Folds
  `2026-12-20-build-TOOL-dGradedGrowth-10-deviation-9` (stricter): the table refuses four more shapes.
  Folds `2026-12-20-build-TOOL-dGradedGrowth-10-deviation-10` (additive): the rows and the floor rise by
  13, with a fifth `New arm:` line. AC6's fixture names one more row that counts though nothing runs. No
  criterion's observation moves.

## 10. Reuse audit

This unit extends `tools/gate-lint/sh_hygiene.py#derive_literal_map`, its `False` answer and the note
`tools/gate-lint/sh_hygiene.py#run_spawn_scan` prints for it, and the `quoting_cases` loop of
`tools/gate-lint/sh_hygiene.py#run_selftest`. The build's scout record,
`2026-12-20-build-TOOL-dGradedGrowth-1-reuse-scout.md`, names no second quote reader. For a quoted
`trap` handler no existing seam fits: `git grep -n trap -- tools/gate-lint/sh_hygiene.py` finds the word
in the list of pure commands alone.

Recall terms used: `spawn idiom quoting derive_literal_map near miss registry fallback backtick heredoc
trap fork scanner`. The query returned unit 4 of this build, TOOL-dRedressedBar-5 and TOOL-aSweptBar-5,
which converted sites and did not change the reader. The open asks on this file, TOOL-aSmoothedDispatch-19
and TOOL-dQuietDisk-23, concern other modes and stay open.

# TOOL-dGradedGrowth-17 — the quote reader carries what `case` and `trap` mean as it walks, and an arm cuts every rule of the walk and reds where no row turns

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 5de5f342 · streams tooling · order 7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dGradedGrowth-17-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dGradedGrowth-17-deviation-11.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-11.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-17-deviation-12.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-12.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-17-deviation-13.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-13.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-17-deviation-14.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-14.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-17-deviation-15.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-15.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-17-deviation-16.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-16.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-17-deviation-17.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-17.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-17-seen-red.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-seen-red.md) | log | TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-10 |
| [2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md](../build/2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-17-fold-prompt-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-17-fold-prompt-writer.md) | research | — |
| [2026-12-20-prompt-TOOL-dGradedGrowth-17-fold-spec-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-17-fold-spec-writer.md) | research | — |
| [2026-12-20-prompt-TOOL-dGradedGrowth-17-fold.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-17-fold.md) | research | — |
| [2026-12-20-prompt-TOOL-dGradedGrowth-17-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-17-spec-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`derive_literal_map` in `tools/gate-lint/sh_hygiene.py` decides what a `case` or a `trap` is by matching a
pattern over the text before it, so it still hides live forks and still calls the source read. This unit makes
the walk carry that state, and adds an arm that cuts each rule of the walk and fails where no row notices. It
closes H1, M1, M2, M3 and M4 of `2026-12-20-review-TOOL-dGradedGrowth-10-closing-diff-review-round2`.

## 2. Scope (IN)

- **S1** — H1, id 3. In a `$(…)`, a `case` or an `esac` is the keyword only where §4 "The word `case`" shows
  it. Anywhere else there, the source is refused. Observed by AC1, AC4 and AC5.
- **S2** — M2, id 5. In the top-level frame a `case` or an `esac` is read only between a bare word `trap` and
  the end of its command, and there it refuses the source. In arithmetic neither is read. So a real `case`
  behind a function header or a pipe no longer reds the file. Observed by AC1.
- **S3** — M1, ids 1, 4 and 10. Every quoted or escaped text after a bare word `trap`, up to the end of its
  simple command, is code. A second `trap` inside that command leaves the first one in force. No list of
  prefixes is left. Observed by AC1 and AC5.
- **S4** — A word that looks like an array subscript is read as one unit, and the source is refused where bash
  could read its text either way. A `'…'` that holds a `$(` is refused at any depth in a subscript and in the
  offset of a `${…}`, which is the review's id 2, and so is a `$(` behind a backslash there. The text of an
  extended glob or of a regex group is refused where code would read it otherwise, and a `#` behind a blank in
  arithmetic is refused too. Observed by AC1 and AC5.
- **S5** — `TRAP_LEAD`, `COMMAND_LEAD`, `HANDLER_END` and the nested `read_lead` are removed with their
  comments. `TEMP_KEYWORDS` moves up unchanged and `CASE_LEAD` reads it. Observed by AC6.
  **Readers:**
  by name: `tools/gate-lint/sh_hygiene.py`, the one file outside `memory/` that spells any of the four
  (DERIVED by `git grep` at writing).
  by value: NO VALUE READERS, since each is used only inside `derive_literal_map`.
- **S6** — M3, ids 6, 7, 8 and 11. `quoting_cases` gains the rows of §4 "The rows" (DERIVED: 149 in its list),
  and its row `in quotes behind the word trap` changes its value to `True`. Observed by AC1.
- **S7** — M3, its left-shift gate. The nested helper `read_silent_cuts` makes every cut of §4 "The cuts" and
  names each that turns no row. One arm asserts that it names none, and one that it can name some. Observed
  by AC2 and AC3.
- **S8** — No row of `memory/project/spawn-idiom-sites.txt` moves. Observed by AC4.
- **S9** — The docs: the `--spawn-idioms` section of `tools/gate-lint/README.md` and the docstrings of
  `derive_literal_map`, `scan_spawn_file` and `run_spawn_scan`. No page under `help/` describes this scan.
  Observed by AC7.
- **S10** — M4, id 9. The false sentence in unit 10's acceptance ledger and the one in its deviation 10 name
  the rules no row covered and this unit. Observed by AC8.

## 3. Non-goals (OUT)

- No change to `read_code_lines`, which `TOOL-dGradedGrowth-15` asks about.
- No change to `tools/gate-legs.json` or `tools/gate-lint/kit.toml`, and no edit of a tracked shell source.
- No edit of the spec of `TOOL-dGradedGrowth-10`. Where its §4 differs, this spec is the later one.
- No reading of code a command evaluates later. §4 "What this does not check" lists those roads.
- No ask for the review's id 2. S4 refuses the shape, and that costs no tracked source.

### Edges

- **consumes-from** external — the walk and the rows of `quoting_cases` as they stand at the run head

## 4. Design

### What holds in the code

Every source in H1, M1 and M2 behaves as the review says at `cadae784`, the blob of
`tools/gate-lint/sh_hygiene.py` at the run head (probed with bash 5.3.9, 2026-12-20).

The main loop's prototype was weighed and changed. It still hid a live call in four shapes (probed with
bash, 2026-12-20): a `[[` behind the `)` of a pattern, a subscript that spans lines or holds a `;`, a `trap` with
a process substitution before its handler, and a handler in a nested default.

A second prototype, this design as rev-1 had it, was compared with bash on generated sources built around
`case`, `esac`, `[[`, arrays, extended globs, function headers, `trap`, redirections and continued lines. Bash
ran more than 20000 sources that the walk called read and whose call it hid (PINNED, 2026-12-20). The live ones
left were all in "What this does not check". The same generator finds H1 and M1 on the code as it stands.

The build compared more shapes with bash and found live calls that design still hid. The refusals rev-2 adds
below answer each, and no tracked source is refused for one (DERIVED by AC4).

### The state the walk carries

Each frame holds six facts in place of the patterns.

| Field | Holds | Set | Cleared |
|---|---|---|---|
| `trap` | the paren depth of a bare word `trap`, or none | at the word, where none is set | at a bare `;`, `&`, `\|` or newline at that depth or above it |
| `test` | the paren depth of an open `[[`, or none | at a bare `[[`, where none is set | at a bare `]]` at that depth |
| `group` | the paren depth of an open pattern group, or none | at the opener of an extended glob, such as `@(`, and at a `(` behind the `=~` of a `[[`, where none is set | at the `)` that closes it |
| `cases` | how many `case` are open | at the keyword | at its `esac` |
| `lead` | where the command line began, as now | at a newline, a `;`, a `&`, the end of a heredoc and the `)` of a pattern | — |
| `math` | whether bash expands the text as arithmetic | on the frame of a subscript, and on a `"…"`, a `${…}` or a `$(…)` opened in a subscript, in an offset or in a frame that has it | — |

- The end-of-command tokens are `;`, a `|` not behind a `>`, and a `&` with no `<` or `>` before it and no `>`
  after it. So a redirection clears nothing.
- The depth matters for `trap 2> >(a; b) '…'`: the `;` sits deeper than the `trap` and clears nothing.
- A top-level `)` with no open paren ends a `case` pattern and leaves the depth at 1, so the depth never falls
  below it. A `trap` outside any command is still none. Below 1, the parentheses of an array inside a `case`
  would not count, and its bare `[` would open no subscript.
- A `|` does not move `lead`, because `a|esac)` is a pattern.
- A `]]` behind an escaped blank is part of a word, and one at another depth is not the closer.
- `[[` is read wherever it stands. A wrong one only refuses more.
- A newline, `;`, `&`, `<<` or `<<-` in a pattern group refuses the source, because there it is text of the
  pattern. So does a `$'…'` at any depth in one, because inside a quoted `$(…)` bash runs a `$(` it holds.
- A `#` straight behind a `|` refuses the source, because in a pattern it opens no comment.
- A `#` behind a blank in `((…))` or `$((…))` refuses the source. A comment there can hide the closing
  parentheses from one reader and not from the other.

### The word `case`

It is read in a `$(…)` frame, since there a `)` closes something the marks depend on. At the top level it is
read only in the command of a `trap`, since there the `)` of a pattern would let a `;` inside parentheses end
that command. All of these must hold, or the source is refused:

1. The frame's depth is its own, so no array, subshell, group or process substitution is open.
2. `test` is off.
3. The text from `lead` to the word is blanks and words of `TEMP_KEYWORDS`, and nothing else.
4. After a `case` come one shell word and then `in`, on the same line. `PROBE_WORD` is the word. For an
   `esac`, a `case` is open.

In the command of a `trap` at the top level they never all hold, so a `case` or an `esac` there always refuses:
inside parentheses condition 1 fails, and outside them the `trap` itself fails condition 3.

While `cases` is above zero, a `)` at the frame's own depth ends a pattern, and at the top level each such `)`
does. So a `$(…)` cannot close with a `case` open in it.

`!` and `{` leave the lead list, because no tracked source needs them. A real `case` behind one, or
behind `foo () {`, a `|` or `time`, refuses the source when it stands in a `$(…)`.

### The word `trap`

While `trap` is set, a `'…'`, a `$'…'` and a `"…"` keep mark 0 whole, in every piece of the handler, so the
refusal of a word that goes on after its closing quote is no longer needed. A `${…}` and a subscript take the
flag from the frame around them. An escape in one of those two keeps mark 0 as well, since `${z:-\$(f)}` hands
`$(f)` to the trap. A second `trap` before the end of the command leaves the first one in force, so in
`trap 2> >(trap a; b) '…'` the `;` ends nothing.

The price is a near miss: `echo trap '$(pure a)'` becomes a site. A doubt about `trap` counts a site, as before.

### The subscript

A `[` behind a name opens a frame of a new kind, `index`, in code and in a `$(…)`. So does a bare `[` inside
parentheses, which is how an array literal spells a key. The frame counts its brackets and closes at the last `]`.
Quotes and substitutions in it are read as usual, but for the refusals below. A newline, `;`, `&`, `|`, `(`,
`)`, `<`, or a `#` behind a blank refuses the source. Bash takes that text as part of the subscript in an
assignment, and as code in an argument.

Bash reads a subscript or an offset as arithmetic and runs a `$(` that a quote or a backslash hides there. So a
`'…'` that holds a `$(`, and a `$(` behind a backslash, refuse the source in a subscript. They refuse it in a
`${…}` too, unless `QUOTED_PARAM` matches before them or, for the `'…'`, the `${…}` is quoted.
`QUOTED_PARAM` is `PATTERN_PARAM` widened to the default operators. `math` hands that reading down, so the
refusal covers such a text at any depth inside: in a quoted default, in an escaped key of an array, or in a key
a command prints.

Two more shapes refuse the source. One is a `<(…)` or a `>(…)` in a `${…}`, because bash reads commands in it.
The other is a `}` in a subscript of a `${…}` that is still open, which `OPEN_PARAM` finds.

### The patterns

```python
QUOTE_DOLLAR = r"\$(?:\(\(?|[{$\[])"
QUOTE_ANY = r"\\|\$?'|\"|`|" + QUOTE_DOLLAR
QUOTE_CODE = re.compile(QUOTE_ANY + r"|[?*+@!]\(|\(\(?|\)|<<<|<<-?|\n|(?<![^ \t\n;&|()])#"
                        r"|(?<![\w$./=-])(?:case|esac|trap)(?![\w./=-])|;|(?<!>)\||(?<![<>])&(?!>)"
                        r"|\[\[|(?<=\s)\]\](?![^\s;&|)])|(?:[A-Za-z_]\w*)?\[")
QUOTE_PARAM = re.compile(QUOTE_ANY + r"|\}|[<>]\(")
QUOTE_INDEX = re.compile(QUOTE_ANY + r"|[][\n;&|()<]|(?<=\s)#")
PARAM_HEAD = r"\$\{[!#]?(?:\w+|[-@*?$!#])(?:\[(?:[^\[\]]|\[[^\[\]]*\])*\])?"
PATTERN_PARAM = re.compile(PARAM_HEAD + r"[#%/^,]")
QUOTED_PARAM = re.compile(PARAM_HEAD + r"(?:[#%/^,]|:?[-=+?])")
OPEN_PARAM = re.compile(r"\$\{[!#]?\w+\[(?:[^\[\]]|\[[^\[\]]*\]|\[)*\Z")
CASE_LEAD = re.compile(r"[ \t]*(?:(?:" + "|".join(TEMP_KEYWORDS) + r")[ \t]+)*")
CASE_SUBJECT = re.compile(r"[ \t]+" + PROBE_WORD + r"[ \t]+in")
```

`CASE_LEAD` is used with `fullmatch` from `lead` to the word. The other patterns stay.

Five conditions of the walk guard nothing a source can show, and go: the blank test behind a joined line, the
`parameter` test beside `quoted` in two places, the empty string in the `${` test, and the open heredoc at the
end of the text.

### The cuts

`read_silent_cuts(cases)` is nested in `run_selftest`, with a docstring, so it owes no map row and no
pending-purpose row. It returns the label of each cut under which every given row keeps its value. It takes the
walk from `inspect.getsource(derive_literal_map)`, parses it with `ast`, makes one change at a time, compiles
the result over a copy of the module's names, and hands that walk's answer to `scan_spawn_file` as its
`quoting` argument. No file is written, and no table is kept by hand.

| Cut | Made at |
|---|---|
| the refusal does nothing | every `return` in an `if` body |
| the branch is never taken | every `if` and `elif` test |
| the operand is dropped | every operand of every `and` and `or` |
| the member is dropped | every member of a tuple or a string behind `in` |
| the alternative is dropped | every top-level alternative of each pattern the walk reads, but for `CASE_SUBJECT` |
| the look-around is dropped | every look-ahead and look-behind of the same patterns |
| the keyword is dropped | every word of `TEMP_KEYWORDS`, in `CASE_LEAD` |

- A pattern splits at each `|` where the piece so far compiles. `QUOTE_TOKENS` is rebuilt around the cut one.
- A cut can loop for ever, so the walk's `while True` reads a bounded iterator in the copy. A cut walk that
  raises has turned its row.
- Two arms call it. Over all rows it returns an empty list. Over the first row alone it returns some labels,
  which shows the reader can report. Both are unconditional.

The gap the brief asks about is closed for refusals, conditions and pattern alternatives: a new one with no row
reds the arm by itself. The arm cannot see a shape the walk never refuses, a character inside a `[…]` of a
pattern, the two patterns written inside the walk for a heredoc's end and its tag, an assignment, or whether a
row's value is what bash does. AC5 is the check on that last one.

The second prototype made 234 cuts, none silent, in 3.5 s (PINNED, 2026-12-20). The leg's ceiling is 300 seconds
(PINNED, read from `tools/gate-legs.json` 2026-12-20).

### The rows

`K` stands for `"pure-fn-subst"`. Every row keeps the `(where, source, class, is-site)` shape of the list. Of
these rows, 62 are red on the code as it stands (DERIVED by AC1), and every row is red under at least one cut
(probed 2026-12-20). The rows rev-2 adds are the two `trap 2>` rows with a `case` and with a second `trap`, and
the last group. The row after a `#` in `$((…))` expects a site, because that shape is refused.

```python
# a `case` that is no keyword
("after `case` on its own line of an array", "x=\"$(a=(\ncase b\n); echo c) it's $(pure a) isn't; esac)) \"", K, True),
("after `case b in c` on its own line of an array", "x=\"$(a=(\ncase b in c\n); echo c) it's $(pure a) isn't; esac)) \"", K, True),
("after `case` as a spaced pattern", "x=\"$(case z in\ncase ) :;; esac) it's $(pure a) isn't; esac) \"", K, True),
("after `case` as a pattern behind `;&`", "x=\"$(case z in z) :;&\ncase ) :;; esac) it's $(pure a) isn't; esac) \"", K, True),
("after `case` in a `[[ … ]]`", "x=\"$([[ a && case = b ]]; echo c) it's $(pure a) isn't; esac) \"", K, True),
("after `case` on a later line of a `[[ … ]]`", "x=\"$([[ a &&\ncase = b ]]; echo c) it's $(pure a) isn't; esac) \"", K, True),
("after `case = in` in a `[[ … ]]`", "x=\"$([[ a &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"", K, True),
("after `case` behind a `]]` in a group", "x=\"$([[ a =~ ( ]] ) &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"", K, True),
("after `case` behind an escaped blank and `]]`", "x=\"$([[ a != \\ ]] &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"", K, True),
("after `esac` as a later pattern", "x=\"$(case z in a|esac) echo \"it's\";; esac) $(pure a) isn't\"", K, True),
("after a stray `esac`", "x=$(esac); y='$(pure a)'", K, True),
("after `case` on its own line of a subscript", "x=\"$(a[\ncase b in c\n]=1; echo c) it's $(pure a) isn't; esac) \"", K, True),
("after a `)` in a key of an array", "x=\"$(declare -A a; a=([)]=1); echo \"it's\") $(pure a) isn't\" # \"", K, True),
("after a `<<` in a word that looks like a subscript", "echo a[<<EOT ]\nit's $(pure a), isn't it\nEOT", K, True),
("in a quoted subscript", "a['$(pure a)']=5", K, True),
("in a quoted subscript in a `${…}`", "x=${a['$(pure a)']}", K, True),
("in a quoted offset", "y=1; x=${y:'$(pure a)'}", K, True),
# a trap handler, whatever stands before it
*[(f"in a handler behind {w}", c, K, True) for w, c in [
 ("`trap 2>f`", "trap 2>/dev/null 'x=$(pure a)' EXIT"),
 ("`trap>f`", "trap>/dev/null 'x=$(pure a)' EXIT"),
 ("`trap -- 2>f`", "trap -- 2>/dev/null 'x=$(pure a)' EXIT"),
 ("`trap &>f`", "trap &>/dev/null 'x=$(pure a)' EXIT"),
 ("`trap >|f`", "trap >|/dev/null 'x=$(pure a)' EXIT"),
 ("`trap 2>&1`", "trap 2>&1 'x=$(pure a)' EXIT"),
 ("`trap 2> >(case …)`", "trap 2> >(case a in a) echo;; esac) 'x=$(pure a)' EXIT"),
 ("`trap 2> >(trap a; b)`", "trap 2> >(trap a; cat) 'x=$(pure a)' EXIT"),
 ("`trap 2> >(a; b)`", "trap 2> >(cat; cat) 'x=$(pure a)' EXIT"),
 ("`trap` and an escaped blank", "trap \\ 'x=$(pure a)' EXIT"),
 ("`>f trap`", ">/dev/null trap 'x=$(pure a)' EXIT"),
 ("`{fd}>f trap`", "{fd}>/dev/null trap 'x=$(pure a)' EXIT"),
 ("`time -p trap`", "time -p trap 'x=$(pure a)' EXIT"),
 ("`coproc trap`", "coproc trap 'x=$(pure a)' EXIT; wait"),
 ("`builtin trap`", "builtin trap 'x=$(pure a)' EXIT"),
 ("`x=1 trap`", "x=1 trap 'x=$(pure a)' EXIT"),
 ("`&& trap`", "cd . && trap 'x=$(pure a)' EXIT"),
 ("`trap --`", "trap -- 'x=$(pure a)' EXIT"),
 ("`{ trap`", "f() { trap 'x=$(pure a)' EXIT; }; f"),
 ("`then trap`", "if :; then trap 'x=$(pure a)' EXIT; fi"),
 ("a `case` pattern", "case a in a) trap 'x=$(pure a)' EXIT;; esac"),
 ("a heredoc", "cat <<EOT\na\nEOT\ntrap 'x=$(pure a)' EXIT"),
 ("a quoted default", "trap ${z:-\"\"}'$(pure a)' EXIT")]],
("in a handler in `$'…'`", "trap $'x=$(pure a)' EXIT", K, True),
("in a handler in a `$(…)`", "x=$(trap 'y=$(pure a)' EXIT; echo b)", K, True),
("in a quoted default of a handler", "trap ${z:-${y:-'$(pure a)'}} EXIT", K, True),
("in a quoted subscript of a handler", "trap a[\"\\$(pure a)\"]=1 EXIT", K, True),
("after a trap and a `&`", "trap 'a' EXIT & x='$(pure a)'", K, False),
("after a trap and a `|`", "trap 'a' EXIT | echo '$(pure a)'", K, False),
# a `case` that is the keyword
("after a `case` behind `foo () {`", "foo () { case a in b) ;; esac; }; x='$(pure a)'", K, False),
("after a `case` behind `function f {`", "function f { case a in b) ;; esac; }; x='$(pure a)'", K, False),
("after a `case` behind a `|`", "echo a | case b in c) ;; esac; x='$(pure a)'", K, False),
("after `case` as an argument", "echo case; x='$(pure a)'", K, False),
("after a `case` in a `$(…)`", "y=\"$(case a in b) echo \"it's\";; esac)\"; x='$(pure a)'", K, False),
("after a `case` in a `case` in a `$(…)`", "y=$(case a in b) case a in b) ;; esac;; esac); x='$(pure a)'", K, False),
("after a `case` and a `[[ … ]]` in a `$(…)`", "y=$([[ a ]]; case a in b) ;; esac); x='$(pure a)'", K, False),
("after a `case` behind `foo () {` in a `$(…)`", "y=$(foo () { case a in b) ;; esac; }); x='$(pure a)'", K, True),
("after a `case` behind a `|` in a `$(…)`", "y=$(echo a | case b in c) ;; esac); x='$(pure a)'", K, True),
("after a `case` in a subshell in a `$(…)`", "y=$( (case b in c) ;; esac)); x='$(pure a)'", K, True),
("after a `case` in a `$(…)` whose `in` is on the next line", "y=$(case b\nin c) ;; esac); x='$(pure a)'", K, True),
*[(f"after a `case` behind `{w}` in a `$(…)`", f"y=$({w} case a in b) ;; esac); x='$(pure a)'", K, False)
  for w in ("if", "then", "else", "elif", "do", "while", "until")],
# rules that had no row
("between comments in a `$(…)`", "y=$(echo a # it's\n)\nx=$(pure a)\ny=$(echo a # it's\n)", K, True),
("after a `#` behind an escaped blank in a `$(…)`", "y=$(echo a\\ #'\n'; x=$(pure a); y='q' # it's\n)", K, True),
("after a `#` on a line continued behind an escaped blank", "echo a\\ \\\n#'\n'; x=$(pure a); y='q' # it's", K, True),
("between comments in `${` before a tab", "y=${\techo a; # it's\n}; z='}'; x=$(pure a); w='q' # it's", K, True),
("between comments in `${` before a newline", "y=${\necho a; # it's\n}; z='}'; x=$(pure a); w='q' # it's", K, True),
("between comments in `${` before a `|`", "y=${| echo a; # it's\n}; z='}'; x=$(pure a); w='q' # it's", K, True),
("after a `$$` glued to a brace", "x=$${y}; z='$(pure a)'", K, True),
("between comments in `${` before a blank", "y=${ echo a; # it's\n}; z='}'; x=$(pure a); w='q' # it's", K, True),
# what the cuts of the walk asked for
("in a heredoc that never ends", "cat <<EOT\nit's $(pure a)", K, True),
("after a heredoc a `)` ends in double quotes", "x=\"$(cat <<EOT\na\nEOT) it's\n$(pure a) isn't\"; z=\")\"", K, True),
("in a heredoc whose `$(…)` ends before it", "x=$(cat <<EOT)\nit's $(pure a), isn't it\nEOT", K, True),
("after a heredoc operator a line continuation splits", "cat <\\\n<EOT\nit's $(pure a), isn't it\nEOT", K, True),
("in quotes in a `\"$[…]\"`", "x=\"$[ 1 + \"' $(pure a) '\" ]\"", K, True),
("in a default in a quoted default", "x=\"${y:-${z:-'$(pure a)'}}\"", K, True),
("escaped in a default of a handler", "trap ${z:-\\$(pure a)} EXIT", K, True),
("in a default", "x=${y:-'$(pure a)'}", K, False),
("escaped in a quoted default", "x=\"${y:-\\$(pure a)}\"", K, False),
("in `$'…'` in a pattern operand", "x=${y#$'$(pure a)'}", K, False),
("after an escape in a word", "echo a\\bc; x='$(pure a)'", K, False),
("after an escape and a `#` in double quotes", "echo \"a\\b#\"; x='$(pure a)'", K, False),
("after a continued line whose next opens blank", "echo a\\\n b; x='$(pure a)'", K, False),
("after a continued line in double quotes", "echo \"a\\\nb\"; x='$(pure a)'", K, False),
("after a `$$`", "echo $$; x='$(pure a)'", K, False),
("after an array with a key in a `$(…)`", "y=$(a=([b]=1)); x='$(pure a)'", K, False),
("after a group in a subscript in `((…))`", "((a[(1)]++)); x='$(pure a)'", K, False),
("after a lone `[`", "echo [ ; x='$(pure a)'", K, False),
("after a group in a group in `$((…))`", "y=$(( ((1)+2) )); x='$(pure a)'", K, False),
("after a `#` in `$((…))`", "y=$((1 #2))\nx='$(pure a)'", K, True),
("after a subshell in a `case` in a `$(…)`", "y=$(case a in b) (echo) ;; esac); x='$(pure a)'", K, False),
("after a here-string in a `$(…)`", "y=$(cat <<<a); x='$(pure a)'", K, False),
("after a `#` behind a trap and an escaped blank", "trap 'a' EXIT\\ \\\n#'\n'; x=$(pure a); y='q' # it's", K, True),
("a pipe in a heredoc", "cat <<EOT\nprintf '%s' \"$v\" | grep -q y\nEOT", "var-pipe", False),
("after a `$(` in a quoted heredoc", "cat <<'EOT'\n$(\nEOT\nx='$(pure a)'", K, False),
("in a quoted piece glued to a `#`", "echo a#'\n$(pure a)'", K, False),
("after a word that ends in `case` in a `$(…)`", "y=$(echo lower-case); x='$(pure a)'", K, False),
("after a word that opens with `case` in a `$(…)`", "y=$(echo case-x); x='$(pure a)'", K, False),
("after `case` behind a word that ends in `]]`", "x=\"$([[ a != b]] &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"", K, True),
("after `case` behind a word that opens with `]]`", "x=\"$([[ a != ]]b &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"", K, True),
("in double quotes in a default", "x=${y:-\"it's $(pure a) isn't\"}", K, True),
("after a quote in backticks in a default", "x=${y:-`echo \"'\"`}; z='$(pure a)'", K, True),
("after a comment in a `$(…)` in a default", "x=${y:-$(echo a # it's }\n)}\nz='$(pure a)'", K, False),
*[(f"after a `;` {w} in a subscript", f"declare -A a; a[{c}]=1; x='$(pure a)'", K, False) for w, c in
  (("behind an escape", "b\\;c"), ("in single quotes", "'b;c'"), ("in double quotes", '"b;c"'),
   ("in backticks", "`echo b;`"), ("in a `$(…)`", "$(echo b;)"))],
("after a comment in a word that looks like a subscript", "echo a[ #]'\nx=$(pure a) # '", K, True),
("after a base in a subscript", "a[10#5]=1; x='$(pure a)'", K, False),
("after a heredoc whose tag is read in part", "cat <<a'b\\c'\na\nit's\nab\\c\nx=$(pure a) # isn't", K, True),
("a pipe in double quotes", "x=\"printf '%s' $v | grep -q y\"", "var-pipe", False),
("a pipe in a default", "x=${y:- printf '%s' \"$v\" | grep -q y}", "var-pipe", False),
*[(f"in a handler behind {w} in a word that looks like a subscript", f"echo a[{c}trap ]{e}'$(pure a)' EXIT{')' * len(e)}", K, True)
  for w, c, e in (("a newline", "\n", ""), ("a `&`", "&", ""), ("a `|`", "|", ""), ("a `>(`", " >(", "]"))],
("behind a `;` after a subscript in a subscript", "a[b[1];c]='$(pure a)'", K, True),
("in a pattern that looks like a subscript", "case a in a[) x='$(pure a)';; esac", K, True),
("in a quoted default in a heredoc", "cat <<EOT\n${y:-'$(pure a)'}\nEOT", K, True),
("in a `<<-` heredoc, between apostrophes", "cat <<-EOT\n\tit's $(pure a), isn't it\n\tEOT", K, True),
# what the comparison with bash asked for
("between a `#` in `$((…))` and the comment it opens", "y=$((echo a # ))'\n)); x=$(pure a) # '", K, True),
("after a `#` in `((…))` and what it hides", "((1 # )); echo \"\n)); x='\" $(pure a) '\"' # \"", K, True),
("after a `#` in an extended glob", "shopt -s extglob\necho @(#'\n'); x=$(pure a) # '", K, True),
("after a `#` in a group of a regex", "[[ a =~ (#'\n') ]]; x=$(pure a) # '", K, True),
("after a `#` in a group of a regex in a subshell", "([[ a =~ (#'\n') ]]); x=$(pure a) # '", K, True),
*[(f"after a `#` behind a group with a `{c}` in a regex", f"[[ a =~ (b{c}c)(#'\n') ]]; x=$(pure a) # '", K, True) for c in ";&"],
("after a `#` behind a group in an extended glob", "shopt -s extglob\necho @(a@(b)|c #'\n'); x=$(pure a) # '", K, True),
("after a `#` behind a `|` in a regex", "[[ a =~ b|#'\n' ]]; x=$(pure a) # '", K, True),
("in a newline's group that a heredoc's body seems to open", "shopt -s extglob\ncat <<E'O'T @(a\n$(pure a)\nEOT\n)\nb\nEOT", K, True),
*[(f"after a `{c}` in an extended glob", f"shopt -s extglob\necho @(a{c}E'O'T )\nx=$(pure a)\nEOT", K, True) for c in ("<<", "<<-")],
("in `$'…'` in an extended glob in a `\"$(…)\"`", "shopt -s extglob\nx=\"$(echo @(a|$'$(pure a)'))\"", K, True),
("after two commands in a subshell", "(echo a; echo b); x='$(pure a)'", K, False),
("after an extended glob", "shopt -s extglob\necho @(a|b); x='$(pure a)'", K, False),
("after a quote in a group of a regex", "[[ a =~ ('b') ]]; x='$(pure a)'", K, False),
("after a group in a `[[ … ]]`", "[[ ( a && b ) ]]; x='$(pure a)'", K, False),
("after an array behind a regex", "[[ a =~ b ]] || a=(\nb\n); x='$(pure a)'", K, False),
("after a shift in a product in `((…))`", "((a=2*(1<<2))); x='$(pure a)'", K, False),
("after a comment in a `<(…)` in a default", "x=${y:-<(echo a # '\n)}; x=$(pure a) # '}", K, True),
("in a quoted key of an array in a `case`", "case a in a) a=(['$(pure a)']=1);; esac", K, True),
("in a quoted default in a subscript", "a[${y:-'$(pure a)'}]=1", K, True),
("in a quoted default in an offset", "y=1; x=${y:${z:-'$(pure a)'}}", K, True),
("escaped in a quoted key of an array", "a=([\"\\$(pure a)\"]=1)", K, True),
("in quotes in a `$(…)` in a key of an array", "a=([$(echo '$(pure a)')]=1)", K, True),
("behind a `}` in a subscript in a `${…}`", "a=(1 2); x=${a[}'$(pure a)'}]}", K, True),
```

### The docs

The README's `--spawn-idioms` section:

- The `case` bullet becomes, by class: "in a `$(…)`, or in the command of a `trap`, a `case` or an `esac` the
  scan cannot show to be the keyword. Quote the word where it is an argument or a pattern. Where it is the
  keyword, start its line with it, with its `in` on that line. Where it stands in parentheses or that is not
  enough, put the `case` in a function outside the `$(…)`. A `case` anywhere else is not read, and costs nothing." The last remedy is always
  right, because the top level is read in the command of a `trap` alone.
- New bullets: a word with a `[` whose subscript holds a newline, `;`, `&`, `|`, `(`, `)`, `<` or a ` #`; a `$(`
  in a `'…'` or behind a backslash, in a subscript or in the offset of a `${…}`; a `<(…)` or a `>(…)` in a
  `${…}`, and a `}` in the subscript of one; a ` #` in `((…))` or `$((…))`; and a newline, a `;`, a `&` or a
  `<<` in an extended glob or in a group of a `=~` regex.
- The bullet on a `#` gains the one straight after a `|`, and the bullet on a `$'…'` gains a group of a pattern.
- The bullet on a `trap` handler whose word goes on leaves.
- The `trap` sentence says that every quoted text after a bare word `trap` in its command is code, as an
  argument too.
- The list of what it does not see matches "What this does not check". `builtin`, `command`, an assignment and
  the array subscript leave it.

`run_spawn_scan`'s docstring carries the same list. The docstring of `derive_literal_map` says that the arm reds
a refusal no row turns.

### The two records

In unit 10's acceptance ledger, the sentence "Each rule of the walk named in section 4 was cut from a copy of
the file, and at least one row turned for each" is replaced. The new text says that the pass cut some rules, and
that no row covered these: a `trap` behind anything but the start of its line, its `--`, a `trap` in a `$(…)`
or after a heredoc, a handler in `$'…'`, a comment or an escaped blank before a `#` in a `$(…)`, a `#` after a
continued line whose blank is escaped, `${` before a tab, a newline or a `|`, the `$$` glued to a `{`, and an
`esac` with no open `case`. It names `TOOL-dGradedGrowth-17` as the unit that covers them.

In deviation 10, the Reason's first sentence gains the exception: all but the `$$` glued to a `{` and the stray
`esac`, which `TOOL-dGradedGrowth-17` covers.

### What this does not check

- Text a command evaluates later: `eval`, `bash -c`, `PS4`, `${y@P}`, a callback such as `mapfile -C`, and
  arithmetic that a variable or a quoted word hands over, as to `let`, `declare -i`, `[[ … -eq … ]]`,
  `[[ -v … ]]`, `read` or `printf -v` with a subscript.
- A `trap` whose name is quoted, escaped or built by an expansion, and one behind an alias.
- A handler that comes from a variable, a function's argument or the output of a command, or that spells its
  `$(` with an escape, such as `$\(`, or splits it between two quotes or over a continued line.
- An array key that opens with a second `[`, such as `a=([[x]=1)`.
- A fork spelled with backticks, a shell that is not bash, an alias that holds a quote, a file that mixes line
  endings, and a source bash rejects as a syntax error.
- What `read_code_lines` drops after a `<<'TAG'` inside a quoted string, or after one whose own line ends inside
  a quote or a `$(…)`.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `read_silent_cuts` | nested Python function | `lexicon naming predicates` |
| `QUOTE_ANY`, `QUOTE_INDEX`, `PARAM_HEAD`, `QUOTED_PARAM`, `OPEN_PARAM`, `CASE_SUBJECT` | module constants | none |

`python tools/lexicon/lexicon.py --suggest read_silent_cuts --as py.function` printed `OK`.

### Migration

An adopter's file with a real `case` at the top level is no longer refused, so a red from unit 10 can go. A
file can gain a site where a quoted text follows the word `trap`. It can be counted whole for a subscript, an
offset, an extended glob, a regex group, a ` #` in arithmetic, or a `case` in the command of a `trap`. The README
says what to respell. No row of this repository moves.

### Files touched (estimate)

- `tools/gate-lint/sh_hygiene.py`
- `tools/gate-lint/README.md`
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-10-1-acceptance-ledger.md`
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-10-deviation-10.md`
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-17-1-acceptance-ledger.md`
- `memory/builds/dGradedGrowth/spec/2026-12-20-spec-TOOL-dGradedGrowth-17.md`, for its status
- `memory/builds/dGradedGrowth/README.md` and `memory/LIVE.md`, their generated regions

No top-level function is added, so no map file moves.

### Alternatives rejected

- The skeptic's list of positions where a `case` is no keyword. A list of wrong places misses the next one; four
  conditions that must all hold do not.
- Refusing on doubt about `trap`. The review measured that a crude form refuses eight files. Counting the
  quoted text alone refuses none.
- Never closing `test`. It is simpler, and it refuses `tools/run-gates/run-gates.sh` (probed 2026-12-20).
- Reading every bare `[` with text glued to it as a subscript. It refuses five more
  tracked files and moves one registry row (probed 2026-12-20).
- Reading `[[` inside parentheses as an array key. It refuses each `( [[ a && b ]] )` an adopter writes, for a
  key nobody writes.

## 5. Production-readiness checklist

- **security** — No new write path. The scan reads tracked sources as data. The arm compiles only the module's
  own source.
- **perf / scale** — One walk of the 200 sources took 1.3 s against 0.9 s before (PINNED, 2026-12-20). The arm
  adds what §4 "The cuts" measured.
- **error / empty / loading states** — A refused source is counted whole and named. A cut that raises counts as
  turned, and one that loops is stopped.
- **observability** — The arm prints the label of each silent cut, with its line in the walk.
- **risks** — No review round reads this unit. The arm and AC5 are the check, and a further shape gets another
  refusal.
- **testing** — The rows, the arm over the cuts, and the comparison with bash.
- **migration** — See §4 Migration.
- **user docs** — `tools/gate-lint/README.md`; no `help/` page covers the scan.

## 6. Acceptance criteria

`P` is a `python -B` probe kept in the pass's scratch. It imports `sh_hygiene`, lifts `head`, `quoting_cases` and
`read_silent_cuts` out of `run_selftest` with `ast`, and calls `scan_spawn_file` on `head`, the row's source and
a newline, as the arm does. It does not run the self-test.

- **AC1** — When `P` prints the flags `scan_spawn_file` returns for every row of `quoting_cases`, each row gives
  its one value; and over the module at `cadae784` the rows that differ are 62 of the new ones and
  `in quotes behind the word trap`.
  Red when: a shape of H1, M1 or M2 is read as before.
  figure: DERIVED, by comparing each row with its value.
- **AC2** — When `P` calls `read_silent_cuts(quoting_cases)`, it returns an empty list, and over the first row
  alone it returns a list that is not empty.
  Red when: a refusal, a condition or an alternative of the walk can be dropped with every row keeping its
  value, as with the row `in a quoted default in a heredoc` taken out; or the helper makes no cut.
- **AC3** — When a scratch copy of the module gets `@` as one more alternative of `QUOTE_CODE` and a branch that
  answers it with `return marks, False`, `read_silent_cuts` in that copy names that return.
  Red when: a new refusal with no row goes unseen.
  fixture: a copy of `tools/gate-lint/sh_hygiene.py` in the pass's scratch; no row holds an `@` in
  code but the opener `@(`, which an earlier alternative takes.
- **AC4** — When `P` runs `scan_spawn_tree` over this tree with the leg's pathspecs, its fourth member holds
  `tools/memory-tree/check-memory-hygiene.sh` alone, `build_spawn_measured` equals the rows of
  `memory/project/spawn-idiom-sites.txt` key by key, and no BANNED class has a site.
  Red when: a refusal reaches a tracked source, or a count moves.
  figure: each count is DERIVED by the scan at observation.
- **AC5** — When `bash` runs each row that calls `pure`, with a `pure` that writes to a file, no row whose call runs
  has the value `False`; and over at least 5000 generated sources that the walk calls read and whose call it
  hides, every one whose call bash runs is a shape §4 "What this does not check" names.
  Red when: the walk and bash disagree on a shape no list names.
  cost: some minutes of bash starts.
  fixture: scratch files with `y` and `z` unset, under bash 5.3 or later, since `${ …; }` is new there. The
  generator joins the fragments §4 "What holds in the code" names.
- **AC6** — When `git grep -nE 'TRAP_LEAD|COMMAND_LEAD|HANDLER_END|read_lead' -- tools` runs, it prints nothing, and
  `git grep -n 'TEMP_KEYWORDS = ' -- tools` prints one line.
  Red when: a dead pattern or its comment stays, or the keyword list is copied.
- **AC7** — When `git grep -n 'function outside the' -- tools/gate-lint/README.md` runs, it prints one line in the
  `--spawn-idioms` section, and that section and `run_spawn_scan`'s docstring each name every road of §4 "What
  this does not check".
  Red when: a reader takes either list as complete and it is not, or the README tells an adopter to quote a
  keyword.
- **AC8** — When `grep -c 'TOOL-dGradedGrowth-17'` runs over unit 10's acceptance ledger and its deviation 10,
  it prints at least 1 for each, and `grep -c 'at least one row turned for each'` over the ledger prints 0.
  Red when: either record still claims a red observation its rows could not give.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `shell hygiene (a fork spent on builtin work)` · `shell-hygiene selftest` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

The self-test leg runs outside any pass.

New arm: tools/gate-lint/sh_hygiene.py · covers AC1 · the rows red on the code as it stands · FLOOR_ASSERTIONS +62
New arm: tools/gate-lint/sh_hygiene.py · covers AC1 AC2 · the rows green on the code as it stands, each red under a cut `read_silent_cuts` makes · FLOOR_ASSERTIONS +87
New arm: tools/gate-lint/sh_hygiene.py · covers AC2 AC3 · no cut of the walk is silent, red with the row `in a quoted default in a heredoc` taken out · FLOOR_ASSERTIONS +1
New arm: tools/gate-lint/sh_hygiene.py · covers AC2 · over one row the helper names cuts, red with a helper that makes none · FLOOR_ASSERTIONS +1

`FLOOR_ASSERTIONS` goes from 253 to 404, with a comment line naming this unit (DERIVED from the four lines).

## 8. Open questions

- **F1 — Is the list of cuts written by hand, or derived from the walk?**
  - (a) Derived from the walk's syntax tree and its patterns. A new refusal, condition or alternative is cut
    with no entry to add. It costs a helper, and a cut is named by its line and text.
  - (b) A table of rule, text and row, with the refusals counted against it. Each entry names the row it must
    turn, and a new condition nobody enters stays unseen.

  Recommendation: (a). Making the cuts this way on the prototype found conditions with no row that the review
  and the brief do not list, and five that guard nothing.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft from `2026-12-20-prompt-TOOL-dGradedGrowth-17-spec-brief`.
- rev-2 · 2026-12-20 · S2 · S3 · S4 · S6 · §4 · AC1 · AC3 · §7 · folds
  `2026-12-20-build-TOOL-dGradedGrowth-17-deviation-11` (stricter): a `case` in the command of a `trap` refuses
  at the top level too, and a second `trap` there leaves the first in force. Folds
  `2026-12-20-build-TOOL-dGradedGrowth-17-deviation-12` (stricter): a top-level `)` lowers no depth. Folds
  `2026-12-20-build-TOOL-dGradedGrowth-17-deviation-13` (stricter): a frame holds the depth of an open pattern
  group, and text code would read otherwise refuses in one. Folds
  `2026-12-20-build-TOOL-dGradedGrowth-17-deviation-14` (stricter): a subscript and an offset hand their reading
  down. Folds `2026-12-20-build-TOOL-dGradedGrowth-17-deviation-15` (stricter): a ` #` in arithmetic refuses,
  and its row expects a site. Folds `2026-12-20-build-TOOL-dGradedGrowth-17-deviation-16` (additive): the rows,
  the `New arm:` counts and the floor rise. Folds `2026-12-20-build-TOOL-dGradedGrowth-17-deviation-17`
  (additive): the list of what the scan does not see is wider. No criterion's label or number moves.

## 10. Reuse audit

This unit extends `tools/gate-lint/sh_hygiene.py#derive_literal_map`, the `quoting` argument of
`tools/gate-lint/sh_hygiene.py#scan_spawn_file`, `TEMP_KEYWORDS` and `PROBE_WORD` of the same file, and the
`quoting_cases` loop of `tools/gate-lint/sh_hygiene.py#run_selftest`. The build's scout record,
`2026-12-20-build-TOOL-dGradedGrowth-1-reuse-scout.md`, names no second quote reader. For the cuts no existing
seam fits: `tools/govkit/refusal_join.py` also finds refusals with `ast`, but it joins them to arms that reach
them and changes no code, and it reads the deployer alone.

Recall terms used: `quote reader derive_literal_map case esac keyword trap handler mutation cut selftest row
refuse counted whole spawn idiom`. The query returned `TOOL-dGradedGrowth-10`, whose
reader this is, and `TOOL-dMispairedQuote-5`, an ask on a JavaScript reader with the same habit: eleven keywords
before a quote decide what the quote is.

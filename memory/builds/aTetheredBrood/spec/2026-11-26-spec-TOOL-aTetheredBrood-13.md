# TOOL-aTetheredBrood-13 — a here-string or a shift opens no heredoc span, the opener is carried, every disjunct and guard has a row that fails, and the restatements of the off heartbeat agree

**Status:** CLOSED · rev-1 · 2026-11-26 · node a · Tier-2 · base 3d6c1702 · streams tooling · order 10

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-26-build-TOOL-aTetheredBrood-13-1-acceptance-ledger.md](../build/2026-11-26-build-TOOL-aTetheredBrood-13-1-acceptance-ledger.md) | journal | — |
| [2026-11-26-build-TOOL-aTetheredBrood-13-red-fix-8.md](../build/2026-11-26-build-TOOL-aTetheredBrood-13-red-fix-8.md) | red-fix | — |
| [2026-11-26-build-TOOL-aTetheredBrood-13-widen-10.md](../build/2026-11-26-build-TOOL-aTetheredBrood-13-widen-10.md) | widen | — |
| [2026-11-26-build-TOOL-aTetheredBrood-13-widen-9.md](../build/2026-11-26-build-TOOL-aTetheredBrood-13-widen-9.md) | widen | — |
| [2026-12-01-build-TOOL-aTetheredBrood-13-widen-18.md](../build/2026-12-01-build-TOOL-aTetheredBrood-13-widen-18.md) | widen | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-11-brief.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-11-brief.md) | research | TOOL-aTetheredBrood-11 TOOL-aTetheredBrood-12 |
| [2026-11-26-prompt-TOOL-aTetheredBrood-13-1-spec-writer.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-13-1-spec-writer.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-13-2-builder.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-13-2-builder.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-13-3-redfix-brief.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-13-3-redfix-brief.md) | research | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-13-4-builder.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-13-4-builder.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Closes M1 to M4, L1 and L2 of the closing review's round 2
(`reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md`, ids 1, 4, 7, 8, 9 and
11). Each finding has a criterion whose red case is the defect the review describes. M1 takes the
skeptic's corrected fix, and each item takes the left-shift gate a table row can carry.

## 2. Scope (IN)

- **S1** — M1: the opener of `scratch-guard.js#scanHeredocBodies` is anchored as `(?<!<)<<(?!<)`,
  so a here-string `<<<` opens no span. `buildCommandView` reads the same spans, so the lines after
  a here-string are read as commands again. Observed by AC1 and AC3.
- **S2** — M2: `scanHeredocBodies` answers each span's `opener`, the index of its `<<` that it
  already holds. `leak-rows.js#scanExpansions` tests that index and no longer searches for it.
  Observed by AC2 and AC4.
- **S3** — M1: the walk of `scanExpansions` records no opener for a `<<` inside an arithmetic
  `((...))` or `$((...))`, whether met unquoted or inside a double-quoted substitution. Observed by
  AC3 and AC7.
- **S4** — The M1 rows and the M2 cross of §4 join the leak table of `scratch-guard.test.sh`.
  Observed by AC3 and AC4.
- **S5** — M3 and M4: the `unread` disjunct and the opener filter each gain their rows and a
  `steps` twin. Observed by AC5 and AC6.
- **S6** — The class of M3 and M4: every other branch of the walk in §4's population gains a
  twin, plus a row where none decides it today. Observed by AC7.
- **S7** — Three conditions of the walk that no input can decide are deleted, each for the reason
  §4 gives. Observed by AC9.
- **S8** — L1: the row `read -t 5 <<< "$(tail -f /dev/null)"`, and one verdict line per command of
  the cross. Each compares `buildCommandView` with the base's. Observed by AC8.
- **S9** — The `check_leak_lines` want for `table.out` rises by the verdict lines S4 to S8 add.
  Observed by AC10.
- **S10** — The `leak-rows.js` header names what a shift still hides. Observed by AC11.
- **S11** — L2: the hook's state-table row for `off`, and step 2 of the kit README's "Taking it
  out", describe the aged off heartbeat. Observed by AC12 and AC13.

## 3. Non-goals (OUT)

- H1 and H2, and what TOOL-aTetheredBrood-11 and TOOL-aTetheredBrood-12 write. That includes the
  re-entry guard unit 11 adds to the span lookup, and its cost rows. A removal twin of that guard
  would run the whole table against a walk that doubles its cost per heredoc, so its check stays
  unit 11's.
- The four skip twins of unit 12: the comment branch made never taken, and the three escape skips.
- The `openers.add` skip of `<<<` that the skeptic's fix also names. §4 "Alternatives rejected"
  says why.
- `scanHeredocBodies` skipping an arithmetic `<<` itself. The view still hides the lines after a
  shift, as it did at 0a8c6151. The `leak-rows.js` header says so (S10).
- A hook self-test that parses the header's state table. L2 names it as optional.
- A gate that derives the walk's branches and refuses a branch with no twin. A gate is a separate
  unit (M2).
- `help/process-cleanup.md`. It already says single-quoted text is not refused, and it already
  describes the aged off heartbeat in "Switching it off".
- Any edit of `tools/hooks/scratch-guard.js` beyond the regex, the `opener` field and the doc
  comment naming it. Another branch rewrites that file.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-12` — its four twins of the walk's skip branches complete
  §4's population. Without them the comment branch and the three escape skips have no twin, and
  the population this unit closes stays open. If unit 12 landed under its F1 (a), this unit writes
  the three escape twins with unit 12's three measured rows.

## 4. Design

### Where the code was read

At `8efcea31`. The blobs: `leak-rows.js` `6b69a7d2`, `scratch-guard.js` `d6fb43ad`,
`scratch-guard.test.sh` `d153adda`, `procmon-hook.js` `f4b48ba7`, the kit README `47c8658c` and
`tether.py` `c3522a21`. These are the blobs the review cites. Every probe ran on node a on
2026-11-26 from a scratch copy of the table's driver, over the landed files and over a prototype of
§4's change. None started a process but its own `node`.

Units 11 and 12 edit `leak-rows.js` and the table before this unit (order 8 and 9). Every twin's
`from` text below is the prototype's. The builder names the same branch as the walk then stands.
A `from` text that stands other than once prints FAIL naming the count
(`tools/hooks/scratch-guard.test.sh@d153adda:2072`), so a drifted twin reds rather than passing.

### S1, the here-string

The opener regex is `/<<-?\s*(['"]?)([A-Za-z_][A-Za-z0-9_]*)\1/g`
(`tools/hooks/scratch-guard.js@d6fb43ad:319`). In `grep a <<< hello` it matches the last two `<`,
and the span runs to the end of the command. At 8efcea31,
`scanHeredocBodies('grep a <<< hello\ntail -f log')` answers `[{"from":17,"to":28,"quoted":false}]`.
`buildCommandView` blanks that span (`tools/hooks/scratch-guard.js@d6fb43ad:347`). So the segments
never read `tail -f log`, and the walk reads the span as an unquoted heredoc body, single quotes
included. The regex becomes `/(?<!<)<<(?!<)-?\s*(['"]?)([A-Za-z_][A-Za-z0-9_]*)\1/g`. The same
call then answers `[]`.

`buildCommandView` feeds every arm of the hook that reads the view, so after a here-string those
arms judge the lines they used to skip. That refuses more, never fewer.

### S2, the carried opener

The walk takes each span's opener as `text.lastIndexOf('<<', s.from - 1)`
(`tools/hooks/leak-rows.js@6b69a7d2:169`). It reads the span only once its walk has recorded that
index unquoted (`tools/hooks/leak-rows.js@6b69a7d2:198`). A quoted or commented `<<` later on the
opener line is the last one, and is never recorded. The span is then skipped, and a quoted
heredoc's body is walked as code. `scanHeredocBodies` already holds the real index as `hm.index`
(`tools/hooks/scratch-guard.js@d6fb43ad:327`). It answers it:

```js
out.push({ from: bodyStart + 1, to: bodyEnd, quoted: hm[1] !== '', opener: hm.index })
```

The two lines at `tools/hooks/leak-rows.js@6b69a7d2:168` become
`const spans = sg.scanHeredocBodies(text)`. `buildCommandView` destructures only `from` and `to`,
so its output does not change. The doc comment of `scanHeredocBodies` names the field and says a
here-string opens no span.

### S3, the arithmetic shift

In `echo $((n<<shift))` the regex still matches `<<shift`, and the walk records that `<<` as an
opener (`tools/hooks/leak-rows.js@6b69a7d2:207`). The last branch of `scanCode` gains a depth mark:

```js
let arith = null // the depth a `((` opened at, while it is open: a `<<` inside it is a shift
...
      else {
        if (ch === '(' && text[i - 1] === '(' && arith === null) arith = depth
        if (ch === '<' && text[i + 1] === '<' && arith === null) openers.add(i)
        depth += ch === '(' ? 1 : ch === ')' ? -1 : 0
        if (depth === arith) arith = null
        i++
      }
```

A `(` right after a `(` opens an arithmetic, unquoted `((` and `$((` alike. A `"$((` reaches
`scanCode` as a level opened at its second `(`. That `(` follows the `(` of `$(`, so the same test
holds. The comment at `tools/hooks/leak-rows.js@6b69a7d2:167` adds that a `<<` in an arithmetic
opens nothing.

### The rows

Every row is a line of the `LEAKJS` driver, which is a quoted heredoc, so the shell expands none of
it. As JavaScript source, after the generated rows and before `const both`:

```js
// TOOL-aTetheredBrood-13 M2: every heredoc form with a second << later on its opener line
for (const [form, row] of [['<<EOF', 'R2'], ['<<-EOF', 'R2'], ["<<'EOF'", null], ['<<"EOF"', null]]) {
  for (const after of [" | sed 's/<</x/' > a.md", ' # <<x']) {
    const c = `cat ${form}${after}\nuse \`tail -f log\` to watch\n${form === '<<-EOF' ? '\t' : ''}EOF`
    if (row) hits.push([c, row]); else misses.push(c)
  }
}
hits.push(
  ["bash -c 'x=\"$(tail -f y)\"'", 'R2'],            // M3, the unread disjunct
  ["bash -c 'x=`tail -f y`'", 'R2'],                  // M3, the unread disjunct
  ["# <<'E'\nx=\"$(tail -f y)\"\nE", 'R2'],           // M4, the opener filter
  ['grep a <<< hello\ntail -f log', 'R2'],            // M1, the anchor
  ['echo $((1+2))\ncat <<EOF\n$(tail -f x)\nEOF', 'R2'], // the end of an arithmetic
  ['read -t 5 <<< "$(tail -f /dev/null)"', 'R2'],     // L1, unit 10's AC6
  ['echo a#"$(tail -f x)"', 'R2'],                    // a # inside a word opens no comment
)
misses.push(
  "echo '<<E'\necho '$(tail -f x)'\nE",                              // M4, the opener filter
  "grep a <<< hello\ngit commit -m 'docs: never $(tail -f x) here'", // M1, the anchor
  "grep a <<< hello\necho 'see `tail -f y`'",                        // M1, the anchor
  "echo $((n<<shift))\necho 'x $(tail -f z)'",                       // M1, an arithmetic
  "((n<<shift))\necho 'x $(tail -f z)'",                             // M1, an arithmetic
  "echo \"$((n<<shift))\"\necho 'x $(tail -f z)'",                   // M1, an arithmetic in quotes
  "x=\"$(echo a)\"'`tail -f y`'",                                    // the close of a level
  "x=\"a\" '`tail -f y`'",                                            // the close of a quoted run
  '# "$(tail -f x)"',                                                // a comment at offset 0
)
```

Each wants what bash does. A body of a heredoc whose delimiter is unquoted runs its backticks, so
the two unquoted forms want R2, and the two quoted forms want null. That makes eight generated
rows, DERIVED by the cross. At 8efcea31 ten rows answer wrong: the five M1 misses answer R2, the
M1 hit answers null, and the four quoted M2 forms answer R2. The other fourteen answer right
today, and their red case is a twin.

### The population of the walk

A member is one branch of `scanCode`, `scanQuoted` or `scanBacktick`, whose whole condition a twin
makes false. Each disjunct of the R2 test of `scanLevel`
(`tools/hooks/leak-rows.js@6b69a7d2:231`) is a member too, and so is each disjunct of the comment
branch's boundary condition. The opener filter is a guard M4 names, and is the one conjunct taken
alone. That makes 23 members, DERIVED by reading those functions in the prototype. Four are unit
12's.

| member | at `6b69a7d2` | twin | today |
|---|---|---|---|
| R2 test, `depth === 0` | `:231` | `the R2 test at depth 0` | a row decides it |
| R2 test, `unread` | `:231` | `the R2 test of an unread body` | M3's two rows |
| R2 test, `bodies.length` | `:231` | `the R2 test of a segment holding a body` | a row decides it |
| the span lookup | `:198` | `the heredoc span of the walk` | a row decides it |
| the opener filter | `:198` | `the opener filter` | M4's two rows |
| a quoted heredoc span | `:199` | `the quoted heredoc skip` | a row decides it |
| a backslash | `:200` | unit 12 | unit 12 |
| a single quote | `:201` | `the single-quote skip of the walk` | a row decides it |
| a double quote | `:202` | `the double-quoted run of the walk` | a row decides it |
| a backtick | `:203` | `the backtick pair of the walk` | a row decides it |
| a comment | `:204` | unit 12 | unit 12 |
| a comment, `i === 0` | `:204` | `the comment at offset 0` | the offset-0 row |
| a comment, the boundary | `:204` | `the comment boundary` | the `a#` row |
| the close of a level | `:205` | `the close of a level` | its row |
| the opener record | `:207` | `the opener record` | a row decides it |
| the depth count | `:208` | `the depth count` | a row decides it |
| an arithmetic opens | new | `the arithmetic of the walk` | the three arithmetic misses |
| an arithmetic ends | new | `the end of an arithmetic` | its row |
| a backslash in a quoted run | `:181` | unit 12 | unit 12 |
| the close of a quoted run | `:182` | `the close of a double-quoted run` | its row |
| a `$(` in a quoted run | `:183` | `the substitution in a quoted run` | a row decides it |
| a backtick in a quoted run | `:187` | `the backtick pair in a quoted run` | a row decides it |
| a backslash in a backtick pair | `:174` | unit 12 | unit 12 |

The 19 twins, as `steps` entries before `the timeout test`, against the prototype's text:

```js
  'the R2 test at depth 0': ['(depth === 0 || unread || bodies.length)', '(unread || bodies.length)'],
  'the R2 test of an unread body': ['(depth === 0 || unread || bodies.length)', '(depth === 0 || bodies.length)'],
  'the R2 test of a segment holding a body': ['(depth === 0 || unread || bodies.length)', '(depth === 0 || unread)'],
  'the heredoc span of the walk': ['if (span) i = span.quoted', 'if (false) i = span.quoted'],
  'the opener filter': [' && openers.has(s.opener))', ')'],
  'the quoted heredoc skip': ['i = span.quoted ? span.to : scanQuoted', 'i = false ? span.to : scanQuoted'],
  'the single-quote skip of the walk': ["else if (ch === \"'\") i =", 'else if (false) i ='],
  'the double-quoted run of the walk': ["else if (ch === '\"') i = scanQuoted", 'else if (false) i = scanQuoted'],
  'the backtick pair of the walk': ["else if (ch === '`') i = scanBacktick(i, found)\n      else if (ch === '#'", "else if (false) i = scanBacktick(i, found)\n      else if (ch === '#'"],
  'the comment at offset 0': ['(i === 0 || /[', '(/['],
  'the comment boundary': ['/[\\s;&|()<>]/.test(text[i - 1])', 'true'],
  'the close of a level': ["else if (ch === ')' && closes && depth === 0) return i", 'else if (false) return i'],
  'the depth count': ["depth += ch === '(' ? 1 : ch === ')' ? -1 : 0", 'depth += 0'],
  'the opener record': ["if (ch === '<' && text[i + 1] === '<' && arith === null) openers.add(i)", ''],
  'the arithmetic of the walk': ["if (ch === '(' && text[i - 1] === '(' && arith === null) arith = depth", ''],
  'the end of an arithmetic': ['if (depth === arith) arith = null', ''],
  'the close of a double-quoted run': ['else if (text[i] === quote) return i + 1', 'else if (false) return i + 1'],
  'the substitution in a quoted run': ["else if (text[i] === '$' && text[i + 1] === '(') {", 'else if (false) {'],
  'the backtick pair in a quoted run': ["} else if (text[i] === '`') i = scanBacktick(i, found)", '} else if (false) i = scanBacktick(i, found)'],
```

Over the prototype with §4's rows, every row answers right and each of the 19 twins answers wrong.
Without §4's rows, eight twins answer right: the eight whose `today` cell names rows of their own.
The other eleven are red over the table as it stands.

### S7, the conditions no input decides

Three conditions of the walk can never change an answer, so no row can make their twin red. Each
is deleted in place of a twin.

| condition | at `6b69a7d2` | why no input decides it |
|---|---|---|
| `.filter((s) => s.to > s.from)` | `:168` | a span with `to <= from` holds no `i` with `from <= i < to`, so the lookup never selects it |
| `quote &&` | `:182` | `text[i]` for `i < end` is one character and never equals `''` |
| `&& depth > 0` | `:208` | with `closes`, a `)` at depth 0 returns at `:205` first; without it, depth is read only by `depth === arith`, against a depth it recorded itself |

The builder re-checks each reason against the walk as unit 11 leaves it. A reason that no longer
holds makes that condition a member, with a twin and a row, in place of a deletion.

### S8, the view of the cross

The view lines read the base's `scratch-guard.js` from git and require it from the driver's
`breaks` folder. They then compare its `buildCommandView` with the hook's for each command of the
cross:

```js
const baseSg = path.join(breaks, 'sg-base.js')
fs.writeFileSync(baseSg, require('child_process').execFileSync('git', ['-C', hooks, 'show', '0a8c6151:tools/hooks/scratch-guard.js']))
const old = require(baseSg)
// for each idiom and each of runs and idles, c = f(idiom):
renderVerdict(sg.buildCommandView(c) === old.buildCommandView(c), `L1 the view of ${JSON.stringify(c)} is the base's`, 'it differs')
```

A history without that commit throws, and the count check then prints FAIL. The suite never skips.
The cross is unit 10's runs and idles, with unit 12's idles. That makes twenty commands, DERIVED by
the cross. In the prototype all twenty views equal the base's. A copy of the base's view with
heredoc openers broken differs on four of them. No command of the cross holds `<<<`, so S1 moves
none of them.

### S10 and S11, the restatements

The header list of what the walk does not see
(`tools/hooks/leak-rows.js@6b69a7d2:26`) gains one clause: the lines after a `<<` inside an
arithmetic, which the view still reads as a heredoc.

The hook's header row reads `off         its mode is off: one line.`
(`tools/process-monitor/procmon-hook.js@f4b48ba7:21`). The code reads an off heartbeat as off only
while it is at most three ticks old (`tools/process-monitor/procmon-hook.js@f4b48ba7:193`). The row
becomes the skeptic's:

```
 *   off         its mode is off and it is at most three ticks old: one line; an older one is stale.
```

Step 2 of "Taking it out" (`tools/process-monitor/README.md@47c8658c:64`) gains a sentence. While a
session still runs, its hook starts a watcher again once the last off heartbeat is three ticks old,
and that watcher exits at once. This repeats until step 3 unwires the fragments. The watcher's
off branch sets its status at `tools/process-monitor/tether.py@c3522a21:609`. It then writes an
exiting beat and returns (`tools/process-monitor/tether.py@c3522a21:637`). Nothing refreshes that
beat.

### What the arm does not check

- The other conjuncts of a branch condition, such as `closes` and `depth === 0` of the close, the
  character-pair tests and the span's bounds. A branch twin breaks each one only as part of its
  whole condition.
- That a member's row is the only row deciding it. A twin reds when any row moves.
- That a branch added later has a twin. The population is read by hand, not derived by a gate.
- Unit 11's re-entry guard, which unit 11's cost rows check.

### Inventory

No function is minted. The answer of `scanHeredocBodies` gains the field `opener`, and `scanCode`
gains the local `arith`. Neither is a function or symbol name, so no `lexicon naming predicates`
cell grades them and `memory/map/generated/symbols.json` does not move.

### Files touched (estimate)

- `tools/hooks/leak-rows.js`
- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/process-monitor/procmon-hook.js`
- `tools/process-monitor/README.md`

### Alternatives rejected

- **`openers.add` skipping `<<<`, as the skeptic's fix also says**: with the anchor, no span's
  `opener` can sit inside a `<<<`. So an index the walk records there is never looked up, and its
  twin could not red.
- **Skipping an arithmetic to its closing `))`, as the skeptic words it**: the walk would stop
  reading the backticks and double quotes inside it, which bash runs. It also needs a second paren
  matcher. The depth mark drops only the opener.
- **An inlined copy of the base's `buildCommandView`**: it is a second copy of 43 lines (PINNED, at 0a8c6151), against
  the base's own bytes. The suite runs only in gov, since `tools/hooks/kit.toml` ships it nowhere,
  and both CI jobs fetch the whole history (`.github/workflows/remote-ci.yml`, `fetch-depth: 0`).
- **An opener found by a search bounded to the opener line**: it is still a search, which is M2's
  class.

## 5. Production-readiness checklist

- security — no new write path, surface or grant. S1 lets every arm reading the view see the lines
  after a here-string, which refuses more and never fewer. S2 and S3 remove false refusals of text
  bash never runs.
- perf / scale — the walk stays linear. The prototype took 17 ms for one pass of the grown table,
  PINNED on node a on 2026-11-26. Nineteen twins and twenty view lines add under a second against
  the leg's ceiling of 490 s (PINNED, chosen in `tools/gate-legs.json`).
- error / empty / loading states — an unclosed `((` keeps `arith` set to the end of its level, so no
  heredoc after it is walked. bash refuses such a command as a syntax error. A history without
  `0a8c6151` makes the view lines throw, which reads as FAIL.
- observability — the refusal text does not change.
- risks — S1 reaches every arm of `scratch-guard.js` that reads `buildCommandView`, as §4 says.
- testing — AC1 to AC13, each with its break. The arm is declared in §7, observed red then green.
- migration — none. The answer of `scanHeredocBodies` gains a field. Its two readers are
  `buildCommandView`, which ignores it, and `scanExpansions`.
- user docs — `help/process-cleanup.md` already states what S1 to S3 make true. The README edit is
  S11.

## 6. Acceptance criteria

The table criteria read the driver's output. The driver is extracted and run alone, with both
paths absolute so that its `require` calls resolve:

```bash
T=$(mktemp -d); mkdir "$T/breaks"
awk '/<<.LEAKJS.$/{f=1;next} /^LEAKJS$/{f=0} f' tools/hooks/scratch-guard.test.sh > "$T/table.js"
node "$T/table.js" "$PWD/tools/hooks" "$T/breaks" > "$T/table.out"
```

The seen-red of a row runs the same driver with its first argument naming a folder that holds the
`leak-rows.js` and `scratch-guard.js` of `8efcea31`.

- **AC1** — When `node -e "console.log(JSON.stringify(require('./tools/hooks/scratch-guard.js').scanHeredocBodies('grep a <<< hello\ntail -f log')))"`
  runs, it prints `[]`.
  Red when: the regex is the base's, and it prints `[{"from":17,"to":28,"quoted":false}]`.
- **AC2** — When `node -e "console.log(JSON.stringify(require('./tools/hooks/scratch-guard.js').scanHeredocBodies(\"cat <<'EOF' | sed 's/<</x/' > a.md\nuse x\nEOF\")))"`
  runs, it prints `[{"from":35,"to":40,"quoted":true,"opener":4}]`.
  `grep -c "lastIndexOf('<<'" tools/hooks/leak-rows.js` prints 0.
  Red when: the answer carries no `opener`, and the walk takes the `<<` inside the sed quotes.
- **AC3** — When the driver runs, the five M1 misses and the hit `grep a <<< hello\ntail -f log`
  each print an `ok` line in `$T/table.out`.
  Red when: run over the files of `8efcea31`, the five misses answer R2 and the hit answers null.
- **AC4** — When the driver runs, the eight rows of the M2 cross each print `ok`: R2 for `<<EOF`
  and `<<-EOF`, null for `<<'EOF'` and `<<"EOF"`.
  Red when: run over the files of `8efcea31`, the four quoted forms answer R2.
  figure: eight, DERIVED by the cross.
- **AC5** — When the driver runs, the rows `bash -c 'x="$(tail -f y)"'` and its backtick twin print
  `ok` with R2. The line for `the R2 test of an unread body` prints `ok`.
  Red when: the two rows are absent, and that twin prints FAIL with `every row still answers right`.
- **AC6** — When the driver runs, the miss `echo '<<E'` and the hit `# <<'E'` print `ok`. The line
  for `the opener filter` prints `ok`.
  Red when: the two rows are absent, and that twin prints FAIL with `every row still answers right`.
- **AC7** — When the driver runs, `grep 'red twin' "$T/table.out" | grep -vc '^ok'` prints 0, and
  each of §4's 19 twin names stands on one line of `$T/table.out`.
  Red when: the rows a `today` cell of the population table names for its member are absent, and
  that member's twin prints FAIL with `every row still answers right`.
- **AC8** — When the driver runs, `read -t 5 <<< "$(tail -f /dev/null)"` prints `ok` with R2, and
  `grep -c 'is the base' "$T/table.out"` prints one `ok` line per command of the cross.
  Red when: the driver's first argument names a copy whose `buildCommandView` skips heredoc bodies,
  and four view lines print FAIL.
  figure: twenty view lines, DERIVED by the cross as unit 12 leaves it.
- **AC9** — When `grep -cE 's\.to > s\.from|quote && text|depth > 0 \?' tools/hooks/leak-rows.js`
  runs, it prints 0, and every row of the driver still prints `ok`.
  Red when: any of the three conditions stands.
- **AC10** — When `grep -cE '^(ok   |FAIL )' "$T/table.out"` counts the verdict lines, it equals the
  want of the `check_leak_lines "$sglk/table.out"` line.
  Red when: the want is left where it stood, and `check_leak_lines` prints `verdict lines, want`.
  figure: DERIVED, the driver's count. §4 adds 63 to the want unit 12 leaves: 24 rows, 19 twins and
  20 view lines.
- **AC11** — When `sed -n '/WHAT IT DOES NOT SEE/,/\*\//p' tools/hooks/leak-rows.js | grep -c arithmetic`
  runs, it prints 1.
  Red when: the header is left as it stands, and it prints 0.
- **AC12** — When `sed -n 15,30p tools/process-monitor/procmon-hook.js | grep -c 'at most three ticks old'`
  runs, it prints 1.
  Red when: the row reads `its mode is off: one line.`, as at `f4b48ba7`, and it prints 0.
- **AC13** — When `sed -n '/^## Taking it out/,/^## /p' tools/process-monitor/README.md | grep -c 'three ticks'`
  runs, it prints 1.
  Red when: step 2 is left as it stands, and it prints 0.

## 7. Gates

The suites are the main loop's to run at the close.

`scratch-guard self-test` · `process-monitor census selftest` · `hook destinations self-test` · `format-guard self-test` · `agent-cap self-test` · `verifier fan-out self-test` · `review-join self-test` · `policy fixtures`

New arm: tools/hooks/scratch-guard.test.sh · covers AC3 AC4 AC5 AC6 AC7 AC8 AC10 · the new rows over the files of 8efcea31, where ten answer wrong, and each new twin without its deciding row, where it prints FAIL · the count of verdict lines

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-26 · initial draft.

## 10. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "heredoc opener here-string arithmetic shift span carried index walk guard removal twin"`
  ranked generic walk and index helpers, none in the hooks kit. No existing seam fits beyond the
  ones this unit extends: `scratch-guard.js#scanHeredocBodies`, which already holds the opener's
  index, the `scanCode` walk of `leak-rows.js#scanExpansions`, and the `steps` table, the generated
  rows and `check_leak_lines` of the `LEAKJS` driver in `tools/hooks/scratch-guard.test.sh`.
- Recall terms used: `heredoc opener here-string arithmetic shift span carried index walk guard removal twin scanHeredocBodies scanExpansions containment-tested-one-way rule-stated-with-no-check-that-fails`

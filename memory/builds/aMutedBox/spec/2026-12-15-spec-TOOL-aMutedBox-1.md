# TOOL-aMutedBox-1 — the gate-guard refuses a blocking wrap_up question from a run's leaseholder

**Status:** CLOSED · rev-1 · 2026-12-15 · node a · Tier-1 · base cbfe5ed8 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-15-prompt-TOOL-aMutedBox-1-1-spec-writer.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-1-1-spec-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-aMutedBox-1-2-prompt-writer.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-1-2-prompt-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-aMutedBox-1-3-spec-writer.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-1-3-spec-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-aMutedBox-1-4-prompt-writer.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-1-4-prompt-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-aMutedBox-1-5-builder.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-1-5-builder.md) | log | — |
| [2026-12-15-prompt-TOOL-aMutedBox-1-brief.md](../prompts/2026-12-15-prompt-TOOL-aMutedBox-1-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

A session holding a non-terminal unattended run's lease cannot ask the owner through
`mcp__ccd_turn__wrap_up` (a non-empty `ask`, or `blocked: true`), as it already cannot through
`AskUserQuestion`. The question arm reads a declared map of question-bearing tools, and the hook
matcher is held equal to the guard's tool lists by a suite arm.

## 2. Scope (IN)

- **S1** — `tools/unattended/gate-guard.js` declares `ASK_TOOLS`, a map from each question-bearing
  tool name to a predicate over its `tool_input` saying whether this call asks. It replaces the
  single-name constant `ASK_TOOL`. Observed by AC1.
  **Readers:**
  by name: `tools/unattended/gate-guard.js`, whose `main` dispatch and export list are the only
  spellings of the name under the tools, skills and .claude trees, by a git grep at base.
  by value: NO VALUE READERS — no suite or script compares, counts or derives from the exported
  value; the PHASES_TERMINAL parity arm reads `PHASES_TERMINAL`, not this constant.
- **S2** — `main` routes any tool in `ASK_TOOLS` whose predicate answers true to the existing
  `checkAsk`, unchanged, and a call whose predicate answers false allows with no spawn. Observed by
  AC3.
- **S3** — `extractAskQuestions` quotes a wrap_up `ask` string as one question with no option
  labels, so `renderAskDeny`, unchanged, prints the wrap_up's text. Observed by AC2.
- **S4** — The matcher in `tools/unattended/gate-guard.fragment.json` and in `.claude/settings.json`
  becomes `Bash|PowerShell|AskUserQuestion|mcp__ccd_turn__wrap_up`. Observed by AC4.
- **S5** — The two `sed` lines of `tools/unattended/adopt-unattended.test.sh` that rewrite the
  gate-guard matcher read it from the fragment instead of a typed literal. Observed by AC5.
- **S6** — `tools/unattended/gate-guard.test.sh` gains the wrap_up arms Q13 to Q16 and the matcher
  parity arm Q17, with its assertion floor raised by their static count. Observed by AC3 and AC4.
- **S7** — The question-arm prose in `tools/unattended/README.md` and the `gate-guard.js` header
  names the wrap_up tool and its predicate. Observed by AC6.

## 3. Non-goals (OUT)

- No change to `checkAsk`'s lease or liveness logic, to `run-lease.js` or to `stop-guard.js`.
- No change to the runlog classifier `tools/runlog/extract.py`.
- No other desktop-app tool: the session-offer tools and every other `mcp__ccd_` tool stay unmatched.
- No change to `renderAskDeny`'s wording or to the bar arm (`checkCommand`, `TOOLS`).
- No adopter settings migration: `govkit update` re-merges the fragment through the target's
  `settings-merge.py`, and the existing wiring check reports an adopter still on the old matcher as
  UNWIRED (`tools/unattended/adopt-unattended.sh@c3cd27dc:1050`).
- No change to the predicate for `AskUserQuestion`: it always asks, as today.

## 4. Design

### The question arm today

`main` dispatches a payload whose `tool_name` equals `ASK_TOOL` (`'AskUserQuestion'`,
`tools/unattended/gate-guard.js@dc9a5dc0:169`) to `checkAsk` before the bar arm's `TOOLS` test,
inside a try that fails open (`tools/unattended/gate-guard.js@dc9a5dc0:936`). `checkAsk` resolves
the leases bound to the payload's `session_id`, drops terminal and finished ones, and returns
`{live, questions: extractAskQuestions(data.tool_input)}` or null
(`tools/unattended/gate-guard.js#checkAsk`). `extractAskQuestions` reads only an input's
`questions` array and yields one `(no question text)` entry otherwise
(`tools/unattended/gate-guard.js#extractAskQuestions`). The hook fires only on the fragment's
matcher, `Bash|PowerShell|AskUserQuestion` (`tools/unattended/gate-guard.fragment.json@efd884e0:4`,
`.claude/settings.json@990db0b0:14`), so a wrap_up never reaches it.

### The change

`ASK_TOOLS` replaces `ASK_TOOL` beside the existing constants and is exported in its place:

```js
// The question arm's tools, each with whether THIS call asks the owner. The hook matcher is
// TOOLS plus these keys, pinned by the parity arm in gate-guard.test.sh.
const ASK_TOOLS = {
  AskUserQuestion: () => true,
  mcp__ccd_turn__wrap_up: (i) => (typeof i.ask === 'string' && i.ask.trim() !== '') || i.blocked === true,
}
```

`main` looks the tool up with an own-property test, so `toString` or `__proto__` as a `tool_name`
is no ask tool. For an ask tool it calls the predicate on `data.tool_input || {}` inside the
existing try, before `checkAsk`: a false answer exits 0 with no lease read, a throw exits 0 as the
arm already does, and a true answer runs the existing `checkAsk` and `renderAskDeny` path
unchanged. A `blocked` that is not the boolean `true` does not ask.

`extractAskQuestions` gains one branch: with no `questions` array and a non-empty trimmed `ask`
string, it returns `[{question: renderAskQuote(ask), labels: []}]`, cut and stripped like every
other quoted value. A `blocked: true` call with no `ask` text keeps the `(no question text)` entry.
`checkAsk` keeps calling it as it does today, so the deny quotes the wrap_up's question without a
change to `checkAsk` or `renderAskDeny`.

### The matcher and its parity

The fragment's and the settings file's matcher both become
`Bash|PowerShell|AskUserQuestion|mcp__ccd_turn__wrap_up`. The `unattended skill wiring` leg already
holds the settings group's matcher exactly equal to the fragment's
(`tools/unattended/adopt-unattended.sh@c3cd27dc:1039` reads it, line 1050 compares it), so the two
files cannot drift apart. The missing half is the fragment against the guard: arm Q17 reads the
fragment's matcher with that same `sed`, and compares it to
`TOOLS.concat(Object.keys(ASK_TOOLS)).join('|')` read from the hook in place, as arm Q6 reads
`PHASES_TERMINAL` (`tools/unattended/gate-guard.test.sh@a4cbe9b8:767`). It reds when either side
gains or loses a name. Against the base guard it reds, because the base exports no `ASK_TOOLS`.

### The suite arms

`run_ask` builds an `AskUserQuestion` payload or a Bash one
(`tools/unattended/gate-guard.test.sh@a4cbe9b8:739`). It gains an optional seventh argument, a JSON
`tool_input` used verbatim when given. The new arms run on the existing `$B` fixture at BUILDING,
leased to `tSess-1`, through the kit copy with the stub driver printing `verdict: LIVE`:

| Arm | Payload | Want |
|---|---|---|
| Q13 | wrap_up, session `tSess-1`, `{"ask": "Ship it?", "blocked": true, "recap": "r"}` | exit 2, and the deny names `Ship it?` |
| Q14 | wrap_up, session `tSess-1`, `{"blocked": true, "recap": "r"}` | exit 2 |
| Q15 | wrap_up, session `tSess-1`, `{"recap": "r"}` | exit 0, empty stderr |
| Q16 | wrap_up, session `tSess-2`, `{"ask": "Ship it?", "blocked": true}` | exit 0, empty stderr |
| Q17 | the parity read above | equal |

`FLOOR_ASSERTIONS` (`tools/unattended/gate-guard.test.sh@a4cbe9b8:911`) rises 223 to 229 with a
`RAISED` comment counting the six assertions: Q13's deny and its token check, Q14, Q15, Q16 and Q17.
The six is DERIVED from this table; the builder recounts the added assertions and writes that count.

### The adopter suite's matcher literal

`tools/unattended/adopt-unattended.test.sh@cf6bb292:433` swaps the matcher for `Bash` and line 436
restores it, both spelling `Bash|PowerShell|AskUserQuestion`. With the wider matcher, line 433
leaves `Bash|mcp__ccd_turn__wrap_up` and line 436 no longer restores it, so every later arm runs on
an unwired settings file. Both lines read the matcher once from `$HERE/gate-guard.fragment.json`
with the `sed` the adopter uses, so the next tool added to the matcher needs no edit here.

### What it does not check

The suite feeds the hook its payload directly. Whether the desktop app routes
`mcp__ccd_turn__wrap_up` through `PreToolUse` at all is UNVERIFIED: no tracked file outside this
build names the tool, and only a live leaseholder session can observe it. The payload fields `ask`,
`blocked` and `recap` are taken from the build README and the owner's report, also UNVERIFIED
against the app's schema. A wrap_up that asks in its `recap` text alone is allowed by design.

### Files touched (estimate)

- `tools/unattended/gate-guard.js`
- `tools/unattended/gate-guard.fragment.json`
- `.claude/settings.json`
- `tools/unattended/gate-guard.test.sh`
- `tools/unattended/adopt-unattended.test.sh`
- `tools/unattended/README.md`

## 5. Acceptance criteria

- **AC1** — When `node -p` requires `tools/unattended/gate-guard.js` and calls
  `ASK_TOOLS.mcp__ccd_turn__wrap_up` on `{ask: 'Ship it?'}`, `{blocked: true}`, `{recap: 'r'}`,
  `{ask: '  ', blocked: 'true'}`, and `ASK_TOOLS.AskUserQuestion` on `{}`, it prints
  `true true false false true`, and `ASK_TOOL` is `undefined`.
  Red when: the wrap_up predicate is absent, reads `recap`, or treats a blank `ask` or a string
  `blocked` as a question.
- **AC2** — When `node -p` calls the exported `extractAskQuestions` on `{ask: 'Ship it?'}`, it
  returns one entry whose question is `Ship it?` with no labels; on `{blocked: true}` it returns the
  `(no question text)` entry.
  Red when: a wrap_up deny quotes `(no question text)` for a call that carried its question.
- **AC3** — When the four wrap_up payloads of the §4 table are piped to `node gate-guard.js` in a
  kit copy beside a stub `unattended.sh`, over a fixture tree leased to `tSess-1` at BUILDING, Q13
  and Q14 exit 2, Q13's stderr names `Ship it?` and `unattended.sh --park fxFix`, and Q15 and Q16
  exit 0 with an empty stderr.
  Red when: the base guard exits 0 on Q13 and Q14, or a recap-only call is denied.
  fixture: a scratch tree and kit copy built as the suite's `build_fixture` and its kit-copy block
  build them; the tree holds none today.
- **AC4** — When the matcher is read from `tools/unattended/gate-guard.fragment.json` with
  `sed -n 's/^[[:space:]]*"matcher":[[:space:]]*"\([^"]*\)".*/\1/p'`, it equals
  `Bash|PowerShell|AskUserQuestion|mcp__ccd_turn__wrap_up`, equals the `gate-guard.js` group's
  matcher in `.claude/settings.json`, and equals `TOOLS.concat(Object.keys(ASK_TOOLS)).join('|')`
  printed by `node -p`; the same compare over a scratch copy of the fragment with
  `|mcp__ccd_turn__wrap_up` deleted differs.
  Red when: the fragment, the settings group or the guard's lists gain or lose a name alone.
- **AC5** — When `grep -n 'Bash|PowerShell|AskUserQuestion' tools/unattended/adopt-unattended.test.sh`
  runs, it prints no line, and the two matcher `sed` lines name a variable read from
  `gate-guard.fragment.json`.
  Red when: a typed matcher literal stays, and the restore line no longer matches the merged group.
- **AC6** — When `grep -n 'mcp__ccd_turn__wrap_up' tools/unattended/README.md tools/unattended/gate-guard.js`
  runs, it prints the README's hook-matcher line, its question-arm paragraph, and the hook's header.
  Red when: the README still names the hook on `Bash|PowerShell|AskUserQuestion` alone.

## 6. Gates

`unattended kit gate` · `unattended skill wiring` · `check-wiring self-test` · `memory hygiene` · `line length` · `lexicon naming predicates`

New arm: tools/unattended/gate-guard.test.sh · covers AC3 · Q13 wrap_up ask under the held lease, red on the base guard at exit 0 · FLOOR_ASSERTIONS 223 to 229
New arm: tools/unattended/gate-guard.test.sh · covers AC3 · Q14 wrap_up blocked true with no ask, red on the base guard at exit 0 · FLOOR_ASSERTIONS 223 to 229
New arm: tools/unattended/gate-guard.test.sh · covers AC3 · Q15 wrap_up recap only allows, green on the base and after; its failing case is a predicate reading recap · FLOOR_ASSERTIONS 223 to 229
New arm: tools/unattended/gate-guard.test.sh · covers AC3 · Q16 another session's wrap_up ask allows; its failing case is a guard denying without the lease · FLOOR_ASSERTIONS 223 to 229
New arm: tools/unattended/gate-guard.test.sh · covers AC4 · Q17 matcher parity, red on the base guard, which exports no ASK_TOOLS, and on a fragment missing the tool · FLOOR_ASSERTIONS 223 to 229

The two suites are withheld from the bar, as the suite's own header says
(`tools/unattended/gate-guard.test.sh@a4cbe9b8:6`): the main loop runs `gate-guard.test.sh` and
`adopt-unattended.test.sh` at VERIFYING.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-15 · initial draft.

## 9. Reuse audit

The seam is `tools/unattended/gate-guard.js#checkAsk`, reused whole: the session lease from
`run-lease.js` and the liveness read through `stop-guard.js`, with `main`'s fail-open dispatch and
`renderAskDeny` around it. `reuse_lookup.py` surfaced `resolveLease` of `tools/unattended/run-lease.js`,
which `checkAsk` already calls; no other seam refuses a tool call by session lease. The matcher's
second half reuses the wiring check's fragment-to-settings compare in
`tools/unattended/adopt-unattended.sh`, and its `sed` read.

Recall terms used: `reuse_lookup.py "refuse a question tool call from the session holding an unattended run lease"`

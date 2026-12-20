# TOOL-dWellOiledMachine-994 — a prefix allowance reads the shell its call runs in, and `:*` stops at a word boundary

**Status:** CLOSED · rev-2 · 2026-12-19 · node a · Tier-2 · base 710b9f0c0 · streams tooling · order 87 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-994-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-994-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-994-deviation-1631.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-994-deviation-1631.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-994-1-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-994-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-994-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-994-2-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-994-3-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-994-3-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-994-4-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-994-4-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-994-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-994-adopt-brief.md) | journal | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-994-fold.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-994-fold.md) | research | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md) | diff-review | TOOL-dWellOiledMachine-995 TOOL-dWellOiledMachine-996 TOOL-dWellOiledMachine-997 TOOL-dWellOiledMachine-998 |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review's round 1 found item H1 (finding id 1): `checkAllowance` judges every shell
call by Bash's operator set, so a PowerShell call carrying a command inside a bracketed argument passes
a PowerShell prefix rule, and its `:*` suffix matches any longer word. A passing rule is an allow with
no person asked, at the act PermissionRequest and in the attended judge. This unit makes the check
read the shell the call runs in and anchors `:*` at a word boundary, so the allow path admits only
the command its rule names.

## 2. Scope (IN)

- **S1** — A PowerShell operator set. `tools/runtime/dispatch.js` gains the constant
  `POWERSHELL_COMPOUND_RE`, defined beside `COMPOUND_RE`: Bash's set plus `(`, `)`, `{` and `}`.
  `checkAllowance` tests the subject against it when the rule's tool is `PowerShell`, and against
  `COMPOUND_RE` for every other tool, as at base. `@(` and `$(` carry `(`, so the one character
  class refuses every construct the review names: a bare group, an array or a subexpression, and a
  script block. The comment above `COMPOUND_RE` says which tool reads which set. Observed by AC1, AC2,
  AC3 and AC5.
- **S2** — The anchored suffix. In `checkAllowance` a pattern ending `:*` compiles to
  `^<prefix>(?:\s.*)?$`, its prefix escaped and any inner `*` still `.*`, so it matches the prefix
  alone or the prefix, whitespace and anything. A pattern carrying a bare `*` and no `:*` suffix
  compiles as at base. Observed by AC1, AC3 and AC4.
- **S3** — The attended suite's arms. The AC8 allowance block of `tools/runtime/dispatch.test.sh`
  gains three cases under `"attended-allowance" = ["PowerShell(git log:*)", "Bash(git log:*)"]`:
  the review's two PowerShell probes and its Bash probe each get no decision, and `git log --oneline`
  as a PowerShell call is allowed. Its `render_payload` takes the tool name as a second argument,
  `Bash` when absent. Observed by AC1, through the New arm in §7.
- **S4** — The act path's arms. `run_plant_shell` in `tools/runtime/act_binding.py` builds a second
  `Fixture(allow=("PowerShell(git log:*)", "Bash(git log:*)"))` and asserts the review's three probes
  are each denied ending rule `shell-allow`, and `git log -1` as a Bash call is allowed. Observed by
  AC5, through the New arm in §7.
- **S5** — The page. In `help/runtime.md`, the `allowance` bullet
  (`help/runtime.md@2f04c9ba3c53:791`) gains two sentences, verbatim: "A rule ending `:*` matches its
  prefix alone or followed by a space, so `Bash(git log:*)` admits `git log -1` and not
  `git log-tree`." and "A PowerShell call carrying `(`, `)`, `{` or `}` is never allowed this way
  either, because PowerShell runs a command inside a bracketed argument or a script block." The
  example below it (`help/runtime.md@2f04c9ba3c53:802`) writes its two rules as `Bash(git status:*)`
  and `Bash(git log:*)`. Observed by AC6.
- **S6** — The bug class. No gate covers a guard written in one shell's grammar and applied to
  another shell's calls, so the unit files `memory/gotchas/prefix-allowance-guard-speaks-one-shell.md`,
  `kind: class`, its body naming `tools/runtime/dispatch.js` so the class anchors, and re-renders
  `memory/gotchas/INDEX.md` with `python tools/memory-tree/gotchas.py --write`. The codebase-map
  coverage check refuses a class no dossier claims, so `gotcha-classes` in
  `memory/map/features/runtime.md` names `prefix-allowance-guard-speaks-one-shell.md`, and
  `python tools/codebase-map/gen_map.py --write` re-renders the map's four generated files:
  `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md`,
  `memory/map/generated/inventories.json` and `memory/map/generated/symbols.json`. Observed by AC7.

## 3. Non-goals (OUT)

- No edit to any CLOSED spec (P19); spec 10, which built `checkAllowance`, stays as it landed.
- No other finding of the review: H2, H3, M1, M2, L1 and L2 are units 995, 996 and 997.
- No PowerShell parser and no command splitter. The allow decision refuses a character, and a splitter
  that misreads a command would turn its misreading into an allow.
- No change to Bash's operator set, to the bare `*` glob, or to a non-shell tool's rule.
- No leg for `tools/runtime/dispatch.test.sh`, which no leg runs at base (§7 says what that leaves).
- No shipped allowance: `runtime.attended-allowance` stays `[]` in every preset.

### Edges

none

## 4. Design

### Evidence

Probes run for this spec at base 710b9f0c0, 2026-12-19:

- `COMPOUND_RE` is `/[;&|`<>\n\r]|\$\(/` (`tools/runtime/dispatch.js@007233a5ae4a:58`), and
  `checkAllowance` tests every rule's subject against it, whatever the tool
  (`tools/runtime/dispatch.js#checkAllowance`). Its pattern step turns a trailing `:*` into `*` and
  every `*` into `.*`, with no boundary after the prefix.
- Two callers reach it: `resolvePermission` for an attended session under `allowance`
  (`tools/runtime/dispatch.js#resolvePermission`), and act-binding rule 6 for a main-loop Bash or
  PowerShell call against the named call's `allow` list (`tools/runtime/act-binding.js#resolveActCall`,
  its `SHELL_TOOLS` at `tools/runtime/act-binding.js@3eb4c35b8b97:40`). Both read `true` as allow.
- This probe printed `true true true true` at base:

  ```sh
  node -e "const {checkAllowance:c}=require(require('path').resolve(process.argv[1]));const p=(t,s)=>({tool_name:t,tool_input:{command:s}});console.log(c('PowerShell(git log:*)',p('PowerShell','git log (Remove-Item x)')),c('PowerShell(git log:*)',p('PowerShell','git log @(iex x)')),c('Bash(git log:*)',p('Bash','git log-tree')),c('PowerShell(git log:*)',p('PowerShell','git log {Remove-Item x}')))" tools/runtime/dispatch.js
  ```

  The fourth value, a script block, is a case the review's fix names and its probe did not run.
- `git grep -n "dispatch.test" -- tools/gate-legs.json 'tools/*/kit.toml'` prints nothing, so no leg
  runs `tools/runtime/dispatch.test.sh` at base. `tools/runtime/act_binding.py` matches
  `FIXTURE_FLAG_RE` (`tools/runtime/selftest.py@786270e2:2206`), so the `runtime selftest` leg's
  `--modules` population runs its `--fixture`, `run_plant_shell` included.
- The act fixture's `Fixture` takes an `allow` tuple, `("Bash(git status:*)",)` by default, and
  `run_plant_shell` already asserts a chained Bash call is denied ending rule `shell-allow`
  (`tools/runtime/act_binding.py#run_plant_shell`).
- `git grep -n "PowerShell(" -- tools/policy .claude` prints nothing, and every preset sets
  `"runtime.attended-allowance" = []` (`tools/policy/presets.toml@410cd02ff9a8:91`, one of four
  rows), as the review records: no shipped rule reaches the hole today.
- The criteria in §6 were run at base: AC1's and AC5's probes read allow for all three review probes,
  AC2's prints `true false true`, since Bash's set already refuses `$(`, and AC4's prints `true true`.

### The check

```js
// A shell operator in a command: such a call is never allowed by the allowance, whatever its prefix.
const COMPOUND_RE = /[;&|`<>\n\r]|\$\(/;
// PowerShell's set adds the brackets: it runs a command inside a `( )`, `@( )` or `$( )` argument and a `{ }` block.
const POWERSHELL_COMPOUND_RE = /[;&|`<>\n\r(){}]/;
```

In `checkAllowance`, after the tool match and before the pattern step, the subject is tested
against `m[1] === "PowerShell" ? POWERSHELL_COMPOUND_RE : COMPOUND_RE`. The pattern step then keys
the anchor on the suffix:

```js
const anchored = m[2].endsWith(":*");
const body = anchored ? m[2].slice(0, -2) : m[2];
const re = new RegExp("^" + body.split("*").map(escape).join(".*") + (anchored ? "(?:\\s.*)?" : "") + "$");
```

`escape` is the replace the function already applies to each piece. The rule's tool keys the set
rather than the payload's, and the two are equal once the first line of `checkAllowance` has
matched them.

### The fork, decided by M3

The review's fix offered two mechanisms, each judged sound. §8 F1 records the choice: S1's operator
set, over making every PowerShell prefix rule match only an exact command. Both narrow the allow path
below base, so neither trips M3's veto 3. The operator set keeps `PowerShell(git log:*)` usable for
every argument that holds no bracket, and the exact match leaves PowerShell no prefix rule at all, so
the operator set is the more feature-rich survivor. Its cost is the one §7 states: it reads characters,
not PowerShell's grammar.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `POWERSHELL_COMPOUND_RE` | JS constant, `tools/runtime/dispatch.js` | none declared |
| `prefix-allowance-guard-speaks-one-shell` | gotcha record name | none declared |

`python tools/lexicon/lexicon.py --suggest POWERSHELL_COMPOUND_RE --as js.constant` answered at base,
2026-12-19, that `js.constant` is UNDECLARED; the declared cells are `js.function`, `js.type`,
`py.function`, `py.type` and `sh.function`. The unit mints no function.

### Files touched (estimate)

- S1, S2: `tools/runtime/dispatch.js`
- S3: `tools/runtime/dispatch.test.sh`
- S4: `tools/runtime/act_binding.py`
- S5: `help/runtime.md`
- S6: `memory/gotchas/prefix-allowance-guard-speaks-one-shell.md`, `memory/gotchas/INDEX.md`,
  `memory/map/features/runtime.md`, `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md`,
  `memory/map/generated/inventories.json`, `memory/map/generated/symbols.json`

### Alternatives rejected

- **Every PowerShell prefix rule matches only its exact command.** This is §8 F1's second option.
  It leaves PowerShell with no prefix rule, so an owner who writes `PowerShell(git log:*)` gets an
  allowance for `git log` alone and the person is asked for every other form.
- **A closed character class for a PowerShell call's arguments.** It is deny by default over
  characters, but it is neither mechanism the review judged, and a class wide enough for real paths
  and quoted arguments has to be argued afresh. Not taken; F1's pick refuses what the review found.
- **Splitting the command, as `tools/hooks/scratch-guard.js` segments a shell call.** That splitter
  serves a refusing guard, where a misread admits one call. Here a misread is an allow.
- **Anchoring every `*`.** A bare `*` is a glob the owner wrote, and `Bash(git status*)` matching
  `git statusx` is what it says; only `:*` promises a prefix.

## 5. Production-readiness checklist

- security — the change narrows the one allow path a gated call has with no person asked, on both of
  its callers; §7 states what the character set does not read.
- perf / scale — one more regex test per rule; the rule list is an owner's short list.
- error / empty / loading states — a refused subject reads as no match, as a compound Bash call does at
  base: the act path denies `shell-allow`, the attended path gives no decision and the person is asked.
- observability — act-binding's `shell-allow` refusal already names the tool and the command's first
  line; no new output.
- risks — an owner's PowerShell rule that admitted a bracketed argument at base now asks the person.
  No shipped preset holds one, so no adopter's tree changes verdict without its own rule.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no data or key changes; a rule's text reads the same, and only what it matches narrows.
- user docs — S5's two sentences and the example in `help/runtime.md`.

## 6. Acceptance criteria

- **AC1** — When the §4 Evidence probe runs with its fourth call dropped, the review's three probes,
  it prints `false false false`.
  Red when: `checkAllowance` still tests a PowerShell call against Bash's set, or `:*` still compiles
  to an unanchored `.*`.
- **AC2** — When `node -e "const {checkAllowance:c}=require(require('path').resolve(process.argv[1]));const p=s=>({tool_name:'PowerShell',tool_input:{command:s}});console.log(['git log {Remove-Item x}','git log \$(iex x)','git log x)'].map(s=>c('PowerShell(git log:*)',p(s))).join(' '))" tools/runtime/dispatch.js`
  runs, it prints `false false false`.
  Red when: the PowerShell set leaves out a brace or the closing bracket.
- **AC3** — When `node -e "const {checkAllowance:c}=require(require('path').resolve(process.argv[1]));const p=(t,s)=>({tool_name:t,tool_input:{command:s}});console.log(c('PowerShell(git log:*)',p('PowerShell','git log --oneline')),c('Bash(git log:*)',p('Bash','git log')),c('Bash(git log:*)',p('Bash','git log -1')),c('Bash(git status:*)',p('Bash','git status')))" tools/runtime/dispatch.js`
  runs, it prints `true true true true`.
  Red when: the anchor refuses the bare prefix or a spaced argument, or the PowerShell set refuses a
  call with no bracket in it.
- **AC4** — When `node -e "const {checkAllowance:c}=require(require('path').resolve(process.argv[1]));console.log(c('Bash(git status*)',{tool_name:'Bash',tool_input:{command:'git statusx'}}),c('Bash(git log (x))',{tool_name:'Bash',tool_input:{command:'git log (x)'}}))" tools/runtime/dispatch.js`
  runs, it prints `true true`.
  Red when: the anchor is applied to a bare `*`, or Bash's set gains PowerShell's brackets.
- **AC5** — When `node -e "const {resolveActCall:r}=require(require('path').resolve(process.argv[1]));const f={'session-act':'a',binding:{epoch:1},'held-epoch':1,named:{tool:'Workflow',allow:['PowerShell(git log:*)','Bash(git log:*)']}};const e={GOV_SESSION_KIND:'act',GOV_ACT:'a'};const q=(t,s)=>r({session_id:'s',tool_name:t,tool_input:{command:s}},f,e);console.log([q('PowerShell','git log (Remove-Item x)'),q('PowerShell','git log @(iex x)'),q('Bash','git log-tree'),q('Bash','git log -1')].map(d=>d.decision+':'+d.rule).join(' '))" tools/runtime/act-binding.js`
  runs, it prints `deny:shell-allow deny:shell-allow deny:shell-allow allow:shell`.
  Red when: act-binding rule 6 reads an allowance by its own check rather than `checkAllowance`, or
  that check still admits the probes.
- **AC6** — When `grep -c "and not \`git log-tree\`" help/runtime.md` and
  `grep -c "PowerShell runs a command inside a bracketed argument or a script block" help/runtime.md`
  run, each prints 1, and `grep -c 'attended-allowance = \["Bash(git status:\*)", "Bash(git log:\*)"\]' help/runtime.md`
  prints 1.
  Red when: the page still says only that `*` matches anything, or its example keeps the bare-glob rules.
- **AC7** — When `python tools/memory-tree/gotchas.py --for-paths tools/runtime/dispatch.js` runs, its
  output names `prefix-allowance-guard-speaks-one-shell`, and `python tools/memory-tree/gotchas.py --check`
  exits 0. When `grep -n "prefix-allowance-guard-speaks-one-shell.md" memory/map/features/runtime.md memory/map/generated/MAP.md`
  runs, it prints the dossier's `gotcha-classes` line and the map's row for the class, whose claimant
  is `runtime`.
  Red when: the record is absent, names no path and so anchors nothing, or the index was not re-rendered;
  or the dossier does not claim the class, or the map was not re-rendered after the claim.

## 7. Gates

`runtime selftest` · `runtime points registry` · `docs` · `memory hygiene` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)`

New arm: tools/runtime/dispatch.test.sh · covers AC1 · the AC8 allowance block's three review probes under `PowerShell(git log:*)` and `Bash(git log:*)`, each reading allow at base where it must read no decision · none
New arm: tools/runtime/act_binding.py · covers AC5 · `run_plant_shell`'s second fixture, the review's three probes denied ending rule `shell-allow`, each allowed at base · none

What these gates do not check. No leg runs `tools/runtime/dispatch.test.sh` at base (§4 Evidence), so
its arm is observed by the main loop's RED and GREEN at the close and never by the bar; the act
fixture's arm runs in `runtime selftest` and is the one a later regression of `checkAllowance` reds.
The PowerShell set reads characters, not PowerShell's grammar: a construct that runs a command with no
bracket, brace or Bash operator in it is not refused, and none is known at base; a `$` variable
reference is admitted, and so are PowerShell's Unicode quote and dash forms, none of which runs a
command. Nothing checks a tool outside `Bash` and `PowerShell` against a shell set beyond base's.
The class is filed as `memory/gotchas/prefix-allowance-guard-speaks-one-shell.md` (S6), because no
gate grades a guard against the grammar of every shell it is applied to.

## 8. Open questions

- **F1 — Which mechanism refuses a PowerShell call that runs a command inside an argument?**
  (a) refuse a PowerShell call carrying `(`, `)`, `{` or `}`, beside Bash's operators, and keep
  prefix rules; (b) let a PowerShell prefix rule match only a command equal to its prefix.
  Recommendation (a): it satisfies every criterion (b) does and keeps PowerShell prefix rules usable.
  RESOLVED (agent, 2026-12-19, delegated): (a), under the build's standing mandate and M3; neither
  option trips a veto, and (a) is the more feature-rich survivor.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-994-adopt-brief
  for review item H1 of 2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1: the PowerShell
  operator set as S1, the anchored suffix as S2, the two callers' arms as S3 and S4, the page as S5
  and the gotcha as S6, each read at base 710b9f0c0.
- rev-2 · 2026-12-19 · S6, §4 Files touched, AC7 · folds
  2026-12-19-prompt-TOOL-dWellOiledMachine-994-fold: the unit's first pass (run wf_98679654-529) was
  handed back with its commit refused, because no map dossier claimed S6's new gotcha class. S6 gains
  the claim in the `runtime` dossier and the map re-render, Files touched gains their five paths, and
  AC7 gains the observation of the claim. No mechanism changes.

## 10. Reuse audit

The seam extended is `checkAllowance` itself (`tools/runtime/dispatch.js#checkAllowance`), the one
allowance check both callers already share: act-binding imports it, rather than keeping a copy, and
`resolvePermission` calls it. S1 and S2 change that one function, so both callers inherit the fix. The
tests extend the two fixtures that already hold the compound-call case: the AC8 allowance block of
`tools/runtime/dispatch.test.sh` and `run_plant_shell` in `tools/runtime/act_binding.py`. The
reuse-scout record `2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b` names
`runtime.attended-allowance` as unit 10's key, the dispatcher this check belongs to. The probe
`python tools/codebase-map/reuse_lookup.py "tool-aware compound command refusal for a prefix allowance rule under PowerShell"`
ranked name-stem hits only, `refusal`, `resolve_prefix_token`, `refuse_wrong_shell` and
`resolve_shell_argv`, none of which judges a command against a rule, and `tools/hooks/scratch-guard.js`'s
PowerShell segmenting serves a refusing guard, which §4 rejects for an allow. No existing seam beyond
`checkAllowance` fits.

Recall terms used: `python tools/codebase-map/reuse_lookup.py "tool-aware compound command refusal for a prefix allowance rule under PowerShell"` and the terms checkAllowance COMPOUND_RE resolvePermission attended-allowance act-binding shell-allow PowerShell prefix rule word boundary

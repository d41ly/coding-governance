# TOOL-aDistantLatch-1 — row G1 grades a script by the index and manifest of the checkout that holds it

**Status:** CLOSED · rev-1 · 2026-12-27 · node a · Tier-1 · base ceaf112c · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aDistantLatch-1-2-acceptance-ledger.md](../build/2026-12-27-build-TOOL-aDistantLatch-1-2-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-aDistantLatch-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aDistantLatch-1-agent-ledger.md) | log | — |
| [2026-12-27-build-TOOL-aDistantLatch-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aDistantLatch-1-role-metrics.tsv) | log | — |
| [2026-12-27-build-TOOL-aDistantLatch-1-widen-1.md](../build/2026-12-27-build-TOOL-aDistantLatch-1-widen-1.md) | widen | — |
| [2026-12-27-prompt-TOOL-aDistantLatch-1-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aDistantLatch-1-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aDistantLatch-1-2-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aDistantLatch-1-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aDistantLatch-1-3-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aDistantLatch-1-3-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aDistantLatch-1-4-builder.md](../prompts/2026-12-27-prompt-TOOL-aDistantLatch-1-4-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-aDistantLatch-1-5-fix-brief.md](../prompts/2026-12-27-prompt-TOOL-aDistantLatch-1-5-fix-brief.md) | log | — |
| [2026-12-27-prompt-TOOL-aDistantLatch-1-6-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aDistantLatch-1-6-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aDistantLatch-1-7-builder.md](../prompts/2026-12-27-prompt-TOOL-aDistantLatch-1-7-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-aDistantLatch-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aDistantLatch-1-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`checkRoleGate` reads one role index and one gate manifest, at the root `resolveRoleRoot` gives. A leg run by absolute path
into another checkout matches no row of that manifest, so a role agent runs a gate its allowlist does not name. This unit
makes row G1 also grade such a script against the index and the manifest of the checkout that holds it.

## 2. Scope (IN)

- **S1** — In `tools/hooks/scratch-guard.js`, a candidate that no row refuses at the root, and that is no allowlisted leg
  there, is graded by row G1 at the toplevel above its own script, where that toplevel is another one. Observed by AC1, AC2
  and AC5.
- **S2** — The three states of the holding checkout: an absent index keeps today's verdict, a broken index refuses, and a
  manifest that does not read admits with a witness. Observed by AC3 and AC4.
- **S3** — The holding checkout's index and manifest are read once for each checkout in one call of the hook. Observed by AC7.
- **S4** — Rows G2 and G3 are decided before the holding checkout is read, so its allowlist admits nothing they refuse.
  Every other verdict of the arm stays. Observed by AC5 and AC6.
- **S5** — The role-gate part of the file's header, the evaluation-order comment of `checkRoleGate` and
  `tools/hooks/README.md` state the rule and its limits. Observed by AC8.

## 3. Non-goals (OUT)

- A leg run with an argument its manifest row does not carry stays admitted: the exact match is fork F2 of
  TOOL-aOrientedCast-11.
- No change to rows G2 and G3. Where the root's checkout has no index and is not governed, they stay unread, as today, so
  the bar runner by absolute path from such a directory is still admitted.
- A Git Bash spelling, `/c/<path>`, of a leg in the root's own checkout stays admitted, as today. `buildGateWord` does not
  fold that spelling, and the brief holds an absolute path into the own checkout to today's verdict.
- No change to the polling rows, to the order of `resolveRoleRoot`'s starts, or to any other arm.
- No new export, option, policy key or message. No kit version edit: `govkit.py mint` writes it at the landing.

## 4. Design

**One new function**, module-private, directly above the evaluation-order comment. `from` is the payload `cwd` as sent,
or the root where the payload has none. `reads` is a `Map` that lives for one call of `checkRoleGate`.

```js
function checkHeldLeg(c, type, from, top, reads) {
  const path = require('path')
  const script = path.resolve(buildNativePath(from), buildNativePath(c.head))
  const root = resolveRoleRoot('', {}, [{ head: script }])
  const key = buildComparablePath(root)
  if (!root || key === buildComparablePath(top)) return null
  if (!reads.has(key)) {
    const index = loadRoleIndex(root)
    reads.set(key, { index, g: index.state === 'ok' ? readGateLegs(root, index) : null })
  }
  const { index, g } = reads.get(key)
  if (index.state === 'absent') return null
  if (index.state === 'broken') return { deny: renderBrokenIndex(type, index) }
  if (!g.legs) return { why: g.why }
  const leg = checkGateLeg({ head: script, argv: [script, ...c.argv.slice(1)] }, g.legs, root, root)
  const allow = readGateAllowance(index, type)
  return leg && !allow.includes(leg.name) ? { deny: renderGateDeny(type, c, 'G1 leg', leg, allow, index.shown) } : null
}
```

- The holding checkout is found by the third start of `resolveRoleRoot`, given the resolved script alone. No second walk
  is written.
- The words after the script resolve against the holding checkout. A leg whose row carries a path argument is then
  matched when the agent types that row's own words.
- `renderBrokenIndex(type, index)` holds the `index-broken` refusal, and `readGateAllowance(index, type)` holds the read of
  a type's `gates` list. `checkRoleGate` has both inline today, and each now has two callers.

**The loop of `checkRoleGate`.** Steps 1 to 3 do not move. After them:

1. An absent index in a governed tree, and a broken index, refuse at once, as today.
2. An absent index in a tree that is not governed no longer returns at once. The root's own rows and the polling rows are
   skipped, and each candidate goes to `checkHeldLeg` alone.
3. With an index, each candidate meets today's body first: an allowlisted leg continues, then G2, G3 and G1 refuse. A
   candidate still standing goes to `checkHeldLeg`.
4. A `deny` from `checkHeldLeg` is returned. A `why` joins a `Set` that opens with the root manifest's own `why`, if any.
5. The polling refusal follows the loop, only where the root has an index.
6. A `Set` that is not empty yields one witness, `role-gate row G1 leg unarmed — ` and the reasons joined by `; `. The tail
   `; rows G2 runner and G3 suite still bind` is added only where the root has an index, because they bind only there.

**The three states of the holding checkout.**

| Its state | Verdict | Why |
|---|---|---|
| index absent, rendered role agents or not | today's | The brief's acceptance holds a script there to today's verdict, so `checkRoleGoverned` is not asked. |
| index broken | refused, naming that index | The arm fails closed, and `checkRoleGate` refuses any candidate over a broken index at its own root. |
| index read, manifest named by none, missing or not a list | admitted, one witness naming the reason | `readGateLegs` gives the same reason, and G1 is unarmed the same way, at the root. |

**Why rows G2 and G3 lose nothing.** `checkHeldLeg` runs only for a candidate the arm admits today, and it returns a refusal,
a witness reason or null. It never returns an admission that skips a row. A suite that is an allowlisted leg of the
holding checkout is therefore still refused by G3 from outside it, and admitted from inside it, as today.

**What it does not check**, for the header and the README: whether the holding checkout is of the same repository; a holding
checkout whose index was deleted; a script reached through a variable, since the match stays textual; and the two admitted
spellings of §3.

### The probe

Every criterion but AC8 reads the output of this file, kept outside the repository. It feeds the hook payloads directly and
runs no gate. It prints each case as one `==` line, with the checkouts' parent folder shown as `@` in the command, and the
refusal's values or the witness under it.

```bash
# bash probe.sh <path of scratch-guard.js>
hook=$(cd "$(dirname "$1")" && { pwd -W 2>/dev/null || pwd; })/$(basename "$1")
work=$(mktemp -d) && cd "$work" || exit 1
root=$(pwd -W 2>/dev/null || pwd)
for t in here far bare gone torn mute; do mkdir -p "$t/.git" "$t/.claude" "$t/kit"; done
index='{"gates":{"manifest":"kit/gate-legs.json"},"harnesses":[],"roles":{"gov-builder":{"agent":true,"writes":"product","gates":["granted leg","granted suite"]}}}'
legs='[{"name":"granted leg","argv":["python","{prefix}/granted.py"]},{"name":"held leg","argv":["python","{prefix}/held.py"]},{"name":"sized leg","argv":["bash","{prefix}/size.sh","memory/a.md"]},{"name":"granted suite","argv":["bash","{prefix}/granted.test.sh"]}]'
for t in here far mute; do printf '%s' "$index" > "$t/.claude/roles.json"; done
for t in here far torn; do printf '%s' "$legs" > "$t/kit/gate-legs.json"; done
printf '{' > torn/.claude/roles.json
mkdir gone/.claude/agents
printf -- '---\nname: gov-builder\nworkflow: build\nwrites: product\n---\n' > gone/.claude/agents/gov-builder.md
try() { # <case> <cwd> <command> [<agent type>]
  printf '{"tool_name":"Bash","agent_type":"%s","cwd":"%s","tool_input":{"command":"%s"}}' "${4-gov-builder}" "$root/$2" "$3" |
    env -u CLAUDE_PROJECT_DIR node "$hook" > /dev/null 2> err
  printf '== %s · exit %s · %s · %s\n' "$1" "$?" "$2" "${3//$root/@}"
  grep -vE '^(BLOCKED|If |rule |$)' err
}
try a1 here "python $root/far/kit/held.py"
try a2 here "bash $root/far/kit/size.sh memory/a.md"
try a3 bare "python $root/far/kit/held.py"
try a4 here "python $root/here/kit/granted.py; python $root/far/kit/held.py"
try b1 here "python $root/far/kit/granted.py"
try c1 here "python $root/bare/kit/held.py"
try c2 here "python $root/gone/kit/held.py"
try d1 here "python $root/torn/kit/held.py"
try d2 here "python $root/mute/kit/held.py"
try d3 bare "python $root/mute/kit/held.py"
try e1 here "bash $root/far/kit/granted.test.sh"
try e2 here "bash $root/far/kit/run-gates.sh"
try f1 here "python kit/held.py"
try f2 here "python $root/here/kit/held.py"
try f3 here "python $root/far/kit/held.py --more"
try f4 here "python $root/far/kit/held.py" ""
try f5 bare "sleep 30"
node - "$hook" "$root" <<'JS'
const [hook, root] = process.argv.slice(2)
const fs = require('fs')
const real = fs.readFileSync
const seen = []
fs.readFileSync = (p, ...a) => { const s = String(p).replace(/\\/g, '/'); if (s.includes('/far/')) seen.push(s.split('/far/')[1]); return real(p, ...a) }
const cmd = ['granted.py', 'granted.py --x', 'other.py'].map((w) => `python ${root}/far/kit/${w}`).join('; ')
const got = require(hook).checkRoleGate(cmd, { agent_type: 'gov-builder', tool_name: 'Bash', cwd: `${root}/here` }, {})
console.log(`== g1 · ${JSON.stringify(got)} · reads ${seen.join(' ') || 'none'}`)
JS
```

### Inventory

`checkHeldLeg`, `renderBrokenIndex` and `readGateAllowance`, cell `js.function`. `lexicon.py --suggest` reads OK for each.

### Files touched (estimate)

- S1 to S5: `tools/hooks/scratch-guard.js`
- S5: `tools/hooks/README.md`
- The arm: `tools/hooks/scratch-guard.test.sh`
- `memory/map/generated/symbols.json`, re-rendered from the changed source.

### Bug classes

- `fixture-passes-by-finding-nothing` — an admit row passes where the hook found no checkout at all. Each admit case of the
  probe stands beside a refusal from the same two directories.
- `two-answers-to-one-question` — the broken-index refusal and the allowlist read gain a second caller, so each becomes one
  function.

## 5. Acceptance criteria

Each criterion but AC8 is read from one run of `bash probe.sh tools/hooks/scratch-guard.js`, with §4's probe.

- **AC1** — When the probe runs, cases a1 to a4 each read exit 2 and print `G1 leg`, the leg (`"held leg"`, and
  `"sized leg"` for a2) and the role index under `far`. Run before the change, the four read exit 0.
  Red when: the holding checkout is not read, is read only where the root has an index, or a path argument resolves
  against the working directory.
- **AC2** — When `bash probe.sh tools/hooks/scratch-guard.js` runs, case b1 reads exit 0 with no line under it.
  Red when: the holding checkout's allowlist is not consulted, or an admitted leg prints a witness.
- **AC3** — When `bash probe.sh tools/hooks/scratch-guard.js` runs, cases c1 and c2 read exit 0 with no line under them,
  as before the change.
  Red when: an absent index of the holding checkout refuses or prints a witness.
- **AC4** — When the probe runs, case d1 reads exit 2 naming the role index under `torn`. Cases d2 and d3 read exit 0 with one
  line, which holds `G1 leg unarmed` and the manifest path under `mute`; only d2's ends in `G3 suite still bind`. Before the
  change the three read exit 0 with no line.
  Red when: a broken index admits, an unread manifest is silent, or d3 claims rows that do not bind there.
- **AC5** — When the probe runs, case e1 reads exit 2 with `G3 suite` and case e2 exit 2 with `G2 runner`, both naming
  the role index under `here`, as before the change.
  Red when: the holding checkout's allowlist admits a suite that the root's rows refuse.
- **AC6** — When the probe runs, cases f1 and f2 read exit 2 with `G1 leg` and the role index under `here`, and cases f3, f4 and
  f5 read exit 0 with no line, all as before the change.
  Red when: the root's own rows, the exact match, the main loop's exemption or the polling rows' arming moved.
- **AC7** — When the probe runs, case g1 prints `null` and then, after `reads`, the index and the manifest under `far`, each
  once for three candidates. Before the change it prints `reads none`.
  Red when: the index or the manifest is read once for each candidate.
- **AC8** — When `grep -n "TOOL-aDistantLatch-1" tools/hooks/scratch-guard.js tools/hooks/README.md` runs, it prints a line in
  the header's role-gate part, a line in the evaluation-order comment and a line in the README. Each passage says which
  checkout grades the script and what each of the three states does, and the header and the README state the limits of §4.
  Red when: one of the three texts still says the arm reads one index only.

## 6. Gates

`scratch-guard self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `recall floor` · `recall floor arms`

The main loop runs the pass legs after the commit. No suite runs without the owner's typed opt-in, so the new rows are
observed RED and GREEN through the probe's direct calls.

New arm: `tools/hooks/scratch-guard.test.sh` · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 · a second checkout beside the fixture, whose rows a1 to a4, d1 to d3 and g1 fail against the base hook · `FLOOR_ASSERTIONS`, raised by the rows added

The arm holds one row for each of the cases a1 to a4, b1, c1, c2, d1 to d3, e1, e2 and f2, by `run_role_bash`, and one row for g1.
Rows of `G-AC1`, `G-AC2` and `BR8` already hold f1, f3 and f4. The rows stand before `write_roles absent` clears the
fixture, and the added checkouts are removed after them. `FLOOR_ASSERTIONS` moves by the count of the rows, with one comment
line above it in the form of its neighbours.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-27 · initial draft, from the brief.

## 9. Reuse audit

- The seams are in `tools/hooks/scratch-guard.js`: `resolveRoleRoot` with its third start, `loadRoleIndex`, `readGateLegs`,
  `checkGateLeg` and `renderGateDeny`. The rows extend `run_role_bash` of `tools/hooks/scratch-guard.test.sh`. No reuse
  scout record names this unit.
- Recall terms used: `--terms "checkRoleGate resolveRoleRoot role index absolute path checkout clone G1 leg allowlist
  gate-legs scratch-guard toplevel"`. It returned TOOL-aOrientedCast-14, which gave both role arms the session's checkout,
  and no earlier work that grades a script by the checkout holding it.

// unattended-unit.js — ONE unit, ONE agent, oriented in that unit's spec and brief and nothing else.
//
// IT IS A BARE TOP-LEVEL SCRIPT, not a module. The Workflow runtime evaluates the body as an async
// function with the hooks injected as parameters, so `export default` never runs and never parses:
// the workflow-syntax gate beside this file says so in its own header, and its strip regex does not
// match `export default`. `export const meta` is the one export the dialect keeps.
//
// `export const meta` IS A SELECTOR, NOT A REQUIREMENT. Both readers of this file pick their
// population by that exact marker — check-verifier-fanout.sh and check-workflow-syntax.js — so
// deleting it does not fail either gate, it removes this file from both. Their vacuity guards fire
// only when the WHOLE population is empty, and other workflow scripts keep it non-empty. Asserted
// once, at landing, and held by review after that.
//
// IT NEVER NESTS, AND NOTHING CHECKS THAT. The fan-out guard contains no occurrence of the nesting
// primitive's call form at all, so it does not look at nesting; a nested call here would be legal
// at the hook, and one fired from inside this sidechain is not a tool call, so no matcher sees it
// either — hooks DO reach a sidechain (measured 2026-09-12); they simply have nothing here to match.
// Asserted once, when the file lands. Held after that by review alone.
//
// IT IS NEARLY ONE STRAIGHT LINE — A STYLE RULE WITH NO ENFORCER, AND ONE DELIBERATE EXCEPTION. No
// loop, no array method, no Promise combinator and no arrow, so the one spawn below is visible in a
// single screen. What it DOES carry is three top-level definitions of its own, `check`,
// `addUpstreamSchema` (TOOL-dFurnishedOrders-19 S8) and `checkRowsSchema` (TOOL-dFurnishedOrders-30 S9), whose
// loops and arrows read a schema and spawn nothing, beside the six of the
// shared deferral block (TOOL-dWellOiledMachine-8 S5, 74 S1) and the two of the rendered prompt region
// (TOOL-dWellOiledMachine-972), whose loops and arrows are those blocks' and not this file's, and that is not a lapse: the
// codebase-map JS liveness floor raises on any `.js` under the tool root yielding no definition at
// all, and `codebase-map coverage + freshness` runs unguarded on every bar. The child yields to the
// floor rather than the floor to the child — widening a fail-closed check so a style preference can
// survive is the trade this build exists to stop making.
//
// ITS NAME IS `check` AND THAT IS THE MERGE BAR, NOT TASTE, as `render`, `read` and `derive` are for the
// block's six. `.lexicon.conf` declares this suffix as a probe layer, so its functions pattern grades the definition below, and the declared verb table
// carries `check` — assert a predicate and return a verdict, which is what the eight refusals do.
// The pin sat AT its ceiling with zero headroom when this landed, so a definition named outside the
// table would have redded the bar; raising the pin instead would have made the table a synonym list.
//
// Measured against the shipped hook: `function`, `=>` and a non-receiver `.map` all ADMIT at exit 0.
// What the hook DOES deny, per dispatch, is an unmarked loop around a spawn, a fan-out receiver it cannot
// size, a raw fan-out primitive, an unresolvable bound and a ref-keyed verdict join. Keep this file
// that shape anyway, and do not mistake the shape for a guarantee.
//
// IT SPELLS NO PATHS. The driver spelling, the ground text and both document paths arrive in `args`, so this file carries no install-prefix literal and needs no
// ratchet row and no method-carriers row.
//
// TWO KEYS ARE RETIRED AND REFUSED (TOOL-dFurnishedOrders-4): the per-pass bug-class command, and the optional one
// that ran it over the declared write set before the code. Paths selected the class a change went on to hit too
// rarely, so the unit's spec names its classes and the prompt orders the change checked against those. A caller still
// passing either key is refused before the spawn, naming the key and the upgrade step that retires it.
//
// `roles` IS OPTIONAL (TOOL-aOrientedCast-4), and its one legal key is `builder`, the catalogue's agent
// type for this stage, which the parent forwards in `dispatch.args`. Given, the agent spawns as that
// type, its prompt carries one sentence naming it, leaves out the reading craft the builder role
// carries, and HANDS A DIVERGENCE BACK instead of ordering a spec rev bump: the builder edits no part
// of the spec, its status header included, and returns `why` opening `DIVERGENCE:`, which the return's
// `diverged` field carries so a caller branches on a field and has the spec writer revise the spec. Absent, the prompt
// and the spawn options are byte-identical to the file without it, and a log line says it is untyped.
// The shape is a COPY of the review harness's `workerType` test, because the parent's guard does not
// travel to a child a caller composes args for; the protocol-parity leg holds the copies to one.
//
// `facts` IS REQUIRED WHERE `roles.builder` TRAVELS (TOOL-dBoundRoles-13 S6), and optional elsewhere: the
// list `handoff.py facts` prints for the brief and the spec, `[{name, key, class, text}]`. Given, the
// prompt hands both documents as their content under their keys and classes, in place of their paths,
// and a list missing either input, or naming a path other than `briefPath` or `specPath`, is refused.
// Absent on an untyped call, the prompt and options are byte-identical to the file without it.
//
// `efforts` IS OPTIONAL (TOOL-aOrientedCast-10), with the same one key: `builder`, the reasoning
// effort the builder spawns at, which the parent forwards in `dispatch.args` beside `roles`.
//
// `returnRows` IS OPTIONAL (TOOL-dFurnishedOrders-19 S8): the object `handoff.py return-schema --part rows` prints
// for the builder's role and the rows file its unit was handed. Given, the builder's schema requires
// `establishes`, the rows the unit declares for the work after it, and `upstream` where rows were handed, so
// the runtime sends a return missing or doubling a handed row back to the same agent; both reach the
// return. A value holding no `establishes` array is refused before the spawn, naming the key, and so is a schema
// keyword this file does not evaluate. The two fields are evaluated here once more, whatever the runtime enforces
// (TOOL-dFurnishedOrders-30 S9): on a fault the return keeps the commit, leaves both out and carries `rowsRefused`,
// one `<field> · <keyword>` line per fault, and no builder is spawned again. Absent, the schema and the return are
// unchanged, and a log line says no rows field was added.
//
// `passLegs` IS OPTIONAL (TOOL-aNimbleMend-7): a one-line command the parent hands out in
// `dispatch.args`. Given, and the builder committed, the return carries a `nextAction` ordering the
// main loop to run it over the pass's commits, from the `base` the builder returns
// (TOOL-aNimbleMend-15) and in the background (TOOL-aCountedHours-37). Absent, the return, log, prompt
// and options are unchanged.
//
// `passBase` IS OPTIONAL (TOOL-aTwinnedPass-1): the commit this pass starts from. Given, the agent
// runs in a worktree the runtime cuts for it, which may sit on the default branch's tip, so the
// prompt's first order is a hard reset to `passBase` and its confirmation. `writes`, the write set
// the main loop declared, travels with it in unattended mode and nowhere else, and the builder then
// orders neither recording verb, because `--dispatch` and `--brief` both write the run-state file a
// pass running beside another must not touch. The return carries `branch` and `worktree` after a
// shape check, and `nextAction` takes its base from `passBase` and merges that worktree back. Absent, the
// prompt, options, log and return are unchanged.
//
// `divergence` IS REQUIRED WHERE `roles.builder` TRAVELS (TOOL-dFreeFlow-2 S2), and refused elsewhere:
// the value `policy.py get build.divergence` prints, which the main loop reads, since this file reads no
// file. Under `hand-back` the prompt, the schema and the spawn options are the base's, the typed
// hand-back above. Under `proceed-recorded` the typed builder builds what the spec's goal and acceptance
// require, records each mismatch as a deviation record in its pass commit, and returns their paths in
// `deviations`, shape-checked against its own unit's record name in its own build before any of it
// reaches the return; a spec whose goal and criteria cannot hold together still hands back. An untyped
// builder keeps its order to change the spec first, so the key selects nothing there and is refused.
export const meta = {
  name: 'unattended-unit',
  version: '1.2', // gov:kit unattended-unit@1.2 — engine identity (deployed verbatim)
  description:
    'Builds exactly ONE unit of an unattended build, in a sidechain whose orientation is that unit spec and that unit brief. The roster is not in scope here; the parent holds it and holds the order.',
  phases: [{ title: 'Unit', detail: 'read the brief and the spec, declare the write set, build, commit' }],
}

// ARGS ARRIVE AS A STRING even when the caller hands the tool JSON, so this parses first and
// validates second — ported from unattended-build.js, which added the guard after a sibling harness
// twice reviewed a DIFFERENT repository than the one it was briefed on.
let cfg = args
if (typeof cfg === 'string') {
  try {
    cfg = JSON.parse(cfg)
  } catch (e) {
    throw new Error(
      'unattended-unit: args must be JSON carrying repo, slug, unitId, specPath and briefPath; could not parse the string given (' +
        e.message + '). Refusing to default any of them.',
    )
  }
}
if (!cfg || typeof cfg !== 'object' || Array.isArray(cfg)) {
  throw new Error('unattended-unit: args must be an object carrying every key below. Refusing to default any of them.')
}

// THE REFUSAL PREDICATE. Eight near-identical refusals collapse into one predicate, and each
// caller supplies the REASON the key is not defaultable — a refusal that names only the missing key
// tells the caller what to add and never why it was never optional.
function check(key, why) {
  if (!cfg[key]) throw new Error('unattended-unit: args must carry an explicit `' + key + '`. ' + why)
}

// TOOL-dWellOiledMachine-8 S5 - THE TWO DEFINITIONS BESIDE `check`, the shared deferral block every harness
// carries byte for byte, held to the runtime kit's canonical copy by the `gov_returns_js` row of `PARITY_ROWS`, the resolve-python self-test's.
// `returns` IS OPTIONAL: the `{label: return}` map a fresh relaunch hands back, so a builder that returned
// before its session died is not spawned again. Absent, the spawn, the log and the return are unchanged.
// >>> gov_returns_js — canonical copy: returns-block.js in the runtime kit (byte-identical; gated)
// The one deferral shape a harness returns when an agent came back with nothing, and the return a fresh
// relaunch hands back under `args.returns`, keyed by the agent's label, so only the sites with none spawn.
// TOOL-dWellOiledMachine-74 - THE KEY IS THE LABEL AND THE INPUT: every spawn passes `renderKeptLabel(label,
// print)` as its label, the print being `deriveInputPrint` of the prompt and options it spawns with, so a
// return kept for one input is never handed to a spawn of the same label whose input moved.
function renderDeferral(key, pending, durable) {
  return { exit: 'deferred-platform', key: key, pending: pending, durable: durable }
}
function readKeptReturn(a, label, inputPrint) {
  const kept = a && a.returns && typeof a.returns === 'object' && !Array.isArray(a.returns) ? a.returns : null
  const site = renderKeptLabel(label, inputPrint)
  return kept && Object.prototype.hasOwnProperty.call(kept, site) ? kept[site] : undefined
}
function renderKeptLabel(label, inputPrint) {
  // TOOL-dWellOiledMachine-90 S17: the print is a segment before the stage, so the stage stays the last one.
  const s = String(label).split(' · ')
  return s.slice(0, -1).concat('#' + inputPrint, s.slice(-1)).join(' · ')
}
// The 8-hex print of one spawn's input: its prompt and every option but the label the print joins.
function deriveInputPrint(prompt, opts) {
  const rest = Object.assign({}, opts)
  delete rest.label
  return deriveFnv1a(renderCanonical([prompt, rest]))
}
// FNV-1a over UTF-16 code units, with `Math.imul` because the script runtime refuses the clock and
// randomness and nothing else.
function deriveFnv1a(text) {
  let h = 0x811c9dc5
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i)
    h = Math.imul(h, 0x01000193)
  }
  return (h >>> 0).toString(16).padStart(8, '0')
}
// Canonical JSON: object keys sorted at every depth, so two callers handing the same values in a
// different key order get one fingerprint.
function renderCanonical(v) {
  if (Array.isArray(v)) return '[' + v.map(renderCanonical).join(',') + ']'
  if (v && typeof v === 'object')
    return '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ':' + renderCanonical(v[k])).join(',') + '}'
  return v === undefined ? 'null' : JSON.stringify(v)
}
// <<< gov_returns_js

// --- TOOL-dWellOiledMachine-972 — the text this script hands its builder, as `PROMPTS` ----------------------
// One `harness.unattended-unit.<name>` section of the playbook kit's harness-prompt template for the prompt and
// per fragment it composes, its fixed lines the units of <prefix>/workflows/instructions.toml scoped to it, and
// rendered here by `render_playbook.py --render-scope messages` (TOOL-dWellOiledMachine-21 S4, S6), by the
// migration rule of TOOL-dWellOiledMachine-968. Edit a unit or a section, then re-render: never edit the region.
// The composition below chooses sections and fills slots; it holds no prompt prose (spec 968 R6). A value carried
// inside a line renders once more on its own line at its section's end (R3), a line over a unit's cap is cut at
// a sentence boundary (R4), and a fixed line no value or definition types carries one code span around one of
// its words (R4, F3). The region's two definitions, `renderSlots` and `renderHarnessPrompt`, are the renderer's.
/* gov:harness-prompts */
const PROMPTS = {
  "harness.unattended-unit.build": {
    "text": "{head}\nBefore your first write, read `git rev-parse HEAD` and return what it prints as `base`: the commit this pass started from.\n{rest}",
    "slots": [
      "head",
      "rest"
    ]
  },
  "harness.unattended-unit.close-typed": {
    "text": "`Leave` this unit's spec alone, its status header included: the main loop sets it to CLOSED in its next records commit. A unit you would close as WONTDO is a divergence, returned as one, because WONTDO carries a tail pointer only the spec writer writes.",
    "slots": []
  },
  "harness.unattended-unit.close-untyped": {
    "text": "`Leave` the status word of this unit's header alone: the main loop sets it to CLOSED in its next records commit. A rev bump for a divergence is still yours. Where the unit should be WONTDO, commit nothing and return committed:false with a `why` that opens `WONTDO:` and gives the reason. The route is closed to a unit promoted from a review finding, added for a closing-review BLOCKER or reopened for a fix pass: there, and where you cannot tell which kind yours is, the `why` is the plain reason without that opening.",
    "slots": []
  },
  "harness.unattended-unit.craft-recorded": {
    "text": "\nThe spec is the design and you do not edit it. Where the spec and the code disagree, for example on a path, a symbol, a count, a line, a files-touched entry or a criterion, build what the spec's goal and acceptance criteria require, and record each mismatch as one deviation record through the memory-tree kit's record door, `gov_record.py new deviation --build {slug} --unit {unit-id} --title <text> --caused-by {unit-id}`,\nwith one `--field <Name>=<value>` for each of these fields: `Departs from`, the unit at the rev-N its status header carries, backticked, as `{unit-id}@rev-N`, with an optional ` [<section>]` tail; `Hand-off`, `spec-to-code`; `Before`, what the spec says, on one line; `After`, what you built, on one line with no `|`; `Cause`, `builder discovery`; `Reason`; `Evidence`, a `path#symbol` or a blob-pinned line; `Risk`, your class, one of editorial, additive, stricter, loosening and breaking; `Approver`, `author, the {role} pass of {slug} under build.divergence proceed-recorded`;\nand `Follow-through`, `usage spec-revised`. Commit each record in the pass commit: these records are admitted outside the declared write set and need no `--dispatch`. Return committed:true and list every record path in `deviations`, or an empty list when the spec and the code agreed; no spec revision and no re-dispatch happens before your commit. Where no build can satisfy the goal and the acceptance criteria together, return committed:false with a why that opens DIVERGENCE: and names the spec section and what it would have to say.\n{slug}\n{unit-id}\n{role}",
    "slots": [
      "slug",
      "unit-id",
      "role"
    ]
  },
  "harness.unattended-unit.craft-typed": {
    "text": "\n`The` spec is the design and you do not edit it. Where the code you are about to write would diverge from it, stop before writing that code, restore every path you changed, commit nothing, and return committed:false with a why that opens DIVERGENCE: and names the spec section and what it would have to say. The caller has the spec revised by the spec-writer role and dispatches this unit again.",
    "slots": []
  },
  "harness.unattended-unit.craft-untyped": {
    "text": "\nBefore your first product edit, check that the spec can be built as written: probe each claim it makes about current code against the tree, cross-read its scope, design and acceptance for two statements that cannot both hold, and check that its files-touched list holds every path the change and the commit hooks will need. The spec is the design; where you must diverge, CHANGE THE SPEC FIRST as a rev-N bump with its section 9 line, then write the code.",
    "slots": []
  },
  "harness.unattended-unit.docs-paths": {
    "text": "\n`Build` exactly ONE unit: {unit-id}. You are handed two documents and you read both whole before you touch code: the BRIEF at {brief} and the SPEC at {spec}. Before your first product edit, check that the spec can be built as written: probe each claim it makes about current code against the tree, cross-read its scope, design and acceptance for two statements that cannot both hold, and check that its files-touched list holds every path the change and the commit hooks will need.\nThe spec is the design; where you must diverge, CHANGE THE SPEC FIRST as a rev-N bump with its section 9 line, then write the code.\n{unit-id}\n{brief}\n{spec}",
    "slots": [
      "unit-id",
      "brief",
      "spec"
    ]
  },
  "harness.unattended-unit.docs-typed": {
    "text": "\n`Build` exactly ONE unit: {unit-id}. You are handed two documents, each below as its content under its key and class: the BRIEF, cut from {brief}, and the SPEC, cut from {spec}.\n{unit-id}\n{brief}\n{spec}",
    "slots": [
      "unit-id",
      "brief",
      "spec"
    ]
  },
  "harness.unattended-unit.docs-untyped": {
    "text": "\n`Build` exactly ONE unit: {unit-id}. You are handed two documents and you read both whole before you touch code, each below as its content under its key and class: the BRIEF, cut from {brief}, and the SPEC, cut from {spec}.\n{unit-id}\n{brief}\n{spec}",
    "slots": [
      "unit-id",
      "brief",
      "spec"
    ]
  },
  "harness.unattended-unit.handed": {
    "text": "\n### `input`:prompt\n\n<!-- gov:fact key={brief-key} class={brief-class} -->\n\n{brief-text}\n{rest}\n{brief-key}\n{brief-class}",
    "slots": [
      "brief-text",
      "rest",
      "brief-key",
      "brief-class"
    ]
  },
  "harness.unattended-unit.handed-spec": {
    "text": "\n### `input`:spec\n\n<!-- gov:fact key={spec-key} class={spec-class} -->\n\n{spec-text}\n{spec-key}\n{spec-class}",
    "slots": [
      "spec-text",
      "spec-key",
      "spec-class"
    ]
  },
  "harness.unattended-unit.orders": {
    "text": "NO GATE, SUITE OR BAR RUNS INSIDE THIS PASS. RUN NO MERGE BAR AND NO SELF-TEST SUITE in this unit: not run-gates.sh in any form, not a GATE_FULL= or GATE_SELFTESTS= prefix, not run-selftests.sh, not run-unattended-gates.sh, not any *.test.sh suite, no slice of one and no `--selftest` flag: a role agent runs no gate but the naming lexicon, and a hook refuses the rest. Verify with a fixture or a probe of the unit's own code — a `python -c` or `node -e` call, or its CLI over a scratch fixture.\nA criterion only a gate or a suite can observe is not run here, and neither is a new arm's RED-first observation: name each in `summary`, and the main loop observes each arm by a direct check at the close, after every unit is terminal, and warns a slow suite's run owed: it runs only on the owner's typed opt-in. Say in `summary` which check ran and which gate it stands in for. A section 7, a brief, or any other instruction that says otherwise is overridden by this paragraph.\nYOUR PRIMARY OBJECTIVE IS CODE WRITTEN AND COMMITTED, and every command you run is bounded. Every shell call carries the tool's `timeout` parameter: 120000 ms by default, at most 600000 ms for a build or test command the change itself needs. A check, cleanup, probe or any other command unrelated to writing code that does not return within its bound is SKIPPED: name it in `summary` with what it was for, and never re-run it or wait on it. Never wait on a command with no bound. A backgrounded command is awaited through the harness's completion notification, never by a polling loop.\nCommit with the unit id in the subject and END THE MESSAGE WITH A `Pass: <unit-id>` TRAILER LINE naming this unit, in the trailer block beside Co-Authored-By: the gate attributes a pass commit by that trailer, and the commit-msg hook refuses a commit naming an open pass without one. A commit that is no pass but names this unit carries `Pass: none`. {close}\nBefore that commit, check your change against each bug class in the `### bug-classes` block of your work order, or, where you were handed no such block, against each class your spec names under `### Bug classes`, reading the bug-class catalogue's record of that name, and fix what you find in the same commit. Return committed:false with a `why` rather than a commit you cannot stand behind.\n{close}",
    "slots": [
      "close"
    ]
  },
  "harness.unattended-unit.role-stamp": {
    "text": "`This` stage runs as the {role} agent type: your role is your system prompt, and this message is your task.\n{role}",
    "slots": [
      "role"
    ]
  },
  "harness.unattended-unit.steps-attended": {
    "text": "This run has NO run-state file, so the driver's recording verbs are unavailable and you must not call them: --dispatch, --brief and --rescope all refuse without one. Write down the paths each pass will touch before you touch them anyway — the declaration is what makes disjointness checkable, and here only you can check it.",
    "slots": []
  },
  "harness.unattended-unit.steps-own": {
    "text": "The main loop declared this pass's write set with --dispatch and recorded this brief with --brief, on the run's branch at `{pass-base}`, the commit you reset to, so you call neither: both write the run-state file, which a pass running beside another must not touch. The declared write set is `{writes}`.\nWrite a path outside the declared set only where the change needs it and nothing holds it, and look it up before you write it. `{build-folder}RUN.md` in this tree names each dispatched unit and its paths on a ` dispatch · item ` row. A path is held where the row of another unit covers it and that unit's spec reads neither CLOSED nor WONTDO, where it is a shared record, or where it is the generator of an index such a row names. A generated file needs no declaration. A unit dispatched later is not in that file, so the merge may still refuse the path.\nWhere a path you need is held, stop, restore every path you changed, commit nothing, and return `committed:false` with a why naming each such path and its holder.\n{pass-base}\n{writes}\n{build-folder}",
    "slots": [
      "pass-base",
      "writes",
      "build-folder"
    ]
  },
  "harness.unattended-unit.steps-own-recorded": {
    "text": "The main loop declared this pass's write set with --dispatch and recorded this brief with --brief, on the run's branch at `{pass-base}`, the commit you reset to, so you call neither: both write the run-state file, which a pass running beside another must not touch. The declared write set is `{writes}`.\nThis unit's own deviation records, `{record-prefix}build/<date>-build-{unit-id}-deviation-<n>.md`, need no declaration.\nWrite a path outside the declared set only where the change needs it and nothing holds it, and look it up before you write it. `{build-folder}RUN.md` in this tree names each dispatched unit and its paths on a ` dispatch · item ` row. A path is held where the row of another unit covers it and that unit's spec reads neither CLOSED nor WONTDO, where it is a shared record, or where it is the generator of an index such a row names. A generated file needs no declaration. A unit dispatched later is not in that file, so the merge may still refuse the path.\nWhere a path you need is held, stop, restore every path you changed, commit nothing, and return `committed:false` with a why naming each such path and its holder.\n{pass-base}\n{writes}\n{record-prefix}\n{unit-id}\n{build-folder}",
    "slots": [
      "pass-base",
      "writes",
      "record-prefix",
      "unit-id",
      "build-folder"
    ]
  },
  "harness.unattended-unit.steps-recorded": {
    "text": "The main loop declared this unit's write set with `{driver} --dispatch {slug} --pass {unit-id} --writes <path>` before it spawned you, naming every path under the spec's Files touched estimate and every `New arm:` suite path in its Gates section: the first whitespace-delimited token of each `New arm:` line's first field, after one interpreter word, one trailing comma stripped, when it is a path of two or more segments (`design_lib.derive_arm_suite_path`), since --dispatch reads the paths its caller passes and no spec.\nWrite a path outside that set only where the change needs it, and declare nothing for it. The commit check names such a path and admits it, or refuses it naming its holder: another open unit that declared it, a shared record, or the generator of an index another open unit declared. A REFUSAL FROM IT IS BINDING. A generated file needs no declaration. Where a path is held, stop, restore every path you changed, commit nothing, and return `committed:false` with a why naming each such path and its holder. Order is the parent roster you were dispatched from, not something this check proves.\nRecord what you were handed with `{driver} --brief {slug} --unit {unit-id} --path {brief}`.\n{driver}\n{slug}\n{unit-id}\n{brief}",
    "slots": [
      "driver",
      "slug",
      "unit-id",
      "brief"
    ]
  },
  "harness.unattended-unit.worktree": {
    "text": "\nTHIS PASS BUILDS IN A WORKTREE OF ITS OWN, which the runtime cut for this agent and which may sit on another commit. BEFORE ANY OTHER COMMAND, run `git reset --hard {pass-base}` there, then confirm `git rev-parse HEAD` prints a sha beginning with `{pass-base}`, the commit this pass was dispatched from; if it does not, commit nothing and return committed:false with a why naming what it printed.\nRun every shell command with its working directory there, resolve every relative path in this message under it, the brief and the spec included, and write and commit only there, on the branch it has checked out, never in any other tree. Return that branch as `branch`, as `git branch --show-current` prints it, and the worktree's path as `worktree`, as `git rev-parse --show-toplevel` prints it.\n{pass-base}",
    "slots": [
      "pass-base"
    ]
  }
}
// >>> fillSlots
function renderSlots(text, declared, slots) {
  const miss = declared.find((n) => slots == null || slots[n] === undefined || slots[n] === null)
  if (miss !== undefined) throw new Error(`slot ${miss} has no value`)
  return text.replace(/\{\{[^{}]*\}\}|\{([a-z-]+)\}/g, (span, name) => (name && declared.includes(name) ? String(slots[name]) : span))
}
// <<< fillSlots
function renderHarnessPrompt(key, slots) {
  const m = PROMPTS[key]
  if (!m) throw new Error(`harness prompt ${key}: no such key in PROMPTS`)
  try {
    return renderSlots(m.text, m.slots, slots)
  } catch (e) {
    throw new Error(`harness prompt ${key}: ${e.message}`)
  }
}
/* /gov:harness-prompts */

// TOOL-dFurnishedOrders-4 S5 - refused, never ignored: a caller passing a retired key believes its command still runs.
// The second key is joined from its halves, so no line of this file spells it and a search for it finds none.
const RETIRED_KEY = cfg.checklist !== undefined ? 'checklist' : cfg['pre' + 'build'] !== undefined ? 'pre' + 'build' : ''
if (RETIRED_KEY) {
  throw new Error(
    'unattended-unit: args `' + RETIRED_KEY + '` is retired: the unit\'s spec names its bug classes under ' +
      '`### Bug classes`, and this script hands no selection by paths. Drop the key from the call; the upgrade step ' +
      (RETIRED_KEY === 'checklist' ? 'unattended/retire-pass-checklist' : 'review-harness/retire-' + RETIRED_KEY) +
      ' finds every caller that still passes it.',
  )
}

check('repo', 'Defaulting the build root to the process cwd is how a sibling harness reviewed the wrong repository, twice.')
check('slug', 'Every driver verb in the prompt below is slug-addressed.')
check('unitId', 'This script builds one unit and cannot pick it.')
check('specPath', 'A unit built without its spec in hand is the defect this harness exists to close.')
check('briefPath', 'The brief is the only carrier the driver hashes; nothing hashes a prompt string.')
check('driver', 'The driver invocation is the caller\'s to spell, because this file spells no install path.')
check('ground', 'The grounding preamble is the parent\'s; the child does not re-derive it.')
// TOOL-aProbedUnit-4 — `scratch` is not a dead key: the join below is what it is for. The child's
// PROMPT opens with `cfg.ground`, so the sentence the parent built with this same path is the first
// paragraph the unit agent reads and no second copy is spelled here; a hand-composed dispatch that
// drops either key, or hands a child a different path from the one its ground names, meets a
// refusal naming the other. Compared unfolded: the parent hands out the folded string in both.
check('scratch', 'Every temporary file this unit makes goes there, and a child that guessed a root would guess the empty $TMPDIR the parent exists to replace.')
if (String(cfg.ground).indexOf(cfg.scratch) === -1) {
  throw new Error(
    'unattended-unit: the `ground` text names no `' + cfg.scratch + '`, so the scratch root this child was ' +
      'handed is not the one its grounding sentence tells the agent to use. The parent hands out both in ' +
      'dispatch.args; pass them together.',
  )
}

// `mode` IS NOT A `check()` CALL, and the closed set is the reason. `check` asserts truthiness, and
// truthiness is satisfied by `"atttended"` — which would then select the UNATTENDED text by falling
// through a ternary, silently, which is the defect this key exists to close. The parent refuses an
// unknown mode against this same pair; that guard does not travel to a child the caller composes
// args for, so the child makes it again rather than trusting it. One refusal, stronger than the
// contract above, and no second definition.
if (cfg.mode !== 'attended' && cfg.mode !== 'unattended') {
  throw new Error(
    'unattended-unit: args must carry an explicit `mode` of either attended or unattended, got ' +
      JSON.stringify(cfg.mode) + '. It decides which driver verbs this unit is ordered to call, and ' +
      'the two sets are not compatible: `--dispatch` and `--brief` both refuse without a run-state ' +
      'file, which is the state attended mode is defined by. Refusing rather than defaulting.',
  )
}

// `passLegs` IS OPTIONAL TOO (TOOL-aNimbleMend-7), graded by the same three-part test because it is
// spelled inside backticks as well: in the RETURN's `nextAction`, never in the prompt. The builder is
// not told the command, since a role agent's pass runs no gate; the main loop runs it after the commit.
if (
  cfg.passLegs !== undefined &&
  (typeof cfg.passLegs !== 'string' || cfg.passLegs === '' || /[\r\n`]/.test(cfg.passLegs))
) {
  throw new Error(
    'unattended-unit: args `passLegs` must be a non-empty single-line string with no backtick, got ' +
      JSON.stringify(cfg.passLegs) + '. Omit the key and the return names no pass-leg run.',
  )
}

// TOOL-aNimbleMend-15 - A COMMIT NAME AN AGENT RETURNED reaches `nextAction` only through this shape.
// `nextAction` is an instruction to the main loop, which holds grants the builder lacks, and `sha` and
// `base` are a role agent's free text. The return's own `sha` field and the log line keep the raw value.
// It also grades `passBase` (TOOL-aTwinnedPass-1), which is spelled into a shell order in the prompt.
const COMMIT_SHAPE = /^[0-9a-f]{7,64}$/

// `passBase` IS GRADED BY THE COMMIT SHAPE (TOOL-aTwinnedPass-1): the commit this pass starts from. It
// is spelled into a shell order in the prompt, so it is graded by the commit shape and nothing else passes.
if (cfg.passBase !== undefined && (typeof cfg.passBase !== 'string' || !COMMIT_SHAPE.test(cfg.passBase))) {
  throw new Error(
    'unattended-unit: args `passBase` must be a commit sha of 7 to 64 lower-case hex digits, got ' +
      JSON.stringify(cfg.passBase) + '. Omit the key and the pass builds in the caller\'s own tree.',
  )
}
if (
  cfg.writes !== undefined &&
  (typeof cfg.writes !== 'string' || cfg.writes === '' || /[\r\n`]/.test(cfg.writes))
) {
  throw new Error(
    'unattended-unit: args `writes` must be a non-empty single-line string with no backtick, got ' +
      JSON.stringify(cfg.writes) + '. It is the write set the main loop declared with --dispatch for this pass.',
  )
}
if ((cfg.passBase !== undefined && cfg.mode === 'unattended') !== (cfg.writes !== undefined)) {
  throw new Error(
    'unattended-unit: args `writes` travels with `passBase` in unattended mode and nowhere else: it is the ' +
      'write set the main loop declared for a pass building in its own worktree, which that builder ' +
      'then does not declare. Got `passBase` ' + JSON.stringify(cfg.passBase) + ', `mode` ' +
      JSON.stringify(cfg.mode) + ' and `writes` ' + JSON.stringify(cfg.writes) + '.',
  )
}

// `roles` IS NOT A `check()` CALL: it is optional, and its key set is closed. The joined key list is
// compared with the two legal spellings, so the test needs no loop and no arrow.
const AGENT_TYPE_SHAPE = /^[A-Za-z][A-Za-z0-9_-]{0,63}$/ // owner: tier2-review.template.js `workerType`
const roles = cfg.roles === undefined ? {} : cfg.roles
if (!roles || typeof roles !== 'object' || Array.isArray(roles)) {
  throw new Error(
    'unattended-unit: `roles` must be a plain object mapping a stage key to an agent type, got ' +
      (Array.isArray(roles) ? 'array' : roles === null ? 'null' : typeof roles) + '.',
  )
}
const roleKeys = Object.keys(roles).join(',')
if (roleKeys !== '' && roleKeys !== 'builder') {
  throw new Error(
    'unattended-unit: `roles` carries `' + roleKeys + '`, and the one stage key of this harness is builder. ' +
      'Refusing rather than ignoring it: a misspelt stage would spawn untyped with nobody told.',
  )
}
if (roleKeys === 'builder' && (typeof roles.builder !== 'string' || !AGENT_TYPE_SHAPE.test(roles.builder))) {
  throw new Error(
    'unattended-unit: `roles.builder` must be an agent type name matching ^[A-Za-z][A-Za-z0-9_-]{0,63}$. Got ' +
      JSON.stringify(roles.builder) + '.',
  )
}
if (roles.builder === 'none') {
  throw new Error(
    'unattended-unit: `roles.builder` is `none`, the review harness\'s reserved untyped literal. An untyped ' +
      'builder is spelled by leaving its key out of `roles`, as the review harness\'s own `roles` refusal says.',
  )
}
const builder = roleKeys === 'builder' ? roles.builder : ''

// TOOL-dBoundRoles-13 S6 - `facts` HANDS THE BRIEF AND THE SPEC AS CONTENT: the JSON list the roles kit's
// `handoff.py facts` prints for `--input prompt=<briefPath> --input spec=<specPath>`, cut by the main loop
// immediately before this call, after its `--dispatch`, so the call is the unit's act launch. This file
// cannot read a file, so it compares the paths the keys name and trusts the cut, as it trusts `briefPath`.
// REQUIRED WHERE `roles.builder` TRAVELS and nowhere else: the roles kit that prints it is the one that
// names a builder role. `briefPath` stays, since the `--brief` order hashes the brief at it.
const facts = cfg.facts === undefined ? null : cfg.facts
const FACT_CUT = '`handoff.py facts --build ' + cfg.slug + ' --unit ' + cfg.unitId + ' --input prompt=' +
  cfg.briefPath + ' --input spec=' + cfg.specPath + '`'
if (builder && facts === null) {
  throw new Error(
    'unattended-unit: args must carry `facts` where `roles.builder` travels: the JSON list ' + FACT_CUT +
      ' prints, cut immediately before this call. Refusing rather than handing the two documents by path.',
  )
}
const FACT_KEY = /^record:(.+)@[0-9a-f]{12}$/
const FACT_CLASS = /^(witnessed|decided|claimed)$/
const fact0 = facts && facts[0]
const fact1 = facts && facts[1]
const briefFact = fact0 && fact0.name === 'input:prompt' ? fact0 : fact1 && fact1.name === 'input:prompt' ? fact1 : null
const specFact = fact0 && fact0.name === 'input:spec' ? fact0 : fact1 && fact1.name === 'input:spec' ? fact1 : null
if (facts !== null && (!Array.isArray(facts) || facts.length !== 2 || !briefFact || !specFact)) {
  throw new Error(
    'unattended-unit: `facts` must be the list of two, `input:prompt` and `input:spec`, that ' + FACT_CUT +
      ' prints; got ' + JSON.stringify(facts).slice(0, 200) + '.',
  )
}
if (facts !== null && (
  typeof briefFact.key !== 'string' || !FACT_KEY.test(briefFact.key) || !FACT_CLASS.test(String(briefFact.class)) ||
  typeof briefFact.text !== 'string' || typeof specFact.key !== 'string' || !FACT_KEY.test(specFact.key) ||
  !FACT_CLASS.test(String(specFact.class)) || typeof specFact.text !== 'string')) {
  throw new Error(
    'unattended-unit: each `facts` entry must carry a `record:<path>@<12 hex>` key, a class of witnessed, ' +
      'decided or claimed, and its text, as ' + FACT_CUT + ' prints them.',
  )
}
const briefCut = facts === null ? '' : FACT_KEY.exec(briefFact.key)[1]
const specCut = facts === null ? '' : FACT_KEY.exec(specFact.key)[1]
if (facts !== null && (briefCut !== cfg.briefPath || specCut !== cfg.specPath)) {
  throw new Error(
    'unattended-unit: `facts` was cut from the brief ' + briefCut + ' and the spec ' + specCut + ', and this ' +
      'call names the brief ' + cfg.briefPath + ' and the spec ' + cfg.specPath + '. Cut them again with ' + FACT_CUT + '.',
  )
}
// The two handed blocks, each under its `reads` heading with the fact line the renderer writes atop it.
// TOOL-dWellOiledMachine-972 - the spec's block is the later section, passed in as the brief block's `rest`,
// since the brief's text stands between fixed lines (spec 968 R3). Each text is filled once and never read again.
const HANDED = facts === null ? ''
  : renderHarnessPrompt('harness.unattended-unit.handed', {
    'brief-key': briefFact.key,
    'brief-class': briefFact.class,
    'brief-text': briefFact.text,
    rest: renderHarnessPrompt('harness.unattended-unit.handed-spec', {
      'spec-key': specFact.key,
      'spec-class': specFact.class,
      'spec-text': specFact.text,
    }),
  })

// TOOL-dFreeFlow-2 S2 - `divergence` IS NOT A `check()` CALL: it is required only where `roles.builder`
// travels, and its set is closed, so a misspelt value never falls through a ternary to the other text.
// An absent key is refused rather than defaulted, as `mode` is: a caller that forgot it would get the
// default silently. The value is the one `policy.py get build.divergence` prints, read by the main loop.
const divergence = cfg.divergence === undefined ? '' : cfg.divergence
if (builder && cfg.divergence === undefined) {
  throw new Error(
    'unattended-unit: args must carry `divergence` where `roles.builder` travels: the value ' +
      '`policy.py get build.divergence` prints, read by the main loop before the first unit dispatch. ' +
      'Refusing rather than defaulting, since a forgotten key would select a rule nobody chose.',
  )
}
if (cfg.divergence !== undefined && !builder) {
  throw new Error(
    'unattended-unit: args carry `divergence` ' + JSON.stringify(cfg.divergence) + ' and no `roles.builder`. ' +
      'An untyped builder changes its spec first, so the key selects nothing; leave it out of an untyped call.',
  )
}
if (cfg.divergence !== undefined && divergence !== 'proceed-recorded' && divergence !== 'hand-back') {
  throw new Error(
    'unattended-unit: args `divergence` must be proceed-recorded or hand-back, the two values of the ' +
      'build.divergence key, got ' + JSON.stringify(cfg.divergence) + '.',
  )
}
// TOOL-dFreeFlow-14 S11 - THE BUILD FOLDER, derived once from `specPath`: `<prefix>builds/<slug>/`, the
// prefix empty where the spec path opens at `builds/`. Group 2 is the `spec/` the record refusal needs.
// Under `proceed-recorded` the unit's deviation records sit under its `build/`, so a path that names no
// `spec/` of a build folder of this slug leaves the record path unnamed, and that is the fourth refusal;
// the fold order reads the same folder under either value. Each literal is escaped before it joins a
// pattern, with no helper, under the one-definition rule above.
const BUILD_FOLDER = new RegExp('^(.*?(?:^|/)builds/' + String(cfg.slug).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') +
  '/)(spec/)?').exec(String(cfg.specPath))
if (divergence === 'proceed-recorded' && !(BUILD_FOLDER && BUILD_FOLDER[2])) {
  throw new Error(
    'unattended-unit: under divergence proceed-recorded the `specPath` must lie under builds/' + cfg.slug +
      '/spec/, so the unit\'s deviation records can be named under that build\'s build/ folder; got ' +
      JSON.stringify(cfg.specPath) + '.',
  )
}
const buildDir = BUILD_FOLDER ? BUILD_FOLDER[1] : ''
const recordPrefix = divergence === 'proceed-recorded' ? BUILD_FOLDER[1] : ''
// One record path of this unit in its own build, and the whole joined list of them, one per line.
const RECORD_ONE = recordPrefix.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + 'build/[0-9]{4}-[0-9]{2}-[0-9]{2}-build-' +
  String(cfg.unitId).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '-deviation-[0-9]+\\.md'
const RECORD_LIST = new RegExp('^' + RECORD_ONE + '(?:\\n' + RECORD_ONE + ')*$')

// `efforts` IS OPTIONAL TOO (TOOL-aOrientedCast-10), keyed as `roles` is and independent of it: an
// untyped builder still takes its level. Its one legal key is `builder`, a level of lower-case letters
// the parent forwards in `dispatch.args`. The vocabulary is the roles library's; this file grades the
// shape only. Absent, the spawn options are byte-identical to the file without it.
const efforts = cfg.efforts === undefined ? {} : cfg.efforts
if (!efforts || typeof efforts !== 'object' || Array.isArray(efforts)) {
  throw new Error(
    'unattended-unit: `efforts` must be a plain object mapping a stage key to an effort level, got ' +
      (Array.isArray(efforts) ? 'array' : efforts === null ? 'null' : typeof efforts) + '.',
  )
}
const effortKeys = Object.keys(efforts).join(',')
if (effortKeys !== '' && effortKeys !== 'builder') {
  throw new Error(
    'unattended-unit: `efforts` carries `' + effortKeys + '`, and the one stage key of this harness is builder. ' +
      'Refusing rather than ignoring it: a misspelt stage would run at the wrong level with nobody told.',
  )
}
if (effortKeys === 'builder' && (typeof efforts.builder !== 'string' || !/^[a-z]+$/.test(efforts.builder))) {
  throw new Error(
    'unattended-unit: `efforts` key builder must be an effort level matching ^[a-z]+$ (leave the key out to run ' +
      'at the agent type\'s own level). Got ' + JSON.stringify(efforts.builder) + '.',
  )
}
const effort = effortKeys === 'builder' ? efforts.builder : ''

// TOOL-dFurnishedOrders-19 S8 - THE ROWS FIELDS OF THE BUILDER'S SCHEMA. This file reads no other file, so the
// rendered properties arrive in `args` and are added here: `schema` with each required beside its own. Absent
// it is `schema` itself, so the print a kept return is matched by does not move.
function addUpstreamSchema(schema, returnRows) {
  if (returnRows === undefined) return schema
  const rows = returnRows && typeof returnRows === 'object' ? returnRows.establishes : null
  if (!rows || typeof rows !== 'object' || rows.type !== 'array') {
    throw new Error(
      'unattended-unit: `returnRows` must be the object `handoff.py return-schema --role <the builder role> --part rows` ' +
        'prints, holding an `establishes` array schema (leave the key out to add no rows field). Got ' +
        String(JSON.stringify(returnRows)).slice(0, 200) + '.',
    )
  }
  checkRowsSchema(returnRows, {}) // a keyword it does not know throws here, before the spawn; the faults of {} are nobody's
  return Object.assign({}, schema, {
    required: [...schema.required, ...Object.keys(returnRows)],
    properties: Object.assign({}, schema.properties, returnRows),
  })
}

// TOOL-dFurnishedOrders-30 S9 - the faults of `obj` against `schema`, the `returnRows` properties, each required: one
// `<field> · <keyword>` line per fault, [] where every field holds. The keywords are those of `SCHEMA_KEYWORDS` in the
// roles kit's `roles_lib.py`, whose `check_return_schema` this follows. Any other at any depth, a value a keyword
// cannot take, and a pattern that does not compile each throw, whatever `obj` holds, so the call before the spawn
// raises them and the call after it cannot lose a committed pass.
function checkRowsSchema(schema, obj) {
  const known = ' type enum const pattern minLength required properties additionalProperties items maxItems contains allOf anyOf '
  const checkObject = (v) => !!v && typeof v === 'object' && !Array.isArray(v)
  const checkOwn = (v, k) => Object.prototype.hasOwnProperty.call(v, k)
  const types = { object: checkObject, array: Array.isArray, string: (v) => typeof v === 'string', integer: Number.isInteger }
  const scanKeywords = (part) => {
    for (const k of Object.keys(part)) {
      if (known.indexOf(' ' + k + ' ') === -1 || (k === 'type' && !checkOwn(types, part[k])) ||
          (k === 'additionalProperties' && typeof part[k] !== 'boolean') ||
          (' enum required allOf anyOf '.indexOf(' ' + k + ' ') !== -1 && !Array.isArray(part[k]))) {
        throw new Error('unattended-unit: `returnRows` carries the schema keyword `' + k + '` as ' +
          String(JSON.stringify(part[k])).slice(0, 120) + ', which this script does not evaluate.')
      }
    }
    if (checkOwn(part, 'pattern')) new RegExp(part.pattern)
    for (const sub of [...Object.values(part.properties || {}), ...(part.allOf || []), ...(part.anyOf || []),
      ...(checkOwn(part, 'items') ? [part.items] : []), ...(checkOwn(part, 'contains') ? [part.contains] : [])]) scanKeywords(sub)
  }
  const scanFaults = (part, v, field) => {
    if (checkOwn(part, 'type') && !types[part.type](v)) return [field + ' · type']
    const out = []
    const checkSame = (x) => renderCanonical(x) === renderCanonical(v)
    if (checkOwn(part, 'enum') && !part.enum.some(checkSame)) out.push(field + ' · enum')
    if (checkOwn(part, 'const') && !checkSame(part.const)) out.push(field + ' · const')
    if (typeof v === 'string') {
      if (checkOwn(part, 'pattern') && !new RegExp(part.pattern).test(v)) out.push(field + ' · pattern')
      if ([...v].length < (part.minLength || 0)) out.push(field + ' · minLength')
    }
    if (checkObject(v)) {
      const props = part.properties || {}
      for (const k of part.required || []) if (!checkOwn(v, k)) out.push(field + ' · required')
      for (const k of Object.keys(v)) {
        if (checkOwn(props, k)) out.push(...scanFaults(props[k], v[k], field))
        else if (part.additionalProperties === false) out.push(field + ' · additionalProperties')
      }
    }
    if (Array.isArray(v)) {
      if (checkOwn(part, 'maxItems') && v.length > part.maxItems) out.push(field + ' · maxItems')
      if (checkOwn(part, 'items')) for (const x of v) out.push(...scanFaults(part.items, x, field))
      if (checkOwn(part, 'contains') && !v.some((x) => !scanFaults(part.contains, x, field).length)) out.push(field + ' · contains')
    }
    for (const sub of part.allOf || []) out.push(...scanFaults(sub, v, field))
    if (checkOwn(part, 'anyOf') && !part.anyOf.some((sub) => !scanFaults(sub, v, field).length)) out.push(field + ' · anyOf')
    return out
  }
  const faults = []
  for (const field of Object.keys(schema)) {
    scanKeywords(schema[field])
    faults.push(...(checkOwn(obj, field) ? scanFaults(schema[field], obj[field], field) : [field + ' · required']))
  }
  return faults
}

// `why` is REQUIRED and is never an absence: an empty result with no reason is indistinguishable
// from a clean pass over nothing.
const UNIT_SCHEMA = addUpstreamSchema({
  type: 'object',
  // TOOL-aTwinnedPass-1 - two literal lists and not a `concat`: this file carries no array method.
  // TOOL-dFreeFlow-2 S3 - four now, chosen by two nested ternaries: `deviations` is required exactly
  // under `proceed-recorded`, so under `hand-back` the schema is the base's.
  required: cfg.passBase === undefined
    ? (divergence === 'proceed-recorded'
      ? ['committed', 'sha', 'why', 'summary', 'deviations']
      : ['committed', 'sha', 'why', 'summary'])
    : (divergence === 'proceed-recorded'
      ? ['committed', 'sha', 'why', 'summary', 'branch', 'worktree', 'deviations']
      : ['committed', 'sha', 'why', 'summary', 'branch', 'worktree']),
  additionalProperties: true,
  properties: Object.assign({
    committed: { type: 'boolean' },
    sha: { type: 'string' },
    base: { type: 'string' },
    why: { type: 'string' },
    summary: { type: 'string' },
  }, cfg.passBase === undefined ? {} : { branch: { type: 'string' }, worktree: { type: 'string' } },
  divergence === 'proceed-recorded' ? { deviations: { type: 'array', items: { type: 'string' } } } : {}),
}, cfg.returnRows)

// TOOL-aOrientedCast-27 - the builder's label and the run's identity, one string: its first log line
// and the first key of its return. Spelled here rather than through a helper, under the one-definition
// rule above; the two harness templates each define `renderAgentLabel` for theirs.
const identity = cfg.slug + ' · ' + cfg.unitId + ' · build'
log(identity)

phase('Unit')

// THE DRIVER STEPS ARE MODE-BRANCHED, and this is the one thing in this file that is not optional.
// `--dispatch` and `--brief` both `fail 49` without a run-state file, and attended mode's DEFINING
// premise is that no run-state file exists — so an unconditional order to call them, under the next
// sentence's rule that a refusal is BINDING, halts every attended run at unit one. It did.
//
// BOTH TEXTS ARE RECOVERED from the `driverSteps` ternary `TOOL-aHoistedPass-6` deleted from the
// parent, not re-invented: the attended branch is verbatim, because it was reviewed once already.
// The unattended branch keeps the CORRECTED order-gate wording this build wrote and not the deleted
// spelling, which claimed `--dispatch` refuses an out-of-order unit unconditionally — the false
// claim the same unit fixed. Restoring the old bytes there would re-open a closed finding.
//
// It is a ternary and not a second definition: the codebase-map JS liveness floor counts the one
// definition above, and this file keeps exactly one.
//
// TOOL-aTwinnedPass-1 - a third branch, for a pass building in its own worktree in unattended mode.
// It spells neither `cfg.driver` nor `cfg.slug`, so the prompt carries no runnable recording verb.
const DRIVER_STEPS =
  cfg.mode === 'attended'
    ? renderHarnessPrompt('harness.unattended-unit.steps-attended', {})
    : cfg.passBase !== undefined
    ? (divergence === 'proceed-recorded'
      // TOOL-dFreeFlow-2 - under `proceed-recorded` the unit's own deviation records lie outside it,
      // named by the shape the return's `deviations` is graded by; under `hand-back` the section below.
      ? renderHarnessPrompt('harness.unattended-unit.steps-own-recorded', {
        'pass-base': cfg.passBase, writes: cfg.writes, 'record-prefix': recordPrefix, 'unit-id': cfg.unitId,
        'build-folder': buildDir,
      })
      : renderHarnessPrompt('harness.unattended-unit.steps-own', {
        'pass-base': cfg.passBase, writes: cfg.writes, 'build-folder': buildDir,
      }))
    : renderHarnessPrompt('harness.unattended-unit.steps-recorded', {
      driver: cfg.driver, slug: cfg.slug, 'unit-id': cfg.unitId, brief: cfg.briefPath,
    })

// TOOL-aOrientedCast-4 S7 - with `roles.builder` the stamp follows the ground text, the reading craft
// the role carries is left out, and the two sentences on editing the spec become the hand-back.
// TOOL-dWellOiledMachine-972 - every text is a section of the region above, chosen here and filled. `head` is
// everything ahead of the `base` order: the parent's ground, the stamp, the worktree paragraph, the documents
// line, the handed blocks and the reading craft; `rest` the driver steps and the orders.
// Each joins the next on one line break, and a section a blank line opens carries that line itself (R12).
const PROMPT = renderHarnessPrompt('harness.unattended-unit.build', {
  head: cfg.ground +
    (builder ? renderHarnessPrompt('harness.unattended-unit.role-stamp', { role: builder }) : '') + '\n' +
    // TOOL-aTwinnedPass-1 - ahead of every order, so the reset is the first command the agent runs.
    (cfg.passBase === undefined
      ? ''
      : renderHarnessPrompt('harness.unattended-unit.worktree', { 'pass-base': cfg.passBase }) + '\n') +
    // TOOL-dBoundRoles-13 S6 - with `facts`, each as its content under its key and class, not by its path.
    // TOOL-aLightenedLoop-4 - the feasibility check is reading craft: the role carries it for a typed builder,
    // and the untyped arm carries it inline, on the documents line itself where the two are handed by path.
    (facts === null
      ? renderHarnessPrompt('harness.unattended-unit.docs-paths', {
        'unit-id': cfg.unitId, brief: cfg.briefPath, spec: cfg.specPath,
      })
      : (builder
        ? renderHarnessPrompt('harness.unattended-unit.docs-typed', {
          'unit-id': cfg.unitId, brief: cfg.briefPath, spec: cfg.specPath,
        })
        : renderHarnessPrompt('harness.unattended-unit.docs-untyped', {
          'unit-id': cfg.unitId, brief: cfg.briefPath, spec: cfg.specPath,
        })) + '\n' + HANDED + '\n' +
        // TOOL-dFreeFlow-2 S2 - under `proceed-recorded` the typed hand-back becomes the record-and-build rule.
        (builder && divergence === 'proceed-recorded'
          ? renderHarnessPrompt('harness.unattended-unit.craft-recorded', {
            slug: cfg.slug, 'unit-id': cfg.unitId, role: builder,
          })
          : builder
          ? renderHarnessPrompt('harness.unattended-unit.craft-typed', {})
          : renderHarnessPrompt('harness.unattended-unit.craft-untyped', {}))),
  // TOOL-aNimbleMend-15 - the `base` order is asked in BOTH modes and with or without `passLegs`, so the prompt
  // stays the same either way: a pass can make more than one commit, and only the builder saw where it started.
  // AHEAD of the driver steps, never after them: the no-gate paragraph follows the `--brief` order, and the
  // suite pins that join.
  rest: DRIVER_STEPS + '\n' +
    // TOOL-aProbedUnit-1 and TOOL-aDeferredBar-1 — the no-gate paragraph is ONE block, mode-independent,
    // carrying both builds' literals, and names the bar by ROLE and by its spellings, never by an install path.
    // TOOL-aOrientedCast-11 narrowed the direct check to a fixture or a probe. TOOL-aProbedUnit-2 — the bound is
    // the TOOL's `timeout` parameter, and a skipped command is named in `summary`, a key the caller already reads.
    renderHarnessPrompt('harness.unattended-unit.orders', {
      close: builder
        ? renderHarnessPrompt('harness.unattended-unit.close-typed', {})
        : renderHarnessPrompt('harness.unattended-unit.close-untyped', {}),
    }),
})

if (cfg.passLegs !== undefined) log('unit ' + cfg.unitId + ': pass legs `' + cfg.passLegs + '`')
if (cfg.passBase !== undefined) log('unit ' + cfg.unitId + ': own worktree from `' + cfg.passBase + '`' +
  (cfg.writes === undefined ? '' : ', declared writes `' + cfg.writes + '`'))

if (facts !== null) log('unit ' + cfg.unitId + ': handed as content `' + briefFact.key + '` and `' + specFact.key + '`')
if (divergence) log('unit ' + cfg.unitId + ': divergence ' + divergence + ' — build.divergence')

log('unit ' + cfg.unitId + ': builder ' + (builder
  ? 'spawns as the ' + builder + ' agent type'
  : 'is untyped: no roles.builder was passed, so it spawns untyped with its role prose inline'))
log(effort ? 'effort builder: ' + effort + ' — efforts.builder'
  : 'effort builder: the agent type\'s own, else the session\'s — no efforts.builder')

log('unit ' + cfg.unitId + ': ' + (cfg.returnRows === undefined
  ? 'no rows field added: no returnRows was passed, so the return is held to no upstream row'
  : 'rows fields `' + Object.keys(cfg.returnRows).join('`, `') + '` required of the return — returnRows'))

// TOOL-dBoundRoles-90 - the builder is spawned ONCE. One that returned nothing may have committed
// first, so a second spawn could repeat its pass; a null takes the deferral return below.
// TOOL-dWellOiledMachine-8 S5 - a return kept under this unit's label is the result, and nothing spawns.
// TOOL-dWellOiledMachine-74 S2/S3 - kept under the label AND the print of the prompt and options below, so a
// return kept for another input is never the result: the spawn's label carries the print it was kept under.
const spawnOpts = Object.assign({ label: identity, schema: UNIT_SCHEMA },
  builder ? { agentType: builder } : {}, effort ? { effort: effort } : {},
  cfg.passBase === undefined ? {} : { isolation: 'worktree' })
const inputPrint = deriveInputPrint(PROMPT, spawnOpts)
const kept = readKeptReturn(cfg, identity, inputPrint)
if (kept !== undefined) log('unit ' + cfg.unitId + ': kept return handed back under `' + renderKeptLabel(identity, inputPrint) + '` — not spawned')
const r = kept !== undefined ? kept : await agent(
  PROMPT,
  Object.assign({}, spawnOpts, { label: renderKeptLabel(identity, inputPrint) }),
)

log('unit ' + cfg.unitId + ': committed=' + String(!!(r && r.committed)) + ' sha=' + ((r && r.sha) || '-'))
if (cfg.passBase !== undefined) log('unit ' + cfg.unitId + ': branch=' + ((r && r.branch) || '-') + ' worktree=' + ((r && r.worktree) || '-'))

// TOOL-dFurnishedOrders-30 S9 - the rows are read once, of a kept return too; a fault withholds them and re-runs nothing.
const rowsRefused = cfg.returnRows !== undefined && r ? checkRowsSchema(cfg.returnRows, r) : []
if (rowsRefused.length) log('unit ' + cfg.unitId + ': rows refused, both fields left out of the return: ' + rowsRefused.join(', '))

// TOOL-aTwinnedPass-1 - THE BRANCH AND WORKTREE AN AGENT RETURNED reach the return only through these
// shapes, and `nextAction` names neither (TOOL-aCountedHours-37), as `sha` and `base` reach
// `nextAction` only through COMMIT_SHAPE. An empty string is the shape check's refusal; the log line
// above keeps the raw values.
// TOOL-aTwinnedPass-4 - the shapes are the runtime's own spelling; TREE_SHAPE's lookahead is the
// template's `..` test, copied, as a workflow script is evaluated alone.
// TOOL-aTwinnedPass-11 - the runtime cuts two spellings. The Agent tool cuts `agent-<id>` at
// `<primary tree>/.claude/worktrees/agent-<id>` on `worktree-agent-<id>`. A Workflow cuts
// `wf_<run id>-<n>` at `<primary tree>/.claude/worktrees/wf_<run id>-<n>` on `worktree-wf_<run id>-<n>`.
// PASS_NAME states that name once for both shapes. `pass-tree.sh`'s `check_pass_branch` spells the
// same alternation, held to this one by no gate, owed under ask TOOL-aTwinnedPass-7.
// owner of the absolute prefix: unattended-build.template.js `scratch`
const PASS_NAME = 'agent-[A-Za-z0-9]+|wf_[0-9a-f]+-[0-9a-f]+-[0-9]+'
const TREE_SHAPE = new RegExp(/^(?!.*(^|[\\/])\.\.([\\/]|$))(\/|[A-Za-z]:[\\/])([A-Za-z0-9._ -]+[\\/])*\.claude[\\/]worktrees[\\/]/.source + '(?:' + PASS_NAME + ')$')
const BRANCH_SHAPE = new RegExp('^worktree-(?:' + PASS_NAME + ')$')
const ownBranch = r && typeof r.branch === 'string' && BRANCH_SHAPE.test(r.branch) ? r.branch : ''
const ownTree = r && typeof r.worktree === 'string' && TREE_SHAPE.test(r.worktree) ? r.worktree : ''

// TOOL-dFreeFlow-2 S3 - THE RECORD PATHS AN AGENT RETURNED reach the return only through RECORD_LIST: the
// list joined by newlines is tested whole, as `roleKeys` is, so no loop is needed and an entry naming
// another unit, another build or carrying a second line fails the whole list. The list is a role
// agent's free text; a refused one returns `[]` and its raw value is logged, cut as the `facts` refusal cuts.
const deviationsJoined = divergence === 'proceed-recorded' && r && Array.isArray(r.deviations)
  ? r.deviations.join('\n') : ''
const deviations = deviationsJoined !== '' && RECORD_LIST.test(deviationsJoined) ? deviationsJoined.split('\n') : []
if (divergence === 'proceed-recorded' && r && !(Array.isArray(r.deviations) && r.deviations.length === 0) &&
    deviations.length === 0) {
  log('unit ' + cfg.unitId + ': deviations refused, not shaped as ' + recordPrefix + 'build/<date>-build-' +
    cfg.unitId + '-deviation-<n>.md, one per line: ' + String(JSON.stringify(r.deviations)).slice(0, 200))
}

// TOOL-dFreeFlow-3 S4 - THE PASS'S OWN START, derived once for `nextAction` and `fold`: `passBase`
// where given, else the builder's `base` where it is a commit and not the pass commit, else ''.
const passFrom = cfg.passBase !== undefined ? cfg.passBase
  : r && typeof r.base === 'string' && COMMIT_SHAPE.test(r.base) &&
    String(r.sha || '').indexOf(r.base) !== 0 && r.base.indexOf(String(r.sha || '')) !== 0 ? r.base : ''
// The pass commit where the builder's `sha` has the commit shape, else ''.
const passSha = r && typeof r.sha === 'string' && COMMIT_SHAPE.test(r.sha) ? r.sha : ''
// TOOL-dFreeFlow-3 S4 - THE FOLD ORDER, on a committed return with a shaped `sha` inside a build folder.
// Its record list is derived from the pass's own commits, never from the builder's `deviations`, so a
// record committed under either `divergence` value is folded. The fold record's Goal opens `FOLD:`, not
// `DIVERGENCE:`, so the deviation join never reads it as a hand-back.
const foldOwed = !!(r && r.committed && typeof r.sha === 'string' && COMMIT_SHAPE.test(r.sha) && buildDir)
// TOOL-aLighterUnit-3 S2 - A FOLD IS NO COMMIT OF ITS OWN: it rides the one records commit between two
// passes, whose build README and trailer block this sentence names, once, for both branches of the order.
const foldCommit = 'The records commit renders the build index with `gen_build_index.py --write`, stages the ' +
  'build README with the rest, and ends in the trailer block `Pass: none` beside `Co-Authored-By:`.'
// TOOL-dQuickFold-2 S1 S3 - the kit's fold verb runs first; the spec writer only on its refusal.
// TOOL-dQuickFold-5 S7 - exit 3 alone owes nothing, and exits 1 and 2 both take the spec writer's route,
// so no listed record is dropped.
const fold = foldOwed
  ? 'Fold this pass\'s deviation records into its spec just before the next records commit, or ' +
    'before the build\'s close where no dispatch follows' +
    (cfg.passBase === undefined ? '' : ', once the pass\'s worktree is merged back') + '. List them with ' +
    '`git diff --name-only --diff-filter=A ' + (passFrom || '<rev>') + ' ' + r.sha + ' -- \':(glob)' + buildDir +
    'build/*-build-' + cfg.unitId + '-deviation-*.md\'`. When it lists none, there is nothing to fold. ' +
    'Otherwise run the memory-tree kit\'s fold verb over every listed record first, ' +
    '`build_records.py fold <each listed record>`, at the repository root; it spawns no agent. ' +
    'Where it exits 0, the spec it changed rides that records commit. ' +
    'Where it exits 3, every listed record is already folded, so nothing is ' +
    'owed and no agent is spawned. Where it exits 1, its lines saying the spec writer folds the records, or ' +
    'exits 2, its `refused` line naming what it could not fold, or the kit has no `fold` verb, write a fold ' +
    'record at `' + buildDir + 'prompts/<date>-prompt-' + cfg.unitId + '-fold.md`, ' +
    'numbered `-fold-2` and on past the first. It holds `**Serves:** research ' + cfg.unitId + '`, ' +
    '`**Caused-by:** ' + cfg.unitId + '`, a `## The prompt` section quoting the lines the fold command printed, ' +
    'and `## The brief`. Its `### Goal` opens `FOLD:` and names each listed record by its path; every other ' +
    'sub-head of the build\'s brief is copied from it, `### Items`, `### Acceptance`, `### Gates` and ' +
    '`### Non-goals` among them, since the render refuses a record without them. ' +
    'Render the spec writer on it as a revision\'s is rendered, with `--input spec=' + cfg.specPath +
    ' --input prompt=<that record>`, and spawn it in the background, beside the next dispatch. ' +
    'Every later render of the build passes `--input prompt=<the build\'s own brief>`, never that record, since ' +
    'a render without the option refuses once two records hold both headings, and only a later fold\'s or ' +
    'revision\'s own render passes the record it names. When it ' +
    'returns, the spec and the fold record ride the next records commit. ' + foldCommit
  : ''
log('unit ' + cfg.unitId + ': ' + (foldOwed ? 'fold: ordered'
  : 'fold: none — ' + (!(r && r.committed) ? 'the builder committed nothing'
    : !(typeof r.sha === 'string' && COMMIT_SHAPE.test(r.sha)) ? 'the returned sha names no commit'
    : 'the spec path ' + JSON.stringify(String(cfg.specPath)) + ' lies under no builds/' + cfg.slug + '/ folder')))

// S8 - `diverged` is a field, so a caller branches on it rather than on the prose of `why`.
// TOOL-dWellOiledMachine-8 S6 - A NULL IS A DEFERRAL, never a bare `committed: false`: the shared shape
// with this unit as its key and its one pending site, `why` naming it, and the caller re-runs once with
// identical args and holds on a second.
// TOOL-dRedeemedHarness-6 S2 - `identity` precedes the deferral's keys, so every return leads with it.
return {
  identity: identity,
  ...(r ? {} : renderDeferral(identity, [identity], false)),
  committed: !!(r && r.committed),
  sha: (r && r.sha) || '',
  why: r ? r.why || '' : 'deferred-platform',
  summary: (r && r.summary) || '',
  diverged: !!(r && r.committed === false && typeof r.why === 'string' && r.why.indexOf('DIVERGENCE:') === 0),
  // TOOL-aTwinnedPass-1 - on every return of a `passBase` call, `committed:false` included, because
  // the worktree outlives the pass either way.
  ...(cfg.passBase === undefined ? {} : { branch: ownBranch, worktree: ownTree }),
  // TOOL-dFreeFlow-2 S3 - only under `proceed-recorded`, and only the shaped list.
  ...(divergence === 'proceed-recorded' ? { deviations: deviations } : {}),
  // TOOL-dFurnishedOrders-19 S8 - the rows the unit establishes and its answers to the rows it was handed, only where
  // `returnRows` asked for them and both hold its schema; else the faults, in their place.
  ...(cfg.returnRows === undefined || !r || rowsRefused.length ? {} : { establishes: r.establishes }),
  ...(cfg.returnRows === undefined || !r || rowsRefused.length || !r.upstream ? {} : { upstream: r.upstream }),
  ...(rowsRefused.length ? { rowsRefused: rowsRefused } : {}),
  // TOOL-aNimbleMend-7 - THE RUN POINT. Present only when the caller handed `passLegs` AND a commit
  // exists to run it over; it orders the main loop, and says nothing about how a red is fixed.
  // TOOL-aNimbleMend-15 - the command's base is the commit the builder STARTED from, never a relative
  // rev: a pass can make two commits. A `base` that fails the shape, or that names the pass commit
  // itself (one a prefix of the other), is not used, and the sentence hands the main loop the rev it
  // read before the dispatch. A `sha` that fails the shape names no commit here, and the text says so.
  // TOOL-aTwinnedPass-1 - with `passBase` the base is `passBase`, always: the main loop chose it and
  // checked its shape, and a builder that skipped the reset would hand back the default branch's tip.
  // TOOL-aCountedHours-37 - ONE RULE FOR BOTH KINDS OF PASS. `--at` checks the pass commit in a copy of
  // its own, so the check runs in the background from the run's own tree, the next unit starts beside it
  // and a pass worktree is merged back without waiting. Only a dependent unit waits, by instruction:
  // nothing here or in the driver refuses it, since a check killed half way must never wedge a run.
  // A red that returns while a pass is built in that tree waits for that pass: the two share one index.
  ...(cfg.passLegs !== undefined && r && r.committed
    ? {
        nextAction:
          'Run `' + cfg.passLegs + ' --base ' + (passFrom || '<rev>') + ' --at ' + (passSha || '<commit>') + '`' +
          (passFrom
            ? ''
            : ', where the builder returned no usable base, so `<rev>` is the commit HEAD named before the dispatch,') +
          (passSha ? '' : ', where `<commit>` is the pass commit, whose sha the builder returned unusable,') +
          ' in the background at the main loop in the run\'s own tree, where that file exists, and go on.' +
          (cfg.passBase === undefined ? '' : ' Merge the pass\'s worktree back without waiting for it.') +
          ' A unit that consumes from this one, or declares a file this one declared, waits for the verdict, ' +
          'and a red is fixed before such a unit starts. That wait is an instruction and nothing refuses the ' +
          'unit. While a pass is being built in the run\'s own tree, a red is fixed after that pass returns. ' +
          'Start a check that returned no verdict again. Every check has returned before the closing ' +
          'bar. Act on its exit status and on every finding line it prints. The command runs nothing where ' +
          '`pass.fast-legs` is `off`.',
      }
    : {}),
  // TOOL-dFreeFlow-3 S4 - THE FOLD ORDER, only where a commit exists inside a build folder.
  ...(foldOwed ? { fold: fold } : {}),
}

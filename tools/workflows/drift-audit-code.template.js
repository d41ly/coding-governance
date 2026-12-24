export const meta = {
  name: 'drift-audit-code',
  version: '1.43',
  description:
    'Drift audit Tier 2, wave 1: dead / inefficient / unwired / duplicated code + instrument integrity. Project-agnostic; all repo facts arrive via args.',
  whenToUse:
    'After Tier 0 (drift_report.py) and only when the question is about CODE rather than records. Run wave 1 and wave 2 sequentially, never together — the concurrency cap is fleet-wide.',
  phases: [
    { title: 'Find', detail: '5 primed lenses over the whole repo, bounded fan-out' },
    { title: 'Verify', detail: 'batched default-refute skeptics, keyed by integer index' },
    { title: 'Synthesize', detail: 'one pass -> report file' },
  ],
}

// gov:kit drift-audit@1.43
// --- bounded fan-out (inlined; workflow scripts cannot import) ------------
// The cap is on CONCURRENCY *and*, for the verify stage, on TOTAL agents. Concurrency is not a
// budget: N findings fanned one-skeptic-each still spawn N agents, a limit's worth at a time.
// BOTH ARE BARE LITERALS IN THE RENDER AND NEITHER IS CALLER-SETTABLE. The retired form bound each of
// them from an `<expr> || 5` fallback, which read as a constant to the guard and as a knob to the
// runtime — so a caller raised this harness's own agent count past the cap with every gate green.
// check-verifier-fanout.js RESOLVES the verify total and refuses that binder form outright; `CAP` is the agent
// limit, `runtime.agents-in-flight`, which the harness's own settings enforce (TOOL-dGroundRules-10). (The spelling itself is paraphrased
// here on purpose: the acceptance grep for it is repo-wide and would match the comment explaining it.)
const CAP = {{FANOUT_CAP}}
// TOOL-dRetiredFork-6, taken from adopter ic's KIT_DRIFT_AUDIT_HARNESS_DELTA. The note used to be a
// hand-written ternary with THREE outcomes that conflated TWO of them: `!synth` gave UNVERIFIED,
// anything non-zero gave PARTIAL, and everything else gave the bare string `complete` — so "nothing
// moved" and "the probe could not run" were the same sentence, and `complete` is a reassuring word
// for a run that measured nothing.
//
// DERIVED, so a consumer gate can re-derive the expected sentence and byte-compare it. That is the
// whole mechanical difference: a gate that re-derives CANNOT be satisfied by a hand-written string,
// and relaxing it to a substring match would make it satisfiable by prose — the first class
// the charter's `[gate]` practice names.
//
// THE SENTENCE IS NOW A CONTRACT (ratified F1). Changing it is a version bump like any other, and
// the drift-audit kit's own README states the three states so a later editor knows the cost.
function deriveLiveness(c) {
  // Order matters and is the fail-closed direction: the WORST state is decided first, so a run that
  // is both dead and partial reports dead.
  if (!c.synth) return 'dead'
  if (c.lensesRun === 0) return 'dead'
  if (c.lensesDead || c.skepticsDead || c.unverified) return 'partial'
  return 'clean'
}

function renderLivenessNote(state, c) {
  if (state === 'dead') {
    // DEAD PROBE, never a zero. The charter's `[gate]` practice: a probe that cannot move says so, because a
    // reassuring zero from a broken signal is indistinguishable from a clean run.
    return `DEAD PROBE: this run measured NOTHING - ${c.lensesRun} lens(es) ran, ` +
      `${c.lensesDead} died, synthesis ${c.synth ? 'returned' : 'DIED'}; the note is not a zero ` +
      `because the signal could not move`
  }
  if (state === 'partial') {
    return `PARTIAL: ${c.lensesDead} lens(es) and ${c.skepticsDead} skeptic batch(es) died, ` +
      `${c.unverified} finding(s) unverified`
  }
  return `CLEAN: ${c.lensesRun} lens(es) ran, none died, ${c.unverified} finding(s) unverified`
}

async function boundedParallel(thunks, cap = CAP) {
  const out = []
  for (let i = 0; i < thunks.length; i += cap)
    out.push(...(await parallel(thunks.slice(i, i + cap)))) // gov:bounded-fanout
  return out
}
function chunk(a, n) {
  const out = []
  for (let i = 0; i < a.length; i += n) out.push(a.slice(i, i + n))
  return out
}

// --- TOOL-dWellOiledMachine-970 — every text this script hands an agent, as `PROMPTS` ------------------------
// One `harness.drift-audit-code.<name>` section of the playbook kit's harness-prompt template per text and per
// fragment a text composes, its fixed lines the units of <prefix>/workflows/instructions.toml scoped to it, and
// rendered here by `render_playbook.py --render-scope messages` (TOOL-dWellOiledMachine-21 S4, S6), by the
// migration rule of TOOL-dWellOiledMachine-968. Edit a unit or a section, then re-render: never edit the region.
// The code below chooses a section and fills its slots; it holds no prompt prose (spec 968 R6). A value carried
// inside a line renders once more on its own line at its section's end (R3), and a fixed line no value or
// definition types carries one code span around one of its words (R4, F3). A value carried as whole lines
// between fixed text splits its text there, the later section passed in as the `rest` slot.
/* gov:harness-prompts */
const PROMPTS = {
  "harness.drift-audit-code.find": {
    "text": "\nYou are auditing the repo at {repo}. Treat {base} as \"what ships\".\n\nSTACK: {stack}\n\nPRODUCT SOURCE: {product}\n\nSCOPE: the WHOLE repo at {base}, not a diff. Ignore vendored/submodule trees — they have their own\nrecords and their own drift.\n\nMEASURED BASELINES (already established; do not re-derive, DO interrogate — a number that cannot move\nis the failure mode this audit exists to catch):\n{measured}\n{rest}\n{repo}\n{base}\n{stack}\n{product}",
    "slots": [
      "measured",
      "rest",
      "repo",
      "base",
      "stack",
      "product"
    ]
  },
  "harness.drift-audit-code.find-known": {
    "text": "\nALREADY KNOWN — DO NOT RE-REPORT AS NEW. You MAY report that one is still live, got worse, or that\nits recorded description is now wrong:\n{by-design}\n{rest}",
    "slots": [
      "by-design",
      "rest"
    ]
  },
  "harness.drift-audit-code.find-rules": {
    "text": "\nEVIDENCE RULES (these decide whether your finding survives the skeptic):\n- Every finding needs a real line you actually read, cited as the blob-pinned line <path>@<sha8>:<line> at the audited sha. Forward slashes only, never backslashes.\n- \"Dead\"/\"unused\" requires that you ACTUALLY searched for consumers across ALL of: direct imports,\n  re-exports through barrels/index files, dynamic imports, framework file-convention exports,\n  string-keyed registries, generated artifacts, decorators/annotations that register a symbol at\n  `import` time, CLI entrypoints, tests, and fixture/seed data. Say WHICH searches you ran. An\n  unsearched claim will be refuted.\n  Framework-referenced exports in this repo: {framework}\n- Prefer few high-confidence findings over many speculative ones. Precision is the metric.\n- Severity: blocker = breaks a merge-bar gate or ships a live defect; high = real user-visible or\n  data-integrity impact; medium = real debt with a concrete cost; low = tidy-up.\n\nCOST IS A VERDICT, AND THIS LENS HAS A BUDGET. Charter [cost]: every suite declares a wall-clock ceiling\nand one arriving without a ceiling reds by that fact. Yours is roughly 30 TOOL CALLS. If a question\ncannot be answered inside it, RECORD THE QUESTION AS UNANSWERED and move on — an unanswered question\non disk is worth more than a perfect one nobody ever receives.\n\nWRITE THE FILE FIRST, THEN APPEND. Create your writeup EARLY and incomplete, and add to it as you\nlearn. Do not hold the whole thing in your head and write at the end.\n\nWHY, and it is not hypothetical. A completeness lens on this exact harness ran 2 HOURS 10 MINUTES\nagainst siblings that finished in TWELVE, building end-to-end fixtures nobody asked it for. It was\nkilled with NOTHING on disk: 75 tool calls, zero durable output, and the whole workflow blocked\nbehind it because verify and synthesize cannot start until every lens returns. Had it written as it\nwent, two hours of real work would have survived instead of being discarded. Nothing here can\nenforce this — a script cannot time out its own agent — so it is a brief, and the brief is the only\ncontrol there is.\n\nOUTPUT: Write your full prose writeup (evidence, commands run, per-finding detail) to\n{out}/wave1-<yourLensSlug>.md and return ONLY the structured object. Keep each structured field\nunder ~300 chars; long detail belongs in the file.\nRequired keys on the returned object: lens, path, summary, findings.\nEach finding requires: file, line, severity, claim, impact, fix.\n\n\n{brief}\n{framework}\n{out}",
    "slots": [
      "brief",
      "framework",
      "out"
    ]
  },
  "harness.drift-audit-code.framework-none": {
    "text": "(`not` supplied — determine them yourself and list them)",
    "slots": []
  },
  "harness.drift-audit-code.known-none": {
    "text": "(`none` supplied — assume nothing is known and expect a lower precision)",
    "slots": []
  },
  "harness.drift-audit-code.lens-dead-code": {
    "text": "LENS 1 — DEAD CODE, trustworthy this time.\nAny fan-in / unused-export metric this repo reports is a HINT computed from a symbol table, and it is\nwrong in BOTH directions. Turn it into a list someone can act on.\nFirst read whatever computes it and learn exactly what it structurally cannot see. Then produce:\n (a) FALSE POSITIVES: classes of symbol the number wrongly includes, with counts and examples. If a\n     large fraction is framework-referenced, the number is decorative and THAT is the finding.\n (`b`) TRUE DEAD CODE you verified has no consumer by exhaustive search. Whole dead FILES and dead\n     FEATURES are worth far more than dead one-line exports.\nAlso hunt what a fan-in metric cannot see at all: branches behind a flag that no longer exists,\nretired-feature tombstones still carrying live paths, modules kept alive only by their own tests, and\nschema/migrations for columns nothing reads.",
    "slots": []
  },
  "harness.drift-audit-code.lens-duplication": {
    "text": "LENS 3 — duplication and reinvention beyond whatever is already recorded.\nClone detectors catch verbatim copies. The MODAL reinvention class is semantic near-duplication and\nORCHESTRATION duplication — differently-strung calls to the same primitives — which no clone detector\nand no name-keyed index can see. Leaf helpers get reused well; what stays duplicated is the\norchestration stringing them together.\nSo do NOT just run a clone detector.\n - Identify this repo's high-fan-in seams, then ask of each: does a second implementation of this\n   `BEHAVIOUR` exist that does not wire through the seam?\n - Concentrate where orchestration lives: service-layer flows, tool/command bodies, CRUD page\n   composition, router preludes (error/permission/flag handling), install/seed loops, fetch wrappers.\n - Report duplication that has DRIFTED (the copies now disagree) at HIGHER severity than duplication\n   that is merely repeated. Drift is a live bug; repetition is debt.",
    "slots": []
  },
  "harness.drift-audit-code.lens-inefficient": {
    "text": "LENS 4 — INEFFICIENT code, on paths that actually run.\n - N+1 queries and per-row awaits, especially on list/index paths;\n - blocking synchronous work on an async event loop (DNS, sockets, file IO, subprocess, crypto);\n - an index that cannot serve its query — an inequality-led composite or wrong column order cannot\n   seek or sort; read the migrations AND the query sites;\n - unbounded queries with no limit on a surface that grows;\n - render-path waste: a component defined inside a render body (new type per parent render, remount\n   `per` keystroke), missing memoization on an expensive list, effects that refetch every render,\n   client bundles pulling in code meant to stay server-side or editor-only;\n - the gate suite itself: is any leg redundant, vacuous, or pathologically slow for what it proves?\nPrefer measured or clearly-reasoned impact over \"this looks slow\". An unmeasured perf claim will be\ndowngraded, and rightly.",
    "slots": []
  },
  "harness.drift-audit-code.lens-instruments": {
    "text": "LENS 5 — ARE THE INSTRUMENTS LYING? (the highest-value lens — be ruthless)\nThe reason anyone commissions this audit is that state feels uncertain. Gates and metrics that report\ngreen or zero while BLIND are how that happens, and they are invisible by construction.\nKnown shapes of this failure, all observed in real repos:\n - a gate comparing two values neither of which is what ships (e.g. two tokens while the painted\n   surface is translucent), whose empty offender list reads as all-clear;\n - a --check freshness gate that is vacuous because the generator's correct output is always\n   \"unchanged\";\n - a test that runs in NEITHER CI leg because it opts into a resource outside the marker mechanism;\n - an assertion whose two operands come from the same generator run;\n - a metric structurally pinned at zero, whose zero reads as \"converged\";\n - a review harness whose verdict lookup never matches, reporting precision 0.00 as a clean bill.\nTargets:\n 1. For EVERY number this repo reports about itself, determine whether it CAN move. Try to make it\n    move: construct the minimal input it should flag and check that it flags it. A number that cannot\n    move is a blocker-class finding regardless of how reassuring it looks.\n 2. For every gate leg: can it fail? Is any leg scope-gated so it never runs where the work happens?\n    Is any assertion vacuous?\n 3. Are any exemption/baseline lists being used to silence real findings rather than sanctioned ones?\n    How large are they, and when did each last shrink?\n 4. Is the gate suite's own declared leg set the same as what CI actually runs?\nDemonstrate, do not assert — run the tool and show the output for every claim.",
    "slots": []
  },
  "harness.drift-audit-code.lens-unwired": {
    "text": "LENS 2 — UNWIRED FUNCTIONALITY (built, shipped, never reachable).\nHunt end-to-end reachability gaps in BOTH directions:\n - an endpoint/handler with no caller in any client, CLI, or automation surface;\n - a service function no adapter reaches;\n - a tool/command registered but unreachable, or gated by a flag nothing can set;\n - a feature flag or setting that gates nothing, or whose gate is unreachable;\n - a registered unit (block/plugin/component) missing from one of the several places registration\n   requires — enumerate ALL of them for this repo and check every unit against every place;\n - a stored field written but never read, or read but never written;\n - a screen with no navigation entry, or a route nothing links to;\n - a docs page describing a control that does not exist — name the control a reader would click;\n - the inverse: a shipped user-facing capability with no docs page at all.\nThis class has a documented shape: computed -> serialized -> passed -> never read. The docs face of it\nis a page promising a capability whose service, endpoint and client all exist while NO UI calls any.",
    "slots": []
  },
  "harness.drift-audit-code.measured-none": {
    "text": "(none supplied — establish your own and show the command that produced each)",
    "slots": []
  },
  "harness.drift-audit-code.product-none": {
    "text": "(not supplied — infer it)",
    "slots": []
  },
  "harness.drift-audit-code.stack-none": {
    "text": "not supplied — infer it from the tree before you start, and say what you inferred.",
    "slots": []
  },
  "harness.drift-audit-code.synthesis": {
    "text": "Synthesize a whole-repo code-drift audit of {repo} (ships at {base}) into ONE report at\n{out}/drift-audit-wave1-code.md.\n\nThe commissioning question was: is the build drifting — is there dead or inefficient code, unwired\nfunctionality, duplicate or reinvented functionality?\n\nWrite it so a tired reader has the answer in the first ten lines. Structure:\n1. Verdict up front: is there drift, how much, and what is the single worst thing.\n2. Severity-ordered table of CONFIRMED findings (id, severity, <path>@<sha8>:<line>, one-line claim).\n3. PARTIAL findings, with the corrected severity beside the original.\n4. UNVERIFIED findings listed explicitly — NOT refuted, NOT cleared. State plainly that no skeptic\n   reached them. If the count is zero, say so and say why that is positive evidence.\n5. Refuted findings, one line each, so the reader knows what was checked and dismissed.\n6. Instrument integrity — a dedicated section on whether this repo's own drift metrics can be\n   trusted. If a metric cannot move or a gate cannot fail, say so loudly and early.\n7. Cross-cutting themes: what the findings say collectively about HOW drift enters this codebase —\n   the mechanism, not the instances.\n8. A prioritized do-this-next list, cheapest-high-value first, each item naming the file to touch.\n\nRules: every claim keeps its blob-pinned line, <path>@<sha8>:<line>. Do not soften or round. Do not invent findings not in the\ndata. Report precision and the raw/confirmed/partial/refuted/unverified counts honestly, and state\nthe correction DIRECTION beside precision — precision 1.00 with zero refutations means nothing was\nfabricated, not that the severities were right. Where findings contradict each other, say so rather\nthan silently picking one.\n\nReturn {path, summary} only — the prose goes in the file. Forward slashes in the path.\n\nDATA:\ncounts: raw {raw}, confirmed {confirmed}, partial {partial}, refuted {refuted}, unverified {unverified}, precision {precision}\nRUN INTEGRITY - state these in the report and do NOT describe this run as complete if any is non-zero:\n`lenses` {lenses-run}/{lenses} returned, {lenses-dead} DIED; skeptic batches {batches-run}/{batches} returned, {skeptics-dead} DIED; {spurious} spurious verdict(s) discarded, {duplicates} duplicate(s), {conflicts} contradictory verdict(s) demoted to unverified, {downgrades} severity correction(s).\nIf lenses died, the finding set is INCOMPLETE and a zero count is not evidence of absence. Say so where you would otherwise call a zero positive evidence.\nlens writeups: {lens-writeups}\njudged findings: {judged}\n{repo}\n{base}\n{out}\n{raw}\n{confirmed}\n{partial}\n{refuted}\n{unverified}\n{precision}\n{lenses-run}\n{lenses}\n{lenses-dead}\n{batches-run}\n{batches}\n{skeptics-dead}\n{spurious}\n{duplicates}\n{conflicts}\n{downgrades}\n{lens-writeups}\n{judged}",
    "slots": [
      "repo",
      "base",
      "out",
      "raw",
      "confirmed",
      "partial",
      "refuted",
      "unverified",
      "precision",
      "lenses-run",
      "lenses",
      "lenses-dead",
      "batches-run",
      "batches",
      "skeptics-dead",
      "spurious",
      "duplicates",
      "conflicts",
      "downgrades",
      "lens-writeups",
      "judged"
    ]
  },
  "harness.drift-audit-code.verify": {
    "text": "You are a DEFAULT-REFUTE skeptic auditing findings from a whole-repo drift audit of {repo}\n(ships at {base}). Your job is to REFUTE. Assume each finding is wrong until its evidence forces you\nto agree. Open the cited pinned line yourself and run the searches the finder claims to have run.\n\nRefute when ANY of these hold:\n- the cited pinned line does not say what the finding claims;\n- a consumer/caller/reference DOES exist that the finder missed — check barrels, re-exports, dynamic\n  imports, framework file conventions, string-keyed registries, generated artifacts, decorators, CLI\n  `entrypoints`, tests and seed data;\n- the \"duplication\" is a sanctioned or justified twin rather than reinvention;\n- the claim is already recorded/backlogged and adds nothing new;\n- the impact does not follow even if the fact is true (debt asserted as a live defect);\n- the finding is speculative, unmeasured, or an aesthetic preference.\nMark \"partial\" when the underlying fact is real but severity or impact is overstated, and give the\ncorrected severity in severityCorrection.\n\nReturn ONE verdict per id below. Required keys: id (integer), verdict\n(confirmed|refuted|partial), reason. Optional: severityCorrection.\nEcho the id EXACTLY as an integer. Return every id in this batch, even if unsure — if you cannot\nreach a judgement use \"partial\" and say why. Do not invent ids not in this batch.\n\nALREADY KNOWN (a finding that merely restates one of these is refuted):\n{by-design}\n{rest}\n{repo}\n{base}",
    "slots": [
      "by-design",
      "rest",
      "repo",
      "base"
    ]
  },
  "harness.drift-audit-code.verify-batch": {
    "text": "\n`FINDINGS` BATCH {batch}:\n{findings}\n{batch}",
    "slots": [
      "findings",
      "batch"
    ]
  },
  "harness.drift-audit-code.verify-known-none": {
    "text": "(`none` supplied)",
    "slots": []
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

// --- inputs (via Workflow `args`) ----------------------------------------
// {
//   repo: "/c/projects/<repo>",            // forward slashes
//   base: "<immutable SHA>",               // what "ships" means
//   outDir: "<repo>/memory/.../reviews",   // where lens writeups + the report land
//   stack: "one paragraph: languages, frameworks, layout, entrypoints",
//   productGlobs: ["src", "packages"],     // what counts as product source
//   frameworkExports: "which exports a framework references by convention, not by import",
//   measured: "the Tier-0 numbers already established — agents must interrogate, not re-derive",
//   byDesign: "recorded/backlogged issues reviewers must NOT re-report as new",
//   workerType: "<agent type>",            // the type every SKEPTIC batch spawns as; absent -> the default
// }
const a = args || {}
const REPO = a.repo || '.'
const BASE = a.base || 'HEAD'
// TOOL-aMendedFleet-67 S3 - `workerType` routes the SKEPTIC batches only. A finder writes its
// writeup to outDir as it works, which is its deliverable and its durability control, and a
// read-only type holds no Write tool. Shape-checked before any spawn.
if (a.workerType !== undefined && (typeof a.workerType !== 'string' || !/^[A-Za-z][A-Za-z0-9_-]{0,63}$/.test(a.workerType)))
  throw new Error('drift-audit-code: `workerType` must be an agent type name matching ^[A-Za-z][A-Za-z0-9_-]{0,63}$. Got ' + JSON.stringify(a.workerType) + '.')
const skepticOpts = a.workerType ? { agentType: a.workerType } : {}
const OUT = a.outDir || `${REPO}/memory`
// The verify total is the agent-cap hook's own MAX_VERIFIERS, the review protocol's, and never the
// agent limit `CAP` renders, which bounds how many run at once (TOOL-dGroundRules-10 F3).
const MAX_VERIFIERS = 5

const FINDING_SCHEMA = {
  type: 'object',
  required: ['lens', 'path', 'summary', 'findings'],
  properties: {
    lens: { type: 'string' },
    path: { type: 'string' },
    summary: { type: 'string' },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        required: ['file', 'line', 'severity', 'claim', 'impact', 'fix'],
        properties: {
          file: { type: 'string' },
          line: { type: 'integer' },
          severity: { type: 'string', enum: ['blocker', 'high', 'medium', 'low'] },
          claim: { type: 'string' },
          impact: { type: 'string' },
          fix: { type: 'string' },
        },
      },
    },
  },
}

const LENSES = [
  {
    slug: 'dead-code',
    label: 'find:dead-code',
    brief: renderHarnessPrompt('harness.drift-audit-code.lens-dead-code', {}),
  },
  {
    slug: 'unwired',
    label: 'find:unwired',
    brief: renderHarnessPrompt('harness.drift-audit-code.lens-unwired', {}),
  },
  {
    slug: 'duplication',
    label: 'find:duplication',
    brief: renderHarnessPrompt('harness.drift-audit-code.lens-duplication', {}),
  },
  {
    slug: 'inefficient',
    label: 'find:inefficient',
    brief: renderHarnessPrompt('harness.drift-audit-code.lens-inefficient', {}),
  },
  {
    slug: 'instruments',
    label: 'find:instrument-integrity',
    brief: renderHarnessPrompt('harness.drift-audit-code.lens-instruments', {}),
  },
]

phase('Find')
const finderResults = await boundedParallel(
  LENSES.map((L) => () =>
    agent(renderHarnessPrompt('harness.drift-audit-code.find', {
      repo: REPO,
      base: BASE,
      stack: a.stack || renderHarnessPrompt('harness.drift-audit-code.stack-none', {}),
      product: (a.productGlobs || [renderHarnessPrompt('harness.drift-audit-code.product-none', {})]).join(', '),
      measured: a.measured || renderHarnessPrompt('harness.drift-audit-code.measured-none', {}),
      rest: renderHarnessPrompt('harness.drift-audit-code.find-known', {
        'by-design': a.byDesign || renderHarnessPrompt('harness.drift-audit-code.known-none', {}),
        rest: renderHarnessPrompt('harness.drift-audit-code.find-rules', {
          framework: a.frameworkExports || renderHarnessPrompt('harness.drift-audit-code.framework-none', {}),
          out: OUT,
          brief: L.brief,
        }),
      }),
    }), { label: L.label, phase: 'Find', schema: FINDING_SCHEMA })
  ),
  CAP
)

const lensOut = finderResults.filter(Boolean)
// Orchestrator-assigned INTEGER index — the verdict join key. A model can echo a small integer
// reliably; it cannot echo "file.py:1234 — long claim text" byte-identically, and every miss
// silently became "refuted" in the ref-keyed harness this replaces.
const indexed = []
lensOut.forEach((r) => {
  ;(r.findings || []).forEach((f) => indexed.push({ id: indexed.length + 1, lens: r.lens, ...f }))
})
// TOOL-dTieredTribunal-3 S1 (from TOOL-aGuardedTally-1 S1 on tier2-review.js) - a dead lens returns
// null and `filter(Boolean)` drops it SILENTLY, so an all-dead run was indistinguishable from an
// all-clean one. The sibling harness learned this from a live run that reported `clean: 0 findings`
// with four transport errors and zero results. Count what came back; never call absence cleanliness.
const lensesDead = LENSES.length - lensOut.length
if (lensesDead) log(`WARNING: ${lensesDead}/${LENSES.length} lens(es) DIED and returned nothing.`)
log(`Find: ${lensOut.length}/${LENSES.length} lenses returned, ${indexed.length} raw findings`)

// TOOL-dTieredTribunal-3 S4 - the all-lenses-dead exit, and the misconfiguration exit beside it.
// The predicate is guarded on `LENSES.length > 0` and never the bare `lensesDead === LENSES.length`.
// An empty lens set makes the bare form read `0 === 0` and report a TYPO as a degraded run, which is
// the vacuous-selector-empty-population class. The two states get two branches and two notes.
// Every counter below is 0 rather than null, and that is a claim rather than a placeholder: no
// verify stage was dispatched on either path, so zero spurious, duplicate and conflicting verdicts
// is what provably happened. A count of events that could not have occurred is 0; an adjudication
// that never ran would be null, which is why the report and summary are null here.
if (LENSES.length === 0) {
  const note = 'REFUSED: the configured lens set is EMPTY, so nothing was reviewed - check the caller\'s lens slugs'
  log(note)
  return {
    counts: { raw: 0, confirmed: 0, partial: 0, refuted: 0, unverified: 0 },
    precision: null, report: null, summary: null,
    lensesRun: 0, lensesDead: 0, skepticsDead: 0, conflicts: 0, duplicates: 0, spurious: 0, note,
    confirmedTop: [], unverifiedList: [],
  }
}
if (LENSES.length > 0 && lensesDead === LENSES.length) {
  const note = `UNVERIFIED: all ${LENSES.length} lens(es) died, so NOTHING was reviewed`
  log(note)
  return {
    counts: { raw: 0, confirmed: 0, partial: 0, refuted: 0, unverified: 0 },
    precision: null, report: null, summary: null,
    lensesRun: 0, lensesDead, skepticsDead: 0, conflicts: 0, duplicates: 0, spurious: 0, note,
    confirmedTop: [], unverifiedList: [],
  }
}

const VERDICT_SCHEMA = {
  type: 'object',
  required: ['verdicts'],
  properties: {
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        required: ['id', 'verdict', 'reason'],
        properties: {
          id: { type: 'integer' },
          verdict: { type: 'string', enum: ['confirmed', 'refuted', 'partial'] },
          reason: { type: 'string' },
          severityCorrection: { type: 'string' },
        },
      },
    },
  },
}

phase('Verify')
// <= MAX_VERIFIERS agents TOTAL. Batch size grows with the finding count; agent count never does.
const batches = indexed.length ? chunk(indexed, Math.ceil(indexed.length / MAX_VERIFIERS)) : [] // gov:fixed-verifiers
const verdictBatches = await boundedParallel(
  batches.map((b, bi) => () =>
    agent(renderHarnessPrompt('harness.drift-audit-code.verify', {
      repo: REPO,
      base: BASE,
      'by-design': a.byDesign || renderHarnessPrompt('harness.drift-audit-code.verify-known-none', {}),
      rest: renderHarnessPrompt('harness.drift-audit-code.verify-batch', { batch: bi + 1, findings: JSON.stringify(b, null, 1) }),
    }),
      Object.assign({ label: `verify:batch${bi + 1}`, phase: 'Verify', schema: VERDICT_SCHEMA }, skepticOpts)
    )
  ),
  CAP
)

// TOOL-dTieredTribunal-3 S2 (from TOOL-aBoundedVerdict-14 S2 on tier2-review.js) - a refutation
// reached with dead skeptics is not a refutation. An all-skeptics-dead run used to return
// `all findings refuted` at precision 0.00 with no indication anything had died.
const liveBatches = verdictBatches.filter(Boolean)
const skepticsDead = batches.length - liveBatches.length
if (skepticsDead) log(`WARNING: ${skepticsDead}/${batches.length} skeptic batch(es) DIED - verification is PARTIAL.`)

// TOOL-dTieredTribunal-3 S5 (from TOOL-aFoldedQuarry-2 U6 on tier2-review.js) - three degraded
// shapes get a counter each instead of silently rewriting or dropping a verdict.
//   spurious  - an id this run never assigned: a hallucinated or renumbered verdict. Counted, ignored.
//   duplicate - a repeat whose verdict TOKEN equals the standing one. Idempotent, counted.
//   conflict  - a repeat whose TOKEN differs. The finding is DEMOTED to unverified, because two
//               skeptics saying opposite things is precisely the state where this harness does not
//               know. The predecessor kept whichever verdict arrived FIRST, silently.
// The vocabulary here is TERNARY where tier2-review.js is binary, so the rule is stated over tokens:
// `partial` is a distinct token, and a `partial` arriving against a standing `confirmed` is a
// CONFLICT rather than partial agreement.
const assignedIds = new Set(indexed.map((f) => f.id))
const vmap = new Map()
const conflictIds = new Set()
let duplicates = 0
let spurious = 0
for (const vb of liveBatches)
  for (const v of vb.verdicts || []) {
    if (!Number.isInteger(v.id) || !assignedIds.has(v.id)) { spurious++; continue }
    const prev = vmap.get(v.id)
    if (!prev) { vmap.set(v.id, v); continue }
    if (prev.verdict === v.verdict) duplicates++
    else conflictIds.add(v.id)
  }
for (const id of conflictIds) vmap.delete(id)
if (conflictIds.size) log(`WARNING: ${conflictIds.size} finding(s) got CONTRADICTORY verdicts - demoted to UNVERIFIED.`)
if (duplicates) log(`note: ${duplicates} repeat verdict(s) agreed with the standing one - idempotent.`)
if (spurious) log(`WARNING: ${spurious} verdict(s) carried an id this run never assigned - discarded.`)
// A finding with NO verdict is UNVERIFIED, never refuted. Two prior runs reported a hard zero
// because the join matched nothing, and a hard zero reads as a clean bill of health.
const judged = indexed.map((f) => {
  const v = vmap.get(f.id)
  return {
    ...f,
    verdict: v ? v.verdict : 'unverified',
    // TOOL-dTieredTribunal-3 S5 - a DEMOTED finding did get verdicts, two of them, and they
    // disagreed. Rendering `no verdict returned` for it would be false, and that string is
    // serialized into the synthesis prompt and into the report.
    reason: v ? v.reason : (conflictIds.has(f.id)
      ? 'DEMOTED: two skeptic batches returned contradictory verdicts for this id'
      : 'no verdict returned'),
    severityCorrection: v && v.severityCorrection,
  }
})
const confirmed = judged.filter((f) => f.verdict === 'confirmed')
const partial = judged.filter((f) => f.verdict === 'partial')
const refuted = judged.filter((f) => f.verdict === 'refuted')
const unverified = judged.filter((f) => f.verdict === 'unverified')
const precision =
  confirmed.length + refuted.length ? confirmed.length / (confirmed.length + refuted.length) : null
const downgrades = judged.filter((f) => f.verdict === 'partial' && f.severityCorrection).length
log(
  `Verify: ${confirmed.length} confirmed, ${partial.length} partial, ${refuted.length} refuted, ` +
    `${unverified.length} UNVERIFIED, precision ${precision === null ? 'n/a' : precision.toFixed(2)}`
)

phase('Synthesize')
const synth = await agent(renderHarnessPrompt('harness.drift-audit-code.synthesis', {
    repo: REPO,
    base: BASE,
    out: OUT,
    raw: indexed.length,
    confirmed: confirmed.length,
    partial: partial.length,
    refuted: refuted.length,
    unverified: unverified.length,
    precision: precision === null ? 'n/a' : precision.toFixed(2),
    'lenses-run': lensOut.length,
    lenses: LENSES.length,
    'lenses-dead': lensesDead,
    'batches-run': batches.length - skepticsDead,
    batches: batches.length,
    'skeptics-dead': skepticsDead,
    spurious: spurious,
    duplicates: duplicates,
    conflicts: conflictIds.size,
    downgrades: downgrades,
    'lens-writeups': JSON.stringify(lensOut.map((r) => ({ lens: r.lens, path: r.path, summary: r.summary })), null, 1),
    judged: JSON.stringify(judged, null, 1),
  }),
  {
    label: 'synth:code-drift',
    phase: 'Synthesize',
    schema: {
      type: 'object',
      required: ['path', 'summary'],
      properties: { path: { type: 'string' }, summary: { type: 'string' } },
    },
  }
)

// TOOL-dTieredTribunal-3 S6 (from TOOL-aBoundedVerdict-14 S6 on tier2-review.js) - the SYNTH-DEATH
// hole. A dead synthesis returned a null report with no indication, and every confirmed finding was
// lost with nothing logged. They exist here in memory; the only thing missing was saying so.
if (!synth) {
  log(`WARNING: the synthesis agent DIED. No report was written, and the ${confirmed.length} confirmed finding(s) below exist only in this log:`)
  for (const f of confirmed) log(`  CONFIRMED [${f.severity}] ${f.file}:${f.line} - ${f.claim}`)
  for (const f of unverified) log(`  UNVERIFIED [${f.severity}] ${f.file}:${f.line} - ${f.claim}`)
}

return {
  wave: 'code-drift',
  // TOOL-dTieredTribunal-3 S3 - this file returned NO lens information at all, which is not safer
  // than returning the wrong thing. The SURVIVING count, as an integer, matching its sibling.
  lensesRun: lensOut.length,
  lensesDead,
  skepticsDead,
  conflicts: conflictIds.size,
  duplicates,
  spurious,
  // TOOL-dTieredTribunal-3, closing-review D1 - ORDER MATTERS HERE and it was wrong. A dead
  // synthesis is the WORST outcome this function can report, so it is tested FIRST. Tested last, it
  // was reachable only when nothing else was degraded, which made the most serious note the least
  // reachable one. This unit's own demote-on-conflict rule makes `unverified.length` non-zero more
  // often, so the port had quietly narrowed the path to its own honest message.
  note: renderLivenessNote(
    deriveLiveness({ synth, lensesRun: LENSES.length - lensesDead, lensesDead, skepticsDead, unverified: unverified.length }),
    { synth, lensesRun: LENSES.length - lensesDead, lensesDead, skepticsDead, unverified: unverified.length },
  ),
  counts: {
    raw: indexed.length,
    confirmed: confirmed.length,
    partial: partial.length,
    refuted: refuted.length,
    unverified: unverified.length,
  },
  precision,
  severityCorrections: downgrades,
  report: synth && synth.path,
  summary: synth && synth.summary,
  confirmedTop: confirmed
    .filter((f) => f.severity === 'blocker' || f.severity === 'high')
    .map((f) => `[${f.severity}] ${f.file}:${f.line} — ${f.claim}`),
  unverifiedList: unverified.map((f) => `${f.file}:${f.line} — ${f.claim}`),
}

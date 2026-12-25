export const meta = {
  name: 'drift-audit-state',
  version: '1.43',
  description:
    "Drift audit Tier 1/2: are this repo's own records still true? Stale maps, stale memory, charter drift, work-state uncertainty, record-gate integrity. Project-agnostic; all repo facts arrive via args.",
  whenToUse:
    'Tier 1: narrow LENSES to the one Tier-0 signal that moved, plus the standing record-gate lens. Tier 2: run all five, sequentially after drift-audit-code (the concurrency cap is fleet-wide).',
  phases: [
    { title: 'Find', detail: 'primed lenses over the memory tree, charter and generated build index' },
    { title: 'Verify', detail: 'batched default-refute skeptics, keyed by integer index' },
    { title: 'Synthesize', detail: 'one pass -> report file' },
  ],
}

// gov:kit drift-audit@1.43
// --- bounded fan-out (inlined; workflow scripts cannot import) ------------
// BOTH THE CONCURRENCY CAP AND THE VERIFIER TOTAL ARE BARE LITERALS IN THE RENDER, and neither is
// caller-settable. The retired form bound each of them from an `<expr> || 5` fallback, which read as a
// constant to the guard and as a knob to the runtime — so a caller raised this harness's own agent
// count past the cap with every gate green. check-verifier-fanout.js RESOLVES the verify total and refuses that
// binder form outright; `CAP` is the agent limit, `runtime.agents-in-flight`, which the harness's own
// settings enforce (TOOL-dGroundRules-10).
// (The spelling itself is paraphrased here on purpose: the acceptance grep for it is repo-wide and
// would match the comment explaining it.)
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

// --- TOOL-dWellOiledMachine-971 — every text this script hands an agent, as `PROMPTS` -----------------------
// One `harness.drift-audit-state.<name>` section of the playbook kit's harness-prompt template per text and per
// fragment a text composes, its fixed lines the units of <prefix>/workflows/instructions.toml scoped to it, and
// rendered here by `render_playbook.py --render-scope messages` (TOOL-dWellOiledMachine-21 S4, S6), by the
// migration rule of TOOL-dWellOiledMachine-968. Edit a unit or a section, then re-render: never edit the region.
// The code below chooses a section and fills its slots; it holds no prompt prose (spec 968 R6). A value carried
// inside a line renders once more on its own line at its section's end (R3), and a fixed line no value or
// definition types carries one code span around one of its words (R4, F3). A value carried as whole lines
// between fixed text splits its text there, the later section passed in as the `rest` slot.
/* gov:harness-prompts */
const PROMPTS = {
  "harness.drift-audit-state.find": {
    "text": "\nYou are auditing the RECORDS of the repo at {repo}. Treat {base} as \"what ships\".\n\nTHE COMMISSIONING QUESTION: the owner reports that the build FEELS like it is drifting and its state\nis UNCERTAIN. This wave audits the repo's SELF-KNOWLEDGE: its memory tree at `{mem}/`, its charter\n`{charter}`, and the gates that police them. A repo whose own records are wrong cannot tell its\nowner what state it is in — that IS the reported symptom, so treat every record-vs-reality gap as a\nfirst-class finding.\n\nMEASURED BASELINES (already established; do not re-derive, DO interrogate/extend):\n{measured}\n{rest}\n{repo}\n{base}\n{mem}\n{charter}",
    "slots": [
      "measured",
      "rest",
      "repo",
      "base",
      "mem",
      "charter"
    ]
  },
  "harness.drift-audit-state.find-known": {
    "text": "\n`ALREADY` KNOWN — do not re-report as new:\n{by-design}\n{rest}",
    "slots": [
      "by-design",
      "rest"
    ]
  },
  "harness.drift-audit-state.find-leads": {
    "text": "\n`HEURISTIC` LEADS handed over by the orchestrator, each with its known failure mode. These are LEADS to\nre-derive, NOT findings. Do not repeat their numbers as fact:\n{heuristics}\n{rest}",
    "slots": [
      "heuristics",
      "rest"
    ]
  },
  "harness.drift-audit-state.find-rules": {
    "text": "\nEVIDENCE RULES (these decide whether your finding survives the skeptic):\n- Every finding needs a real line you actually opened, cited as the blob-pinned line <path>@<sha8>:<line> at the audited sha. Forward slashes only, no backslashes.\n- A \"stale record\" claim must show BOTH sides: what the record says, and what is actually true, each\n  with its own pinned line or command output. A one-sided claim will be refuted.\n- Distinguish three very different things and never conflate them:\n  (a) a record that is WRONG — says X, reality is not-X. The serious class.\n  (`b`) a record that is merely OLD but still true.\n  (c) an APPEND-ONLY record deliberately superseded by a later id, or one under an archive/ path.\n      That is the designed behaviour of a decision log and is NOT staleness. Reporting (c) as drift\n      will be refuted.\n- Quantify. \"Some specs are stale\" is worthless; \"N of M, here is the list\" is a finding.\n- Severity: blocker = actively misleads a session into wrong work, or breaks a gate; high = a session\n  would make a materially wrong decision from it; medium = real cost; low = tidy-up.\n\nCOST IS A VERDICT, AND THIS LENS HAS A BUDGET. Charter [cost]: every suite declares a wall-clock ceiling\nand one arriving without a ceiling reds by that fact. Yours is roughly 30 TOOL CALLS. If a question\ncannot be answered inside it, RECORD THE QUESTION AS UNANSWERED and move on — an unanswered question\non disk is worth more than a perfect one nobody ever receives.\n\nWRITE THE FILE FIRST, THEN APPEND. Create your writeup EARLY and incomplete, and add to it as you\nlearn. Do not hold the whole thing in your head and write at the end.\n\nWHY, and it is not hypothetical. A completeness lens on this exact harness ran 2 HOURS 10 MINUTES\nagainst siblings that finished in TWELVE, building end-to-end fixtures nobody asked it for. It was\nkilled with NOTHING on disk: 75 tool calls, zero durable output, and the whole workflow blocked\nbehind it because verify and synthesize cannot start until every lens returns. Had it written as it\nwent, two hours of real work would have survived instead of being discarded. Nothing here can\nenforce this — a script cannot time out its own agent — so it is a brief, and the brief is the only\ncontrol there is.\n\nOUTPUT: Write your full prose writeup (evidence, commands, per-finding detail, and any list too long\nfor the structured return) to {out}/wave2-<yourLensSlug>.md and return ONLY the structured object.\nKeep each structured field under ~300 chars.\nRequired keys on the returned object: lens, path, summary, findings.\nEach finding requires: file, line, severity, claim, impact, fix.\n\n\n{brief}\n{out}",
    "slots": [
      "brief",
      "out"
    ]
  },
  "harness.drift-audit-state.known-none": {
    "text": "(none `supplied`)",
    "slots": []
  },
  "harness.drift-audit-state.leads-none": {
    "text": "(none `supplied`)",
    "slots": []
  },
  "harness.drift-audit-state.lens-charter-drift": {
    "text": "LENS — DOES THE CHARTER STILL DESCRIBE THE REPO?\n`{charter}` is auto-loaded into EVERY session and its directives are binding, so a false sentence\nthere propagates into every future session's behaviour. It is the highest-leverage document here.\nRead ALL of it and verify every checkable factual assertion against the tree at {base}.\n - Any hand-kept INVENTORY in charter prose (a gate-leg list, a package list, a count) against its\n{rest}\n{charter}\n{base}",
    "slots": [
      "rest",
      "charter",
      "base"
    ]
  },
  "harness.drift-audit-state.lens-charter-drift-manifest": {
    "text": "   generated or authoritative source — start with `{manifest}`. A\n{rest}\n{manifest}",
    "slots": [
      "rest",
      "manifest"
    ]
  },
  "harness.drift-audit-state.lens-charter-drift-rest": {
    "text": "   `hand`-kept twin of a generated list is a recorded defect class; find every instance.\n - Every in-repo path the charter names: does it still exist?\n - Every command it prescribes: does it still work, and is it still the right one?\n - Do the charter and any SECONDARY governance doc (a kickoff manifest, a skill, a protocol file)\n   CONTRADICT each other? A session obeying the wrong one behaves wrongly, and the two documents\n   usually share no greppable token, so only reading both finds it.\n - User-facing docs: does each page name a control a reader can actually click? Is any page describing\n   `a` capability that never shipped or has been removed? Which shipped features have no page?",
    "slots": []
  },
  "harness.drift-audit-state.lens-charter-drift-source": {
    "text": "   `generated` or authoritative source. A\n{rest}",
    "slots": [
      "rest"
    ]
  },
  "harness.drift-audit-state.lens-map-truth": {
    "text": "LENS — IS THE MACHINE-VERIFIED LAYER STILL TRUE?\nIf this repo has a codebase map, dossier layer, or any artifact advertised as CI-verified, sessions are\ntold to TRUST IT OVER PROSE. That makes a false claim there far more dangerous than a false journal\nnote. Audit it:\n - Read the generator and the gate. Learn exactly what the ratchet DOES prove (usually: every\n   inventory key is claimed somewhere, and no claim names a deleted key) and what it does NOT (that\n   the surrounding PROSE is true; that a claim is non-redundant — multi-claim is typically legal).\n - `Then` sample dossiers for BUSY areas and check their prose against source. Name specific false\n   sentences with both pinned lines.\n - Every grace/backfill/exemption list: how big, what is still parked there, has it shrunk? A large\n   permanent baseline means the coverage gate is mostly excused.\n - If a shrink mechanism is documented, find its CALLERS. A grace list whose un-gracing command is\n   invoked by nothing is permanent, and any docstring promising \"no human remembering\" is false.\n - Which shipped features have NO entry at all? Undossiered features are invisible to the premise.",
    "slots": []
  },
  "harness.drift-audit-state.lens-memory-rot": {
    "text": "LENS — IS THE MEMORY TREE STILL TRUE, AND IS IT AFFORDABLE?\n - THE SPEC STATUS QUESTION (highest value). For each non-terminal spec (OPEN/SPECCED/BLOCKED/\n   INPROGRESS), determine whether its unit actually landed — cross-reference the generated build\n   index, the decision indexes, the backlog rows (the asks `gen_build_index.py --asks --json --all`\n   prints, or the backlog shards when its `mode` field says `shards`), and git\n   (`git log --grep=<id>`, and whether a named merge sha is an ancestor of {base}). Report the\n   REAL count whose header contradicts reality, with the list. A spec frozen mid-build is a named\n   rot class; a spec that shipped and still says SPECCED is the same class.\n - Which memory documents make claims now FALSE about the code at {base}? Sample the\n   highest-traffic notes and verify their concrete claims — paths, flags, commands, ports.\n - Does any CURRENT (non-archive) doc still instruct a session to use a RETIRED mechanism? That\n   actively misleads. An archived or explicitly-superseded doc doing so is by design.\n - `COST`: is the read path affordable? Measure what a session is actually told to read at DoR against\n   what it plausibly reads. A mandate nobody can follow is worse than a smaller one they would.\n - Indexes: is each within its declared byte/line budget? Are journals bounded or unbounded?\n{base}",
    "slots": [
      "base"
    ]
  },
  "harness.drift-audit-state.lens-record-gate-integrity": {
    "text": "LENS — CAN THE RECORD-POLICING GATES ACTUALLY FAIL? (the keystone — be ruthless)\nIf they cannot, every \"green\" above is meaningless and the drift the owner feels is invisible BY\nCONSTRUCTION. Do not assume; TEST.\n 1. Enumerate every check in the hygiene/record gate suite. For a sample, CONSTRUCT the minimal\n    violating input and verify the check actually reds. Report any check that is unreachable,\n    permanently satisfied, grandfathered into irrelevance, or gated on a date/path condition that no\n    longer selects anything. If a golden harness exists, check whether it covers every check or only\n    some — an uncovered check is one nobody has ever seen fail.\n 2. Distinguish SHAPE checks from TRUTH checks and count each. A check that a status token is spelled\n    legally is not a check that it is true. If nothing in the suite adjudicates truth, that gap is the\n    finding, and it is the mechanism behind every stale record above.\n 3. Date-gated or path-gated checks: what selects the population? If a session chooses the date or the\n    path, it chooses whether the check applies. Test whether the gate can be evaded.\n 4. Any ratchet or pin: is it pinned to a floor that is trivially met? Quantify how much of the\n    population is LOAD-BEARING versus excused.\n 5. Does the local gate suite run the same legs as CI? Twin enforcement points that no test compares\n    are a recorded defect class — and unifying on the form that silences a symptom trades a false\n    positive for a false NEGATIVE, so enumerate every state the predicate can see.\n 6. Is any gate currently RED at the tip of the shared default branch? A leg that always runs being\n    red at the tip is itself proof the full bar did not run at that push boundary.\nDemonstrate, do not assert — run the tool and show the output for every claim.",
    "slots": []
  },
  "harness.drift-audit-state.lens-work-state": {
    "text": "LENS — WHAT STATE IS THE WORK ACTUALLY IN? (the owner's literal question)\nThe GENERATED build index (`{mem}/LIVE.md` and `{mem}/ledger/<month>.md`) is the record of who\ntouched what. It is DERIVED from build front matter, so test it against git rather than trusting it.\n - For each build the index calls non-terminal: does git agree? Separate a record's BASE sha (\"off\n   `X`\") from its WORK shas — the base is an ancestor by construction and proves nothing, and\n   conflating them makes every record a false positive. Report the real count that contradicts git.\n - `The` inverse and more dangerous direction: work claimed as LANDED that is NOT an ancestor of\n   {base}, and work sitting on branches nobody tracks.\n - Say explicitly what is STRUCTURALLY UNKNOWABLE from this clone. Other nodes are other machines;\n   their landed work is visible, their working trees are not. An audit that pretends to see them is\n   worse than one that names the blind spot. Name the unknowables.\n - Do the branches and worktrees any record names still resolve? A pointer at a deleted worktree is\n   work nobody can resume. Be careful to judge only THIS node's paths.\n - `Is` the index still a byte-identical render of its source, or has someone hand-edited it?\n - The bottom line the owner needs: is there work that is BUILT, GATED, REVIEWED and simply LOST —\n   nobody merged it and no record accurately says so? Name it, or state plainly that there is none.\n{mem}\n{base}",
    "slots": [
      "mem",
      "base"
    ]
  },
  "harness.drift-audit-state.measured-none": {
    "text": "(`none` supplied — establish your own and show the command behind each number)",
    "slots": []
  },
  "harness.drift-audit-state.synthesis": {
    "text": "Synthesize a records/state drift audit of {repo} (ships at {base}) into ONE report at\n{out}/drift-audit-wave2-state.md.\n\nThe commissioning question was: are the records stale, and why does the project's state feel uncertain?\n\nWrite it so a tired reader has the answer in the first ten lines. Structure:\n1. Verdict up front: are the records trustworthy, and what is the single worst instance.\n2. THE STATE ANSWER — a plain-language statement of what state the work is actually in: how many\n   build records contradict git, what is built-but-unlanded, and what is structurally UNKNOWABLE from\n   this clone. The owner asked this directly; answer it directly and do not bury it.\n3. Severity-ordered table of CONFIRMED findings (id, severity, <path>@<sha8>:<line>, one-line claim).\n4. PARTIAL findings with the corrected severity beside the original.\n5. UNVERIFIED findings, listed explicitly — NOT refuted, NOT cleared. If the count is zero, say so and\n   explain why that is positive evidence rather than an absence of checking.\n6. Refuted findings, one line each.\n7. Gate integrity: can the record-policing gates actually fail? Say which were TESTED versus assumed.\n   Separate SHAPE checks from TRUTH checks and say whether anything adjudicates truth at all.\n8. Cross-cutting themes: the MECHANISM by which records go stale here, not the instances.\n9. A prioritized do-this-next list, cheapest-high-value first, each naming the file to touch.\n\nRules: every claim keeps its blob-pinned line, <path>@<sha8>:<line>. Do not soften or round. Do not invent findings not in the\ndata. Report precision and all five counts honestly. Where a number came from an orchestrator\nheuristic and was NOT re-derived, label it as such. Where findings contradict each other, surface the\ncontradiction rather than silently picking one — include a short contradictions appendix if there are\nseveral.\n\nReturn {path, summary} only — the prose goes in the file. Forward slashes in the path.\n\nDATA:\ncounts: raw {raw}, confirmed {confirmed}, partial {partial}, refuted {refuted}, unverified {unverified}, precision {precision}\nRUN INTEGRITY - state these in the report and do NOT describe this run as complete if any is non-zero:\nlenses {lenses-run}/{lenses} `returned`, {lenses-dead} DIED; skeptic batches {batches-run}/{batches} returned, {skeptics-dead} DIED; {spurious} spurious verdict(s) discarded, {duplicates} duplicate(s), {conflicts} contradictory verdict(s) demoted to unverified, {downgrades} severity correction(s).\nIf lenses died, the finding set is INCOMPLETE and a zero count is not evidence of absence. Say so where you would otherwise call a zero positive evidence.\nlens writeups: {lens-writeups}\njudged findings: {judged}\n{repo}\n{base}\n{out}\n{raw}\n{confirmed}\n{partial}\n{refuted}\n{unverified}\n{precision}\n{lenses-run}\n{lenses}\n{lenses-dead}\n{batches-run}\n{batches}\n{skeptics-dead}\n{spurious}\n{duplicates}\n{conflicts}\n{downgrades}\n{lens-writeups}\n{judged}",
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
  "harness.drift-audit-state.verify": {
    "text": "You are a DEFAULT-REFUTE skeptic auditing findings from a records/state drift audit of {repo}\n(ships at {base}). Your job is to REFUTE. Assume each finding is wrong until its evidence forces you\nto agree. Open the cited pinned line yourself and re-run the checks.\n\nRefute when ANY of these hold:\n- the cited pinned line does not say what the finding claims;\n- the record is APPEND-ONLY and was deliberately superseded by a later id — designed behaviour, not\n  staleness;\n- the document is under an archive/ path, or is explicitly marked SUPERSEDED/rotated;\n- the claim rests on an orchestrator HEURISTIC (with its stated failure mode) rather than on the\n  finder's own re-derivation;\n- a sha the finding calls a \"work sha\" is actually the row's BASE sha, an ancestor by construction;\n- the item is correctly grandfathered by an explicit date cutoff or exemption file;\n- the gate the finding calls vacuous CAN in fact fail — if you can construct a failing input, refute;\n- the claim is already recorded/backlogged and adds nothing new;\n- the impact does not follow even if the fact is true (cost asserted as correctness);\n- the finding is speculative, unquantified, or an aesthetic preference.\nMark \"partial\" when the fact is real but severity/impact is overstated; give the corrected severity in\nseverityCorrection.\n\nReturn ONE verdict per id below. Required keys: id (integer), verdict\n(confirmed|refuted|partial), reason. Optional: severityCorrection.\nEcho the id EXACTLY as an integer. Return every id in this batch, even if unsure — if you cannot reach\na judgement use \"partial\" and say why. Do not invent ids not in this batch.\n\nHEURISTICS the finders were given as leads, NOT findings:\n{heuristics}\n{rest}\n{repo}\n{base}",
    "slots": [
      "heuristics",
      "rest",
      "repo",
      "base"
    ]
  },
  "harness.drift-audit-state.verify-batch": {
    "text": "\nFINDINGS `BATCH` {batch}:\n{findings}\n{batch}",
    "slots": [
      "findings",
      "batch"
    ]
  },
  "harness.drift-audit-state.verify-known": {
    "text": "\n`ALREADY` KNOWN:\n{by-design}\n{rest}",
    "slots": [
      "by-design",
      "rest"
    ]
  },
  "harness.drift-audit-state.verify-known-none": {
    "text": "(none `supplied`)",
    "slots": []
  },
  "harness.drift-audit-state.verify-leads-none": {
    "text": "(none `supplied`)",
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
//   repo, base, outDir,                      // as in drift-audit-code
//   memoryRoot: "memory",                    // from .memory-tree.conf
//   charter: "AGENTS.md",                    // the file holding the binding rules + node registry
//   gateManifest: "{{TOOL_ROOT}}gate-legs.json",    // the generated/authoritative leg list, if any
//   measured: "Tier-0 numbers, to interrogate not re-derive",
//   heuristics: "any orchestrator heuristic handed over, WITH its known failure mode",
//   byDesign: "recorded/backlogged issues reviewers must NOT re-report",
//   lenses: ["map-truth","memory-rot","charter-drift","work-state","record-gate-integrity"],
//   workerType: "<agent type>",            // the type every SKEPTIC batch spawns as; absent -> the default
// }
const a = args || {}
const REPO = a.repo || '.'
const BASE = a.base || 'HEAD'
// TOOL-aMendedFleet-67 S3 - `workerType` routes the SKEPTIC batches only. A finder writes its
// writeup to outDir as it works, which is its deliverable and its durability control, and a
// read-only type holds no Write tool. Shape-checked before any spawn.
if (a.workerType !== undefined && (typeof a.workerType !== 'string' || !/^[A-Za-z][A-Za-z0-9_-]{0,63}$/.test(a.workerType)))
  throw new Error('drift-audit-state: `workerType` must be an agent type name matching ^[A-Za-z][A-Za-z0-9_-]{0,63}$. Got ' + JSON.stringify(a.workerType) + '.')
const skepticOpts = a.workerType ? { agentType: a.workerType } : {}
const OUT = a.outDir || `${REPO}/memory`
const MEM = a.memoryRoot || 'memory'
const CHARTER = a.charter || 'AGENTS.md'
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

const ALL_LENSES = [
  {
    slug: 'map-truth',
    label: 'find:map-truth',
    brief: renderHarnessPrompt('harness.drift-audit-state.lens-map-truth', {}),
  },
  {
    slug: 'memory-rot',
    label: 'find:memory-rot',
    brief: renderHarnessPrompt('harness.drift-audit-state.lens-memory-rot', { base: BASE }),
  },
  {
    slug: 'charter-drift',
    label: 'find:charter-drift',
    brief: renderHarnessPrompt('harness.drift-audit-state.lens-charter-drift', {
      charter: CHARTER,
      base: BASE,
      rest: a.gateManifest
        ? renderHarnessPrompt('harness.drift-audit-state.lens-charter-drift-manifest', {
            manifest: a.gateManifest,
            rest: renderHarnessPrompt('harness.drift-audit-state.lens-charter-drift-rest', {}),
          })
        : renderHarnessPrompt('harness.drift-audit-state.lens-charter-drift-source', {
            rest: renderHarnessPrompt('harness.drift-audit-state.lens-charter-drift-rest', {}),
          }),
    }),
  },
  {
    slug: 'work-state',
    label: 'find:work-state',
    brief: renderHarnessPrompt('harness.drift-audit-state.lens-work-state', { mem: MEM, base: BASE }),
  },
  {
    slug: 'record-gate-integrity',
    label: 'find:record-gate-integrity',
    brief: renderHarnessPrompt('harness.drift-audit-state.lens-record-gate-integrity', {}),
  },
]

// gov:fixed-verifiers — derived from the ALL_LENSES literal above; `.filter` cannot grow it, so the
// agent count stays the constant the source shows.
const LENSES = a.lenses && a.lenses.length ? ALL_LENSES.filter((L) => a.lenses.includes(L.slug)) : ALL_LENSES // gov:fixed-verifiers

phase('Find')
const finderResults = await boundedParallel(
  LENSES.map((L) => () =>
    agent(renderHarnessPrompt('harness.drift-audit-state.find', {
      repo: REPO,
      base: BASE,
      mem: MEM,
      charter: CHARTER,
      measured: a.measured || renderHarnessPrompt('harness.drift-audit-state.measured-none', {}),
      rest: renderHarnessPrompt('harness.drift-audit-state.find-leads', {
        heuristics: a.heuristics || renderHarnessPrompt('harness.drift-audit-state.leads-none', {}),
        rest: renderHarnessPrompt('harness.drift-audit-state.find-known', {
          'by-design': a.byDesign || renderHarnessPrompt('harness.drift-audit-state.known-none', {}),
          rest: renderHarnessPrompt('harness.drift-audit-state.find-rules', {
            out: OUT,
            brief: L.brief,
          }),
        }),
      }),
    }), { label: L.label, phase: 'Find', schema: FINDING_SCHEMA })
  ),
  CAP
)

const lensOut = finderResults.filter(Boolean)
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
const batches = indexed.length ? chunk(indexed, Math.ceil(indexed.length / MAX_VERIFIERS)) : [] // gov:fixed-verifiers
const verdictBatches = await boundedParallel(
  batches.map((b, bi) => () =>
    agent(renderHarnessPrompt('harness.drift-audit-state.verify', {
      repo: REPO,
      base: BASE,
      heuristics: a.heuristics || renderHarnessPrompt('harness.drift-audit-state.verify-leads-none', {}),
      rest: renderHarnessPrompt('harness.drift-audit-state.verify-known', {
        'by-design': a.byDesign || renderHarnessPrompt('harness.drift-audit-state.verify-known-none', {}),
        rest: renderHarnessPrompt('harness.drift-audit-state.verify-batch', { batch: bi + 1, findings: JSON.stringify(b, null, 1) }),
      }),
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
// TOOL-aScouredKit-9 - the AGGREGATE its sibling drift-audit-code.js has had since 1.4. The
// per-finding `severityCorrection` already reaches the synthesis writer, because `judged` is
// serialized wholesale into that prompt; what was missing is the number an operator reads WITHOUT
// opening the report. A run where every finding was downgraded and a run where none was looked
// identical on this line.
const downgrades = judged.filter((f) => f.verdict === 'partial' && f.severityCorrection).length
log(
  `Verify: ${confirmed.length} confirmed, ${partial.length} partial, ${refuted.length} refuted, ` +
    `${unverified.length} UNVERIFIED, precision ${precision === null ? 'n/a' : precision.toFixed(2)}`
)

phase('Synthesize')
const synth = await agent(renderHarnessPrompt('harness.drift-audit-state.synthesis', {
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
    label: 'synth:state-drift',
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
  wave: 'state-drift',
  // TOOL-dTieredTribunal-3 S3 - the SURVIVING count, not the CONFIGURED set. This returned
  // `LENSES.map((L) => L.slug)`, so a dead lens was invisible to the caller. BREAKING: an array
  // becomes an integer. The survivor IDENTITIES are not derivable here - `r.lens` is agent-typed
  // free text and `filter(Boolean)` has already destroyed the index alignment - so they are not
  // returned under any key rather than guessed at.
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

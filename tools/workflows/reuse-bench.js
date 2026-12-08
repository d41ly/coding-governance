// reuse-bench.js — aScoutedSeam's benchmark re-run with the shipped reuse scout (TOOL-dLinkedLibrary-2 S11).
//
// ONE gov-reuse-scout agent per case, over the case's tree and its house index, up to five cases per call,
// as the M1c arm ran them: the caller builds the trees and indexes first with the codebase-map kit's
// `house_index.py --bench`, hands each case's paths in `args.cases`, and calls this script once per batch of
// five ids. The fan is the five-slot literal below, so the agent count per call is visible in the source.
//
// THE SCRIPT RETURNS THE RESULTS AND WRITES NOTHING: a workflow script holds no filesystem. The return is
// `{ <case id>: { needs, sketch, census, seams, constraints, unmet } }`, the `scouted-seam` shape the
// workflows kit's `replay_scorer.py` grades (a `seams` list per case); the caller merges each batch under one
// arm key into the results file the build commits and scores with `--experiment`.
//
// Gov-only: `kit.toml` withholds it from installs with a `project-owned` row, and it spells no path.
export const meta = {
  name: 'reuse-bench',
  description:
    'Re-runs the reuse benchmark with the shipped gov-reuse-scout: one agent per case over its tree and house index, up to five cases per call. Returns the scouted-seam results; the caller writes them.',
  phases: [{ title: 'Scout', detail: 'one gov-reuse-scout agent per case, bounded fan-out' }],
}

async function boundedParallel(thunks, cap = 5) {
  const out = []
  for (let i = 0; i < thunks.length; i += cap)
    out.push(...(await parallel(thunks.slice(i, i + cap)))) // gov:bounded-fanout
  return out
}

// ARGS ARRIVE AS A STRING even when the caller hands JSON: parse first, validate second.
let cfg = args
if (typeof cfg === 'string') {
  try {
    cfg = JSON.parse(cfg)
  } catch (e) {
    throw new Error('reuse-bench: args must be JSON carrying cases and ids; could not parse the string given (' + e.message + ')')
  }
}
if (!cfg || typeof cfg !== 'object' || !cfg.cases || !Array.isArray(cfg.ids)) {
  throw new Error('reuse-bench: args must carry `cases` ({id: {repo, tree, index, prompt}}) and `ids` (at most five)')
}
if (cfg.ids.length > 5) throw new Error('reuse-bench: at most five ids per call; got ' + cfg.ids.length)
for (const id of cfg.ids) {
  const c = cfg.cases[id]
  if (!c || !c.tree || !c.index || !c.prompt || !c.repo) {
    throw new Error('reuse-bench: case ' + id + ' must carry repo, tree, index and prompt; refusing to scout without its house index')
  }
}

const SEAMS = {
  type: 'object', required: ['needs', 'sketch', 'seams', 'constraints', 'unmet'],
  properties: {
    needs: { type: 'array', items: { type: 'string' } },
    sketch: { type: 'array', items: { type: 'string' } },
    census: { type: 'array', items: { type: 'string' } },
    seams: { type: 'array', items: { type: 'object', required: ['repo', 'path', 'symbol', 'binding', 'need', 'how', 'evidence'], properties: {
      repo: { type: 'string' }, path: { type: 'string' }, symbol: { type: 'string' },
      binding: { type: 'string', enum: ['MUST', 'SHOULD'] }, need: { type: 'string' },
      how: { type: 'string' }, evidence: { type: 'string' }, not: { type: 'string' } } } },
    constraints: { type: 'array', items: { type: 'object', required: ['path', 'rule', 'how'], properties: {
      path: { type: 'string' }, rule: { type: 'string' }, how: { type: 'string' } } } },
    unmet: { type: 'array', items: { type: 'string' } },
  },
}

function renderPrompt(c) {
  const trees = 'PRIMARY TREE (' + c.repo + '): ' + c.tree + (c.core_tree ? '\nHOST CORE TREE (incms, the platform this package installs into): ' + c.core_tree : '')
  return [
    'You scout one request that has not been specced yet. Your output binds whoever specs and builds it, so precision matters as much as recall.',
    trees,
    'Work ONLY inside the tree(s) above, read-only. Never read any other checkout, and never consult git history beyond the tree HEAD: you stand at the moment the request arrived.',
    'THE HOUSE INDEX was generated from the tree(s) before you started: ' + c.index + '. Read it whole before any search and follow its `## Steps` in order. Do not run house_index.py again.',
    'THE REQUEST:\n"""' + c.prompt + '"""',
    'OUTPUT. needs: the request\'s needs, implied ones included. sketch: the components a builder would write. census: one `<choice>: <majority> (<n> of <m>)` line per shared choice, or empty. seams: at most 12, best first, each an EXISTING implementation of a need or a sketched component, with repo, path (repo-relative), symbol (the exact name), binding (MUST where writing new code instead would be a defect, else SHOULD), need, how (the call, prop or extension point), evidence (the file and line you read) and, optionally, not (the stale copy or lure not to use). constraints: at most 5 rules that will constrain the build. unmet: the needs nothing fits, each with what you searched.',
  ].join('\n\n')
}

const SLOTS = [0, 1, 2, 3, 4]
const results = await boundedParallel(SLOTS.map((s) => () => {
  const id = cfg.ids[s]
  if (!id) return Promise.resolve(null)
  return agent(renderPrompt(cfg.cases[id]), { label: 'reuse-bench' + (cfg.tag ? '-' + cfg.tag : '') + ':' + id, phase: 'Scout', schema: SEAMS, agentType: 'gov-reuse-scout', ...(cfg.effort ? { effort: cfg.effort } : {}) })
}), 5)
const out = {}
SLOTS.forEach((s) => { if (cfg.ids[s]) out[cfg.ids[s]] = results[s] })
return out

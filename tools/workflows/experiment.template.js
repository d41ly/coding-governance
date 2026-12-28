// experiment.js — the research harness and the one experiment factory (TOOL-dIndexedDesign-5).
//
//   args: { mode: 'research', slug, unit, question, brief?, ids?, repo?, roles, efforts }
//   args: { mode: 'experiment', slug, unit, table, cases, heldOut?, resultsPath?, roles, efforts }
//
// `research` spawns one researcher and returns its record's text. `experiment` runs an entry's
// `[workflow.experiment]` table: one subject agent per blind case for each run of each `reruns` key, every variant
// on one schema, then a scorer's manifest or one blind judge per case. `table` is what the roles kit's
// `handoff.py experiment-args` prints and `cases` what `replay_scorer.py --blind` beside this file prints. It
// writes nothing, and no agent it spawns has a write class: the caller writes and commits what it returns.

// THE TOTAL IS THE TABLE'S AND THE WIDTH IS THIS FILE'S. A run is the cases times the sum of `reruns`, committed
// before it starts, so no verify-stage total applies. The fan-out check judges an `agent()` it sees under an
// iteration and does not see the call sites of `runSpawn`, so nothing but that table bounds the count; `fan`, never
// above the agent limit, bounds how many run at once. WHAT IT DOES NOT CHECK: that an agent with a shell read
// nothing beyond its prompt, that an answer fits `## Returns`, or that the table is right.

export const meta = {
  name: 'experiment',
  description:
    'Runs one researcher over a question, or one pre-registered experiment over blind cases: variants on one schema, bounded fan-out, a scorer manifest or a blind judge. Returns the text and data; the caller writes them.',
  phases: [
    { title: 'Research', detail: 'one researcher, research mode' },
    { title: 'Subjects', detail: 'one agent per case and run, bounded fan-out' },
    { title: 'Judge', detail: 'one blind judge per case, where the table names one' },
  ],
}

// The fan-out block of the build harness's template, copied since a workflow script cannot import.
async function boundedParallel(thunks, cap = {{FANOUT_CAP}}) {
  const out = []
  for (let i = 0; i < thunks.length; i += cap)
    out.push(...(await parallel(thunks.slice(i, i + cap)))) // gov:bounded-fanout
  return out
}

// An argument a command printed, parsed where it arrived as a string.
function parseLine(value, name) {
  if (typeof value !== 'string') return value
  try {
    return JSON.parse(value)
  } catch (e) {
    throw new Error('experiment: `' + name + '` is a string that is no JSON (' + e.message + ')')
  }
}
// Refuses the run, naming why.
function check(ok, why) {
  if (!ok) throw new Error('experiment: ' + why)
}
// True for a plain object.
const checkMap = (v) => !!v && typeof v === 'object' && !Array.isArray(v)

const cfg = parseLine(args, 'args')
check(checkMap(cfg), 'args must be an object carrying `mode`, `slug` and `unit`')
check(cfg.mode === 'research' || cfg.mode === 'experiment', '`mode` must be `research` or `experiment`, got ' + JSON.stringify(cfg.mode))
// Each lands in an agent's label and in a record's header line, so a blank or a space would forge a second field.
for (const key of ['slug', 'unit'])
  check(typeof cfg[key] === 'string' && /^\S+$/.test(cfg[key]), '`' + key + '` must be one word, got ' + JSON.stringify(cfg[key]))
const roles = cfg.roles === undefined ? {} : cfg.roles
const efforts = cfg.efforts === undefined ? {} : cfg.efforts
check(checkMap(roles) && checkMap(efforts), '`roles` and `efforts` must be the objects `handoff.py harness-args experiment` and `handoff.py stage-efforts <workflow>` print')

// An agent's label, `<slug> · <unit> · <stage>`.
function renderAgentLabel(stage) {
  return [cfg.slug, cfg.unit, stage].join(' · ')
}
// The one spawn of this file. `effort` left undefined runs at the agent type's own level.
function runSpawn(prompt, stage, type, effort, title) {
  return agent(prompt, Object.assign({ label: renderAgentLabel(stage), phase: title, agentType: type }, effort ? { effort: effort } : {}))
}

if (cfg.mode === 'research') {
  check(typeof cfg.question === 'string' && cfg.question.trim(), 'research mode needs `question`')
  const ids = cfg.ids === undefined ? [cfg.unit] : [].concat(cfg.ids)
  check(ids.length && ids.every((id) => typeof id === 'string' && /^\S+$/.test(id)), '`ids` must be the unit ids the record serves, got ' + JSON.stringify(cfg.ids))
  phase('Research')
  const said = await runSpawn(
    [
      ...(cfg.repo ? ['The repository is at ' + cfg.repo + '.'] : []),
      '## Question\n\n' + cfg.question.trim(),
      ...(cfg.brief ? ['## Brief\n\n' + String(cfg.brief).trim()] : []),
      'Where a candidate\'s losing test is an experiment, name the workflow entry that runs it, or say that none does.',
    ].join('\n\n'),
    'researcher',
    roles.researcher || 'gov-researcher',
    efforts.researcher,
    'Research',
  )
  if (said === null || said === undefined) {
    log('the researcher returned nothing, so there is no record to write')
    return { mode: 'research', record: null }
  }
  const text = typeof said === 'string' ? said.trim() : JSON.stringify(said, null, 2)
  return {
    mode: 'research',
    record: ['**Serves:** research ' + ids.join(' '), '**Caused-by:** ' + cfg.unit, '', 'kind: research-return', '', text, ''].join('\n'),
  }
}

// ---- experiment mode: every refusal before the first spawn.
const entry = parseLine(cfg.table, 'table')
const cases = parseLine(cfg.cases, 'cases')
check(checkMap(entry) && checkMap(entry.table) && checkMap(entry.stages) && checkMap(entry.blocks), '`table` must be the line `handoff.py experiment-args <workflow>` prints, holding `table`, `stages` and `blocks`')
const table = entry.table
check(Array.isArray(table.variants) && table.variants.length && checkMap(table.reruns), 'the table must hold `variants` and `reruns`')
check(!!table.scorer !== !!table.judge, 'the table must name exactly one of `scorer` and `judge`')
check(Number.isInteger(table.fan) && table.fan >= 1 && table.fan <= {{FANOUT_CAP}}, '`fan` must be an integer from 1 to {{FANOUT_CAP}}, the agent limit, got ' + JSON.stringify(table.fan))
check(Array.isArray(cases) && cases.length, '`cases` must be the non-empty list `replay_scorer.py --blind` prints')
const seen = new Set()
for (const c of cases) {
  check(checkMap(c) && typeof c.id === 'string' && c.id && checkMap(c.input), 'every case must hold a string `id` and an object `input`, got ' + JSON.stringify(Object.keys(c || {})))
  const extra = Object.keys(c).filter((k) => k !== 'id' && k !== 'input')
  check(!extra.length, 'case ' + c.id + ' carries ' + extra.join(', ') + ', and a case holds `id` and `input` alone, since any other key could hand a subject the answer')
  check(!seen.has(c.id), 'case ' + c.id + ' appears twice')
  seen.add(c.id)
}
for (const name of table.variants) check(typeof entry.blocks[name] === 'string', 'no block for the variant ' + name)
check(typeof entry.blocks.Returns === 'string', 'no `Returns` block, so the variants have no one schema')
// The stage's role is the entry's own. The spawn guard admitted the call on `roles`, so one naming another refuses.
for (const key of table.judge ? ['subject', 'judge'] : ['subject']) {
  check(typeof entry.stages[key] === 'string', 'the entry has no `' + key + '` stage')
  check(roles[key] === undefined || roles[key] === entry.stages[key], '`roles.' + key + '` is ' + roles[key] + ', and the entry runs that stage as ' + entry.stages[key])
}

// `{variant: [level, ...]}` in the order `reruns` lists its keys, a key whose variant is unlisted refused.
const levels = {}
for (const key of Object.keys(table.reruns)) {
  const dot = key.lastIndexOf('.')
  const variant = key.slice(0, dot)
  check(table.variants.includes(variant), 'the reruns key ' + key + ' names the variant ' + variant + ', which `variants` does not list')
  check(Number.isInteger(table.reruns[key]) && table.reruns[key] >= 1, 'the reruns of ' + key + ' must be an integer of at least 1')
  levels[variant] = (levels[variant] || []).concat(key.slice(dot + 1))
}

// THE ARMS, `<variant>@<level>#<k>`, each one differing from its base in one key: a later run from the first by
// `rerun`, another variant from the first variant at its level by `variant`, and a level the first variant does
// not run from the same variant's first shared level by `effort`. A variant sharing no level has no such base.
function deriveArms() {
  const first = table.variants[0]
  const arms = []
  for (const variant of table.variants) {
    const mine = levels[variant] || []
    const shared = mine.find((level) => (levels[first] || []).includes(level))
    check(shared !== undefined, 'the variant ' + variant + ' runs at no level the first variant, ' + first + ', runs at, so no arm of it differs from a base in one key')
    for (const level of mine) {
      const root = variant + '@' + level + '#1'
      const base = variant === first ? (level === mine[0] ? null : first + '@' + mine[0] + '#1')
        : levels[first].includes(level) ? first + '@' + level + '#1' : variant + '@' + shared + '#1'
      for (let k = 1; k <= table.reruns[variant + '.' + level]; k++)
        arms.push({ name: variant + '@' + level + '#' + k, base: k === 1 ? base : root, settings: { variant: variant, effort: level, rerun: k }, dispatched: cases.length })
    }
  }
  return arms
}

// An answer as a JSON object, one whole-answer fence taken off, else null: never retried, so it counts unparsed.
function parseAnswer(said) {
  if (checkMap(said)) return said
  const bare = String(said === null || said === undefined ? '' : said).trim().replace(/^```(?:json)?[ \t]*\n([\s\S]*?)\n```$/, '$1')
  try {
    const got = JSON.parse(bare)
    return checkMap(got) ? got : null
  } catch (e) {
    return null
  }
}
// The case as a prompt carries it: its `input` alone.
function renderCaseBlock(c) {
  return '## Case\n\n```json\n' + JSON.stringify(c.input, null, 2) + '\n```'
}
const returnsBlock = '## Returns\n\n' + entry.blocks.Returns.trim()

const arms = deriveArms()
const width = Math.min(table.fan, {{FANOUT_CAP}})
const runs = []
for (const arm of arms) for (const c of cases) runs.push({ arm: arm, c: c })
log(arms.length + ' arm(s) over ' + cases.length + ' case(s): ' + runs.length + ' subject agent(s), ' + width + ' at a time')

phase('Subjects')
const answers = await boundedParallel(runs.map((r) => () => runSpawn(
  [entry.blocks[r.arm.settings.variant].trim(), returnsBlock, renderCaseBlock(r.c)].join('\n\n'),
  'subject:' + r.arm.name + ':' + r.c.id, entry.stages.subject, r.arm.settings.effort, 'Subjects')), width)
const results = {}
runs.forEach((r, i) => {
  results[r.arm.name] = results[r.arm.name] || {}
  results[r.arm.name][r.c.id] = parseAnswer(answers[i])
})
for (const arm of arms) {
  const unparsed = cases.length - Object.values(results[arm.name]).filter(Boolean).length
  log('parsed ' + arm.name + ': ' + (arm.dispatched - unparsed) + ' of ' + arm.dispatched + ', ' + unparsed + ' unparsed')
}

if (table.scorer) {
  const manifest = { instance: table.scorer, cases: table.cases, arms: arms }
  if (cfg.resultsPath) manifest.results = cfg.resultsPath
  if (cfg.heldOut) manifest.heldOut = cfg.heldOut
  return { mode: 'experiment', results: results, manifest: manifest }
}

// THE BLIND JUDGE. A case's labels are the arms rotated by its index, so no arm holds one label, or one place in
// the prompt, on every case; the key leaves in the return and never in a prompt.
const labelKey = {}
cases.forEach((c, i) => {
  labelKey[c.id] = {}
  arms.forEach((_arm, j) => { labelKey[c.id]['L' + (j + 1)] = arms[(i + j) % arms.length].name })
})
phase('Judge')
const verdicts = await boundedParallel(cases.map((c) => () => runSpawn(
  [
    'Judge each labelled answer to the case below against the case and the shape the answers owed. The labels say nothing about where an answer came from.',
    returnsBlock.replace('## Returns', '## The shape owed'),
    renderCaseBlock(c),
    '## Answers\n\n' + Object.keys(labelKey[c.id]).map((label) => '### ' + label + '\n\n```json\n' + JSON.stringify(results[labelKey[c.id][label]][c.id], null, 2) + '\n```').join('\n\n'),
    'Return one JSON object and nothing else, keyed by label, each value `{"score": <0 to 10>, "why": "<one sentence>"}`. A `null` answer scores 0.',
  ].join('\n\n'),
  'judge:' + c.id, entry.stages.judge, efforts.judge, 'Judge')), width)
const judged = {}
cases.forEach((c, i) => { judged[c.id] = parseAnswer(verdicts[i]) })
return { mode: 'experiment', results: results, arms: arms, labelKey: labelKey, judged: judged }

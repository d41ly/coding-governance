// plan-streams.js — the planning workflow: one planner groups a build's units into streams (TOOL-dIndexedDesign-15).
//
//   args: { repo, slug, when, roles: { planner }, efforts?: { planner } }
//
// `when` is the line `plan_streams.py when <slug>` printed, read by the caller, since this file reads no file: any
// other than one opening `run — ` returns `{ skipped }` and spawns nothing. The planner writes its record through
// `plan_streams.py write`, which refuses a plan that pairs two units whose write sets meet, so a return here is no
// verdict: `plan_streams.py check` is what a caller reads. WHAT IT DOES NOT CHECK: that the returned path exists.
export const meta = {
  name: 'plan-streams',
  description:
    'Runs one planner that groups the units of a build into streams several node units can take at once, and returns the stream-plan record it wrote or the findings that stood.',
  phases: [{ title: 'Plan', detail: 'one planner groups the units and writes the stream-plan record' }],
}

// The text handed to the planner, rendered by `render_playbook.py --render-scope messages` from the units scoped to
// `message.harness.plan-streams.planner`. Edit a unit, then re-render: never edit the region.
/* gov:harness-prompts */
const PROMPTS = {
  "harness.plan-streams.planner": {
    "text": "`Group` the units of the build {slug} into streams that several node units can take at once. The repository is at {repo}: run every command below from there.\nFirst run `{planner} context {slug}`. It prints a `unit` line per unit, with its declared order and its write set, a `meets` line per pair whose write sets meet, then one `foreign` line per other build whose write sets meet this build's, with its overlaps and the unacknowledged ones counted. Your plan cannot sequence another build's unit, so a `foreign` line is no finding, and a list cut short there costs you nothing.\nTwo units can run at once where they sit in two streams, whatever their orders, or in one stream at one `order`. So put two units a `meets` line names in ONE stream at different orders, and never let a unit whose write set is unknown run at once with another. Inside a stream keep the declared order. Plan every unit exactly once.\nWrite the plan to a scratch file outside the repository, one `[[stream]]` table per stream, holding `name = \"<one lower-case word>\"` and `units = [{ id = \"<unit id>\", order = <n> }]`, an entry per unit. Then run `{planner} write {slug} --from <that file>`. On a finding it writes nothing and prints a line for each: revise the plan and run it again, at most three times in all.\nReturn `outcome` `grouped` with `record`, the path on the last line a clean `write` printed, and in `reason` why the units group as they do. Where no run was clean, return `outcome` `probe` with no `record`, and in `reason` the lines the last run printed, one per line and unchanged.\n{repo}\n{slug}\n{planner}",
    "slots": [
      "repo",
      "slug",
      "planner"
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

// Refuses the run, naming why.
function check(ok, why) {
  if (!ok) throw new Error('plan-streams: ' + why)
}
// True for a plain object.
const checkMap = (v) => !!v && typeof v === 'object' && !Array.isArray(v)

let cfg = args
if (typeof cfg === 'string') {
  try {
    cfg = JSON.parse(cfg)
  } catch (e) {
    throw new Error('plan-streams: `args` is a string that is no JSON (' + e.message + ')')
  }
}
check(checkMap(cfg), '`args` must be an object carrying `repo`, `slug`, `when` and `roles`')
for (const key of ['repo', 'slug'])
  check(typeof cfg[key] === 'string' && cfg[key].trim(), 'args must carry an explicit `' + key + '`, got ' + JSON.stringify(cfg[key]))
check(/^\S+$/.test(cfg.slug), '`slug` must be one word, got ' + JSON.stringify(cfg.slug))
const roles = cfg.roles
const efforts = cfg.efforts === undefined ? {} : cfg.efforts
check(
  checkMap(roles) && Object.keys(roles).join() === 'planner' && typeof roles.planner === 'string' && roles.planner.trim(),
  'args must carry `roles` naming the one stage `planner`, as `handoff.py harness-args plan-streams` prints it, got ' + JSON.stringify(roles),
)
check(checkMap(efforts) && Object.keys(efforts).every((k) => k === 'planner'), '`efforts` may name the one stage `planner`, got ' + JSON.stringify(efforts))

if (typeof cfg.when !== 'string' || !cfg.when.startsWith('run — ')) {
  log('no planner was spawned: ' + (cfg.when === undefined ? 'the call carried no `when` line' : cfg.when))
  return { skipped: cfg.when === undefined ? 'the call carried no `when` line' : cfg.when }
}

phase('Plan')
const options = {
  label: [cfg.slug, 'streams', 'planner'].join(' · '),
  phase: 'Plan',
  agentType: roles.planner,
  schema: {
    type: 'object',
    required: ['outcome', 'reason'],
    properties: {
      outcome: { type: 'string' },
      record: { type: 'string' },
      reason: { type: 'string' },
      establishes: { type: 'array', items: { type: 'string' } },
    },
  },
}
if (efforts.planner) options.effort = efforts.planner
const said = await agent(
  renderHarnessPrompt('harness.plan-streams.planner', {
    repo: cfg.repo,
    slug: cfg.slug,
    planner: 'python {{MEMORY_TREE_DIR}}/plan_streams.py',
  }),
  options,
)
if (said && said.outcome === 'grouped' && said.record) return { record: said.record }
const lines = String((said && said.reason) || '').split(/\r?\n/).filter((line) => line.trim())
return { findings: lines.length ? lines : [said ? 'the planner returned no record and no reason' : 'the planner returned nothing'] }

// unit-harness-probe.js — the probe `tier2-review.test.sh` runs over the unit harness (TOOL-dWellOiledMachine-8 AC5).
//   node unit-harness-probe.js <unattended-unit.js>    prints one `ok` or `FAIL` line per arm
const fs = require('fs')
const src = fs.readFileSync(process.argv[2], 'utf8').replace(/^\s*export\s+const\s+meta\s*=/m, 'const meta =')
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
const base = { repo: '/tmp/r', slug: 'tBFix', unitId: 'A-tBFix-1', specPath: 's1', briefPath: 'b1', driver: 'bash d.sh',
  ground: 'G under /tmp/s', checklist: 'python g.py', scratch: '/tmp/s', mode: 'attended' }
const label = 'tBFix · A-tBFix-1 · build'
// Evaluates the whole harness with a stub `agent()` that counts its spawns, and returns that count, the labels and the result.
async function runUnit(extra, answer) {
  let spawned = 0
  const labels = []
  const runAgent = async (prompt, opts) => { spawned++; labels.push(opts && opts.label); return answer }
  try {
    const r = await new AsyncFunction('args', 'log', 'agent', 'phase', 'parallel', src)(Object.assign({}, base, extra), () => {}, runAgent, () => {}, null)
    return { r: r, spawned: spawned, labels: labels }
  } catch (e) { return { threw: e.message, spawned: spawned, labels: labels } }
}
;(async () => {
  const dead = await runUnit({}, null)
  const okDead = dead.r && dead.r.exit === 'deferred-platform' && dead.r.why === 'deferred-platform' &&
    dead.r.committed === false && dead.r.key === label && JSON.stringify(dead.r.pending) === JSON.stringify([label])
  console.log((okDead ? 'ok   ' : 'FAIL ') + 'DM8 AC5 a null agent() returns the deferral, why deferred-platform -> ' + JSON.stringify(dead.r || dead.threw))
  // TOOL-dWellOiledMachine-74 AC2 - the spawn's label is the unit label and the print of the args it was given:
  // a return kept under that one label is the result, and one kept under the same label and another print is not.
  const keyed = String(dead.labels[0] || '')
  // TOOL-dWellOiledMachine-90 S17 - the print is a segment before the stage, so the last segment is the bare stage.
  const print = keyed.split(' · ').pop() === 'build' ? (/^tBFix · A-tBFix-1 · #([0-9a-f]{8}) · build$/.exec(keyed) || [])[1] || '' : ''
  const renderKeyed = (p) => 'tBFix · A-tBFix-1 · #' + p + ' · build'
  const keptReturn = { committed: true, sha: 'abcdef1', why: '', summary: 'kept' }
  const kept = await runUnit({ returns: { [keyed]: keptReturn } }, { committed: false, why: 'spawned' })
  const okKept = !!print && kept.spawned === 0 && kept.r && kept.r.committed === true && kept.r.sha === 'abcdef1' && kept.r.summary === 'kept'
  console.log((okKept ? 'ok   ' : 'FAIL ') + 'DM8 AC5 / DM74 AC2 a return kept under the unit label and its input print spawns no agent and is the result -> ' + keyed + ', spawned ' + kept.spawned)
  const other = (print === '00000000' ? '11111111' : '00000000')
  const moved = await runUnit({ returns: { [renderKeyed(other)]: keptReturn, [label]: keptReturn } }, { committed: false, why: 'spawned' })
  const okMoved = !!print && moved.spawned === 1 && moved.labels[0] === renderKeyed(print) && moved.r && moved.r.why === 'spawned'
  console.log((okMoved ? 'ok   ' : 'FAIL ') + 'DM74 AC2 a return kept under the unit label and another print, or none, spawns exactly once, its print the segment before the stage -> ' + JSON.stringify(moved.labels))
})()

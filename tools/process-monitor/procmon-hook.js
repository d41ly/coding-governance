#!/usr/bin/env node
/**
 * procmon-hook — put the process monitor's verdict where a session actually reads it.
 *
 * gov:kit process-monitor@0.34
 *
 * Contract: memory/builds/aReapedSpinner/spec/2026-09-08-spec-TOOL-aReapedSpinner-5.md, and for the
 * owner half memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-6.md
 *
 * WHY A HOOK AT ALL. The kit's report is a command, and a command nobody runs is the state this
 * whole set of agents was in when the sweep found two spin loops 11.4 hours old. The verdict has to arrive
 * without being asked for.
 *
 * TWO HALVES, each reporting whatever the other does. The OWNER half, first: at SessionStart it runs
 * `tether.py register --watch`, and off the throttle it reads the heartbeat file of this session's
 * watcher, one state of a closed set, first match wins:
 *   undeclared  the conf assigns no PROCMON_OWNER_ key: one line at SessionStart, and nothing starts.
 *   young       no heartbeat yet, and a session record under a minute old: SILENT.
 *   missing     no heartbeat otherwise: one line, and registered again.
 *   unreadable  it does not parse, or lacks a key read here: one line, and registered again.
 *   off         its mode is off and it is at most three ticks old: one line; an older one is stale.
 *   stale       too old, or its process has ended: one line, and registered again.
 *   blind       a source could not be read, so nothing was counted or ended: one line naming it.
 *   fresh       found = ended + kept + unsure, each unsure process named; SILENT over zeros.
 *
 * The CENSUS half has THREE DISTINGUISHABLE STATES, and keeping them apart is the point:
 *   nothing flagged      -> SILENT. A "0 flagged" line on every window is the noise that gets a
 *                           hook removed, and a removed hook reports nothing at all.
 *   something flagged    -> a short list, each row with its pid, verdict and age.
 *   the monitor is broken-> ONE line naming the failure. Never silence: "nothing flagged" and
 *                           "the probe could not run" are different facts and this is the file
 *                           where they would otherwise become the same one.
 *
 * THE WINDOW IS SHARED by every session of the repository, the owner half's too: a busy sibling can
 * win it again and again, and this session's lost watcher is then reported late. What it left is ended
 * by any other live watcher either way.
 *
 * THE THROTTLE CHECK STARTS NO PROCESS. It runs on the overwhelming majority of tool calls, so the
 * early-exit path reads the conf and the `.git` pointer files, stats the stamp, and spawns neither
 * git nor a census. A census measured ~1.2s over a 320ms PowerShell floor; at the declared window
 * that is a fraction of a percent of a session's tool-call time, and paying it per call would not be.
 *
 * IT FAILS OPEN, ALWAYS. A monitoring fault may not block a tool call. Every path here exits 0.
 *
 * AND IT NEVER KILLS. Reporting and killing are separate authorities in this kit; the hook runs the
 * report path whatever `PROCMON_REAP_MODE` says. The watcher it starts may end what an ended owner
 * left, under `PROCMON_OWNER_MODE`.
 */
'use strict'

const { spawnSync } = require('child_process')
const fs = require('fs')
const path = require('path')

const DEFAULT_THROTTLE_S = 300
const CENSUS_BOUND_MS = 90000
const TETHER_BOUND_MS = 20000
// One deadline covers the run: the budget of the pack that serves the event, less this margin. Past the
// budget the dispatcher kills this hook, so nothing is said, no stamp is left and the next call pays the
// whole wait again (TOOL-aSparedStart-3). The margin covers what the dispatcher counts and this process's
// clock does not, its own start and the kill of a child, and then the end of the run.
const MARGIN_MS = 2000
// Below this a python start and a process-table read cannot both fit, so the child is not started.
const LEAST_CHILD_MS = 1000
const DEFAULT_BUDGET_MS = 10000 // what dispatch.js#readVerdict gives a pack that declares none
const YOUNG_S = 60
const NAMED_UNSURE = 8
const NAMED_BLIND = 3
const FIGURES = ['found', 'ended', 'kept', 'unsure', 'ended_total']
const SESSION_SHAPE = /^[A-Za-z0-9_-]{8,64}$/

function readInput() {
  try {
    return JSON.parse(fs.readFileSync(0, 'utf8')) || {}
  } catch {
    return {}
  }
}

function resolveRoot() {
  const fromEnv = process.env.CLAUDE_PROJECT_DIR || process.env.PROCMON_ROOT
  if (fromEnv && fs.existsSync(path.join(fromEnv, '.process-monitor.conf'))) return fromEnv
  let dir = process.cwd()
  for (let i = 0; i < 12; i += 1) {
    if (fs.existsSync(path.join(dir, '.process-monitor.conf'))) return dir
    const up = path.dirname(dir)
    if (up === dir) break
    dir = up
  }
  return null
}

function readThrottleSeconds(root) {
  try {
    const text = fs.readFileSync(path.join(root, '.process-monitor.conf'), 'utf8')
    const hit = /^PROCMON_THROTTLE_S=\s*"?(\d+)"?/m.exec(text)
    return hit ? Number(hit[1]) : DEFAULT_THROTTLE_S
  } catch {
    return DEFAULT_THROTTLE_S
  }
}

/** The `budget-ms` of the pack that serves this event, off the fragment beside this hook. Never throws. */
function readBudgetMs(sessionStart) {
  try {
    const name = sessionStart ? 'procmon-session.fragment.json' : 'procmon-hook.fragment.json'
    const budget = Number(JSON.parse(fs.readFileSync(path.join(__dirname, name), 'utf8'))['budget-ms'])
    return budget > 0 ? budget : DEFAULT_BUDGET_MS
  } catch {
    return DEFAULT_BUDGET_MS
  }
}

/**
 * The stamp lives in the git COMMON dir, for the reason `.unattended.conf` records about its own
 * lander marker: in a linked worktree `.git` is a FILE, so a tree-relative path fails outright.
 * It also makes the window shared across concurrent sessions on one repo, which is correct — the
 * standing population is shared too, and N sessions should not each pay for a census of it.
 * It is found by READING the `.git` pointer files — `gitdir:`, then `commondir` — the walk
 * `recall-opened.js#gitCommonDir` does, and never by spawning git: this runs on the throttled path,
 * which starts no process (TOOL-aMeasuredDrag-5). Any failure answers null, and a null stamp is
 * never throttled.
 */
function resolveStamp(root) {
  try {
    const dot = path.join(root, '.git')
    let common = dot
    if (!fs.statSync(dot).isDirectory()) {
      const m = /^gitdir:\s*(.+)$/m.exec(fs.readFileSync(dot, 'utf8'))
      if (!m) return null
      const gitdir = path.resolve(root, m[1].trim())
      const cd = path.join(gitdir, 'commondir')
      common = fs.existsSync(cd) ? path.resolve(gitdir, fs.readFileSync(cd, 'utf8').trim()) : gitdir
    }
    // Only under a common dir that EXISTS: writeStamp creates the stamp's parent, so a pointer
    // naming a missing path must not make the hook create one.
    return fs.statSync(common).isDirectory() ? path.join(common, 'procmon-stamp') : null
  } catch {
    return null
  }
}

function checkThrottled(stamp, windowS) {
  try {
    const age = (Date.now() - fs.statSync(stamp).mtimeMs) / 1000
    return age < windowS
  } catch {
    return false // no stamp yet: this is the first run, and it must not be throttled
  }
}

// The launcher names after PROCMON_PYTHON and GOV_PYTHON, in the order format-guard.js#PYTHON_LAUNCHERS tries them
// (TOOL-dWellOiledMachine-94 S20). ponytail: one split string, so no quoted launcher literal reads as a bare spawn.
const PYTHON_LAUNCHERS = 'python3 python py'.split(' ')

/**
 * spawnSync of `args` under the first python launcher that runs: PROCMON_PYTHON, GOV_PYTHON, then
 * PYTHON_LAUNCHERS. A launcher failing ENOENT or exiting 9009, the Microsoft Store stub's exit, is passed
 * over; any other outcome is the answer, and the last launcher's is returned where none ran.
 * Each child gets the smaller of `opts.timeout` and what is left until `deadline`, in ms of
 * `process.uptime()`, and `timeout` of the answer is the bound it had. With under LEAST_CHILD_MS left
 * nothing is started and the error is NO_TIME: spawnSync reads a timeout of 0 as no bound, and throws
 * on a negative or a fractional one.
 */
function runPython(args, opts, deadline) {
  const launchers = [process.env.PROCMON_PYTHON, process.env.GOV_PYTHON, ...PYTHON_LAUNCHERS]
    .filter((c) => typeof c === 'string' && c)
  let done
  for (const exe of launchers) {
    const timeout = Math.min(opts.timeout, Math.floor(deadline - process.uptime() * 1000))
    if (timeout < LEAST_CHILD_MS) return { error: { code: 'NO_TIME' } }
    done = spawnSync(exe, args, { ...opts, timeout, encoding: 'utf8' })
    done.timeout = timeout
    if (!((done.error && done.error.code === 'ENOENT') || done.status === 9009)) return done
  }
  return done
}

/** A bound as the seconds a line prints, cut to one decimal and never rounded up past the bound. */
function renderSeconds(ms) {
  return `${Math.floor(ms / 100) / 10} s`
}

/** Runs one verb of the tether.py beside this hook: "" or the first line of what went wrong. */
function runTether(root, args, deadline) {
  const tether = path.join(__dirname, 'tether.py')
  if (!fs.existsSync(tether)) return 'there is no tether.py beside this hook'
  const done = runPython([tether, ...args, '--root', root], {
    cwd: root,
    encoding: 'utf8',
    timeout: TETHER_BOUND_MS,
    stdio: ['ignore', 'ignore', 'pipe'],
  }, deadline)
  // The code and never the message: node spells the program it was given into it.
  if (done.error) {
    return done.error.code === 'ETIMEDOUT' ? `no answer within ${renderSeconds(done.timeout)}`
      : done.error.code === 'NO_TIME' ? 'no time was left to start it'
        : `python did not start (${done.error.code})`
  }
  const said = done.stderr.split('\n').map((l) => l.trim()).filter(Boolean)
  if (done.status !== 0) return said[0] || `exit ${done.status}`
  // `register` exits 0 over a watcher that did not start, having written the record.
  return said.find((l) => l.includes('watcher did not start')) || ''
}

function checkAlive(pid) {
  try {
    process.kill(pid, 0)
    return true
  } catch (err) {
    return err.code === 'EPERM'
  }
}

/** Every key the hook reads, in its type. A figure may be null only where the watcher says why. */
function checkHeartbeat(hb) {
  if (!hb || !Array.isArray(hb.blind) || !Array.isArray(hb.unsure_names)) return false
  const uncounted = hb.mode === 'off' || hb.blind.length > 0
  return Number.isInteger(hb.pid) && hb.pid > 0 && Number.isInteger(hb.tick) && hb.tick > 0
    && (typeof hb.mode === 'string' || hb.blind.length > 0)
    && FIGURES.every((k) => Number.isInteger(hb[k]) || (uncounted && hb[k] === null))
}

/**
 * `{ state, hb, age }` of the heartbeat of `session` under the registry `home`, spawning nothing.
 * ponytail: the age is the file's modification time and the pid is tested without its start, so a
 * reused pid reads as alive until three ticks have passed; `tether.py status` tests the start. And
 * YOUNG_S is three of the SHIPPED tick, since with no heartbeat there is no declared one to read.
 */
function readHeartbeat(home, session) {
  const beat = path.join(home, 'watch', `${session}.json`)
  let age = null
  let hb = null
  try {
    age = (Date.now() - fs.statSync(beat).mtimeMs) / 1000
    hb = JSON.parse(fs.readFileSync(beat, 'utf8'))
  } catch (err) {
    if (err.code === 'ENOENT') {
      const young = checkThrottled(path.join(home, 'sessions', `${session}.json`), YOUNG_S)
      return { state: young ? 'young' : 'missing', hb: null, age: null }
    }
  }
  let state = 'fresh'
  if (!checkHeartbeat(hb)) state = 'unreadable'
  else if (hb.mode === 'off' && age <= 3 * hb.tick) state = 'off' // an older one falls to the staleness test
  else if (age > 3 * hb.tick || !checkAlive(hb.pid)) state = 'stale'
  else if (hb.blind.length) state = 'blind'
  return { state, hb, age }
}

/** One heartbeat field as one bounded line of text. */
function renderField(value) {
  return String(value ?? '').replace(/\s+/g, ' ').slice(0, 200)
}

/** The lines one state prints. `again` is what registering again answered, "" being that it worked. */
function renderHeartbeat(state, hb, age, again) {
  const renderLine = (text) => [`process-monitor: ${text}`]
  const tried = again ? `; starting it again failed: ${again}` : '; started again'
  const loss = 'so what it leaves behind is not cleaned up'
  switch (state) {
    case 'undeclared':
      return renderLine('the owner cleanup is undeclared, no PROCMON_OWNER_ key is in .process-monitor.conf, '
        + 'so nothing a session leaves behind is found or ended')
    case 'missing':
      return renderLine(`no watcher for this session, ${loss}${tried}`)
    case 'unreadable':
      return renderLine(`the heartbeat of this session's watcher is unreadable, so nothing is known${tried}`)
    case 'off':
      return renderLine('the owner cleanup is off, by PROCMON_OWNER_MODE, so nothing is found or ended')
    case 'stale':
      return renderLine(`the watcher of this session is stale, its heartbeat ${Math.round(age)} s old, `
        + `${loss}${tried}`)
    case 'blind': {
      const more = hb.blind.length - NAMED_BLIND
      return renderLine(`BLIND, so nothing was counted or ended: ${
        hb.blind.slice(0, NAMED_BLIND).map(renderField).join(', ')}${more > 0 ? `, and ${more} more` : ''}`)
    }
    case 'fresh':
      break
    default:
      return []
  }
  const { found, ended, kept, unsure, unsure_names: names } = hb
  if (found !== ended + kept + unsure || unsure !== names.length) {
    return renderLine(`the watcher's counts do not add up: found ${found}, ended ${ended}, kept ${kept}, `
      + `unsure ${unsure}, and ${names.length} named`)
  }
  if (!found && !hb.ended_total) return []
  const out = renderLine(`found ${found} = ended ${ended} + kept ${kept} + unsure ${unsure} `
    + `(ended since the watcher started: ${hb.ended_total}, mode ${renderField(hb.mode)})`)
  for (const one of names.slice(0, NAMED_UNSURE)) {
    out.push(`  unsure ${renderField(one?.winpid)} ${renderField(one?.image)}: ${renderField(one?.why)}`)
  }
  if (names.length > NAMED_UNSURE) {
    const tether = path.join(__dirname, 'tether.py').split(path.sep).join('/')
    out.push(`  ${names.length - NAMED_UNSURE} more are left, all printed by: python ${tether} status`)
  }
  return out
}

/** The owner half: registers, reads the heartbeat, prints. It computes no count and ends nothing. */
function runOwnerHalf(root, stamp, input, sessionStart, deadline) {
  const writeLines = (lines) => lines.forEach((l) => process.stdout.write(`${l}\n`))
  // The presence of a key and never its value: `read_owner_conf` in tether.py is the one reader.
  const conf = fs.readFileSync(path.join(root, '.process-monitor.conf'), 'utf8')
  if (!/^\s*PROCMON_OWNER_/m.test(conf)) {
    if (sessionStart) writeLines(renderHeartbeat('undeclared', null, null, ''))
    return
  }
  const session = String(input.session_id || process.env.CLAUDE_CODE_SESSION_ID || '')
  if (!stamp || !SESSION_SHAPE.test(session)) {
    writeLines(['process-monitor: this session cannot be watched, it has no valid id or no git common dir'])
    return
  }
  const runRegister = () => runTether(root, ['register', '--watch', `--session=${session}`], deadline)
  // Once per run: a SessionStart that then finds no live watcher has already registered again.
  let again = sessionStart ? runRegister() : null
  const { state, hb, age } = readHeartbeat(path.join(path.dirname(stamp), 'procmon'), session)
  const lost = ['missing', 'unreadable', 'stale'].includes(state)
  if (lost && again === null) again = runRegister()
  if (!lost && again) {
    writeLines([`process-monitor: the watcher of this session could not be started: ${again}`])
  }
  writeLines(renderHeartbeat(state, hb, age, again))
}

function main() {
  const input = readInput()
  const sessionStart = input.hook_event_name === 'SessionStart'
  const root = resolveRoot()
  if (!root) return 0 // not adopted here; silence is correct

  const stamp = resolveStamp(root)
  const windowS = readThrottleSeconds(root)

  // SessionStart ignores the window deliberately: a fresh session inherits another session's stamp
  // and would otherwise report nothing, which is precisely how a two-day-old orphan goes unseen.
  if (!sessionStart && stamp && checkThrottled(stamp, windowS)) return 0

  const deadline = readBudgetMs(sessionStart) - MARGIN_MS
  try {
    runOwnerHalf(root, stamp, input, sessionStart, deadline)
  } catch (err) {
    const what = (err && (err.code || err.name)) || 'unknown failure'
    process.stdout.write(`process-monitor: the owner half could NOT run — ${what}\n`)
  }

  // The stamp is written AFTER the work, not before it. Written first, a crashing hook throttles
  // itself out of ever running again and the silence reads exactly like a clean tree.
  // Beside this hook, derived the way the remedy line below derives it (TOOL-aRepatriatedFork-2 S2).
  const census = runPython([path.join(__dirname, 'reap.py'), '--sweep', '--dry-run'], {
    cwd: root,
    encoding: 'utf8',
    timeout: CENSUS_BOUND_MS,
    env: { ...process.env, PROCMON_ROOT: root, PROCMON_REAP_MODE: 'report' },
  }, deadline)
  if (census.error || census.status !== 0) {
    const err = census.error
    const why = (err && err.code === 'ETIMEDOUT') || census.signal === 'SIGTERM'
      ? `the census did not answer within ${renderSeconds(census.timeout)}`
      : err && err.code === 'NO_TIME' ? 'no time was left to start the census'
        : err ? `python did not start (${err.code})`
          : (String(census.stderr || '').trim().split('\n')[0] || `exit ${census.status}`)
    // A named failure, never silence, and never a non-zero exit.
    process.stdout.write(`process-monitor: could NOT run — ${why}\n`)
    writeStamp(stamp)
    return 0
  }
  const out = census.stdout || ''
  writeStamp(stamp)

  const lines = out.split('\n').filter((l) => l.trim())
  const flagged = lines.filter((l) => /^(ORPHAN|SPIN|IDLE|UNKNOWN)\s/.test(l))
  if (!flagged.length) return 0 // SILENT on clean

  process.stdout.write(
    `process-monitor: ${flagged.length} process(es) past the declared ceiling and still running:\n`,
  )
  for (const l of flagged.slice(0, 8)) process.stdout.write(`  ${l}\n`)
  if (flagged.length > 8) process.stdout.write(`  ... and ${flagged.length - 8} more\n`)
  // DERIVED, never a literal: this kit sits wherever the adopter installed it, and a `tools/`
  // literal in shipped bytes prints a command that does not exist at another prefix.
  const rel = path.relative(root, path.join(__dirname, 'reap.py')).split(path.sep).join('/')
  process.stdout.write(
    `  reap them with: python ${rel} --sweep   (--dry-run to look first)\n`,
  )
  return 0
}

function writeStamp(stamp) {
  if (!stamp) return
  try {
    fs.mkdirSync(path.dirname(stamp), { recursive: true })
    fs.writeFileSync(stamp, String(Date.now()))
  } catch {
    /* a stamp we cannot write costs a repeated census, never a blocked tool call */
  }
}

module.exports = { readBudgetMs, readHeartbeat, renderHeartbeat }
if (require.main === module) process.exit(main())

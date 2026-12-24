#!/usr/bin/env node
/**
 * answered-calls — the roles kit's `PreToolUse` hook on `Read|Grep|Bash` (TOOL-dFurnishedOrders-6): a role agent's call
 * whose answer its work order already holds is refused, warned or recorded, as the policy key `roles.answered-calls`
 * says. Beside it, the parts TOOL-dFurnishedOrders-14 built: the read a tool call makes, the file ranges a rendered
 * work order hands, and the one matcher between them.
 *
 * WHAT IS JUDGED. A call whose payload `agent_type` names a role of `.claude/roles.json`, and whose agent transcript
 * opens with a work order carrying one `gov:handoff` marker. The main loop never is, nor an agent whose first record
 * cannot be read as a work order. An answered call is one of three (`checkAnsweredCall`): a read inside a handed
 * `blob:` range at the file's blob now, a `Read` of a whole method document whose slice the work order holds, and a
 * STATE_READERS command whose handed `cmd:` value still holds. A verifier's read of a range handed under a
 * `### <slot>` heading its role's `subject-reads` lists is its subject, and runs (TOOL-dFurnishedOrders-23). Of a group
 * entry, slots joined by `|`, only the first one the work order hands is (TOOL-dFurnishedOrders-32). So is a range
 * handed under `### input:code` to a role whose `verifies` names a class (TOOL-dFurnishedOrders-73). No renderer keys a
 * `subject-reads` slot by lines today, so that half of the exemption waits for one that does, as the method and state
 * classes wait for theirs.
 *
 * THE RECORD. One JSON line per decision in `<git common dir>/gov/answered-calls/<session_id>.jsonl`, which
 * `roles_lib.read_answered_calls` reads. A throw is a `hook-failed` line: below CLI 2.1.295, where a rule on an ungated
 * tool stays open when its hook fails, or where `AI_AGENT` names no version, the call then runs; from 2.1.295 the hook
 * exits 1 and `runtime.hook-failure` decides. An install with no hooks kit is no failure of this hook: nothing is
 * judged or recorded, one stderr line names the kit, and the call runs (TOOL-dFurnishedOrders-29 S20). A
 * `scratch-guard.js` that is there and does not load is one.
 *
 * Lines are 1-based and inclusive, counted over the LF-folded bytes, and a blob is the first 12 hex digits of the git
 * blob id of the same bytes, `spawn-guard.js`'s `deriveBlobId`, so a read and a handed key count one way on every
 * checkout. The fact grammar is that file's `FACT_RE`, and the shell readers are the hooks kit's `scanShellReads`,
 * reached through that file's loader; neither is spelled again here.
 *
 * WHAT IT DOES NOT SEE, each of which runs: a read through a program SHELL_READERS does not name; a compound command
 * or one that redirects its output; a PowerShell read; a `Read` with a `limit` past the last line, which asks for more
 * lines than a handed whole file holds; and a `Read` with no `limit`, read as one to the last line though the tool
 * stops at its own default. Every one errs toward running the call. So does a method slice the agent file
 * `.claude/agents/<role>.md` carries: the work order holds none of it, and the file on disk is not proof of the text
 * the running agent was started with. A hook killed before its catch runs records nothing.
 */
'use strict'

const fs = require('fs')
const path = require('path')
const { createHash } = require('crypto')
const { spawnSync } = require('child_process')
const { deriveBlobId, FACT_RE, loadScratchGuard } = require('./spawn-guard.js')

// The excerpt form of a `blob:` key, `roles_lib.BLOB_KEY_RE` with the same named groups.
const BLOB_KEY_RE = /^blob:(?<path>\S+)@(?<blob12>[0-9a-f]{12}):(?<lo>[0-9]+)-(?<hi>[0-9]+)$/
// A `cmd:` key, `roles_lib.derive_fact_key`'s: the argv joined by NUL and its output, each hashed to 12 hex digits.
const CMD_KEY_RE = /^cmd:(?<argv12>[0-9a-f]{12}):(?<out12>[0-9a-f]{12})$/
// A handed slice's heading under `### Method slices`, `roles_lib.render_slices_block`'s `handed` form.
const SLICE_HEAD_RE = /^#### (?<tag>\S+) — (?<path>\S+):[0-9]+-[0-9]+$/
// The bound on the policy read and on a state command's re-run, in milliseconds each.
const SPAWN_BOUND_MS = 5000
const ANSWERED_CALLS_KEY = 'roles.answered-calls'
// From this Claude Code version the harness acts on a failed hook; below it the call runs.
const FAIL_CLOSED_CLI = '2.1.295'
const RECORD_LINE_CAP = 1024
const RECORD_ID_RE = /^[A-Za-z0-9_-]{1,64}$/
// The state commands a handed value may answer, each a test of the words after `git`: read-only ones alone, since the
// hook runs a matched one again.
const STATE_READERS = [
  (w) => w[0] === 'rev-parse',
  (w) => w[0] === 'branch' && w.length === 2 && w[1] === '--show-current',
  (w) => w[0] === 'merge-base',
  (w) => w[0] === 'ls-files',
]

/**
 * The read the tool call of the hook payload <data> makes (S2): `{ path, blob12, lo, hi }`, `path` relative to the
 * checkout <root> with `/` separators and `blob12` the file's blob now, or null where the call reads no one file's
 * range. A `Read` is `offset`, 1 when absent, to `offset + limit - 1`, or to the last line; a `Grep` in `content` mode
 * over one file is the whole of it, with no `glob` and no `type`; a `Bash` command is what `scanShellReads` finds. A
 * path outside <root>, a directory, a missing file and an empty range are no read.
 */
function deriveCallRead(data, root) {
  const ti = (data && data.tool_input) || {}
  let file
  let span
  if (data.tool_name === 'Read') {
    const lo = ti.offset === undefined ? 1 : Math.max(1, Number(ti.offset))
    file = ti.file_path
    span = (n) => [lo, ti.limit === undefined ? n : lo + Number(ti.limit) - 1]
  } else if (data.tool_name === 'Grep') {
    if (ti.output_mode !== 'content' || ti.glob || ti.type) return null
    file = ti.path
    span = (n) => [1, n]
  } else if (data.tool_name === 'Bash') {
    const read = loadScratchGuard().scanShellReads(String(ti.command || ''))
    if (!read) return null
    file = read.file
    span = read.span
  }
  if (typeof file !== 'string' || file === '') return null
  let rel
  let buf
  try {
    const abs = path.resolve(data.cwd || root, loadScratchGuard().buildNativePath(file))
    // both ends through the native realpath, so a drive's or a name's case on Windows does not part one file from its key
    rel = path.relative(fs.realpathSync.native(root), fs.realpathSync.native(abs))
    if (rel === '' || path.isAbsolute(rel) || rel.split(path.sep)[0] === '..') return null
    buf = fs.readFileSync(abs, { encoding: null }) // the bytes: the blob id is taken over them
  } catch {
    return null // a directory, a missing file or one this process cannot read
  }
  const text = buf.toString('latin1')
  const [lo, hi] = span(text.split('\n').length - (text === '' || text.endsWith('\n') ? 1 : 0))
  if (!Number.isInteger(lo) || !Number.isInteger(hi) || lo < 1 || lo > hi) return null
  return { path: rel.split(path.sep).join('/'), blob12: deriveBlobId(buf), lo, hi }
}

/**
 * The file ranges a rendered work order's <text> hands (S4), this file's alone: one `{ key, path, blob12, lo, hi,
 * block, section }` per unfenced fact line keyed `blob:`, `block` the nearest `### ` heading above it
 * and `section` the nearest `## ` one, null where there is none. A `blob:` fact classed `claimed` is left out: only a
 * carried repair's is, and it hands a finding, not the lines its key names.
 */
function readHandedRanges(text) {
  const out = []
  let block = null
  let section = null
  for (const [, line] of loadScratchGuard().readUnfencedLines(String(text).replace(/\r/g, ''))) {
    if (line === null) continue
    if (line.startsWith('### ')) block = line.slice(4).trim()
    else if (line.startsWith('## ')) section = line.slice(3).trim()
    const f = FACT_RE.exec(line)
    const m = f && f.groups.class !== 'claimed' ? BLOB_KEY_RE.exec(f.groups.key) : null
    if (m) out.push({ key: f.groups.key, path: m.groups.path, blob12: m.groups.blob12, lo: Number(m.groups.lo), hi: Number(m.groups.hi), block, section })
  }
  return out
}

/**
 * The first entry of <handed>, readHandedRanges', that answers a read of lines <lo> to <hi> of <file> at the blob
 * <blob12> (S5), else null: the same path, the same blob and the whole read inside its lines. A partial overlap and a
 * moved file are not answered. `roles_lib.check_answered_range` is the same matcher, held to this one by one case table.
 */
function checkAnsweredRange(handed, file, blob12, lo, hi) {
  return handed.find((h) => h.path === file && h.blob12 === blob12 && h.lo <= lo && hi <= h.hi) || null
}

/**
 * The method slices a work order's <text> hands: `{ tag, path }` of each unfenced `#### <tag> — <path>:<lo>-<hi>`
 * heading under `### Method slices`. The `pointer` form is a `- ` line and hands no text, so it is none.
 */
function readHandedSlices(text) {
  const out = []
  let open = false
  for (const [, line] of loadScratchGuard().readUnfencedLines(String(text).replace(/\r/g, ''))) {
    if (line === null) continue
    if (/^#{1,3} /.test(line)) open = line.trim() === '### Method slices'
    const m = open ? SLICE_HEAD_RE.exec(line) : null
    if (m) out.push({ tag: m.groups.tag, path: m.groups.path })
  }
  return out
}

/**
 * The handed `cmd:` fact of <text> that answers the `Bash` payload <data>, `{ key, block }`, or null: one simple
 * STATE_READERS command, no redirect, prefix or assignment about it, whose argv hashes to the fact's, and whose output,
 * run again in the payload's `cwd`, hashes to the fact's too. A re-run that fails or overruns its bound answers nothing.
 */
function checkStateCall(data, text) {
  const sg = loadScratchGuard()
  const cs = sg.scanCommandHeads(String((data.tool_input || {}).command || ''), 0, { inline: true, reserved: true })
  if (cs.length !== 1 || cs[0].head !== 'git' || !/^git\s/.test(cs[0].text)) return null
  const argv = cs[0].argv
  if (!STATE_READERS.some((admits) => admits(argv.slice(1)))) return null
  const derive12 = (v) => createHash('sha256').update(v).digest('hex').slice(0, 12)
  const argv12 = derive12(argv.join('\0'))
  let block = null
  let out12 = null
  for (const [, line] of sg.readUnfencedLines(String(text).replace(/\r/g, ''))) {
    if (line === null) continue
    if (line.startsWith('### ')) block = line.slice(4).trim()
    const f = FACT_RE.exec(line)
    const m = f && CMD_KEY_RE.exec(f.groups.key)
    if (!m || m.groups.argv12 !== argv12) continue
    if (out12 === null) {
      const r = spawnSync('git', argv.slice(1), { encoding: 'buffer', cwd:sg.buildNativePath(data.cwd || process.cwd()), timeout: SPAWN_BOUND_MS, windowsHide: true })
      if (r.error || r.status !== 0) return null
      out12 = derive12(r.stdout)
    }
    if (m.groups.out12 === out12) return { key: f.groups.key, block }
  }
  return null
}

/** The session's Claude Code version from `AI_AGENT`, by the kickoff checker's rule: the field between
 * `claude-code_` and the next `_`, dashes as dots, two to four integers. '' where it names none. */
function readSessionCli(env) {
  const m = /^claude-code_([^_]*)/.exec((env && env.AI_AGENT) || '')
  const v = m ? m[1].replace(/-/g, '.') : ''
  return /^\d+(?:\.\d+){1,3}$/.test(v) ? v : ''
}

/** Whether the CLI <version> is at or above FAIL_CLOSED_CLI, compared number by number; false for ''. */
function checkFailClosedCli(version) {
  const have = version.split('.').map(Number)
  for (const [i, want] of FAIL_CLOSED_CLI.split('.').map(Number).entries()) {
    if ((have[i] || 0) !== want) return (have[i] || 0) > want
  }
  return true
}

/**
 * Append one decision to the session's record: <row>'s `role`, `item`, `verdict` and `anchor` beside the payload's ids
 * and tool, the line cut to RECORD_LINE_CAP bytes at its `anchor`. An id outside RECORD_ID_RE writes nothing.
 */
function writeAnsweredCall(data, top, row) {
  if (!RECORD_ID_RE.test(String(data.session_id)) || !RECORD_ID_RE.test(String(data.agent_id))) return
  const sg = loadScratchGuard()
  const common = sg.resolveCommonDir(sg.resolveToplevel(top))
  if (!common) throw new Error('no git common dir resolves for the record')
  let anchor = String(row.anchor).slice(0, RECORD_LINE_CAP)
  const renderLine = () => JSON.stringify({ utc: new Date().toISOString().replace(/\.\d+Z$/, 'Z'), agent_id: data.agent_id, role: row.role, item: row.item, tool: data.tool_name, verdict: row.verdict, anchor }) + '\n'
  while (anchor && Buffer.byteLength(renderLine()) > RECORD_LINE_CAP) anchor = anchor.slice(0, -1)
  const dir = path.join(common, 'gov', 'answered-calls')
  fs.mkdirSync(dir, { recursive: true })
  fs.appendFileSync(path.join(dir, `${data.session_id}.jsonl`), renderLine(), 'utf8')
}

/**
 * `roles.answered-calls` of the repository at <top>, asked of the policy kit's own reader in a process of its own. A
 * reader that is absent, fails, overruns its bound or prints another value throws.
 */
function readAnsweredPolicy(top) {
  const helper = loadScratchGuard().resolvePolicyHelper()
  if (!helper) throw new Error('no policy kit resolves, so roles.answered-calls is not read')
  const r = spawnSync(process.execPath, [helper, 'get', ANSWERED_CALLS_KEY, '--repo', top], { encoding: 'utf8', timeout: SPAWN_BOUND_MS, windowsHide: true })
  if (r.error || r.status !== 0) throw new Error(`roles.answered-calls is not read: ${r.error ? r.error.message : (r.stderr || '').trim() || `exit ${r.status}`}`)
  const v = r.stdout.trim()
  if (!['refuse', 'warn', 'record'].includes(v)) throw new Error(`roles.answered-calls reads ${JSON.stringify(v)}, none of refuse, warn and record`)
  return v
}

/**
 * Where the work order <text> answers the payload <data> of the index role <role>: `{ call, block, key }`, `call` the
 * call in words, or null where it runs. In order: a range handed under one of the role's subject slots, which runs; a
 * handed range; a whole method document whose slices are handed; a state command. The subject slots are those its
 * `subject-reads` lists, none where that is absent or no list of strings (TOOL-dFurnishedOrders-23 S2), and
 * `input:code` where its `verifies` is a non-empty list (TOOL-dFurnishedOrders-73 S1). A group entry `a|b` names one
 * slot, the first member with an unfenced `### ` heading in the order, whatever that block holds: `readHandedRanges`
 * would miss a subject handed as text and take the criterion beside it for the subject (TOOL-dFurnishedOrders-32 S3).
 */
function deriveAnswer(data, top, text, role) {
  const read = deriveCallRead(data, top)
  if (read) {
    const handed = readHandedRanges(text)
    const at = [read.path, read.blob12, read.lo, read.hi]
    const declared = role['subject-reads']
    let subjects = Array.isArray(declared) && declared.every((s) => typeof s === 'string') ? declared : []
    if (subjects.some((s) => s.includes('|'))) {
      const slots = new Set()
      for (const [, line] of loadScratchGuard().readUnfencedLines(String(text).replace(/\r/g, ''))) if (line !== null && line.startsWith('### ')) slots.add(line.slice(4).trim())
      subjects = subjects.map((s) => s.split('|').find((slot) => slots.has(slot)))
    }
    if (Array.isArray(role.verifies) && role.verifies.length) subjects = [...subjects, 'input:code']
    if (checkAnsweredRange(handed.filter((h) => subjects.includes(h.block)), ...at)) return null
    const call = `${data.tool_name} of ${read.path} lines ${read.lo}-${read.hi}`
    const hit = checkAnsweredRange(handed, ...at)
    if (hit) return { call, block: hit.block || hit.section || '-', key: hit.key }
    const ti = data.tool_input
    if (data.tool_name === 'Read' && ti.offset === undefined && ti.limit === undefined) {
      const tags = readHandedSlices(text).filter((h) => h.path === read.path).map((h) => h.tag)
      if (tags.length) return { call, block: 'Method slices', key: tags.join(', ') }
    }
    return null
  }
  const state = data.tool_name === 'Bash' ? checkStateCall(data, text) : null
  return state && { call: `Bash ${String(data.tool_input.command).trim()}`, block: state.block || '-', key: state.key }
}

/**
 * THE DECISION over one payload: `{ exit, text }`, the exit status and what stderr gets. No `agent_type`, no checkout,
 * a type the index does not name, no work order, not one marker and no answer each run the call and record nothing.
 * Every throw past the checkout is a `hook-failed` record, open or exit 1 by the session's CLI version.
 */
function checkAnsweredCall(data, env) {
  const run = { exit: 0, text: '' }
  const type = data && typeof data.agent_type === 'string' ? data.agent_type : ''
  if (!type || !['Read', 'Grep', 'Bash'].includes(data.tool_name)) return run
  let top = null
  let mark = { role: type, item: null }
  try {
    let sg
    try {
      sg = loadScratchGuard()
    } catch (e) {
      // Only the resolver's own refusal carries `receipt`; a guard that was found and threw does not.
      if (!e || !e.receipt) throw e
      return { exit: 0, text: `answered-calls: ${e.message}, so no call is judged\n` }
    }
    top = sg.resolveRoleRoot(data.cwd, env)
    if (!top) return run
    const index = sg.loadRoleIndex(top)
    if (index.state === 'broken') throw new Error(`${index.shown} ${index.why}`)
    if (index.state !== 'ok' || !Object.prototype.hasOwnProperty.call(index.roles, type)) return run
    const { text } = sg.readWorkOrderText(data)
    const marks = text ? sg.extractHandoffMarker(text) : []
    if (marks.length !== 1) return run
    mark = marks[0]
    const hit = deriveAnswer(data, top, text, index.roles[type])
    if (!hit) return run
    const value = readAnsweredPolicy(top)
    const writeVerdict = (verdict) => writeAnsweredCall(data, top, { role: mark.role, item: mark.item, verdict, anchor: `${hit.block} ${hit.key}` })
    if (value === 'refuse') {
      writeVerdict('refused')
      return { exit: 2, text: sg.loadMessages().renderRefusal('hooks.answered-calls.answered-call', { call: hit.call, block: `### ${hit.block}`, key: hit.key }, __dirname) }
    }
    writeVerdict(value === 'warn' ? 'warned' : 'recorded')
    return value === 'warn' ? { exit: 0, text: `answered-calls: this ${hit.call} is answered in your work order under ### ${hit.block}, ${hit.key}; roles.answered-calls is warn, so it runs\n` } : run
  } catch (e) {
    const why = String((e && e.message) || e).split(/\r?\n/)[0]
    let said = `answered-calls: hook-failed — ${why}\n`
    try {
      if (!top) throw new Error('no checkout was resolved to hold it')
      writeAnsweredCall(data, top, { role: mark.role, item: mark.item, verdict: 'hook-failed', anchor: why })
    } catch (w) {
      said += `answered-calls: the failure is not on record — ${String((w && w.message) || w).split(/\r?\n/)[0]}\n`
    }
    const cli = readSessionCli(env)
    return { exit: cli && checkFailClosedCli(cli) ? 1 : 0, text: said }
  }
}

/** The hook: one payload on stdin, checkAnsweredCall's verdict as the exit status and stderr. */
function main() {
  let data
  try {
    data = JSON.parse(fs.readFileSync(0, 'utf8'))
  } catch {
    process.exit(0)
  }
  const verdict = checkAnsweredCall(data, process.env)
  if (verdict.text) process.stderr.write(verdict.text)
  process.exitCode = verdict.exit
}

module.exports = { deriveCallRead, readHandedRanges, checkAnsweredRange, readHandedSlices, checkStateCall, readSessionCli, checkAnsweredCall }
if (require.main === module) main()

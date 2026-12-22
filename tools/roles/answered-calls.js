/**
 * answered-calls — whether a role agent's read is answered by its work order (TOOL-dFurnishedOrders-14): the read a
 * tool call makes, the file ranges a rendered work order hands, and the one matcher between them. It wires no hook and
 * refuses nothing; TOOL-dFurnishedOrders-6's hook arm is its reader.
 *
 * Lines are 1-based and inclusive, counted over the LF-folded bytes, and a blob is the first 12 hex digits of the git
 * blob id of the same bytes, `spawn-guard.js`'s `deriveBlobId`, so a read and a handed key count one way on every
 * checkout. The fact grammar is that file's `FACT_RE`, and the shell readers are the hooks kit's `scanShellReads`,
 * reached through that file's loader; neither is spelled again here.
 *
 * WHAT IT DOES NOT SEE, each of which runs: a read through a program SHELL_READERS does not name; a compound command
 * or one that redirects its output; a PowerShell read; a `Read` with a `limit` past the last line, which asks for more
 * lines than a handed whole file holds; and a `Read` with no `limit`, read as one to the last line though the tool
 * stops at its own default. Every one errs toward running the call.
 */
'use strict'

const fs = require('fs')
const path = require('path')
const { deriveBlobId, FACT_RE, loadScratchGuard } = require('./spawn-guard.js')

// The excerpt form of a `blob:` key, `roles_lib.BLOB_KEY_RE` with the same named groups.
const BLOB_KEY_RE = /^blob:(?<path>\S+)@(?<blob12>[0-9a-f]{12}):(?<lo>[0-9]+)-(?<hi>[0-9]+)$/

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
    buf = fs.readFileSync(abs)
  } catch {
    return null // a directory, a missing file or one this process cannot read
  }
  const text = buf.toString('latin1')
  const [lo, hi] = span(text.split('\n').length - (text === '' || text.endsWith('\n') ? 1 : 0))
  if (!Number.isInteger(lo) || !Number.isInteger(hi) || lo < 1 || lo > hi) return null
  return { path: rel.split(path.sep).join('/'), blob12: deriveBlobId(buf), lo, hi }
}

/**
 * The file ranges a rendered work order's <text> hands (S4), `roles_lib.read_handed_ranges`' copy: one `{ key, path,
 * blob12, lo, hi, block, section }` per unfenced fact line keyed `blob:`, `block` the nearest `### ` heading above it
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

module.exports = { deriveCallRead, readHandedRanges, checkAnsweredRange }

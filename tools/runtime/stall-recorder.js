#!/usr/bin/env node
/**
 * stall-recorder — a `StopFailure` hook that writes an API-error stall of a session bound to an
 * unattended run to disk, at zero API cost, after the turn the API refused.
 *
 * gov:kit runtime@1.10 — the runtime kit's marker, which `govkit selfcheck` pairs with the
 * `KIT_RUNTIME_VERSION` constant the kit's descriptor names in `version_from`.
 *
 * Contract: the spec for TOOL-aWokenSentinel-4 under the build folder of that slug.
 *
 * WHY THIS IS A HOOK. A turn that ends on `rate_limit`, `overloaded`, `server_error` or
 * `max_output_tokens` leaves nothing on disk that names the run, and four Tier-2 reviews that died
 * on limits were found by a human reading a journal. `StopFailure` is the one surface that sees
 * the API refuse a turn, and the harness discards this event's output by documentation — so this
 * hook RECORDS and CANNOT BLOCK: nothing on stdout in any case, exit 0 in any case.
 *
 * THE KEY is run-lease.js's: the payload's `session_id` against the `session:` fact of every
 * run-state record under `<MEMORY_ROOT>/builds/<slug>/RUN.md`. No record binds: exit 0, nothing
 * written. A bound run gets ONE journal line in the runtime producer's `runlog/runtime.log`, through
 * the runtime kit's writer CLI (TOOL-dWellOiledMachine-34 S7), never parsed or spelled here:
 *
 *   python journal.py write stall session=<id> slug=<slug> error=<error-class-or-unknown> reset=<utc|none> payload_keys=<k,k,...> limit_record=<last|earlier|stale|none>
 *
 * `reset` is `readLimitRecord`'s, the limit's reset the supervisor's limit hold reads off this line
 * (TOOL-dWellOiledMachine-65), read from the session transcript's API-error record (TOOL-dWellOiledMachine-81)
 * and taken only when that record is this session's, recent and still in force (TOOL-dWellOiledMachine-91);
 * `payload_keys` names the payload's top-level keys, and `limit_record` where the record sat or why it was
 * refused, so the first real stall measures what `StopFailure` hands over and whether the API-error record was
 * already on disk. The line carries a class, an instant and key names, never payload or transcript text.
 *
 * `--liveness` prints the slug's last such line as `last-stall:`, read back through `journal.py read`.
 * The old sidecar `<git-dir>/unattended/stall.<slug>.log` is retired as a write home.
 *
 * ONE FIELD IS ASSUMED, AND IT IS UNVERIFIED. The `StopFailure` stdin was never measured on this
 * fleet; the harness documentation shows an `error` field carrying the matcher value, inferred
 * from the page's pattern rather than quoted. The hook tries `error` and falls back to `unknown`.
 * `transcript_path` is measured on `Stop` (format-guard.js) and unverified here: absent, the reset reads
 * `none`, and `payload_keys` says so at the first real stall.
 *
 * WHAT THIS DOES NOT CHECK. It does not grade the run's phase, does not resume, notify or block,
 * and does not prove it is WIRED — the adopter's `--check` and `check-hook-destinations.sh` own
 * that. A journal write no python runs, or one the writer refuses, prints one stderr sentence, which
 * the harness discards, and exits 0; an uncaught error exits 0. Every failure path is silence.
 */
'use strict'

const fs = require('fs')
const path = require('path')
const { spawnSync } = require('child_process')
const lease = require(path.join(__dirname, 'run-lease.js'))

// ponytail: the runtime kit is found as this kit's sibling, the way dispatch.js finds the policy kit;
// an install that homes the two kits apart records no stall, and says so on stderr.
const JOURNAL = path.join(__dirname, '..', 'runtime', 'journal.py')

/** -> true when the runtime journal took one `stall` line, written through the runtime kit's one python launcher,
 * `bash pyrun.sh journal.py`, under the bash the dispatcher runs a `bash` pack with (TOOL-dWellOiledMachine-79 S31). */
function writeStallLine(root, sessionId, slug, cls, reset, keys, limitRecord) {
  const args = ['journal.py', 'write', 'stall', `session=${sessionId}`, `slug=${slug}`, `error=${cls}`, `reset=${reset}`,
    `payload_keys=${keys}`, `limit_record=${limitRecord}`]
  const kit = path.dirname(JOURNAL)
  let bash
  try {
    [bash] = require(path.join(kit, 'dispatch.js')).parsePackCommand('bash "${CLAUDE_PROJECT_DIR}/pyrun.sh"', kit)
  } catch {
    return false
  }
  const r = spawnSync(bash, [path.join(kit, 'pyrun.sh'), ...args], { cwd: root, encoding: 'utf8', timeout: 20000, windowsHide: true })
  return !r.error && r.status === 0
}

const KIT_STALL_RECORDER_VERSION = '1.0'
const CLASS_UNKNOWN = 'unknown'
const RESET_NONE = 'none'

/**
 * The payload's `error` when it is a non-empty string, its whitespace folded to `-` so the class
 * stays one space-free field; `unknown` otherwise — absent, empty, or not a string at all.
 */
function extractErrorClass(data) {
  const e = data && data.error
  if (typeof e !== 'string' || !e.trim()) return CLASS_UNKNOWN
  return e.trim().replace(/\s+/g, '-')
}

const TRANSCRIPT_TAIL_BYTES = 262144
// TOOL-dWellOiledMachine-91 S1: how far, either side of the hook's clock, a limit record's `timestamp` may sit
// and still be this stall's. The calibration knob: the first real stall's `limit_record` says if it is too tight.
const RESET_RECORD_MAX_AGE_SECONDS = 300

/**
 * TOOL-dWellOiledMachine-81 S1 and TOOL-dWellOiledMachine-91 S1-S2: the limit record of the transcript
 * `data.transcript_path` names, never a payload field: within its last 256 KiB, the LAST line carrying
 * `isApiErrorMessage: true` and a `quotaLimits` whose `status` is `rejected` — the record and the three keys
 * the runlog kit's `_scan_assistant` reads. It is ACCEPTED only when its `sessionId` is `data.session_id`, its
 * `resetsAt` epoch seconds are still ahead of `nowMs`, and its `timestamp` lies within
 * RESET_RECORD_MAX_AGE_SECONDS of `nowMs`; a refused record is not passed over for an earlier one, which is
 * older still. -> `{reset, limitRecord}`: `reset` the accepted `resetsAt` as a UTC instant,
 * `2026-10-27T09:00:00Z`, else `none`; `limitRecord` `last` when the accepted record is the window's last JSON
 * line, `earlier` when JSON lines follow it, `stale` when the record was refused, `none` for no path, an
 * unreadable file or no such record.
 */
function readLimitRecord(data, nowMs = Date.now()) {
  const absent = { reset: RESET_NONE, limitRecord: 'none' }
  const p = data && data.transcript_path
  if (typeof p !== 'string' || !p) return absent
  let text
  let cut
  try {
    const fd = fs.openSync(p, 'r')
    try {
      const size = fs.fstatSync(fd).size
      const start = Math.max(0, size - TRANSCRIPT_TAIL_BYTES)
      const buf = Buffer.alloc(size - start)
      fs.readSync(fd, buf, 0, buf.length, start)
      text = buf.toString('utf8')
      cut = start > 0
    } finally {
      fs.closeSync(fd)
    }
  } catch {
    return absent
  }
  const lines = text.split('\n')
  if (cut) lines.shift()   // the first line of a cut tail is a fragment, never a record
  const sid = data.session_id
  let later = false
  for (let i = lines.length - 1; i >= 0; i--) {
    let rec
    try { rec = JSON.parse(lines[i]) } catch { continue }
    const q = rec && rec.isApiErrorMessage === true ? rec.quotaLimits : null
    if (!q || typeof q !== 'object' || q.status !== 'rejected') { later = true; continue }
    const at = q.resetsAt
    const fresh = typeof sid === 'string' && sid !== '' && rec.sessionId === sid
      && Number.isSafeInteger(at) && at * 1000 > nowMs && at * 1000 <= 8.64e15   // 8.64e15: the last instant a Date holds
      && Math.abs(nowMs - Date.parse(rec.timestamp)) <= RESET_RECORD_MAX_AGE_SECONDS * 1000
    if (!fresh) return { reset: RESET_NONE, limitRecord: 'stale' }
    return { reset: lease.renderUtc(new Date(at * 1000)), limitRecord: later ? 'earlier' : 'last' }
  }
  return absent
}

/** The accepted limit record's reset, `readLimitRecord`'s `reset`: the one the supervisor's limit hold reads. */
function extractResetUtc(data, nowMs) {
  return readLimitRecord(data, nowMs).reset
}

/** S2: the payload's top-level keys matching `[A-Za-z0-9_]+`, sorted and comma-joined; names only, never a value. */
function extractPayloadKeys(data) {
  if (!data || typeof data !== 'object' || Array.isArray(data)) return ''
  return Object.keys(data).filter((k) => /^[A-Za-z0-9_]+$/.test(k)).sort().join(',')
}

function main() {
  let data
  try {
    data = JSON.parse(lease.readStdin())
  } catch {
    process.exit(0)
  }
  const sessionId = data && typeof data.session_id === 'string' ? data.session_id : ''
  if (!sessionId) process.exit(0)
  // Wrapped because a recorder that THROWS is noise on an event whose output is discarded anyway:
  // an uncaught error exits 1, which the harness surfaces as a hook error. Fail silent.
  try {
    const cwd = data.cwd || process.env.CLAUDE_PROJECT_DIR || process.cwd()
    const repo = lease.resolveRepo(cwd)
    if (!repo) process.exit(0)
    const memoryRoot = lease.readMemoryRoot(repo.root)
    if (!memoryRoot) process.exit(0)
    const leases = lease.resolveLease(repo.root, memoryRoot, sessionId)
    const cls = extractErrorClass(data)
    const { reset, limitRecord } = readLimitRecord(data)
    const keys = extractPayloadKeys(data)
    // Two records claiming one session cannot come from the driver; a hand-edited tree that
    // produces them is recorded under each, the way stop-guard.js reads them all.
    for (const l of leases) {
      if (!writeStallLine(repo.root, sessionId, l.slug, cls, reset, keys, limitRecord)) {
        process.stderr.write(`stall-recorder: journal-unwritten — ${JOURNAL} took no stall line for ${l.slug}; ` +
          'the stall is not recorded, and this hook cannot block.\n')
      }
    }
  } catch {
    process.exit(0)
  }
  process.exit(0)
}

if (require.main === module) main()
module.exports = { extractErrorClass, readLimitRecord, extractResetUtc, extractPayloadKeys, main, KIT_STALL_RECORDER_VERSION,
  CLASS_UNKNOWN, RESET_NONE, RESET_RECORD_MAX_AGE_SECONDS }

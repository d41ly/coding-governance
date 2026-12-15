#!/usr/bin/env node
/**
 * stall-recorder — a `StopFailure` hook that writes an API-error stall of a session bound to an
 * unattended run to disk, at zero API cost, after the turn the API refused.
 *
 * gov:kit unattended@1.145 — a courtesy marker; the kit version gate pairs the four named `.sh`
 * carriers and every `*.template.md`, and does not read this one.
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
 *   python journal.py write stall session=<id> slug=<slug> error=<error-class-or-unknown> reset=<utc|none>
 *
 * `reset` is `extractResetUtc`'s, the limit's reset the supervisor's limit hold reads off this line
 * (TOOL-dWellOiledMachine-65); the line carries a class and an instant, never payload text.
 *
 * `--liveness` prints the slug's last such line as `last-stall:`, read back through `journal.py read`.
 * The old sidecar `<git-dir>/unattended/stall.<slug>.log` is retired as a write home.
 *
 * ONE FIELD IS ASSUMED, AND IT IS UNVERIFIED. The `StopFailure` stdin was never measured on this
 * fleet; the harness documentation shows an `error` field carrying the matcher value, inferred
 * from the page's pattern rather than quoted. The hook tries `error` and falls back to `unknown`.
 *
 * WHAT THIS DOES NOT CHECK. It does not grade the run's phase, does not resume, notify or block,
 * and does not prove it is WIRED — the adopter's `--check` and `check-hook-destinations.sh` own
 * that. A journal write no python runs, or one the writer refuses, prints one stderr sentence, which
 * the harness discards, and exits 0; an uncaught error exits 0. Every failure path is silence.
 */
'use strict'

const path = require('path')
const { spawnSync } = require('child_process')
const lease = require(path.join(__dirname, 'run-lease.js'))

// ponytail: the runtime kit is found as this kit's sibling, the way dispatch.js finds the policy kit;
// an install that homes the two kits apart records no stall, and says so on stderr.
const JOURNAL = path.join(__dirname, '..', 'runtime', 'journal.py')

/** -> true when the runtime journal took one `stall` line; dispatch.js's writeHookFailure's launcher order. */
function writeStallLine(root, sessionId, slug, cls, reset) {
  const args = [JOURNAL, 'write', 'stall', `session=${sessionId}`, `slug=${slug}`, `error=${cls}`, `reset=${reset}`]
  for (const py of [process.env.GOV_PYTHON, 'python3', 'python', 'py'].filter(Boolean)) {
    const r = spawnSync(py, args, { cwd: root, encoding: 'utf8', timeout: 20000, windowsHide: true })
    if (!r.error && (r.status === 0 || r.status === 2)) return r.status === 0
  }
  return false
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

/**
 * TOOL-dWellOiledMachine-65 S1: the limit's reset as a UTC instant, `2026-10-27T09:00:00Z`, where the payload's
 * `quotaLimits.status` reads `rejected` and its `resetsAt` is epoch seconds (the shape the runlog kit's
 * transcript reader reads); `none` otherwise. The one parser of the payload's reset: the supervisor's limit
 * hold reads it off the journal line.
 */
function extractResetUtc(data) {
  const q = data && data.quotaLimits
  if (!q || typeof q !== 'object' || q.status !== 'rejected') return RESET_NONE
  const at = q.resetsAt
  if (typeof at !== 'number' || !Number.isFinite(at)) return RESET_NONE
  const d = new Date(at * 1000)
  return Number.isNaN(d.getTime()) ? RESET_NONE : lease.renderUtc(d)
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
    const reset = extractResetUtc(data)
    // Two records claiming one session cannot come from the driver; a hand-edited tree that
    // produces them is recorded under each, the way stop-guard.js reads them all.
    for (const l of leases) {
      if (!writeStallLine(repo.root, sessionId, l.slug, cls, reset)) {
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
module.exports = { extractErrorClass, extractResetUtc, main, KIT_STALL_RECORDER_VERSION, CLASS_UNKNOWN, RESET_NONE }

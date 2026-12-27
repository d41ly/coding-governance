#!/usr/bin/env node
/**
 * stop-guard — a `Stop` hook that refuses the turn end of a session bound to a non-terminal
 * unattended run, and continues the conversation with the absent-owner instruction instead.
 *
 * gov:kit runtime@1.13 — the runtime kit's marker, which `govkit selfcheck` pairs with the
 * `KIT_RUNTIME_VERSION` constant the kit's descriptor names in `version_from`.
 *
 * Contract: the spec for TOOL-aWokenSentinel-3 under the build folder of that slug.
 *
 * WHY THIS IS A HOOK. Four of six recorded stalls are class E: the run parked and ended its turn to
 * wait for an owner who had left, and nothing saw that act. The rule ("never end the turn by
 * asking") sits in the protocol, the Skill and the build method, and a run inside a compacted
 * context still types the question. The `Stop` event is the one surface that sees the decision
 * to end the turn, and a hook there can refuse it (research record, section 6: a
 * `{"decision":"block","reason":…}` on exit 0 reaches the model as `Stop hook feedback:`).
 *
 * THE KEY. The payload's `session_id` against the `session:` fact of every run-state record under
 * `<MEMORY_ROOT>/builds/<slug>/RUN.md` (run-lease.js). No record binds: exit 0, nothing written,
 * which is every session on the node that holds no run — one directory listing and one small read
 * per build folder, no spawn. A record with no `session:` fact keys nothing, so every run
 * preflighted before TOOL-aWokenSentinel-1 landed is invisible until `--resume --keepalive-id`
 * re-records its lease: the hook lands DARK for the run that builds it.
 *
 * THE DECISION on a bound session, in this order (spec §4 table, amended by TOOL-aWokenSentinel-8):
 *   verdict TERMINAL              allow   `terminal`
 *   verdict HELD                  allow   `held` — a paused run's restart is the node tick's
 *                                         (TOOL-dWellOiledMachine-28 S6), so its session stops with nothing to do
 *   verdict ELSEWHERE             allow   `elsewhere` — the payload's cwd is a worktree not on the
 *                                         run's branch, whose copy cannot say whether the run is open
 *   no verdict, non-zero exit,
 *     or the liveness bound       allow   `liveness-unreadable`
 *   background_tasks non-empty    allow   `background-tasks` — the harness re-invokes the session
 *                                         when a task completes; a block there is a wasted turn
 *   STOP_GUARD_BLOCKS malformed   allow   `knob-malformed`
 *   blocks so far >= the knob     allow   `blocks-exhausted`
 *   verdict FINISHED-UNSTAMPED    BLOCK   `landing-unstamped` — the one act left is `--landed`
 *   otherwise                     BLOCK   `run-open`
 * The verdict comes from `bash <this dir>/driver.sh --liveness <slug>`, the runtime kit's one way to
 * the unattended kit's driver (TOOL-dWellOiledMachine-28 S3), run with cwd at the repo root and
 * bounded at LIVENESS_BOUND_MS. `stop_hook_active` changes nothing but the reason
 * text, which says so.
 *
 * THE LIVENESS CACHE (TOOL-aLightenedLoop-5). The driver's stdout is kept in
 * `<git-dir>/unattended/liveness.<slug>.json` under a sha256 of every input its verdict reads but
 * the clock and the moves: the session, the run-state file, HEAD, `git show-ref --head` (a git
 * spawn of its own beside `readHead`'s), the common dir's landed log, the conf, the git config and
 * the driver's own two files. A stored LIVE expires before a fresh read could say STALE; STALE and any failed
 * read are never stored. A cache hit does not reproduce a probe fault: while an entry is valid, a
 * stop is served the last good verdict where a dead or slow driver would have allowed with
 * `liveness-unreadable`. `STOP_GUARD_LIVENESS_CACHE=off` in the hook's environment restores the
 * fresh read on every stop, reading and writing no cache file.
 *
 * WHY `landing-unstamped` BLOCKS. `--landed` runs after the lander, so its refusals fire when the
 * witness is already on `origin/<default>` and `--liveness` reads FINISHED-UNSTAMPED; each refusal
 * ends the turn on the promise that this hook records the harness's cron listing and continues
 * the session. An allow here is the wedge the aWokenSentinel spec-audit's B1 names: the turn ends,
 * nothing resumes the session, and the record sits at LANDING with its work on `main`. A bound
 * session at that verdict is therefore blocked, under the same cap as `run-open`, and told that
 * `--landed` is the one act left — never `next.py` or `--abort`, because a finished run has no unit
 * to build and nothing to abort. An UNBOUND record at LANDING never reaches this table: every
 * pre-unit-1 record in the tree keeps ending its turns silently, by construction of the key.
 *
 * TWO BOUNDS, SIDE BY SIDE. The HARNESS ends a turn after 8 consecutive stop-hook blocks
 * (HARNESS_CONSECUTIVE_CAP, measured in the aReplayedCard orientation record cited beside it), so
 * inside one turn no knob above 8 is reachable. THE HOOK bounds the session's blocks BETWEEN TWO
 * COMMITS (TOOL-aProppedDoor-8): the count is derived from the sidecar, persists across resumes and
 * starts again once the worktree stands on another commit, so a run that goes on working keeps its
 * guard for weeks and a session that commits nothing is let out. BLOCKS_DEFAULT = 6 sits below the
 * harness cap, so at one commit the hook's ANNOUNCED exhaustion — a sidecar line and a reason naming
 * `--abort` — precedes the harness's silent one. Who made the commit is not read: a merge into the
 * branch and a reset renew the count too. A commit that cannot be read renews nothing, so there
 * every block of the session counts.
 *
 * THE KNOB diverges from the driver's `read_bound_key` in ONE way: a declared value that is not a
 * positive integer ALLOWS with reason `knob-malformed` and one stderr line. The driver exits 2 on
 * the same input, which is right for a verb; for a `Stop` hook exit 2 is a BLOCK, so the driver's
 * shape would turn a conf typo into a session that cannot end its turn (spec §8 F4).
 *
 * THE SIDECAR. Every stop on a bound session, allowed or blocked, appends one compact JSON line to
 * `<git-dir>/unattended/stop.<slug>.log` carrying the payload's `session_crons` VERBATIM — the
 * harness's own listing of the cron store no script can reach, which is what `--landed` checks
 * `keepalive-reaped` against (TOOL-aWokenSentinel-7). That key stays LAST: the driver's
 * `read_stop_listing` takes everything after it. The block count is derived from that file and the
 * worktree's commit, and from nothing else. An UNWRITABLE sidecar allows with `sidecar-unwritable` on
 * stderr: a bound the hook cannot derive is a bound it cannot enforce, and a hook that blocks without
 * one loops.
 *
 * WHAT THIS DOES NOT CHECK. It does not fire for a sub-agent (`Stop` is the main agent's event;
 * a payload carrying `agent_id`, or any event but `Stop`, exits 0 silently). It does not grade the
 * run's units, does not know what the session is doing, and cannot tell a healthy long bar from a
 * hung one — that is `--liveness`'s STALE verdict and the process-monitor kit. It does not prove
 * it is WIRED: the adopter's `--check` and `check-hook-destinations.sh` own that. A broken hook
 * never blocks a stop — every failure path is an allow, and an uncaught error exits 0.
 */
'use strict'

const fs = require('fs')
const path = require('path')
const crypto = require('crypto')
const { spawnSync } = require('child_process')
const lease = require(path.join(__dirname, 'run-lease.js'))

const KIT_STOP_GUARD_VERSION = '1.0'
const KNOB = 'STOP_GUARD_BLOCKS'
// The harness ends a turn after this many CONSECUTIVE stop-hook blocks. Measured, not chosen:
// memory/builds/aReplayedCard/build/2026-09-13-build-KICK-aReplayedCard-1-0-orientation-design.md:299,
// verdicts 8 and 22 against the hooks documentation. A default above it promises blocks a single
// turn can never deliver.
const HARNESS_CONSECUTIVE_CAP = 8
// Two under the harness cap, so the hook's announced exhaustion precedes the harness's silent one.
const BLOCKS_DEFAULT = 6
// The driver's startup is seconds; sixty is the ceiling past which a hung liveness reads as
// unreadable and allows. STOP_GUARD_LIVENESS_BOUND_MS overrides it — the fixture's seam.
const LIVENESS_BOUND_MS = 60000
const REASONS = ['terminal', 'held', 'elsewhere', 'liveness-unreadable', 'background-tasks',
                 'knob-malformed', 'blocks-exhausted', 'landing-unstamped', 'run-open']

// >>> resolve_bash_js -- canonical copy: resolve_bash.js in the gov lib dir (byte-identical; gated)
// `{found, tried, refusal}`: resolve_bash.py's `scan_bash`, the same candidates, walk and acceptance.
// GOV_BASH first, and when set nothing after it is tried; then Git's own `bin/bash.exe`, the third
// parent of `git --exec-path`; then each PATH directory's `bash.exe` and `bash`, a System32 or
// WindowsApps launcher reported and never run. A candidate passes when one run prints `uname -s` as
// its first line and exits 0, `test -f` on `script` included when one is given; on a `windows` host
// the answer must start MINGW or MSYS, so WSL's launcher is refused under any name. Past GOV_BASH every
// candidate is run and reported once; `found` is the first that passed, or "" with `refusal` naming
// every `tried` line. The bare name `bash` is never returned, and nothing is memoised here. On a
// `posix` host the hosting file is judged first: WSL running it from a Windows checkout under `/mnt/`
// returns no `found`, an empty `tried` and the wrong-shell refusal, before any candidate is tried.
// `wrongShellAt` is resolve_bash.py's `wrong_shell_at` and the shell block `refuse_wrong_shell`'s:
// true when `wsl` is set and the path sits under a single-letter `/mnt/<drive>/` (TOOL-dWitnessedBar-27).
function wrongShellAt(path, wsl) {
  return Boolean(wsl) && /^\/mnt\/[a-z]\//.test(String(path));
}
function scanBash({ script = "", host = "" } = {}) {
  const cp = require("child_process"), fs = require("fs"), path = require("path");
  const hostRule = host || (process.platform === "win32" ? "windows" : "posix");
  if (hostRule === "posix") {
    const here = path.resolve(__filename);
    const wsl = Boolean(process.env.WSL_DISTRO_NAME) || fs.existsSync("/proc/sys/fs/binfmt_misc/WSLInterop");
    if (wrongShellAt(here, wsl)) return { found: "", tried: [], refusal: "WSL is running " + here +
      " from a Windows checkout under /mnt/; run it with Git's bash (C:/Program Files/Git/bin/bash.exe)" };
  }
  const tried = [], seen = new Set();
  const runProbe = (cand) => {
    const r = cp.spawnSync(cand, ["-c", 'uname -s && { [ -z "$1" ] || test -f "$1"; }', "_", String(script)],
      { stdio: ["ignore", "pipe", "pipe"], timeout: 20000, windowsHide: true, encoding: "utf8" });
    if (r.error || r.status === null) return "did not run";
    const u = (r.stdout || Buffer.alloc(0)).toString("utf8").replace(/\0/g, "").split("\n")[0].trim();
    if (!u) return "did not run";
    if (hostRule === "windows" && !u.startsWith("MINGW") && !u.startsWith("MSYS")) return "answered " + u;
    return r.status === 0 ? "runs" : "cannot see " + String(script);
  };
  const checkCandidate = (cand) => {
    const key = hostRule === "windows" ? cand.toLowerCase() : cand;
    if (seen.has(key)) return false;
    seen.add(key);
    const low = cand.toLowerCase();
    const why = low.includes("/system32/") || low.includes("/windowsapps/") ? "a launcher" : runProbe(cand);
    tried.push(cand + ": " + why);
    return why === "runs";
  };
  const checkFile = (p) => { try { return fs.statSync(p).isFile(); } catch (_e) { return false; } };
  const gov = process.env.GOV_BASH || "";
  if (gov) {
    const why = runProbe(gov);
    tried.push(gov + ": " + why);
    if (why === "runs") return { found: gov, tried, refusal: "" };
    return { found: "", tried, refusal: "GOV_BASH is set to '" + gov + "' and " + why + ", so nothing after it is tried: " +
      "an override that is set and unusable is refused, never a fall-through" };
  }
  const g = cp.spawnSync("git", ["--exec-path"], { stdio: ["ignore", "pipe", "pipe"], timeout: 20000, windowsHide: true, encoding: "utf8" });
  const ex = !g.error && g.status === 0 ? (g.stdout || Buffer.alloc(0)).toString("utf8").trim().replace(/\\/g, "/") : "";
  let found = "";
  if (!ex) {
    tried.push("git --exec-path: did not run");
  } else {
    const cand = ex.replace(/\/+$/, "").split("/").slice(0, -3).join("/") + "/bin/bash.exe";
    if (!checkFile(cand)) tried.push(cand + ": absent");
    else if (checkCandidate(cand)) found = cand;
  }
  for (const d of (process.env.PATH || "").split(path.delimiter)) {
    for (const name of ["bash.exe", "bash"]) {
      const cand = (d.replace(/[/\\]+$/, "") + "/" + name).replace(/\\/g, "/");
      if (d && checkFile(cand) && checkCandidate(cand)) found = found || cand;
    }
  }
  if (found) return { found, tried, refusal: "" };
  return { found: "", tried, refusal: "no bash runs" + (script ? " that can see " + String(script) : "") + ": " +
    tried.join("; ") + "; set GOV_BASH to Git's bash" };
}
// <<< resolve_bash_js

/**
 * `bash <kitDir>/driver.sh --liveness <slug>` with cwd at the root, because the driver sources
 * the conf of the tree it runs in; `driver.sh` finds the unattended kit's driver and runs it
 * (TOOL-dWellOiledMachine-28 S3), and gate-guard's `checkAsk` reaches it through this same function.
 * The path is forward-slashed because MSYS mangles a backslash path handed to a shell (charter
 * [cross-os]). Returns `{stdout, ok}` where `ok` is a zero exit
 * within the bound; a spawn error, a non-zero exit or the bound is `ok: false`, and so is no bash
 * resolving: the bash is the one `scanBash` finds, never the bare name, which the Windows loader
 * answers with WSL's launcher (TOOL-dWitnessedBar-26).
 */
function runLiveness(kitDir, root, slug) {
  const driver = path.join(kitDir, 'driver.sh').replace(/\\/g, '/')
  const bound = Number(process.env.STOP_GUARD_LIVENESS_BOUND_MS) > 0
    ? Number(process.env.STOP_GUARD_LIVENESS_BOUND_MS) : LIVENESS_BOUND_MS
  const bash = scanBash().found
  if (!bash) return { stdout: '', ok: false }
  const r = spawnSync(bash, [driver, '--liveness', slug],
                      { cwd: root, encoding: 'utf8', timeout: bound, killSignal: 'SIGKILL',
                        stdio: ['ignore', 'pipe', 'pipe'], windowsHide: true })
  return { stdout: r.stdout || '', ok: !r.error && r.status === 0 }
}

/**
 * The unattended kit's directory, absolute, as `bash <kitDir>/driver.sh --dir` prints it
 * (TOOL-dWellOiledMachine-28 S3), or '' where no bash resolves, the spawn fails, exits non-zero or
 * prints nothing within the bound. The liveness key's driver parts and the block's `landed` and
 * `abort` commands are read from it; '' leaves the key underivable, so the stop takes the plain read.
 */
function readDriverDir(kitDir, root) {
  const bound = Number(process.env.STOP_GUARD_LIVENESS_BOUND_MS) > 0
    ? Number(process.env.STOP_GUARD_LIVENESS_BOUND_MS) : LIVENESS_BOUND_MS
  const bash = scanBash().found
  if (!bash) return ''
  const r = spawnSync(bash, [path.join(kitDir, 'driver.sh').replace(/\\/g, '/'), '--dir'],
                      { cwd: root, encoding: 'utf8', timeout: bound, killSignal: 'SIGKILL',
                        stdio: ['ignore', 'pipe', 'pipe'], windowsHide: true })
  const dir = !r.error && r.status === 0 ? String(r.stdout || '').trim() : ''
  return dir && path.isAbsolute(dir) ? dir : ''
}

/**
 * The hex sha256 over every input the driver's verdict reads but the clock and the moves (spec
 * TOOL-aLightenedLoop-5 §4 "The key"), each part written `<name>\0<value>\0`; null when the ref
 * listing cannot be read or a file that exists cannot be read. An absent file is the value
 * `absent`. `--git-dir` is explicit so git never walks up from the payload's cwd: a fixture whose
 * `.git` holds only HEAD fails `show-ref`, and the hook keeps today's spawn there. `driverDir` is
 * the directory `driver.sh --dir` resolved, where the driver's two files are read.
 */
function deriveLivenessKey(repo, driverDir, record, slug, sessionId) {
  const readBytes = (file) => {
    try { return fs.readFileSync(file) } catch (e) {
      if (e && e.code === 'ENOENT') return Buffer.from('absent')
      throw e
    }
  }
  const refs = spawnSync('git', ['--git-dir=' + repo.gitDir, 'show-ref', '--head'],
                         { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], windowsHide: true })
  if (refs.error || refs.status !== 0) return null
  let commonDir = repo.gitDir
  try {
    commonDir = path.resolve(repo.gitDir, fs.readFileSync(path.join(repo.gitDir, 'commondir'), 'utf8').trim())
  } catch { /* no commondir file: the git dir is its own common dir */ }
  try {
    const parts = [
      ['session', Buffer.from(sessionId)],
      ['record', readBytes(path.join(repo.root, record))],
      ['head', readBytes(path.join(repo.gitDir, 'HEAD'))],
      ['refs', Buffer.from(refs.stdout)],
      ['landed', readBytes(path.join(commonDir, lease.SIDECAR_DIRNAME, 'landed.' + slug + '.log'))],
      ['conf', readBytes(path.join(repo.root, lease.CONF_BASENAME))],
      ['config', Buffer.concat([readBytes(path.join(commonDir, 'config')),
                                readBytes(path.join(repo.gitDir, 'config.worktree'))])],
      ['driver', Buffer.concat([readBytes(path.join(driverDir, 'unattended.sh')),
                                readBytes(path.join(driverDir, 'lib-unattended.sh'))])],
    ]
    const h = crypto.createHash('sha256')
    for (const [name, value] of parts) h.update(Buffer.concat([Buffer.from(name + '\0'), value, Buffer.from('\0')]))
    return h.digest('hex')
  } catch {
    return null
  }
}

/**
 * `runLiveness`'s `{stdout, ok}` for lease `l`, served from `liveness.<slug>.json` when its key
 * equals the derived one and, for LIVE, a fresh read could not yet say STALE: the deadline is
 * `t0 - last-move + stale-bound`, and a hit at second `t` needs `t + W + 1 <= deadline`, `W` the
 * bound in whole seconds rounded up. A miss spawns and stores a zero-exit, parseable, non-STALE
 * read, a LIVE one only with digit `last-move` and `stale-bound`. Every cache failure is a miss or
 * a skipped store, silently. `STOP_GUARD_LIVENESS_CACHE=off` is today's spawn and nothing else, and
 * so is an empty `driverDir`, whose key cannot be derived.
 */
function readLiveness(kitDir, repo, l, sessionId, driverDir) {
  if (process.env.STOP_GUARD_LIVENESS_CACHE === 'off' || !driverDir) return runLiveness(kitDir, repo.root, l.slug)
  const key = deriveLivenessKey(repo, driverDir, l.record, l.slug, sessionId)
  if (!key) return runLiveness(kitDir, repo.root, l.slug)
  const file = path.join(repo.gitDir, lease.SIDECAR_DIRNAME, 'liveness.' + l.slug + '.json')
  // The hook's own bound, as runLiveness reads it, in whole seconds rounded up.
  const bound = Number(process.env.STOP_GUARD_LIVENESS_BOUND_MS) > 0
    ? Number(process.env.STOP_GUARD_LIVENESS_BOUND_MS) : LIVENESS_BOUND_MS
  const wait = Math.ceil(bound / 1000)
  try {
    const entry = JSON.parse(fs.readFileSync(file, 'utf8'))
    if (entry && entry.key === key && typeof entry.stdout === 'string') {
      const stored = parseLiveness(entry.stdout)
      const now = Math.floor(Date.now() / 1000)
      if (stored && (stored.verdict !== 'LIVE' ||
                     (typeof entry.deadline === 'number' && now + wait + 1 <= entry.deadline))) {
        return { stdout: entry.stdout, ok: true }
      }
    }
  } catch { /* absent, torn or unreadable: a miss */ }
  const t0 = Math.floor(Date.now() / 1000)
  const run = runLiveness(kitDir, repo.root, l.slug)
  const fresh = run.ok ? parseLiveness(run.stdout) : null
  if (!fresh || fresh.verdict === 'STALE') return run
  let deadline = null
  if (fresh.verdict === 'LIVE') {
    const readDigits = (k) => {
      const m = new RegExp('^' + k + ':[ \\t]*([0-9]+)\\r?$', 'm').exec(run.stdout)
      return m ? Number(m[1]) : null
    }
    const lastMove = readDigits('last-move')
    const staleBound = readDigits('stale-bound')
    if (lastMove === null || staleBound === null) return run
    deadline = t0 - lastMove + staleBound
  }
  const tmp = file + '.' + process.pid + '.tmp'
  try {
    fs.mkdirSync(path.dirname(file), { recursive: true })
    fs.writeFileSync(tmp, JSON.stringify({ key, stdout: run.stdout, deadline }), 'utf8')
    fs.renameSync(tmp, file)
  } catch {
    try { fs.unlinkSync(tmp) } catch { /* nothing was written */ }
  }
  return run
}

/** `{verdict, phase}` from the driver's `key: value` lines; null when no `verdict:` line exists. */
function parseLiveness(stdout) {
  const read = (key) => {
    const m = new RegExp('^' + key + ':[ \\t]*(.*)$', 'm').exec(stdout)
    return m ? m[1].replace(/\r$/, '').trim() : ''
  }
  const verdict = read('verdict')
  if (!verdict) return null
  return { verdict, phase: read('phase') || 'unknown' }
}

/**
 * The commit the worktree of `gitDir` stands on, or '' where git reads none. `--git-dir` is explicit
 * for the reason `deriveLivenessKey` gives: git must never walk up and answer for another repository.
 */
function readHead(gitDir) {
  const r = spawnSync('git', ['--git-dir=' + gitDir, 'rev-parse', '--verify', '--quiet', 'HEAD'],
                      { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], windowsHide: true })
  return !r.error && r.status === 0 ? String(r.stdout || '').trim() : ''
}

/**
 * The block count for this session at commit `head`: its sidecar lines of decision `block`, newest
 * first, back to the first one made at another commit. A line with no `head`, or an empty one, is
 * counted, and with an empty `head` every line is, so an unreadable commit never renews the count
 * and the guard always lets go.
 */
function measureBlocks(sidecar, sessionId, head) {
  let blocks = 0
  for (const l of lease.readSidecarLines(sidecar).reverse()) {
    if (!l || l.session !== sessionId || l.decision !== 'block') continue
    if (head && l.head && l.head !== head) break
    blocks++
  }
  return blocks
}

/**
 * The §4 table over `{liveness, backgroundTasks, knob, blocks}`: `{decision, reason}`. `liveness`
 * is parseLiveness's result or null; `knob` is readBoundKey's `{value, source}`; `blocks` is the
 * count BEFORE this stop.
 */
function checkStop(liveness, backgroundTasks, knob, blocks) {
  if (!liveness) return { decision: 'allow', reason: 'liveness-unreadable' }
  if (liveness.verdict === 'TERMINAL') return { decision: 'allow', reason: 'terminal' }
  // TOOL-dDerivedDocket-61 S5: a HELD run is paused on purpose and its session was told to file
  // nothing and stop, so the stop is allowed before `background-tasks` is consulted and no block is
  // spent on it. `--liveness` reads HELD ahead of STALE, so a silent paused run never reaches run-open.
  if (liveness.verdict === 'HELD') return { decision: 'allow', reason: 'held' }
  // TOOL-dDerivedDocket-62 S5: the liveness was read in the worktree the payload's cwd names, and
  // that worktree is not on the run's branch, so its copy cannot tell a held run from a working one;
  // blocking with `run-open` would send the session to `next.py` from a stale copy. Every other path
  // on which this hook cannot read the run allows, and so does this one, spending no block.
  if (liveness.verdict === 'ELSEWHERE') return { decision: 'allow', reason: 'elsewhere' }
  if (backgroundTasks > 0) return { decision: 'allow', reason: 'background-tasks' }
  if (knob.source === 'malformed') return { decision: 'allow', reason: 'knob-malformed' }
  if (blocks >= knob.value) return { decision: 'allow', reason: 'blocks-exhausted' }
  if (liveness.verdict === 'FINISHED-UNSTAMPED') return { decision: 'block', reason: 'landing-unstamped' }
  return { decision: 'block', reason: 'run-open' }
}

/**
 * The reason text the model reads under `Stop hook feedback:`, rendered from the kit's `messages.json`
 * (TOOL-dWellOiledMachine-966): the block of the reason class's key, its run's values and commands as
 * slots, and its `continued` slot the rule's continuation section under `stop_hook_active`, else empty.
 * `kitRel` is this pack's directory and `driverRel` the driver's, each relative to the repository root:
 * the `landed` and `abort` commands name the driver's, the `next` command this pack's
 * (TOOL-dWellOiledMachine-28 S3); with no `driverRel` both name this pack's.
 */
function renderBlock(reason, slug, phase, verdict, n, total, kitRel, stopHookActive, driverRel) {
  const { renderRefusal, renderMessage } = lease.loadMessages()
  const block = `block ${n}/${total}`
  const driver = `bash ${driverRel || kitRel}/unattended.sh`
  if (reason === 'landing-unstamped') {
    const continued = stopHookActive ? renderMessage('hooks.stop-guard.landing-unstamped.continued', {}, __dirname) : ''
    return renderRefusal('hooks.stop-guard.landing-unstamped.block',
      { slug, phase, block, landed: `${driver} --landed ${slug}`, continued }, __dirname)
  }
  const continued = stopHookActive ? renderMessage('hooks.stop-guard.run-open.continued', {}, __dirname) : ''
  // The step to take is the runtime kit's `next.py <slug>` (TOOL-dWellOiledMachine-2 S9), that kit found
  // through the resolver, its path spelled from this kit's own; where no runtime kit resolves, the line
  // names the kit rather than a guessed path.
  let next = `python <the runtime kit>/next.py ${slug}`
  try {
    const dir = path.relative(__dirname, lease.resolveKitDir('runtime', 'next.py', __dirname)).replace(/\\/g, '/')
    next = `python ${path.posix.join(kitRel, dir)}/next.py ${slug}`
  } catch {}
  return renderRefusal('hooks.stop-guard.run-open.block', {
    slug, phase, verdict, block, next,
    abort: `${driver} --abort ${slug} --reason <text> --code <halt-code>`, continued,
  }, __dirname)
}

function main() {
  let data
  try {
    data = JSON.parse(lease.readStdin())
  } catch {
    process.exit(0)
  }
  if (!data || data.hook_event_name !== 'Stop' || data.agent_id) process.exit(0)
  const sessionId = typeof data.session_id === 'string' ? data.session_id : ''
  if (!sessionId) process.exit(0)
  // Wrapped because a guard that THROWS is worse than one that misses: an uncaught error exits 1,
  // which the harness reads as a non-blocking failure and surfaces as noise. Fail open.
  let block = null
  try {
    block = checkSession(data, sessionId)
  } catch {
    process.exit(0)
  }
  if (block) process.stdout.write(JSON.stringify({ decision: 'block', reason: block }))
  process.exit(0)
}

/** The whole decision for one payload; the first block's reason text, or null to allow. */
function checkSession(data, sessionId) {
  const cwd = data.cwd || process.env.CLAUDE_PROJECT_DIR || process.cwd()
  const repo = lease.resolveRepo(cwd)
  if (!repo) return null
  const memoryRoot = lease.readMemoryRoot(repo.root)
  if (!memoryRoot) return null
  const leases = lease.resolveLease(repo.root, memoryRoot, sessionId)
  if (leases.length === 0) return null
  const tasks = Array.isArray(data.background_tasks) ? data.background_tasks.length : 0
  const active = data.stop_hook_active === true
  const knob = lease.readBoundKey(repo.root, KNOB, BLOCKS_DEFAULT)
  if (knob.source === 'default') {
    process.stderr.write(`unattended: NOTE - this project declares no ${KNOB}, so a bound session is ` +
      `blocked at most ${BLOCKS_DEFAULT} times between two commits. Declare one in ${lease.CONF_BASENAME} to change it.\n`)
  } else if (knob.source === 'malformed') {
    process.stderr.write(`stop-guard: ${KNOB} is declared as '${knob.raw}', which is not a positive integer, ` +
      'so this stop is allowed with reason knob-malformed rather than refused — a conf typo must not ' +
      'become a session that cannot end its turn.\n')
  }
  const kitRel = path.relative(repo.root, __dirname).replace(/\\/g, '/') || '.'
  // The unattended kit's directory, resolved once per stop through driver.sh (TOOL-dWellOiledMachine-28 S3).
  const driverDir = readDriverDir(__dirname, repo.root)
  const driverRel = driverDir ? path.relative(repo.root, driverDir).replace(/\\/g, '/') || '.' : ''
  const head = readHead(repo.gitDir)
  let first = null
  // Two records claiming one session cannot come from the driver; a hand-edited tree that produces
  // them is read whole, and the first that is open is the one named.
  for (const l of leases) {
    const sidecar = lease.deriveSidecarPath(repo.gitDir, 'stop', l.slug)
    const run = readLiveness(__dirname, repo, l, sessionId, driverDir)
    const liveness = run.ok ? parseLiveness(run.stdout) : null
    const before = measureBlocks(sidecar, sessionId, head)
    const verdict = checkStop(liveness, tasks, knob, before)
    const blocks = verdict.decision === 'block' ? before + 1 : before
    const line = {
      utc: lease.renderUtc(), session: sessionId, decision: verdict.decision, reason: verdict.reason,
      phase: liveness ? liveness.phase : 'unknown', verdict: liveness ? liveness.verdict : 'unreadable',
      blocks, background_tasks: tasks, stop_hook_active: active, head,
      session_crons: data.session_crons === undefined ? null : data.session_crons,
    }
    try {
      lease.writeSidecarLine(sidecar, JSON.stringify(line))
    } catch (e) {
      process.stderr.write(`stop-guard: sidecar-unwritable — ${sidecar}: ${e && e.message ? e.message : e}; ` +
        'this stop is allowed because a bound the hook cannot derive is a bound it cannot enforce.\n')
      continue
    }
    if (verdict.decision === 'block' && first === null) {
      first = renderBlock(verdict.reason, l.slug, line.phase, line.verdict, blocks, knob.value, kitRel, active, driverRel)
    }
  }
  return first
}

if (require.main === module) main()
module.exports = {
  runLiveness, readDriverDir, deriveLivenessKey, readLiveness, parseLiveness, readHead, measureBlocks,
  checkStop, renderBlock, checkSession, main,
  KIT_STOP_GUARD_VERSION, BLOCKS_DEFAULT, HARNESS_CONSECUTIVE_CAP, LIVENESS_BOUND_MS, REASONS, KNOB,
}

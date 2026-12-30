#!/usr/bin/env node
// dispatch.js <Event> — the one enforcement entry per event (TOOL-dWellOiledMachine-10 S2, S6, S8).
//
// settings-merge renders ONE settings entry per event, `node "<prefix>/runtime/dispatch.js" <Event>`, and
// the pack table `.claude/hook-packs.json` beside it. This reads that table and the policy, and nothing
// else: it never globs for fragments, and it never runs a foreign entry, which the harness runs beside it.
//
// For each pack of the event whose matcher takes the payload's `tool_name` (or `source`, or `trigger`), in
// registration order, it runs the pack's rendered command with the payload on stdin, bounded by its
// `budget-ms`, and reads the verdict as the harness reads it: exit 2 with a stderr reason, or stdout JSON
// carrying `decision`, `hookSpecificOutput` or `additionalContext`. The first refusal of a `refuse` pack
// ends the run and is this process's output, its closing `rule — <rule>` line swapped for the declared
// `refusal —` line (TOOL-dWellOiledMachine-31 S3), and a rule it does not declare is a failed pack; `warn`
// and `record` packs never block; contexts are joined in order.
//
// A pack whose row names a `needs-env` variable that is unset or empty here is passed over: no process starts and
// nothing is journalled, so it can neither refuse nor fail (TOOL-aSparedStart-1 S1). A pack inherits this process's
// environment, so the answer is the one the pack would have read.
//
// A FAILED PACK (S6) is one that cannot start, exits other than 0 or 2, overruns `budget-ms`, or prints
// output that opens with `{` and does not parse. `runtime.hook-failure` decides: `closed` refuses the call,
// `open` journals a `hook-failure` line and continues. Read in process through the policy kit's
// `readPolicy`, found beside this kit by a path join, and read only when a pack failed, so a clean call
// pays no policy read. Unset in every source, the pack's own `failure` field decides; no helper, or a
// read that throws, is `closed`, the catalogue default, journalled naming why.
//
// THE MANAGED GUARDS (DEPL-dShippedRelease-24 S9): `gov-guard-packs.json` in the platform's managed directory, a
// path fixed here, holds the core guards' rows as an operator installed them, and `GOV_GUARD_PACKS` names a second
// such table, for a fixture. Each table's rows for the event run ahead of the project's and take the place of its
// rows of their names, the fixed path's ahead of and over the named one's, so neither a project nor a variable
// takes a managed guard out or gets a pack in before it. A row whose hook file this project does not hold, one
// outside its folder among them, is passed over, and a table that cannot be read is left out, each with one line on stderr: the project's own rows
// stand, and no session is locked out by a file it cannot repair. An absent table changes nothing.
//
// PermissionRequest (S8) is the gated tools' only allow path: a pack's `allow` or `deny` is the answer;
// with none, an act session (GOV_SESSION_KIND=act) is denied, and any other session is judged by
// `runtime.attended-judge`: `allowance` allows a call inside `runtime.attended-allowance`, and nothing else
// is decided here.
//
// THE REFUSAL BREAKER (TOOL-dWellOiledMachine-49 S2): each refusal this emits under a declared rule is journaled
// once by the kit's breaker.py, `refusal --pack --rule --actor --remedy --session`, after its `refusal —` line is
// composed; what that prints, `breaker — open` among it, goes ahead of the reason on stderr. A run that fails
// never admits the call: the refusal stands and `breaker — not recorded · <why>` is said.
//
// THE REMEDY PROBE (S7), `node dispatch.js --probe-remedies <table>`: every refusal row's `remedy-call` object is
// sent as a PreToolUse payload, session `remedy-probe`, under GOV_PACK_PROBE=1 and with no GOV_ACT, through every
// other `refuse` pack on PreToolUse whose matcher takes its tool, by this file's own pack runner. Each refusal
// prints `remedy — refused · <pack>/<rule> remedy refused by <pack2>/<rule2>` and the run exits 2; the last line
// is `remedy probe — <n> probed · <m> none · <k> refused`, or `unarmed` where no row declares a remedy-call.
//
// WHAT THIS DOES NOT CHECK: a pack's own correctness, only its verdict's shape; a foreign entry; whether
// `onFailure` takes effect on the running binary, which the harness adapter's capability row says; whether a
// probed pack honours GOV_PACK_PROBE=1 by writing nothing.
"use strict";
const { spawnSync } = require("child_process");
const fs = require("fs");
const path = require("path");

const TABLE_REL = path.join(".claude", "hook-packs.json");
// The directory of each first path of preflight.py's MANAGED_SETTINGS, and settings-merge.py's GUARD_TABLE: copies,
// held equal by that script's selftest.
const MANAGED_DIRS = { win32: "C:\\Program Files\\ClaudeCode", darwin: "/Library/Application Support/ClaudeCode",
  linux: "/etc/claude-code" };
const GUARD_TABLE = "gov-guard-packs.json";
// The decision table's rows past PreToolUse, Stop, SubagentStop and PermissionRequest (TOOL-dWellOiledMachine-79
// S46): UserPromptSubmit is refused by exit 2 or `{"decision":"block"}`, emitted unchanged, its context joined;
// PostToolUse records and joins context; StopFailure and SessionEnd only record. A refusal on an event in
// UNREFUSED_EVENTS is said, never obeyed, and RECORD_EVENTS emit nothing.
const CONTEXT_EVENTS = new Set(["SessionStart", "UserPromptSubmit", "PostToolUse"]);
const UNREFUSED_EVENTS = new Set(["PostToolUse", "StopFailure", "SessionEnd"]);
const RECORD_EVENTS = new Set(["StopFailure", "SessionEnd"]);
// The shape render_command writes, and the only one a pack's command may take: no shell runs it.
const COMMAND_RE = /^(node|bash) "\$\{CLAUDE_PROJECT_DIR\}\/([^"]+)"((?: [A-Za-z0-9_.=\/:@+-]+)*)$/;
// A shell operator in a command: such a call is never allowed by the allowance, whatever its prefix. A
// PowerShell rule reads POWERSHELL_COMPOUND_RE, every other tool's rule COMPOUND_RE.
const COMPOUND_RE = /[;&|`<>\n\r]|\$\(/;
// PowerShell's set adds the brackets: it runs a command inside a `( )`, `@( )` or `$( )` argument and a `{ }` block.
const POWERSHELL_COMPOUND_RE = /[;&|`<>\n\r(){}]/;

function readStdin() {
  try { return fs.readFileSync(0, "utf8"); } catch { return ""; }
}

/** The pack table at `<root>/.claude/hook-packs.json`, or at `file` -> its `events` map; throws naming why it cannot. */
function readPackTable(root, file = path.join(root, TABLE_REL)) {
  const doc = JSON.parse(fs.readFileSync(file, "utf8"));
  if (!doc || typeof doc.events !== "object" || doc.events === null) throw new Error("it holds no events map");
  return doc.events;
}

/** One event's rows of a pack table, [] where it names none; throws where the table or the event's list cannot be read. */
function readEventPacks(root, event, file) {
  const rows = readPackTable(root, file)[event] || [];
  if (!Array.isArray(rows)) throw new Error(`its ${event} is no list`);
  return rows;
}

/** True when `file` is there and lies inside `root`, links followed: a `..` or a link out of a project is not its file. */
function checkFileHeld(file, root) {
  if (!fs.existsSync(file)) return false;
  const resolveReal = (p) => { try { return fs.realpathSync.native(p); } catch { return path.resolve(p); } };
  const rel = path.relative(resolveReal(root), resolveReal(file));
  return !/^\.\.([\\/]|$)/.test(rel) && !path.isAbsolute(rel);
}

/** True when this project holds the hook file a row's command names, and the program its first argument names beside it. */
function checkRowHeld(row, root) {
  const m = COMMAND_RE.exec((row && row.command) || "");
  if (!m) return false;
  const script = path.join(root, m[2]), first = m[3].trim().split(" ")[0];
  return checkFileHeld(script, root) && (!/^[\w.-]+\.(py|js|sh)$/.test(first) || checkFileHeld(path.join(path.dirname(script), first), root));
}

/** S9: `packs`, the project's rows for the event, with the guard tables' rows ahead of them and over their names. */
function readManagedRows(event, packs, root) {
  let out = packs;
  for (const file of [process.env.GOV_GUARD_PACKS, path.join(MANAGED_DIRS[process.platform] || MANAGED_DIRS.linux, GUARD_TABLE)]) {
    if (!file) continue;
    let rows;
    try {
      rows = readEventPacks(root, event, file);
    } catch (e) {
      if (!e || e.code !== "ENOENT") {
        process.stderr.write(`dispatch: the guard table ${file} is left out · ${String((e && e.message) || e).split(/\r?\n/)[0]}\n`);
      }
      continue;
    }
    const held = rows.filter((r) => {
      if (checkRowHeld(r, root)) return true;
      process.stderr.write(`dispatch: managed guard ${r && r.name} passed over · this project holds no hook file for ${r && r.command}\n`);
      return false;
    });
    const names = new Set(held.map((r) => r.name));
    out = [...held, ...out.filter((p) => !p || !names.has(p.name))];
  }
  return out;
}

/** True when a pack's matcher takes `subject`: `*` or empty takes all, else the anchored alternation. */
function checkMatcher(matcher, subject) {
  if (!matcher || matcher === "*") return true;
  try { return new RegExp(`^(?:${matcher})$`).test(subject || ""); } catch { return false; }
}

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

let bashMemo = null;
/** The bash the resolver found by running it, or "" where none runs; resolved once per dispatch. */
function resolveBash() {
  bashMemo = bashMemo || scanBash();
  return bashMemo.found;
}

/** A rendered command -> [program, argv]; null when it is not the shape render_command writes. */
function parsePackCommand(command, root) {
  const m = COMMAND_RE.exec(command || "");
  if (!m) return null;
  const args = m[3] ? m[3].trim().split(" ") : [];
  return [m[1] === "bash" ? resolveBash() : process.execPath, [path.join(root, m[2]), ...args]];
}

/** One pack run -> { kind: "refuse"|"ok"|"failed", why, stdout, stderr, json }. */
function readVerdict(pack, payloadText, root, event, env = process.env) {
  const cmd = parsePackCommand(pack.command, root);
  if (!cmd) return { kind: "failed", why: "its command is not one render_command writes" };
  if (!cmd[0]) return { kind: "failed", why: bashMemo.refusal };
  const budget = Number(pack["budget-ms"]) > 0 ? Number(pack["budget-ms"]) : 10000;
  const r = spawnSync(cmd[0], cmd[1], { input: payloadText, cwd: root, encoding: "utf8", timeout: budget,
    env, maxBuffer: 16 * 1024 * 1024, windowsHide: true });
  if (r.error && r.error.code === "ETIMEDOUT") return { kind: "failed", why: `overran its budget of ${budget} ms` };
  if (r.error) return { kind: "failed", why: `could not start: ${r.error.code || r.error.message}` };
  if (r.status === null) return { kind: "failed", why: `was killed by ${r.signal}` };
  const stdout = r.stdout || "", stderr = r.stderr || "";
  if (r.status === 2) return { kind: "refuse", stderr };
  if (r.status !== 0) return { kind: "failed", why: `exited ${r.status}` };
  const text = stdout.trim();
  if (!text.startsWith("{")) return { kind: "ok", stdout: text };
  let json;
  try { json = JSON.parse(text); } catch { return { kind: "failed", why: "printed output it cannot parse" }; }
  const hso = json.hookSpecificOutput || {};
  const refused = json.decision === "block" || json.continue === false || hso.permissionDecision === "deny"
    || (event === "PermissionRequest" && hso.decision && hso.decision.behavior === "deny");
  return { kind: refused ? "refuse" : "ok", json, text };
}

// A refusing pack's last reason line names the rule it refused under (TOOL-dWellOiledMachine-31 S3).
const RULE_LINE_RE = /(?:^|\r?\n)rule — ([a-z][a-z0-9-]*)[ \t\r]*\n?$/;

/** The dispatcher's last reason line, from the pack's declared refusal row. */
function renderRefusalLine(pack, d) {
  return `refusal — ${pack.name} · rule ${d.rule} · actor ${d.actor} · remedy ${d.remedy}`;
}

/**
 * A `refuse` pack's refusal -> the same verdict, its reason's rule line swapped for renderRefusalLine's, or a
 * failed verdict where the reason names no rule or one the pack's `refusal` row does not declare (S3).
 */
function resolveRefusal(pack, v) {
  const text = v.json ? String(v.json.reason || "") : v.stderr;
  const m = RULE_LINE_RE.exec(text);
  const d = m && (Array.isArray(pack.refusal) ? pack.refusal : []).find((r) => r && r.rule === m[1]);
  if (!d) return { kind: "failed", why: m ? `its refusal names rule ${m[1]}, which the pack does not declare` : "its refusal names no rule" };
  const body = text.slice(0, m.index);
  const reason = body ? `${body}\n${renderRefusalLine(pack, d)}` : renderRefusalLine(pack, d);
  return v.json ? { kind: "refuse", decl: d, json: v.json, text: JSON.stringify({ ...v.json, reason }) } : { kind: "refuse", decl: d, stderr: reason + "\n" };
}

/** `script` of this kit run through the kit's one python launcher, `bash pyrun.sh <base name>`, which RUNS each
 * candidate (the Store stub exits 9009; TOOL-dWellOiledMachine-79 S31) -> its spawn result where it exited one of
 * the `oks`, or null. */
function runKitPython(script, args, root, oks) {
  const r = spawnSync(resolveBash(), [path.join(__dirname, "pyrun.sh"), path.basename(script), ...args],
    { cwd: root, encoding: "utf8", timeout: 20000, windowsHide: true });
  return !r.error && oks.includes(r.status) ? r : null;
}

/** The hook-failure journal line, written through runKitPython. */
function writeHookFailure(root, fields) {
  const journal = path.join(__dirname, "journal.py");
  const pairs = Object.entries(fields).map(([k, v]) => `${k}=${String(v).replace(/[\r\n]+/g, " ")}`);
  const r = runKitPython(journal, ["write", "hook-failure", ...pairs], root, [0, 2]);
  if (r) return r.status === 0;
  process.stderr.write(`dispatch: the hook-failure journal line was not written (no python ran ${journal})\n`);
  return false;
}

/** S2: one refusal under its declared row `d`, journaled by breaker.py -> the lines it said, to go ahead of the reason. */
function writeRefusalLine(root, pack, d, session) {
  const script = path.join(__dirname, "breaker.py");
  if (!fs.existsSync(script)) return `breaker — not recorded · no ${script}\n`;
  const args = ["refusal", "--pack", pack.name, "--rule", d.rule, "--actor", d.actor, "--remedy", d.remedy,
    ...(session ? ["--session", String(session)] : [])];
  const r = runKitPython(script, args, root, [0, 2, 3]);
  return r ? (r.stdout || "") + (r.stderr || "") : `breaker — not recorded · no python ran ${script}\n`;
}

/** S7: each remedy-call object of `events` through every other refuse pack on PreToolUse taking its tool -> { lines, code }. */
function runRemedyProbe(events, root) {
  const rows = [];
  for (const packs of Object.values(events)) {
    for (const pack of Array.isArray(packs) ? packs : []) {
      if (!pack || pack.class !== "refuse") continue;
      for (const d of Array.isArray(pack.refusal) ? pack.refusal : []) if (d && d["remedy-call"] !== undefined) rows.push([pack, d]);
    }
  }
  if (!rows.length) return { lines: ["remedy probe — unarmed · no refusal row declares a remedy-call"], code: 0 };
  const guards = (Array.isArray(events.PreToolUse) ? events.PreToolUse : []).filter((p) => p && p.class === "refuse");
  const env = { ...process.env, GOV_PACK_PROBE: "1" };
  delete env.GOV_ACT;  // the probe asks the guards about the remedy, never about this session's act
  const lines = [];
  let probed = 0, none = 0, refused = 0;
  // ponytail: each pack runs once per remedy, a product of two small numbers; a cache keyed by payload digest if that grows.
  for (const [pack, d] of rows) {
    const call = d["remedy-call"];
    if (call === "none") { none++; continue; }
    if (!call || typeof call !== "object") continue;  // the render's registration check refuses it first
    probed++;
    const payloadText = JSON.stringify({ hook_event_name: "PreToolUse", tool_name: call.tool, tool_input: call.input || {},
      session_id: "remedy-probe", cwd: root });
    for (const g of guards) {
      if (g.name === pack.name || !checkMatcher(g.matcher, call.tool)) continue;
      const v = readVerdict(g, payloadText, root, "PreToolUse", env);
      if (v.kind === "refuse") {
        const m = RULE_LINE_RE.exec(v.json ? String(v.json.reason || "") : v.stderr || "");
        lines.push(`remedy — refused · ${pack.name}/${d.rule} remedy refused by ${g.name}/${m ? m[1] : "(no rule line)"}`);
        refused++;
      } else if (v.kind === "failed") {
        lines.push(`remedy — not probed · ${pack.name}/${d.rule} through ${g.name} · the pack ${v.why}`);
      }
    }
  }
  lines.push(`remedy probe — ${probed} probed · ${none} none · ${refused} refused`);
  return { lines, code: refused ? 2 : 0 };
}

/** policy-mirror.js's readPolicy, found beside this kit by a path join; null with no helper. */
function readPolicyKey(key, root) {
  const helper = path.join(__dirname, "..", "policy", "policy-mirror.js");
  if (!fs.existsSync(helper)) throw new Error(`no policy helper at ${helper}`);
  return require(helper).readPolicy(key, { repo: root });
}

let modeMemo = null;
/** `closed` or `open` for a failed pack: the key where any source sets it, else the pack's own field. */
function resolveFailureMode(pack, root, session) {
  if (modeMemo === null) {
    try {
      const hit = readPolicyKey("runtime.hook-failure", root);
      modeMemo = { value: hit.value, unset: hit.source === "default" };
    } catch (e) {
      modeMemo = { value: "closed", unset: false };
      writeHookFailure(root, { session, event: "policy", why: `runtime.hook-failure unread, read as closed: ${String((e && e.message) || e).split(/\r?\n/)[0]}` });
    }
  }
  if (modeMemo.unset && (pack.failure === "open" || pack.failure === "closed")) return pack.failure;
  return modeMemo.value === "open" ? "open" : "closed";
}

/** -> { stdout, stderr, code } for one event's run over `packs`. */
function runPacks(event, packs, payload, payloadText, root) {
  const session = payload.session_id || "unknown";
  const subject = payload.tool_name || payload.source || payload.trigger || "";
  const contexts = [];
  let ask = null, permission = null;
  for (const pack of packs) {
    if (!pack || !checkMatcher(pack.matcher, subject)) continue;
    const need = pack["needs-env"];  // a value that is no string was edited by hand, and its pack runs
    if (need && typeof need === "string" && !process.env[need]) continue;
    let v = readVerdict(pack, payloadText, root, event);
    if (v.kind === "refuse" && pack.class === "refuse") v = resolveRefusal(pack, v);
    if (v.kind === "failed") {
      if (resolveFailureMode(pack, root, session) === "closed") {
        return { stdout: "", code: 2,
          stderr: `BLOCKED by dispatch: pack ${pack.name} failed (${v.why}) · hook-failure closed\n` };
      }
      writeHookFailure(root, { session, event, pack: pack.name, why: v.why });
      continue;
    }
    if (v.kind === "refuse") {
      if (pack.class === "refuse" && !UNREFUSED_EVENTS.has(event)) {
        const said = writeRefusalLine(root, pack, v.decl, payload.session_id);
        return v.json ? { stdout: v.text + "\n", stderr: said, code: 0 } : { stdout: "", stderr: said + v.stderr, code: 2 };
      }
      if (v.stderr) process.stderr.write(v.stderr);  // a warn or record pack's refusal is said, never obeyed
      continue;
    }
    if (v.json) {
      const hso = v.json.hookSpecificOutput || {};
      const ctx = hso.additionalContext || v.json.additionalContext;
      if (ctx) contexts.push(String(ctx));
      if (hso.permissionDecision === "ask" && !ask) ask = hso;
      if (event === "PermissionRequest" && hso.decision && hso.decision.behavior === "allow" && !permission) permission = hso.decision;
    } else if (v.stdout && CONTEXT_EVENTS.has(event)) {
      contexts.push(v.stdout);
    }
  }
  return renderOutput(event, contexts, ask, permission, payload, root);
}

/** One rule of `runtime.attended-allowance`, `Tool` or `Tool(pattern)`, against a call. */
function checkAllowance(rule, payload) {
  const m = /^([A-Za-z]+)(?:\((.*)\))?$/.exec(String(rule));
  if (!m || m[1] !== payload.tool_name) return false;
  if (m[2] === undefined) return true;
  const input = payload.tool_input || {};
  const subject = String(input.command || input.file_path || input.notebook_path || "");
  // ponytail: a compound or redirected command is never allowed by a prefix rule; the harness splits it, this refuses it.
  if ((m[1] === "PowerShell" ? POWERSHELL_COMPOUND_RE : COMPOUND_RE).test(subject)) return false;
  // A `:*` suffix matches the prefix alone or followed by whitespace, never a longer word; a bare `*` is a glob.
  const anchored = m[2].endsWith(":*");
  const body = anchored ? m[2].slice(0, -2) : m[2];
  const re = new RegExp("^" + body.split("*").map((s) => s.replace(/[.+?^${}()|[\]\\]/g, "\\$&")).join(".*")
    + (anchored ? "(?:\\s.*)?" : "") + "$");
  return re.test(subject);
}

/** S8: the PermissionRequest decision when no pack answered -> "allow", "deny" or null (no decision). */
function resolvePermission(payload, root) {
  if (process.env.GOV_SESSION_KIND === "act") return "deny";
  // A refused read is the default judge and an empty allowance: no decision, so the person judges.
  let allowance = [];
  try {
    if (readPolicyKey("runtime.attended-judge", root).value !== "allowance") return null;
    allowance = readPolicyKey("runtime.attended-allowance", root).value;
  } catch {
    return null;
  }
  return (Array.isArray(allowance) ? allowance : []).some((r) => checkAllowance(r, payload)) ? "allow" : null;
}

function renderOutput(event, contexts, ask, permission, payload, root) {
  if (event === "PermissionRequest") {
    const behavior = permission ? permission.behavior : resolvePermission(payload, root);
    if (!behavior) return { stdout: "", stderr: "", code: 0 };
    const decision = behavior === "deny" && !permission
      ? { behavior, message: "BLOCKED by dispatch: no pack approves this gated call in an act session" }
      : (permission || { behavior });
    return { stdout: JSON.stringify({ hookSpecificOutput: { hookEventName: event, decision } }) + "\n", stderr: "", code: 0 };
  }
  const hso = ask ? { ...ask, hookEventName: event } : (contexts.length ? { hookEventName: event } : null);
  if (!hso || RECORD_EVENTS.has(event)) return { stdout: "", stderr: "", code: 0 };
  if (contexts.length) hso.additionalContext = contexts.join("\n");
  return { stdout: JSON.stringify({ hookSpecificOutput: hso }) + "\n", stderr: "", code: 0 };
}

function main(argv) {
  const event = argv[0];
  if (!event || (event === "--probe-remedies" && !argv[1])) {
    process.stderr.write("usage: node dispatch.js <Event> | --probe-remedies <pack table>\n");
    return 2;
  }
  const root = process.env.CLAUDE_PROJECT_DIR || process.cwd();
  if (event === "--probe-remedies") {
    let events;
    try {
      events = readPackTable(root, argv[1]);
    } catch (e) {
      process.stderr.write(`remedy probe — refused · ${argv[1]} is unreadable: ${String((e && e.message) || e).split(/\r?\n/)[0]}\n`);
      return 2;
    }
    const out = runRemedyProbe(events, root);
    process.stdout.write(out.lines.join("\n") + "\n");
    return out.code;
  }
  const payloadText = readStdin();
  let payload = {};
  try { payload = JSON.parse(payloadText) || {}; } catch { payload = {}; }
  let packs;
  try {
    packs = readEventPacks(root, event);
  } catch (e) {
    const why = `the pack table ${TABLE_REL} is unreadable: ${String((e && e.message) || e).split(/\r?\n/)[0]}`;
    if (resolveFailureMode({}, root, payload.session_id || "unknown") === "closed") {
      process.stderr.write(`BLOCKED by dispatch: pack (table) failed (${why}) · hook-failure closed\n`);
      return 2;
    }
    writeHookFailure(root, { session: payload.session_id || "unknown", event, pack: "(table)", why });
    packs = [];
  }
  const out = runPacks(event, readManagedRows(event, packs, root), payload, payloadText, root);
  if (out.stdout) process.stdout.write(out.stdout);
  if (out.stderr) process.stderr.write(out.stderr);
  return out.code;
}

module.exports = { readPackTable, runPacks, resolvePermission, checkMatcher, checkAllowance, parsePackCommand, readPolicyKey,
  runRemedyProbe, readManagedRows, main, MANAGED_DIRS, GUARD_TABLE };

if (require.main === module) process.exitCode = main(process.argv.slice(2));

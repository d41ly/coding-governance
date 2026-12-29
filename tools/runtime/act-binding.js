#!/usr/bin/env node
// act-binding.js <PermissionRequest|PreToolUse> — every gated call of an act session bound to the one call its
// act names and to the epoch the node holds (TOOL-dWellOiledMachine-7 S4, S5).
//
// Two packs run it: `act-binding` at PermissionRequest decides, failing closed, and its `allow` or `deny` is the
// dispatcher's answer; `act-binding-early` at PreToolUse, failing open, only refuses early: it never prints an
// allow and never creates `<act>.admitted`. In a session whose environment lacks GOV_SESSION_KIND=act or GOV_ACT
// it makes no decision and reads nothing, but for one call: in a session with no GOV_SESSION_KIND, the owner's
// hosting the driver, a main-loop Workflow call whose args carry `act` is judged by rules 2 and 4 alone, against
// that act's binding, named call and held epoch, the hosted marker's where no supervisor's pid file names one
// (TOOL-dWellOiledMachine-25 S5); a call carrying no `act` is the owner's own and gets no decision. Otherwise it
// reads the facts once, through this kit's pyrun.sh running `act_binding.py facts <session> <act>`, and the first
// rule that applies answers:
//   1. no session binding, or one naming another act: deny no-binding;
//   2. the act's binding `not-local` or `malformed`, or on another epoch than the node holds: deny stale-epoch,
//      with the binding's `why` where it carries one;
//   3. a call carrying `agent_id`, made inside the admitted call: allow;
//   4. a main-loop Workflow call: allow once, when the named call's tool is Workflow, `scriptPath` resolves to its
//      target, `args.act` is the act and the args hash to its `args-sha`; else deny unnamed-call naming each field.
//      Then the call's `args.roles`, `args.efforts` and its harness row's `fan` (the facts' `harness-fan`, over
//      the stage keys of `shape-parts`) are hashed by `handoff.py shape-digest`'s rule: equal to the named call's
//      `shape` admits; else, under `roles.shape-enforce` `refuse` (its default, and what a refused read or no
//      policy helper reads), deny shape naming each part that differs, and under `record` allow and write
//      `<act>.shape-mismatch.json` beside the named call naming them (TOOL-dWellOiledMachine-19 S4);
//   5. a main-loop Agent call: deny agent-call;
//   6. a main-loop Bash or PowerShell call: allow where an `allow` entry matches it, by the dispatcher's own
//      `checkAllowance`; else deny shell-allow;
//   7. a main-loop write tool: allow where the named call's tool is `none`; else deny write-tool.
// A deny is exit 2 with its text on stderr, first line `BLOCKED by act-binding: <rule> · <act> · <what differs>`,
// last line the rule line the dispatcher swaps for the pack's declared refusal.
//
// WHAT THIS DOES NOT CHECK: what an agent inside the admitted call does, which the guard packs judge at
// PreToolUse; how many agents the admitted script starts, which `act_binding.py reconcile` reads at the act's end.
"use strict";
const { spawnSync } = require("child_process");
const crypto = require("crypto");
const fs = require("fs");
const path = require("path");
const { checkAllowance, parsePackCommand, readPolicyKey } = require("./dispatch.js");

const SHELL_TOOLS = new Set(["Bash", "PowerShell"]);
const WRITE_TOOLS = new Set(["Write", "Edit", "MultiEdit", "NotebookEdit"]);
const FACTS_BOUND_MS = 4500;   // inside the packs' budget-ms of 5000

/** `v` as JSON with every object's keys sorted and no whitespace: Python's `sort_keys` and compact separators. */
function renderCanonicalJson(v) {
  if (Array.isArray(v)) return "[" + v.map(renderCanonicalJson).join(",") + "]";
  if (v && typeof v === "object") {
    return "{" + Object.keys(v).sort().map((k) => JSON.stringify(k) + ":" + renderCanonicalJson(v[k])).join(",") + "}";
  }
  return JSON.stringify(v === undefined ? null : v);
}

/** The first 12 hex of the SHA-256 of the args without `returns`, as act_binding.py's derive_args_sha. */
function deriveArgsSha(args) {
  const body = {};
  for (const k of Object.keys(args)) if (k !== "returns") body[k] = args[k];
  return crypto.createHash("sha256").update(renderCanonicalJson(body), "utf8").digest("hex").slice(0, 12);
}

/** S4 of TOOL-dWellOiledMachine-19: the parts, of roles, efforts, fan, in which a call's shape differs from the
 * named call's: `args.roles`, `args.efforts` and `fan`, the harness row's value at each stage key of the named
 * `shape-parts`, hashed as `handoff.py shape-digest` hashes; `["shape"]` where the named call carries none. An
 * experiment's `experiment` part, its cases blob and table, is no call input: it is hashed as named
 * (TOOL-dWellOiledMachine-30 S1), and the reconcile holds the run to it. */
function checkShapeCall(args, named, harnessFan) {
  const parts = named && named["shape-parts"];
  if (!named || !named.shape || !parts || typeof parts !== "object") return ["shape"];
  const row = harnessFan && typeof harnessFan === "object" ? harnessFan : null;
  const fan = {};
  for (const k of Object.keys(parts.fan || {})) fan[k] = row && k in row ? row[k] : null;
  const call = { efforts: args.efforts, fan, roles: args.roles };
  if (parts.experiment !== undefined) call.experiment = parts.experiment;
  const digest = crypto.createHash("sha256").update(renderCanonicalJson(call), "utf8").digest("hex").slice(0, 12);
  if (digest === named.shape) return [];
  const differs = ["roles", "efforts", "fan"].filter((p) => renderCanonicalJson(call[p]) !== renderCanonicalJson(parts[p]));
  return differs.length ? differs : ["shape"];
}

/** `roles.shape-enforce` through the policy kit's in-process reader: `record`, or `refuse` for anything else. */
function readShapeEnforce(root) {
  try { return readPolicyKey("roles.shape-enforce", root).value === "record" ? "record" : "refuse"; } catch { return "refuse"; }
}

/** A Workflow call's args as an object, parsed where the harness sent a string; null otherwise. */
function readWorkflowArgs(input) {
  let a = input && input.args;
  if (typeof a === "string") {
    try { a = JSON.parse(a); } catch { return null; }
  }
  return a && typeof a === "object" && !Array.isArray(a) ? a : null;
}

/** A script path resolved against `base`, symlinks followed, as compared: relative to `top`, `/`-separated,
 * folded to lower case on Windows, as the spawn guard resolves a harness. */
function resolveScriptKey(p, base, top) {
  const folded = process.platform === "win32" ? String(p).replace(/\\/g, "/").replace(/^\/([A-Za-z])\//, "$1:/") : String(p);
  const resolveRealPath = (q) => { try { return fs.realpathSync(q); } catch { return q; } };
  const rel = path.relative(resolveRealPath(top), resolveRealPath(path.resolve(base, folded))).replace(/\\/g, "/");
  return process.platform === "win32" ? rel.toLowerCase() : rel;
}

/** TOOL-dWellOiledMachine-25 S5: the act a hosted call names, in a session with no GOV_SESSION_KIND, the owner's
 * hosting the driver: a main-loop Workflow call whose args carry `act`; null for any other call, the owner's own. */
function readHostedAct(payload, env) {
  if (env.GOV_SESSION_KIND || payload.tool_name !== "Workflow") return null;
  const args = readWorkflowArgs(payload.tool_input || {});
  return args && typeof args.act === "string" && args.act ? args.act : null;
}

/** S4: one gated call against the facts -> { decision: "allow"|"deny"|null, rule, why, admit }. A hosted call
 * (`readHostedAct`) is judged by rules 2 and 4 alone, against the act its args name. */
function resolveActCall(payload, facts, env = process.env, readEnforce = readShapeEnforce) {
  const hosted = readHostedAct(payload, env);
  if (!hosted && (env.GOV_SESSION_KIND !== "act" || !env.GOV_ACT)) return { decision: null };
  const act = hosted || env.GOV_ACT, tool = payload.tool_name, input = payload.tool_input || {};
  const buildDeny = (rule, why) => ({ decision: "deny", rule, why });
  if (!hosted) {
    const bound = facts["session-act"];
    if (!bound) return buildDeny("no-binding", `no binding for session ${payload.session_id || "unknown"}`);
    if (bound !== act) return buildDeny("no-binding", `no binding for this act: the session binding names ${bound}`);
  }
  const b = facts.binding || {};
  if (b.source === "not-local" || b.source === "malformed") return buildDeny("stale-epoch", `stale epoch: the act's binding reads ${b.source}${b.why ? `: ${b.why}` : ""}`);
  if (String(b.epoch) !== String(facts["held-epoch"])) {
    return buildDeny("stale-epoch", `stale epoch: the binding holds ${b.epoch}, the node holds ${facts["held-epoch"]}`);
  }
  if (payload.agent_id && !hosted) return { decision: "allow", rule: "agent" };
  const named = facts.named || null;
  if (tool === "Workflow") {
    if (!named || named.tool !== "Workflow") return buildDeny("unnamed-call", `no Workflow is named: the named call's tool is ${named ? named.tool : "unread"}`);
    const differs = [];
    if (resolveScriptKey(input.scriptPath || "", payload.cwd || process.cwd(), facts.top) !== resolveScriptKey(named.target, facts.top, facts.top)) {
      differs.push(`scriptPath ${input.scriptPath || "(none)"} is not ${named.target}`);
    }
    const args = readWorkflowArgs(input);
    if (!args) {
      differs.push("args is no object");
    } else {
      if (args.act !== act) differs.push(`args.act ${args.act === undefined ? "(none)" : args.act} is not ${act}`);
      const sha = deriveArgsSha(args);
      if (sha !== named["args-sha"]) differs.push(`args-sha ${sha} is not ${named["args-sha"]}`);
    }
    if (facts.admitted) differs.push("the named call was admitted already, and runs once");
    if (differs.length) return buildDeny("unnamed-call", differs.join("; "));
    const shape = checkShapeCall(args, named, facts["harness-fan"]);
    if (shape.length && readEnforce(facts.top) !== "record") return buildDeny("shape", `${shape.join(", ")} differ`);
    return { decision: "allow", rule: "named-call", admit: true, mismatch: shape.length ? shape : null };
  }
  if (tool === "Agent") return buildDeny("agent-call", "no act names a main-loop Agent call");
  if (SHELL_TOOLS.has(tool)) {
    const allow = named && Array.isArray(named.allow) ? named.allow : [];
    if (allow.some((r) => checkAllowance(r, payload))) return { decision: "allow", rule: "shell" };
    return buildDeny("shell-allow", `${tool} ${String(input.command || "").split(/\r?\n/)[0].slice(0, 120)} matches no allow entry`);
  }
  if (WRITE_TOOLS.has(tool)) {
    return named && named.tool === "none" ? { decision: "allow", rule: "write" } : buildDeny("write-tool", `${tool} from the main loop of a Workflow act`);
  }
  return { decision: null };
}

/** A deny's text: the BLOCKED line, then the rule line the dispatcher reads. */
function renderDeny(act, d) {
  return `BLOCKED by act-binding: ${d.rule} · ${act} · ${d.why}\n` + "rule — " + d.rule + "\n";
}

/** S3's facts through pyrun.sh -> { ok, value } or { ok: false, why }. */
function readFacts(sid, act, root) {
  // The bash the dispatcher runs a `bash` pack with: Git's on Windows, never the WSL launcher a bare `bash` names.
  const [bash] = parsePackCommand('bash "${CLAUDE_PROJECT_DIR}/pyrun.sh"', __dirname);
  if (!bash) return { ok: false, why: "no bash runs" };
  const r = spawnSync(bash, [path.join(__dirname, "pyrun.sh"), "act_binding.py", "facts", sid, act],
    { cwd: root, encoding: "utf8", timeout: FACTS_BOUND_MS, windowsHide: true });
  if (r.error) return { ok: false, why: r.error.code || r.error.message };
  if (r.status !== 0) return { ok: false, why: `exit ${r.status}: ${(r.stderr || "").trim().split(/\r?\n/).pop()}` };
  try { return { ok: true, value: JSON.parse(r.stdout) }; } catch { return { ok: false, why: "unparseable facts" }; }
}

function main(argv) {
  const event = argv[0];
  if (event !== "PermissionRequest" && event !== "PreToolUse") {
    process.stderr.write("usage: node act-binding.js <PermissionRequest|PreToolUse>\n");
    return 1;
  }
  const env = process.env;
  const acting = env.GOV_SESSION_KIND === "act" && env.GOV_ACT;
  if (!acting && env.GOV_SESSION_KIND) return 0;
  let payload = {};
  try { payload = JSON.parse(fs.readFileSync(0, "utf8")) || {}; } catch { payload = {}; }
  const act = acting ? env.GOV_ACT : readHostedAct(payload, env);
  if (!act) return 0;   // the owner's own call, which carries no act: the attended judge's
  const facts = readFacts(String(payload.session_id || "none"), act, env.CLAUDE_PROJECT_DIR || process.cwd());
  if (!facts.ok) {
    process.stderr.write(`act-binding: the facts were not read: ${facts.why}\n`);
    return 1;
  }
  let d = resolveActCall(payload, facts.value, env);
  if (d.decision === "allow" && d.admit && event === "PermissionRequest") {
    try {
      fs.writeFileSync(facts.value["admitted-path"], new Date().toISOString() + "\n", { encoding: "utf8", flag: "wx" });
      if (d.mismatch) {
        const held = facts.value["admitted-path"].replace(/\.admitted$/, ".shape-mismatch.json");
        fs.writeFileSync(held, JSON.stringify({ act, parts: d.mismatch, at: new Date().toISOString() }) + "\n", { encoding: "utf8" });
      }
    } catch (e) {
      d = { decision: "deny", rule: "unnamed-call", why: e.code === "EEXIST" ? "the named call was admitted already, and runs once"
        : `the admitted marker was not written: ${e.code || e.message}` };
    }
  }
  if (d.decision === "deny") {
    process.stderr.write(renderDeny(act, d));
    return 2;
  }
  if (d.decision === "allow" && event === "PermissionRequest") {
    process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: event, decision: { behavior: "allow" } } }) + "\n");
  }
  return 0;
}

module.exports = { resolveActCall, deriveArgsSha, checkShapeCall };

if (require.main === module) process.exitCode = main(process.argv.slice(2));

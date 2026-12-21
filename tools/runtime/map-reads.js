#!/usr/bin/env node
// map-reads.js — the `map-reads` record pack at PostToolUse (TOOL-dWellOiledMachine-24 S1).
//
// Reads the payload from stdin and acts only when `tool_input.command` matches MAP_CALL_RE: a call of
// `gov_map.py`, the stand-in for `gov map`, or the words `gov map` at a command position. On a match whose
// payload carries a non-empty `agent_type` it runs `map_reads.py record --role <agent_type> --session
// <session_id>`, with `--act <GOV_ACT>` where the environment carries one, through this kit's pyrun.sh, which
// resolves the interpreter. A main loop's call carries no `agent_type` and is never judged. It never blocks and
// exits 0 on every path, the record class's rule; a payload that is not JSON is one stderr line.
//
// WHAT THIS DOES NOT CHECK: a map command spelled through a variable or run from a script, which no pattern
// over the command's text can see; until TOOL-dTotalRecall-14's map command lands no live call matches.
"use strict";
const { spawnSync } = require("child_process");
const fs = require("fs");
const path = require("path");
const { parsePackCommand } = require("./dispatch.js");

const MAP_CALL_RE = /(?:^|[\s"'\/\\])gov_map\.py\b|(?:^|[;&|(`\n]|\$\()\s*gov\s+map(?:\s|$)/;
const RECORD_BOUND_MS = 2800;   // inside the pack's budget-ms of 3000

function main() {
  let payload;
  try { payload = JSON.parse(fs.readFileSync(0, "utf8")); } catch (e) { payload = null; }
  if (!payload || typeof payload !== "object") {
    process.stderr.write("map-reads: the payload is not a JSON object, so no map read is judged\n");
    return;
  }
  const command = String((payload.tool_input && payload.tool_input.command) || "");
  const role = typeof payload.agent_type === "string" ? payload.agent_type.trim() : "";
  if (!MAP_CALL_RE.test(command) || !role) return;
  const args = ["map_reads.py", "record", `--role=${role}`, `--session=${String(payload.session_id || "")}`];
  if (process.env.GOV_ACT) args.push(`--act=${process.env.GOV_ACT}`);
  // The bash the dispatcher runs a `bash` pack with: Git's on Windows, never the WSL launcher a bare `bash` names.
  const [bash] = parsePackCommand('bash "${CLAUDE_PROJECT_DIR}/pyrun.sh"', __dirname);
  const r = spawnSync(bash, [path.join(__dirname, "pyrun.sh"), ...args],
    { cwd: process.env.CLAUDE_PROJECT_DIR || process.cwd(), encoding: "utf8", timeout: RECORD_BOUND_MS, windowsHide: true });
  if (r.error) process.stderr.write(`map-reads: not recorded: ${r.error.code || r.error.message}\n`);
  else if (r.stderr) process.stderr.write(r.stderr);
}

try { main(); } catch (e) { process.stderr.write(`map-reads: not recorded: ${e.message}\n`); }
process.exitCode = 0;

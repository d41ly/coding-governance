#!/usr/bin/env node
// breaker-gate.js — the `breaker` pack (TOOL-dWellOiledMachine-49 S5), on PreToolUse over the gated tools.
//
// An act whose refusal breaker opened has its typed refusal return at `<git-common-dir>/gov/breaker/<act>.json`,
// written by breaker.py. This refuses every call of that act, the act named by GOV_ACT, with the return verbatim
// and the instruction to return it as the act's final answer, under its one declared rule `breaker-open`. It
// reads one file and spawns nothing: the git common dir is found by reading `.git` and its `commondir`. With no
// act, or no return, it admits. A return it cannot read for any reason but its absence throws, a failed pack.
//
// WHAT THIS DOES NOT CHECK: that the return is well formed, which breaker.py wrote whole by one rename; a call of
// a tool outside its matcher; an act whose project dir is not the work tree's root.
"use strict";
const fs = require("fs");
const path = require("path");

const ACT_RE = /^act-[0-9a-f]{12}$/;

/** The typed refusal return breaker.py wrote for `act` in the clone at `root` -> its text, null where absent. */
function readBreakerReturn(root, act) {
  let gitDir = path.join(root, ".git");
  let st;
  try { st = fs.statSync(gitDir); } catch { return null; }
  if (st.isFile()) {
    const m = /^gitdir: (.+)$/m.exec(fs.readFileSync(gitDir, "utf8"));
    if (!m) return null;
    gitDir = path.resolve(root, m[1].trim());
  }
  let common = gitDir;
  try { common = path.resolve(gitDir, fs.readFileSync(path.join(gitDir, "commondir"), "utf8").trim()); } catch { /* its own common dir */ }
  try {
    return fs.readFileSync(path.join(common, "gov", "breaker", act + ".json"), "utf8");
  } catch (e) {
    if (e && e.code === "ENOENT") return null;
    throw e;
  }
}

function main() {
  const act = process.env.GOV_ACT || "";
  if (!ACT_RE.test(act)) return 0;  // an owner session is never broken
  const text = readBreakerReturn(process.env.CLAUDE_PROJECT_DIR || process.cwd(), act);
  if (text === null) return 0;
  let rule = "(an unreadable return)";
  try { rule = String(JSON.parse(text).rule || rule); } catch { /* the return is still the answer */ }
  process.stderr.write(`BLOCKED by breaker: act ${act} ended by rule ${rule}\n${text.trim()}\n`
    + "return this typed refusal as the act's final answer, and make no other call\nrule — breaker-open\n");
  return 2;
}

module.exports = { readBreakerReturn };

if (require.main === module) process.exitCode = main();

#!/usr/bin/env node
// visual-capture.js — the `visual.capture` adapter's DevTools driver (TOOL-dWellOiledMachine-29 S2).
//
// Reads one JSON request on stdin, written by visual_capture.py: `browser` (a Chromium-family binary), `profile`
// (a fresh user-data directory), `out` (the scratch directory screenshots land in), `bound` (seconds per
// navigation), `pages` ([{page, url}]), `viewports` ([[W, H]]) and `probes` ([[name, expression]]). It starts the
// browser headless on `--remote-debugging-port=0`, reads the DevTools endpoint from its stderr, and over node's
// built-in WebSocket disables the cache, then per page and viewport sets the viewport, navigates, waits for the
// load event, collects the console, evaluates each probe by value, reads `document.body.innerText` and captures
// the page. Prints one JSON object, `{version, captures}`, and exits 0; `{error}` and exit 2 where the browser
// or the socket failed. It kills the browser's process tree on every exit path.
//
// WHAT IT DOES NOT CHECK: what a probe means or whether a screenshot is clean, both visual_capture.py's.
"use strict";
const { spawn, spawnSync } = require("child_process");
const fs = require("fs");
const path = require("path");

let browserProc = null;

function runTreeKill() {
  const proc = browserProc;
  if (!proc || proc.exitCode !== null || proc.signalCode !== null) return;
  try {
    if (process.platform === "win32") {
      spawnSync("taskkill", ["/F", "/T", "/PID", String(proc.pid)], { stdio: "ignore", encoding: "utf8", timeout: 30000 });
    } else {
      process.kill(-proc.pid, "SIGKILL");
    }
  } catch (e) { /* already gone */ }
  try { proc.kill("SIGKILL"); } catch (e) { /* already gone */ }
}

function runBrowser(req) {
  return new Promise((resolve, reject) => {
    const args = ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${req.profile}`, "--no-first-run",
      "--no-default-browser-check", "--disable-extensions", "--disable-gpu", "about:blank"];
    const proc = spawn(req.browser, args, { stdio: ["ignore", "ignore", "pipe"], detached: process.platform !== "win32" });
    browserProc = proc;
    let seen = "";
    proc.stderr.setEncoding("utf8");
    proc.stderr.on("data", (d) => {
      seen += d;
      const m = /DevTools listening on (ws:\/\/\S+)/.exec(seen);
      if (m) resolve(m[1]);
      const refused = /^.*remote debugging is disallowed.*$/im.exec(seen);
      if (refused) reject(new Error(`the browser refused DevTools: ${refused[0].trim()}`));
    });
    proc.on("error", (e) => reject(new Error(`the browser did not start: ${e.message}`)));
    proc.on("exit", (c) => reject(new Error(`the browser exited ${c} before it named its DevTools endpoint`)));
  });
}

function readSocket(url) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(url);
    const pending = new Map();
    const listeners = [];
    let next = 0;
    ws.onmessage = (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id === undefined) {
        for (const fn of listeners) fn(msg);
        return;
      }
      const p = pending.get(msg.id);
      pending.delete(msg.id);
      if (p && msg.error) p.reject(new Error(`${p.method}: ${msg.error.message}`));
      else if (p) p.resolve(msg.result || {});
    };
    ws.onerror = () => reject(new Error("the DevTools socket failed"));
    ws.onopen = () => resolve({
      send(method, params = {}, sessionId) {
        const id = ++next;
        ws.send(JSON.stringify({ id, method, params, sessionId }));
        return new Promise((res, rej) => pending.set(id, { resolve: res, reject: rej, method }));
      },
      listen(fn) { listeners.push(fn); },
      close() { ws.close(); },
    });
  });
}

function readLoaded(state, ms) {
  return new Promise((resolve) => {
    const t0 = Date.now();
    const readTick = () => (state.loaded ? resolve(true) : Date.now() - t0 > ms ? resolve(false) : setTimeout(readTick, 50));
    readTick();
  });
}

function readConsoleText(args) {
  return (args || []).map((a) => (a.value !== undefined ? String(a.value) : a.description || "")).join(" ");
}

async function runVisualDriver(req) {
  const cdp = await readSocket(await runBrowser(req));
  const version = (await cdp.send("Browser.getVersion")).product || "";
  const { targetId } = await cdp.send("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await cdp.send("Target.attachToTarget", { targetId, flatten: true });
  const runCommand = (method, params) => cdp.send(method, params, sessionId);
  const state = { loaded: false, console: [] };
  cdp.listen((msg) => {
    if (msg.sessionId !== sessionId) return;
    const p = msg.params || {};
    if (msg.method === "Page.loadEventFired") state.loaded = true;
    else if (msg.method === "Runtime.consoleAPICalled") {
      const level = p.type === "warning" ? "warning" : p.type === "error" || p.type === "assert" ? "error" : p.type;
      state.console.push({ level, text: readConsoleText(p.args) });
    } else if (msg.method === "Runtime.exceptionThrown") {
      const d = p.exceptionDetails || {};
      state.console.push({ level: "error", text: (d.exception || {}).description || d.text || "" });
    } else if (msg.method === "Log.entryAdded") {
      state.console.push({ level: p.entry.level, text: p.entry.text });
    }
  });
  for (const m of ["Page.enable", "Runtime.enable", "Log.enable", "Network.enable"]) await runCommand(m);
  await runCommand("Network.setCacheDisabled", { cacheDisabled: true });
  const readValue = async (expression) => {
    const r = await runCommand("Runtime.evaluate", { expression, returnByValue: true });
    return r.exceptionDetails ? null : (r.result || {}).value;
  };
  const captures = [];
  let n = 0;
  for (const page of req.pages) {
    for (const [w, h] of req.viewports) {
      await runCommand("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false });
      state.loaded = false;
      state.console = [];
      await runCommand("Page.navigate", { url: page.url });
      const navigated = await readLoaded(state, req.bound * 1000);
      const probes = {};
      for (const [name, expr] of req.probes) probes[name] = await readValue(expr);
      const measured = await readValue("window.innerWidth + 'x' + window.innerHeight");
      const text = await readValue("document.body ? document.body.innerText : ''");
      const shot = await runCommand("Page.captureScreenshot", { format: "png" });
      const png = path.join(req.out, `${++n}.png`);
      fs.writeFileSync(png, shot.data || "", { encoding: "base64" });
      captures.push({ page: page.page, viewport: `${w}x${h}`, navigated, measured, console: state.console, probes,
        text: text || "", png });
    }
  }
  try { await cdp.send("Browser.close"); } catch (e) { /* the kill below ends it */ }
  cdp.close();
  return { version, captures };
}

async function main() {
  let req;
  try {
    req = JSON.parse(fs.readFileSync(0, "utf8"));
  } catch (e) {
    return [{ error: `the request is unreadable: ${e.message}` }, 2];
  }
  const navigations = (req.pages || []).length * (req.viewports || []).length + 1;
  const timer = setTimeout(() => {
    runTreeKill();
    process.stdout.write(JSON.stringify({ error: `the driver overran ${req.bound}s per navigation` }) + "\n",
      () => process.exit(2));
  }, req.bound * navigations * 1000);
  try {
    return [await runVisualDriver(req), 0];
  } catch (e) {
    return [{ error: String((e && e.message) || e) }, 2];
  } finally {
    clearTimeout(timer);
    runTreeKill();
  }
}

main().then(([out, code]) => process.stdout.write(JSON.stringify(out) + "\n", () => process.exit(code)));

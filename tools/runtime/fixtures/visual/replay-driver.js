#!/usr/bin/env node
// replay-driver.js — the visual.capture fixture's stand-in driver, named by GOV_VISUAL_DRIVER in the offline plants.
// It reads the request visual_capture.py writes on stdin, starts no browser, and replays `recorded.json` beside it:
// each capture's `png` base64 is written into the request's `out` directory as the real driver writes it.
"use strict";
const fs = require("fs");
const path = require("path");

function runReplay() {
  const req = JSON.parse(fs.readFileSync(0, "utf8"));
  const rec = JSON.parse(fs.readFileSync(path.join(__dirname, "recorded.json"), "utf8"));
  rec.captures.forEach((c, i) => {
    const png = path.join(req.out, `${i + 1}.png`);
    fs.writeFileSync(png, c.png, { encoding: "base64" });
    c.png = png;
  });
  process.stdout.write(JSON.stringify(rec) + "\n");
}

runReplay();

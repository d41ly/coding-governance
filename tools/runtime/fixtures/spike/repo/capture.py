"""The runtime spike's capture hook: append the payload it received to hooks.jsonl, one line.

On SubagentStop it also appends one `spike.persisted` line: the input of the agent's last
StructuredOutput call in `agent_transcript_path`, the return as a ledger would persist it. `--hold N`
sleeps N seconds after capturing, the hold a PreToolUse entry places on the marked call.
"""
import json
import os
import sys
import time

raw = sys.stdin.buffer.read().decode("utf-8", "replace")
home = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
lines = [" ".join(raw.split("\n")).strip()]
try:
    payload = json.loads(raw)
except ValueError:
    payload = {}
if payload.get("hook_event_name") == "SubagentStop":
    found = None
    try:
        with open(payload.get("agent_transcript_path") or "", encoding="utf-8") as f:
            for ln in f:
                try:
                    ev = json.loads(ln)
                except ValueError:
                    continue
                for c in (ev.get("message") or {}).get("content") or []:
                    if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") == "StructuredOutput":
                        found = c.get("input")
    except OSError:
        pass
    lines.append(json.dumps({"hook_event_name": "spike.persisted", "agent_id": payload.get("agent_id"),
                             "return": found}))
with open(os.path.join(home, "hooks.jsonl"), "a", encoding="utf-8", newline="\n") as f:
    f.write("".join(ln + "\n" for ln in lines))
if "--hold" in sys.argv:
    time.sleep(int(sys.argv[sys.argv.index("--hold") + 1]))

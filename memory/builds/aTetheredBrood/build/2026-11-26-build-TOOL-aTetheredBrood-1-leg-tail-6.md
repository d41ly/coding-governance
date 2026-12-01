# TOOL-aTetheredBrood-1 leg-tail 6 — leak shapes (every leftover ends within its bound) failed in run unattended-179571490333886222051-1597817

**Serves:** leg-tail TOOL-aTetheredBrood-1

- **Leg:** leak shapes (every leftover ends within its bound)
- **Hash:** 6a3224717d918f48eb79e043be1a8d63d77fef4c
- **Run:** unattended-179571490333886222051-1597817
- **Sha:** 6958bba7ee08c0d482b73b26fdb3dcd4e502b330
- **Cause:** run:aTetheredBrood

```
refusal procsub-wait-loop	R1 refuses `tail -f /dev/null`: python "C:/projects/coding-governance/.claude/worktrees/unattended-leftover-processes-eebbac/tools/process-monitor/wait.py" --bound <seconds> --exists <file>
refusal pipe-reader-exits	R2 refuses `tail -f /dev/null`: python "C:/projects/coding-governance/.claude/worktrees/unattended-leftover-processes-eebbac/tools/process-monitor/wait.py" --bound <seconds> --exists <file>
refusal pipe-grep-m1	R2 refuses `tail -f f.txt`: python "C:/projects/coding-governance/.claude/worktrees/unattended-leftover-processes-eebbac/tools/process-monitor/wait.py" --bound <seconds> --exists <file>
refusal monitor-pipeline	R2 refuses `tail -f f.txt`: python "C:/projects/coding-governance/.claude/worktrees/unattended-leftover-processes-eebbac/tools/process-monitor/wait.py" --bound <seconds> --exists <file>
refusal coproc	R2 refuses `coproc tail -f /dev/null`: python "C:/projects/coding-governance/.claude/worktrees/unattended-leftover-processes-eebbac/tools/process-monitor/wait.py" --bound <seconds> --exists <file>
reread settles	ok: LEFTOVER after 2 read(s)
reread stays-blind	ok: UNSURE after 3 read(s)
reread break	ok: UNSURE after 1 read(s)
shape timeout-msys-tree	ok
shape timeout-native-grandchild	ok
shape monitor-until-loop	ok
shape stop-native-child	ok
shape timeout-native-spawns-native	ok
shape stop-bash-msys-grandchild	RED: the shape leaked nothing, so it tests nothing
shape wait-replacement	ok
shape amp-msys	ok
shape amp-native	ok
shape amp-msys-redir	ok
shape pipe-reader-exits	ok
shape pipe-grep-m1	ok
shape procsub-wait-loop	ok
shape stop-bash-native-grandchild	ok
shape stop-script-bg	ok
shape kill-shell-only	ok
shape monitor-pipeline	ok
shape agent-call-stopped	RED: expected LEFTOVER, and read 8444 sleep.exe LIVE (3 a live ancestry to its owner)
shape nohup	RED: expected KEPT, and read 34668 nohup.exe UNSURE (8a no reader's answer for its environment could be taken)
shape coproc	ok
shape disown	ok
shape session-killed-bg-native	ok
shape session-killed-mid-call	ok
shape session-closed	ok
shape bar-wall	ok
shape nohup-native	ok
shape watcher-killed	ok
shape native-detached	ok
shape bar-stopped	RED: expected LEFTOVER, and read 40328 bash.exe UNSURE (8a no reader's answer for its environment could be taken); 17468 bash.exe UNSURE (8a no reader's answer for its environment could be taken)
shape node-detached	ok
truth blind-source	ok
shape lander-stopped	ok
truth conf-unreadable	ok
shape start-process	ok
shape post-merge-detached	RED: expected LIVE, and read 16204 bash.exe UNSURE (8a no reader's answer for its environment could be taken); 31660 bash.exe UNSURE (8a no reader's answer for its environment could be taken)
truth planted-counts	ok
truth heartbeat-missing	ok
case sibling-session	ok
case outside-roots	ok
case live-background-call	ok
case unregistered-session	ok
case other-repository	ok
case older-live-call	ok
case owner-alive	ok
case graphical-program	ok
case kept-name	ok
case reused-target-pid	ok
case kept-descendant	ok
case listener	ok
case reused-owner-pid	ok
case nohup-live-session	ok
leak-shapes: RED · 33 shape(s) run, 2 not of this host · 14 case(s), 14 break(s) · 4 truth case(s) · 409 file(s), 402 construct line(s) scanned · 5 red, 0 not exercised · 360 s
```

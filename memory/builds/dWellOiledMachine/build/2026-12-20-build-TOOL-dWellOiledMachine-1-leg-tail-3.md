# TOOL-dWellOiledMachine-1 leg-tail 3 — leak shapes (every leftover ends within its bound) failed in run unattended-17977991773179434060-1465681

**Serves:** leg-tail TOOL-dWellOiledMachine-1

- **Leg:** leak shapes (every leftover ends within its bound)
- **Hash:** 5078b436b7e82a85d7186f597aa83094b65e0824
- **Run:** unattended-17977991773179434060-1465681
- **Sha:** 1ed6a65b36b840c54ead89c64839c3ae529eaf04
- **Cause:** run:dWellOiledMachine

```
handoff judged-wrong	ok: expected KEPT, and read 8 sleep.exe LEFTOVER (stub)
handoff empty-hand	ok: expected KEPT, and read no member
handoff kept-member	ok: passed
handoff owner-left-out	ok: expected KEPT, and read no member
handoff new-start	ok: passed
handoff past-bound	ok: expected KEPT, and read no member
pool-tops	ok: two runs made leak.n1tf5we_ and leak.mvs5ie_4
members-only limits	ok: 2 process(es) listed
shape timeout-msys-tree	ok
shape timeout-native-grandchild	ok
shape stop-native-child	ok
shape monitor-until-loop	ok
shape wait-replacement	ok
shape timeout-native-spawns-native	RED: the shape's members did not end within 30 s; it last read 40104 getprocaddr64.exe <- 71476
shape pipe-reader-exits	ok
shape amp-msys	ok
shape amp-msys-redir	ok
shape amp-native	ok
shape pipe-grep-m1	ok
shape procsub-wait-loop	ok
shape kill-shell-only	ok
shape stop-script-bg	ok
shape stop-bash-native-grandchild	ok
shape stop-bash-msys-grandchild	ok
shape monitor-pipeline	ok
shape disown	ok
shape coproc	ok
shape bar-wall	ok
shape nohup	ok
shape nohup-native	ok
truth conf-unreadable	ok
truth blind-source	ok
shape lander-stopped	ok
shape native-detached	ok
shape agent-call-stopped	ok
shape session-closed	RED: 2 survivor(s) past 120 s: 14196 bash.exe of no read verdict; 26544 python.exe of no read verdict
shape session-killed-mid-call	RED: 4 survivor(s) past 120 s: 9400 bash.exe of no read verdict; 38360 bash.exe of no read verdict; 41100 bash.exe of no read verdict; 46308 sleep.exe of no read verdict
shape session-killed-bg-native	RED: 3 survivor(s) past 120 s: 33980 bash.exe of no read verdict; 51512 bash.exe of no read verdict; 61164 python.exe of no read verdict
shape watcher-killed	ok
truth planted-counts	ok
shape bar-stopped	ok
shape node-detached	ok
shape post-merge-detached	ok
shape start-process	ok
truth heartbeat-missing	ok
case sibling-session	ok
case live-background-call	ok
case older-live-call	ok
case owner-alive	ok
case unregistered-session	ok
case other-repository	ok
case outside-roots	ok
case graphical-program	ok
case kept-name	ok
case reused-target-pid	ok
case listener	ok
case nohup-live-session	ok
case kept-descendant	ok
case reused-owner-pid	ok
leak-shapes: RED · 33 shape(s) run, 2 not of this host · 14 case(s), 14 break(s) · 4 truth case(s) · 549 file(s), 465 construct line(s) scanned · 4 red, 0 not exercised · 341 s
```

# TOOL-dLinkedLibrary-1 leg-tail 16 — leak shapes (every leftover ends within its bound) failed in run unattended-179742620889785610592-125172

**Serves:** leg-tail TOOL-dLinkedLibrary-1

- **Leg:** leak shapes (every leftover ends within its bound)
- **Hash:** 3ac6cd6d42d2030fcdb6518bd5c3e0fdfb09c8f6
- **Run:** unattended-179742620889785610592-125172
- **Sha:** 0d6784833d4d52619482b32ecc4eb2e53b7f012d
- **Cause:** run:dLinkedLibrary

```
handoff judged-wrong	ok: expected KEPT, and read 8 sleep.exe LEFTOVER (stub)
handoff empty-hand	ok: expected KEPT, and read no member
handoff kept-member	ok: passed
handoff owner-left-out	ok: expected KEPT, and read no member
handoff new-start	ok: passed
handoff past-bound	ok: expected KEPT, and read no member
pool-tops	ok: two runs made leak.bupnknra and leak.0c6_u617
members-only limits	ok: 2 process(es) listed
shape timeout-native-grandchild	ok
shape timeout-msys-tree	ok
shape stop-native-child	ok
shape timeout-native-spawns-native	ok
shape wait-replacement	ok
shape monitor-until-loop	RED: the shape's members did not end within 30 s; it last read 59084 bash.exe <- 12084
shape procsub-wait-loop	ok
shape amp-native	ok
shape pipe-reader-exits	ok
shape amp-msys-redir	ok
shape pipe-grep-m1	ok
shape amp-msys	ok
shape stop-bash-native-grandchild	ok
truth conf-unreadable	ok
shape stop-bash-msys-grandchild	ok
shape kill-shell-only	ok
shape stop-script-bg	ok
shape monitor-pipeline	ok
truth blind-source	ok
truth planted-counts	ok
shape coproc	ok
shape nohup	ok
shape nohup-native	ok
shape session-killed-mid-call	ok
shape session-killed-bg-native	ok
shape disown	ok
shape session-closed	ok
shape watcher-killed	ok
shape bar-stopped	ok
shape lander-stopped	ok
shape bar-wall	ok
shape agent-call-stopped	ok
shape node-detached	ok
shape native-detached	ok
truth heartbeat-missing	ok
shape start-process	ok
shape post-merge-detached	ok
case older-live-call	ok
case sibling-session	ok
case live-background-call	ok
case other-repository	ok
case unregistered-session	ok
case owner-alive	ok
case outside-roots	ok
case reused-target-pid	ok
case graphical-program	ok
case kept-name	ok
case kept-descendant	ok
case listener	ok
case reused-owner-pid	ok
case nohup-live-session	ok
leak-shapes: RED · 33 shape(s) run, 2 not of this host · 14 case(s), 14 break(s) · 4 truth case(s) · 459 file(s), 419 construct line(s) scanned · 1 red, 0 not exercised · 237 s
```

# TOOL-dEarlyRed-1 leg-tail 6 — leak shapes (every leftover ends within its bound) failed in run unattended-17977046880528976906-1668

**Serves:** leg-tail TOOL-dEarlyRed-1

- **Leg:** leak shapes (every leftover ends within its bound)
- **Hash:** dda4946dff8f951b9d42f0f415f9da9c07579cfb
- **Run:** unattended-17977046880528976906-1668
- **Sha:** 3f56e650460088422d77b99ebcc239a14e67f822
- **Cause:** run:dEarlyRed

```
handoff judged-wrong	ok: expected KEPT, and read 8 sleep.exe LEFTOVER (stub)
handoff empty-hand	ok: expected KEPT, and read no member
handoff kept-member	ok: passed
handoff owner-left-out	ok: expected KEPT, and read no member
handoff new-start	ok: passed
handoff past-bound	ok: expected KEPT, and read no member
pool-tops	ok: two runs made leak.9emvrmt9 and leak.u09yapo2
members-only limits	ok: 2 process(es) listed
shape timeout-msys-tree	ok
shape timeout-native-grandchild	ok
shape stop-native-child	ok
shape timeout-native-spawns-native	ok
shape wait-replacement	ok
truth blind-source	ok
truth conf-unreadable	ok
truth heartbeat-missing	ok
truth planted-counts	ok
shape monitor-until-loop	RED: the shape's members did not end within 30 s; it last read 24596 bash.exe <- 39428
shape watcher-killed	ok
shape amp-msys	ok
shape procsub-wait-loop	ok
shape amp-msys-redir	ok
shape amp-native	ok
shape pipe-reader-exits	ok
shape pipe-grep-m1	ok
shape monitor-pipeline	ok
shape stop-bash-msys-grandchild	ok
shape stop-bash-native-grandchild	ok
shape kill-shell-only	ok
shape stop-script-bg	ok
shape coproc	ok
shape session-closed	ok
shape disown	ok
shape session-killed-mid-call	ok
shape session-killed-bg-native	ok
shape nohup	ok
shape nohup-native	ok
shape bar-wall	ok
shape bar-stopped	ok
shape native-detached	ok
shape post-merge-detached	ok
shape node-detached	ok
shape lander-stopped	ok
shape agent-call-stopped	ok
shape start-process	ok
case other-repository	ok
case unregistered-session	ok
case outside-roots	ok
case live-background-call	ok
case older-live-call	ok
case sibling-session	ok
case owner-alive	ok
case graphical-program	ok
case reused-target-pid	ok
case kept-name	ok
case listener	ok
case kept-descendant	ok
case reused-owner-pid	ok
case nohup-live-session	ok
leak-shapes: RED · 33 shape(s) run, 2 not of this host · 14 case(s), 14 break(s) · 4 truth case(s) · 462 file(s), 420 construct line(s) scanned · 1 red, 0 not exercised · 156 s
```

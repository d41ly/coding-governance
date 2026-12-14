# TOOL-dQuickFold-1 leg-tail 8 — leak shapes (every leftover ends within its bound) failed in run unattended-179727896985608930668-1090471

**Serves:** leg-tail TOOL-dQuickFold-1

- **Leg:** leak shapes (every leftover ends within its bound)
- **Hash:** 41f07ba5e6f2155b598ecc02719801f68b6cfd55
- **Run:** unattended-179727896985608930668-1090471
- **Sha:** 69efc198609e923e66f79efd9825f2580e4ce203
- **Cause:** run:dQuickFold

```
handoff judged-wrong	ok: expected KEPT, and read 8 sleep.exe LEFTOVER (stub)
handoff empty-hand	ok: expected KEPT, and read no member
handoff kept-member	ok: passed
handoff owner-left-out	ok: expected KEPT, and read no member
handoff new-start	ok: passed
handoff past-bound	ok: expected KEPT, and read no member
pool-tops	ok: two runs made leak.12rt_ty5 and leak.33ehbhus
members-only limits	ok: 2 process(es) listed
shape timeout-native-grandchild	ok
shape timeout-msys-tree	ok
shape monitor-until-loop	ok
shape stop-native-child	ok
shape timeout-native-spawns-native	ok
shape wait-replacement	ok
shape coproc	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape nohup-native	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape disown	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape procsub-wait-loop	ok
shape kill-shell-only	ok
shape watcher-killed	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape bar-wall	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape post-merge-detached	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape lander-stopped	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
case sibling-session	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape stop-bash-msys-grandchild	RED: 3 survivor(s) past 120 s: 34436 sleep.exe LEFTOVER; 45308 bash.exe LEFTOVER; 50156 bash.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape stop-script-bg	RED: 3 survivor(s) past 120 s: 29832 sleep.exe LEFTOVER; 33152 sleep.exe LEFTOVER; 35352 sleep.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape stop-bash-native-grandchild	RED: 3 survivor(s) past 120 s: 19316 bash.exe LEFTOVER; 31032 python.exe LEFTOVER; 36052 bash.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape monitor-pipeline	RED: 2 survivor(s) past 120 s: 21852 tail.exe LEFTOVER; 36176 grep.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape node-detached	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
case other-repository	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape amp-native	RED: 2 survivor(s) past 120 s: 45648 bash.exe LEFTOVER; 48560 python.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
case older-live-call	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
case live-background-call	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape amp-msys	RED: 1 survivor(s) past 120 s: 40656 sleep.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape amp-msys-redir	RED: 1 survivor(s) past 120 s: 50376 sleep.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape pipe-reader-exits	RED: 1 survivor(s) past 120 s: 42604 tail.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape pipe-grep-m1	RED: 1 survivor(s) past 120 s: 35908 tail.exe LEFTOVER
shape session-killed-bg-native	RED: 3 survivor(s) past 120 s: 4440 python.exe LEFTOVER; 30180 bash.exe LEFTOVER; 35932 bash.exe LEFTOVER
shape session-closed	RED: 2 survivor(s) past 120 s: 38400 bash.exe LEFTOVER; 52416 python.exe LEFTOVER
shape session-killed-mid-call	RED: 4 survivor(s) past 120 s: 26960 bash.exe LEFTOVER; 43868 sleep.exe LEFTOVER; 48360 bash.exe LEFTOVER; 48632 bash.exe LEFTOVER
truth blind-source	ok
truth conf-unreadable	ok
shape nohup	RED: 1 survivor(s) past 120 s: 46584 sleep.exe LEFTOVER
shape native-detached	ok
truth planted-counts	ok
shape agent-call-stopped	ok
shape bar-stopped	ok
shape start-process	ok
truth heartbeat-missing	ok
case owner-alive	ok
case unregistered-session	ok
case outside-roots	ok
case graphical-program	ok
case kept-name	ok
case reused-target-pid	ok
case listener	ok
case kept-descendant	ok
case nohup-live-session	ok
case reused-owner-pid	ok
leak-shapes: RED · 25 shape(s) run, 2 not of this host · 10 case(s), 10 break(s) · 4 truth case(s) · 436 file(s), 415 construct line(s) scanned · 13 red, 12 not exercised · 328 s
```

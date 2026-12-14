# DEPL-dBlankedReceipt-1 leg-tail 4 — leak shapes (every leftover ends within its bound) failed in run unattended-179728116154478216793-1207969

**Serves:** leg-tail DEPL-dBlankedReceipt-1

- **Leg:** leak shapes (every leftover ends within its bound)
- **Hash:** 29a153cc246f8b8f9ba8b0d4bf9fbe353834522a
- **Run:** unattended-179728116154478216793-1207969
- **Sha:** 6ff4356594dad702a983b858882c5bc70b9343a3
- **Cause:** run:dBlankedReceipt

```
handoff empty-hand	ok: expected KEPT, and read no member
handoff kept-member	ok: passed
handoff owner-left-out	ok: expected KEPT, and read no member
handoff new-start	ok: passed
handoff past-bound	ok: expected KEPT, and read no member
pool-tops	ok: two runs made leak.c9plx54s and leak.1h7ah0uo
members-only limits	ok: 2 process(es) listed
shape timeout-msys-tree	ok
shape timeout-native-grandchild	ok
shape stop-native-child	ok
shape timeout-native-spawns-native	ok
shape monitor-until-loop	ok
shape wait-replacement	ok
shape lander-stopped	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape pipe-grep-m1	ok
shape stop-bash-native-grandchild	ok
shape post-merge-detached	NOT EXERCISED: a blind read, twice: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape start-process	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
truth blind-source	ok
truth conf-unreadable	ok
case kept-name	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape amp-native	RED: 2 survivor(s) past 120 s: 20392 python.exe of no read verdict; 52392 bash.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape amp-msys-redir	RED: 1 survivor(s) past 120 s: 33112 sleep.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape amp-msys	RED: 1 survivor(s) past 120 s: 40384 sleep.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape pipe-reader-exits	RED: 1 survivor(s) past 120 s: 10488 tail.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape procsub-wait-loop	RED: 20 survivor(s) past 120 s: 16528 tail.exe of no read verdict; 17164 tail.exe of no read verdict; 18528 tail.exe of no read verdict; 21680 tail.exe of no read verdict; 32104 tail.exe of no read verdict; 33440 tail.exe of no read verdict; 33796 tail.exe of no read verdict; 35052 tail.exe of no read verdict; 36712 tail.exe of no read verdict; 40588 tail.exe of no read verdict; 40744 tail.exe of no read verdict; 41288 tail.exe of no read verdict; 43268 tail.exe of no read verdict; 45732 tail.exe of no read verdict; 47944 tail.exe of no read verdict; 48948 tail.exe of no read verdict; 48988 tail.exe of no read verdict; 50688 tail.exe of no read verdict; 51284 tail.exe of no read verdict; 53908 tail.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
truth planted-counts	RED: the sweep says tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
tether: a dry run waited for no grace and ended nothing; 0 unsure process(es) with no owner were read and not counted
case reused-owner-pid	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
case kept-descendant	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
case listener	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
case reused-target-pid	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
case nohup-live-session	NOT EXERCISED: a blind sweep, twice: tether: BLIND, so there are no figures: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape monitor-pipeline	RED: 2 survivor(s) past 120 s: 32176 grep.exe of no read verdict; 34384 tail.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape kill-shell-only	RED: 3 survivor(s) past 120 s: 28020 bash.exe of no read verdict; 34856 sleep.exe of no read verdict; 52768 bash.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape stop-bash-msys-grandchild	RED: 3 survivor(s) past 120 s: 31844 sleep.exe of no read verdict; 38972 bash.exe of no read verdict; 53532 bash.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape stop-script-bg	RED: 3 survivor(s) past 120 s: 28660 sleep.exe of no read verdict; 51868 sleep.exe of no read verdict; 53632 sleep.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape node-detached	RED: 1 survivor(s) past 120 s: 40944 node.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape coproc	RED: 1 survivor(s) past 120 s: 49704 tail.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape disown	RED: 1 survivor(s) past 120 s: 48576 sleep.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape bar-wall	RED: 3 survivor(s) past 120 s: 28684 python.exe LEFTOVER; 36704 python.exe LEFTOVER; 49208 python.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape session-killed-bg-native	RED: 3 survivor(s) past 120 s: 19244 python.exe LEFTOVER; 23256 bash.exe LEFTOVER; 38164 bash.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape session-closed	RED: 2 survivor(s) past 120 s: 30584 bash.exe of no read verdict; 50612 python.exe of no read verdict — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape session-killed-mid-call	RED: 4 survivor(s) past 120 s: 29348 bash.exe LEFTOVER; 30124 sleep.exe LEFTOVER; 49540 bash.exe LEFTOVER; 53080 bash.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape nohup	RED: 1 survivor(s) past 120 s: 34012 sleep.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape bar-stopped	RED: 3 survivor(s) past 120 s: 38264 python.exe LEFTOVER; 46152 python.exe LEFTOVER; 50908 python.exe LEFTOVER
shape watcher-killed	RED: 3 survivor(s) past 120 s: 26168 python.exe LEFTOVER; 44424 bash.exe LEFTOVER; 48172 bash.exe LEFTOVER
shape native-detached	RED: 1 survivor(s) past 120 s: 18732 python.exe LEFTOVER
shape nohup-native	RED: 2 survivor(s) past 120 s: 28612 python.exe LEFTOVER; 31148 nohup.exe LEFTOVER — blind: git-bash: C:/Program Files/Git/bin/bash.exe: did not answer within 20s
shape agent-call-stopped	RED: 3 survivor(s) past 120 s: 39176 sleep.exe LEFTOVER; 49020 bash.exe LEFTOVER; 52296 bash.exe LEFTOVER
case live-background-call	RED: the control 27320 is alive past 120 s
truth heartbeat-missing	ok
case outside-roots	RED: the control 15964 is alive past 120 s
case older-live-call	RED: the control 11712 is alive past 120 s
case other-repository	RED: the control 30548 is alive past 120 s
case owner-alive	RED: the control 52892 is alive past 120 s
case sibling-session	RED: the control 39956 is alive past 120 s
case unregistered-session	RED: the control 53896 is alive past 120 s
case graphical-program	ok
leak-shapes: RED · 30 shape(s) run, 2 not of this host · 8 case(s), 1 break(s) · 4 truth case(s) · 436 file(s), 415 construct line(s) scanned · 30 red, 9 not exercised · 275 s
```

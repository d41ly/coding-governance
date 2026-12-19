# KICK-dReboundCard-1 leg-tail 1 — shell hygiene (a fork spent on builtin work) failed in run unattended-179727959553655325272-1128514

**Serves:** leg-tail KICK-dReboundCard-1

- **Leg:** shell hygiene (a fork spent on builtin work)
- **Hash:** 3f7f64f6a60e5c9cbb291435f0c10ae48eb1759c
- **Run:** unattended-179727959553655325272-1128514
- **Sha:** 68f9380fa7a7711453049154bcfa8778ebf4215c
- **Cause:** run:dReboundCard

```
sh-hygiene: registered — tools/unattended/gate-guard.test.sh: `cat-file` × 4
sh-hygiene: registered — tools/unattended/gate-guard.test.sh: `path-subst` × 4
sh-hygiene: registered — tools/unattended/gate-guard.test.sh: `var-pipe` × 1
sh-hygiene: registered — tools/unattended/lib-unattended.sh: `path-subst` × 6
sh-hygiene: registered — tools/unattended/lib-unattended.sh: `var-pipe` × 6
sh-hygiene: registered — tools/unattended/pass-tree.test.sh: `path-subst` × 1
sh-hygiene: registered — tools/unattended/pass-tree.test.sh: `printf-subst` × 2
sh-hygiene: registered — tools/unattended/resume-tick.sh: `date-fmt` × 3
sh-hygiene: registered — tools/unattended/resume-tick.sh: `path-subst` × 1
sh-hygiene: registered — tools/unattended/resume-tick.sh: `var-pipe` × 1
sh-hygiene: registered — tools/unattended/resume-tick.test.sh: `cat-file` × 3
sh-hygiene: registered — tools/unattended/resume-tick.test.sh: `date-fmt` × 2
sh-hygiene: registered — tools/unattended/resume-tick.test.sh: `path-subst` × 4
sh-hygiene: registered — tools/unattended/resume-tick.test.sh: `printf-subst` × 4
sh-hygiene: registered — tools/unattended/resume-tick.test.sh: `var-pipe` × 18
sh-hygiene: registered — tools/unattended/run-unattended-gates.sh: `path-subst` × 2
sh-hygiene: registered — tools/unattended/run-unattended-gates.sh: `var-pipe` × 1
sh-hygiene: registered — tools/unattended/runlog-writer.test.sh: `cat-file` × 3
sh-hygiene: registered — tools/unattended/runlog-writer.test.sh: `path-subst` × 4
sh-hygiene: registered — tools/unattended/runlog-writer.test.sh: `printf-subst` × 3
sh-hygiene: registered — tools/unattended/runlog-writer.test.sh: `var-pipe` × 8
sh-hygiene: registered — tools/unattended/stall-recorder.test.sh: `cat-file` × 3
sh-hygiene: registered — tools/unattended/stall-recorder.test.sh: `path-subst` × 4
sh-hygiene: registered — tools/unattended/stall-recorder.test.sh: `pure-fn-subst` × 22
sh-hygiene: registered — tools/unattended/stall-recorder.test.sh: `var-pipe` × 1
sh-hygiene: registered — tools/unattended/stop-guard.test.sh: `cat-file` × 3
sh-hygiene: registered — tools/unattended/stop-guard.test.sh: `path-subst` × 4
sh-hygiene: registered — tools/unattended/stop-guard.test.sh: `var-pipe` × 1
sh-hygiene: registered — tools/unattended/unattended.sh: `cat-file` × 6
sh-hygiene: registered — tools/unattended/unattended.sh: `date-fmt` × 7
sh-hygiene: registered — tools/unattended/unattended.sh: `path-subst` × 12
sh-hygiene: registered — tools/unattended/unattended.sh: `printf-subst` × 7
sh-hygiene: registered — tools/unattended/unattended.sh: `pure-fn-subst` × 43
sh-hygiene: registered — tools/unattended/unattended.sh: `var-pipe` × 63
sh-hygiene: registered — tools/unattended/unattended.test.sh: `cat-file` × 17
sh-hygiene: registered — tools/unattended/unattended.test.sh: `date-fmt` × 2
sh-hygiene: registered — tools/unattended/unattended.test.sh: `path-subst` × 13
sh-hygiene: registered — tools/unattended/unattended.test.sh: `printf-subst` × 22
sh-hygiene: registered — tools/unattended/unattended.test.sh: `var-pipe` × 19
sh-hygiene: registered — tools/workflows/check-protocol-parity.test.sh: `path-subst` × 5
sh-hygiene: registered — tools/workflows/check-protocol-parity.test.sh: `var-pipe` × 2
sh-hygiene: registered — tools/workflows/check-review-join.sh: `path-subst` × 1
sh-hygiene: registered — tools/workflows/check-review-join.sh: `var-pipe` × 4
sh-hygiene: registered — tools/workflows/check-review-join.test.sh: `path-subst` × 4
sh-hygiene: registered — tools/workflows/check-review-join.test.sh: `var-pipe` × 1
sh-hygiene: registered — tools/workflows/check-verifier-fanout.sh: `path-subst` × 1
sh-hygiene: registered — tools/workflows/check-verifier-fanout.sh: `var-pipe` × 1
sh-hygiene: registered — tools/workflows/check-verifier-fanout.test.sh: `path-subst` × 5
sh-hygiene: registered — tools/workflows/check-verifier-fanout.test.sh: `var-pipe` × 1
sh-hygiene: registered — tools/workflows/tier2-review.test.sh: `path-subst` × 4
sh-hygiene: registered — tools/workflows/tier2-review.test.sh: `var-pipe` × 1
sh-hygiene: registered — tools/workflows/unattended-build.test.sh: `cat-file` × 1
sh-hygiene: registered — tools/workflows/unattended-build.test.sh: `path-subst` × 5
sh-hygiene: registered — tools/workflows/unattended-build.test.sh: `printf-subst` × 95
sh-hygiene: registered — tools/workflows/unattended-build.test.sh: `pure-fn-subst` × 36
sh-hygiene: registered — tools/workflows/unattended-build.test.sh: `var-pipe` × 71
sh-hygiene: 3 finding(s). Each idiom below forks a process for work bash does in-process, at 89 to 315 ms a fork under MSYS.
  skills/session-kickoff/manifest-check.sh: 1 `cat-file` site(s) and no registry row declares them — convert each to the no-fork form, or declare the row with its reason
  skills/session-kickoff/manifest-check.sh: the registry declares 2 site(s) at `pure-fn-subst` and the scan measures 1 — the count may fall with the sites and may not rise
  skills/session-kickoff/manifest-check.test.sh: the registry declares 20 site(s) at `pure-fn-subst` and the scan measures 21 — the count may fall with the sites and may not rise
```

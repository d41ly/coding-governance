# TOOL-dEarlyRed-1 leg-tail 1 — shell hygiene (a location probe asked from a moved directory) failed in run unattended-17977046880528976906-1668

**Serves:** leg-tail TOOL-dEarlyRed-1

- **Leg:** shell hygiene (a location probe asked from a moved directory)
- **Hash:** ee13cbe9a1a15d33e8afd8dd19842e4e465d880c
- **Run:** unattended-17977046880528976906-1668
- **Sha:** 3f56e650460088422d77b99ebcc239a14e67f822
- **Cause:** run:dEarlyRed

```
# run-gates | leg shell hygiene (a location probe asked from a moved directory) | exit 1
sh-hygiene: location probes — 164 tracked shell source(s) scanned
sh-hygiene:   [GATED] 1 site(s) in 1 file(s) — a location probe asked from a moved directory with no scrub
sh-hygiene:   [scrubbed] 150 site(s) in 69 file(s) — the same probe, first in a substitution opening `(unset GIT_DIR GIT_WORK_TREE;`
sh-hygiene:   [near miss] 35 site(s) in 21 file(s) — `-C <dir> rev-parse` asking the git dir or the common dir
sh-hygiene:   [near miss] 94 site(s) in 71 file(s) — `rev-parse --show-*` with no `-C` and no `cd` — it asks the caller's directory
sh-hygiene:   [near miss] 3 site(s) in 3 file(s) — a comment carrying the gated spelling — it never runs
sh-hygiene: 1 finding(s). With GIT_DIR set and no GIT_WORK_TREE, which git exports into a linked worktree's hooks and merge drivers, git takes the current directory for the top of the work tree, so a probe asked from a moved directory answers about that directory as if it were the root.
  tools/run-gates/run-gates.test.sh: the location probe `-C "$AD/repo" --show-toplevel` is asked bare and no registry row declares it — scrub each site in place:
    tools/run-gates/run-gates.test.sh@18756620:3219: AD_ROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$AD/repo" rev-parse --show-toplevel); AD_ARGV=$'bash\037fx/x.sh'
```

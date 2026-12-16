# TOOL-dLinkedLibrary-3 red-fix 35 — shell hygiene (a fork spent on builtin work) fixed in 7f69116c

**Serves:** red-fix TOOL-dLinkedLibrary-3

- **Leg:** shell hygiene (a fork spent on builtin work)
- **Red line:** tools/unattended/unattended.sh: the registry declares 63 site(s) at var-pipe and the scan measures 66 — the count may fall with the sites and may not rise
- **Files:** memory/guides/SESSION-KICKOFF.md, memory/project/spawn-idiom-sites.txt, skills/session-kickoff/manifest-check.sh, tools/check-microformats.test.sh, tools/hooks/annotations-read.test.sh, tools/lib/resolve-python.test.sh, tools/memory-tree/annotations.sh, tools/unattended/unattended.sh
- **Commit:** 7f69116c7547bad5a4cd18db9f87a5d15d8afac8
- **Rerun:** the leg's own command, `sh_hygiene.py --spawn-idioms`, exits 0 with no registry finding; the `_out` rewrite answers byte-for-byte what the `sed` pipeline did on four planted outputs, and `annotations-read.test.sh` prints PASS (18 assertions) (PINNED, at 7f69116c). The sites came from units 3, 7, 10, 18, 52, 65, 80, 86, 114 and 116 (DERIVED, `git log` per file); `check-microformats.test.sh` and `resolve-python.test.sh` are held suites, owed on the owner's opt-in
- **Caused-by:** TOOL-dLinkedLibrary-3

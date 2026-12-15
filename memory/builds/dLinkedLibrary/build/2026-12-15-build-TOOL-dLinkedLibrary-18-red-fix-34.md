# TOOL-dLinkedLibrary-18 red-fix 34 — shell hygiene (a quoting hazard) fixed in 75b4f7e9

**Serves:** red-fix TOOL-dLinkedLibrary-18

- **Leg:** shell hygiene (a quoting hazard)
- **Red line:** tools/memory-tree/marker-contract.test.sh: the registry declares 1 site(s) at heredoc-source and the scan measures 2
- **Files:** tools/memory-tree/marker-contract.test.sh
- **Commit:** 75b4f7e9274775326e48fbd38e682b1c4b43f2f5
- **Rerun:** the leg's own command, `sh_hygiene.py --quoting`, prints `OK — 214 registered site(s) in 94 row(s) match the scan`; `marker-contract.test.sh` prints PASS over 117 cases, and the probe still answers `accept:x@1 a|c` and `refuse:malformed` on two planted documents (PINNED, at 75b4f7e9)
- **Caused-by:** TOOL-dLinkedLibrary-18

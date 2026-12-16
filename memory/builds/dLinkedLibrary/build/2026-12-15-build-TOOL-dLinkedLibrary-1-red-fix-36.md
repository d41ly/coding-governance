# TOOL-dLinkedLibrary-1 red-fix 36 — portability (shell lines only shrink) fixed in f9873b79

**Serves:** red-fix TOOL-dLinkedLibrary-1

- **Leg:** portability (shell lines only shrink)
- **Red line:** tools/unattended/unattended.sh: code line(s) above its row — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
- **Files:** memory/builds/dLinkedLibrary/README.md, memory/builds/dLinkedLibrary/build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-27.md, memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md, memory/project/shell-role.txt
- **Commit:** f9873b7971d8710774b06962142cdf8706432ef5
- **Rerun:** the leg's own command, `sh_hygiene.py --shell-role`, prints `OK — 164 shell file(s) at their rows` (PINNED, at f9873b79). The 15 rows cite widen-27, whose reason names the specced units that grew them; `ratchet.py widen` adds one per key, so each row was set to the leg's measure, as widen-7 set its rows
- **Caused-by:** TOOL-dLinkedLibrary-1

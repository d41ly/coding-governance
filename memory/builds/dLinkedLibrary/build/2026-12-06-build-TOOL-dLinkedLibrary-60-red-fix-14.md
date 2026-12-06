# TOOL-dLinkedLibrary-60 red-fix 14 — install-prefix (shipped surface) fixed in a0d29344

**Serves:** red-fix TOOL-dLinkedLibrary-60

- **Leg:** install-prefix (shipped surface)
- **Red line:** install-prefix: RED — 2 kit-path spellings: library_views.py reached the playbook kit as KIT.parent / playbook (red-fix 12's alias read), and reuse_entries.py's docstring spelled the memory-tree kit path before REC_TAIL
- **Files:** tools/memory-tree/library_views.py, tools/memory-tree/reuse_entries.py
- **Commit:** a0d29344cc27a6c8f6cfbb4d1f449e5c67b0160a
- **Rerun:** bash tools/check-install-prefix.sh — clean, 0 kit-path spellings; library_views.py --fixture PASS; reuse_entries.py --fixture --plant seam-call PASS
- **Caused-by:** TOOL-dLinkedLibrary-60

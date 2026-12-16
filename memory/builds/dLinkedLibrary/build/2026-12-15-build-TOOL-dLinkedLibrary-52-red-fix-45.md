# TOOL-dLinkedLibrary-52 red-fix 45 — lexicon naming predicates fixed in 43089bdf

**Serves:** red-fix TOOL-dLinkedLibrary-52

- **Leg:** lexicon naming predicates
- **Red line:** lexicon: verb offenders 1456 over pin 1455
- **Files:** .lexicon.conf
- **Commit:** 43089bdf478b051d6d8b96ece3c09cb4abce9f69
- **Rerun:** the leg's own command, `lexicon.py`, exits 0, and so does the lexicon wiring leg, `adopt-lexicon.sh --check` (PINNED, at 43089bdf). The one arrival since the 1455 pin is `__missing__` on `_Kept` in `tools/codebase-map/gen_map.py`, from unit 52 (DERIVED, the `--offenders` keys diffed against a detached checkout of 1f80ac23, then `git log -S` after 05b80b49). Renaming `lookup_annotations`, the lexicon's first suggestion, was tried and reverted, because spec 7's S2 fixes that name
- **Caused-by:** TOOL-dLinkedLibrary-52

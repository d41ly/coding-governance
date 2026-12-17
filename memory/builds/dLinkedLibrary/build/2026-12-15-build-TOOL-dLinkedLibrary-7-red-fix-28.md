# TOOL-dLinkedLibrary-7 red-fix 28 — encoding posture (JavaScript text IO names its encoding) fixed in 2b5c619a

**Serves:** red-fix TOOL-dLinkedLibrary-7

- **Leg:** encoding posture (JavaScript text IO names its encoding)
- **Red line:** [js-io] appendFileSync(...) names no encoding, in `tools/hooks/annotations-read.js#main`
- **Files:** tools/hooks/annotations-read.js
- **Commit:** 2b5c619a55bf855922551fb9a52fa699c7e7787a
- **Rerun:** the leg's own command, `encoding_posture.py --js`, prints OK over 31 tracked *.js (PINNED, its output at 2b5c619a)
- **Caused-by:** TOOL-dLinkedLibrary-7

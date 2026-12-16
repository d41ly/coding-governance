# TOOL-dLinkedLibrary-11 widen 43 — spec-token-waivers widened

**Serves:** widen TOOL-dLinkedLibrary-11

- **Population:** spec-token-waivers
- **Keys:** `annotations-read self-test <- tools/memory-tree/annotations.py`
- **Reason:** closed spec TOOL-dLinkedLibrary-11 names tools/memory-tree/annotations.py in its §4 files-touched; the annotations-read self-test leg that now guards that path landed later with TOOL-dLinkedLibrary-7 (fa38844dd), and a built spec is never rewritten in place (P19)
- **Caused-by:** TOOL-dLinkedLibrary-11

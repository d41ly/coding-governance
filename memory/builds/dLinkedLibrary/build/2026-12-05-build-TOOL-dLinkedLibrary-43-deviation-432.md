# TOOL-dLinkedLibrary-43 deviation 432 — the charter practices check reads its pair with scan_pair, so its faults keep their line numbers

**Serves:** deviation TOOL-dLinkedLibrary-43

- **Departs from:** TOOL-dLinkedLibrary-43@rev-3 [S3]
- **Hand-off:** spec-to-code
- **Before:** S3 has `tools/playbook/instruction_units.py#check_charter_practices` read the practices region with `read_region`, imported from `render_playbook` beside `read_envelopes`, a `RegionError` its one fault naming the rule, each re-point keeping its messages.
- **After:** the function reads the pair with `scan_pair`, imported from `render_playbook` beside `read_envelopes` with `RegionError`, slices the region from the open and close indexes it returns, and returns one fault naming the rule on a `RegionError`.
- **Cause:** builder discovery
- **Reason:** each fault names its line, `line <n> is no practice's one line`, numbered from the open marker's index; `read_region` returns the region's lines and not that index, so a second scan for the marker would be one more parser outside the factory, a census site. `scan_pair` is the factory primitive `read_region` slices with, in the same `region_py` block, so the region read and its refusals are the factory's either way.
- **Evidence:** a probe ran the function at this pass's tip and at `3e309fa7a` over `AGENTS.md` with a `- [bogus] x` line planted in its practices region, and both returned `line 89 is no practice's one line: - [bogus] x`; over a copy with its open marker doubled the tip returned one fault naming `rule count` (DERIVED from the builder's probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of the unattended run, under the build README's `author-recorded` value
- **Follow-through:** ask TOOL-dLinkedLibrary-119
- **Caused-by:** TOOL-dLinkedLibrary-43

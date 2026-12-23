# TOOL-aUntrackedPacket-1 deviation 1 — the rendered indexes are part of the write set

**Serves:** deviation TOOL-aUntrackedPacket-1

- **Departs from:** TOOL-aUntrackedPacket-1@rev-1 [4. Design / Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** the list names one rendered records region, of dClosedLoop's first spec, and tools/gate-legs.json as rendered
- **After:** the commit also carries the rendered regions of the 22 chain builds' READMEs, of dClosedLoop's and of this build's, memory/LIVE.md, memory/backlog/TOOL.md, memory/map/generated/symbols.json and memory/views/research.md, and the kind line the build index asks of this build's own research record, and tools/gate-legs.json does not move
- **Cause:** builder discovery
- **Reason:** migration step 3 renders the indexes, and each README's record count names the packet it lost; the legs factory renders no registry prose, so the changed prose moves no byte of its file
- **Evidence:** python tools/memory-tree/gen_build_index.py --write wrote 27 artifacts; the pre-commit hook refused a commit whose symbols.json was stale; python tools/run-gates/leg_factory.py --write printed the manifest already fresh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aUntrackedPacket under build.divergence proceed-recorded
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aUntrackedPacket-1
- **Made-by:** owner
- **Origin:** written

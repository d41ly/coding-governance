# TOOL-aUntrackedPacket-1 deviation 3 — the ignore line leaves the packet's date open

**Serves:** deviation TOOL-aUntrackedPacket-1

- **Departs from:** TOOL-aUntrackedPacket-1@rev-1 [4. Design / The packet]
- **Hand-off:** spec-to-code
- **Before:** .gitignore gains the packet's one exact name
- **After:** .gitignore gains memory/builds/*/prompts/*-prompt-PLAY-dClosedLoop-1-packet.md, the same name with its date left open
- **Cause:** builder discovery
- **Reason:** once no commit holds the packet its exact name is a deleted file's, so tools/check-dead-paths.sh reads the ignore line as a dead path; the waiver that would admit it spells the name under memory/project, which AC3 forbids. The open date meets both, and hides no other record
- **Evidence:** git log --all --diff-filter=A over that pattern lists the 22 packets and nothing else; the needle and haystack derivation of tools/check-dead-paths.sh, read and not run
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aUntrackedPacket under build.divergence proceed-recorded
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aUntrackedPacket-1
- **Made-by:** owner
- **Origin:** written

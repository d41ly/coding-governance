# TOOL-dLightToll-6 deviation 1 — an existing config file that holds no key is not seen either

**Serves:** deviation TOOL-dLightToll-6

- **Departs from:** `TOOL-dLightToll-6@rev-1` [4. Design, What the key does not see]
- **Hand-off:** spec-to-code
- **Before:** the config files the key cannot see are a system file or an include target that did not exist at the read
- **After:** built as section 4 states, with git config --list naming the files; git lists no origin for a file holding no key, so an include target or system file that exists and is empty at the read is unseen too until another input moves
- **Cause:** builder discovery
- **Reason:** the listing prints one origin per key, so a file with none is never named; the cost is the one section 4 already accepts, a note pushed or omitted until any other input moves
- **Evidence:** `tools/hooks/annotations-read.js#readConfigFiles`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-6
- **Made-by:** owner
- **Origin:** written

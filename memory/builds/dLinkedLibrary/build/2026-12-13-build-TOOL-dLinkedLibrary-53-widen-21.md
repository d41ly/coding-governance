# TOOL-dLinkedLibrary-53 widen 21 — dead-path-waivers widened

**Serves:** widen TOOL-dLinkedLibrary-53

- **Population:** dead-path-waivers
- **Keys:** `{prefix}/govkit/fixtures/adopter-ic-2cff5855.receipt.json	"{prefix}/codebase-map/reuse-lookup.agent.md",`, `{prefix}/govkit/fixtures/adopter-ic-2cff5855.receipt.json	"{prefix}/codebase-map/reuse-lookup.agent.md"`, `{prefix}/govkit/fixtures/adopter-ic-2cff5855.receipt.json	"{prefix}/codebase-map/reuse_lookup.py",`, `{prefix}/govkit/fixtures/adopter-ic-2cff5855.receipt.json	"{prefix}/codebase-map/reuse_lookup.py"`
- **Reason:** the govkit receipt fixture is a frozen copy of an adopter's install receipt taken before TOOL-dLinkedLibrary-3 retired the lookup, so its rows keep the two names: a carrier that unit's What keeps the name lists
- **Caused-by:** TOOL-dLinkedLibrary-53

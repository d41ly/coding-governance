# DEPL-dShippedRelease-10 widen 4 — dead-path-waivers widened

**Serves:** widen DEPL-dShippedRelease-10

- **Population:** dead-path-waivers
- **Keys:** `{prefix}/govkit/registry.toml	"file:{prefix}/check-kit-versions.sh", "installable:{prefix}/check-kit-versions.sh",`, `{prefix}/govkit/registry.toml	"file:{prefix}/memory-tree/check-verdict-epoch.sh", "installable:{prefix}/memory-tree/check-verdict-epoch.sh",`, `{prefix}/govkit/registry.toml	"file:{prefix}/playbook/check-kit-versions.kit.toml", "installable:{prefix}/playbook/check-kit-versions.kit.toml",`
- **Reason:** the [[retired]] row of the check-kit-versions entry names the files that left, which is what lets an update release them and the step gate witness them
- **Caused-by:** DEPL-dShippedRelease-10

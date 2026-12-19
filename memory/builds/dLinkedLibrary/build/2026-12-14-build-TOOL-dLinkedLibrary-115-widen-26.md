# TOOL-dLinkedLibrary-115 widen 26 — dead-path-waivers widened

**Serves:** widen TOOL-dLinkedLibrary-115

- **Population:** dead-path-waivers
- **Keys:** `{prefix}/govkit/selftest.py	def check_retire_reuse_step(tmp: pathlib.Path, step_py: pathlib.Path = HERE / "steps" / "retire_reuse_lookup.py") -> None:`, `{prefix}/govkit/selftest.py	"reuse_lookup.py", "reuse-lookup.agent.md", "house_index.py", "map_lib.py"))`, `{prefix}/govkit/selftest.py	rr = "retire_reuse_lookup.py"`
- **Reason:** the retire step's census arm names the file that step retires, reuse_lookup.py, and the step's own file, whose name carries it (TOOL-dLinkedLibrary-115 S1, the step it runs)
- **Caused-by:** TOOL-dLinkedLibrary-115

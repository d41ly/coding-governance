# TOOL-dLinkedLibrary-17 red-fix 38 — layer dependencies (the core never depends on an expansion) fixed in 5db7f9cc

**Serves:** red-fix TOOL-dLinkedLibrary-17

- **Leg:** layer dependencies (the core never depends on an expansion)
- **Red line:** layers: RED tools/playbook/edge_grammar.py#read_dossier_edges · probe · core kit playbook-render depends on non-core kit codebase-map, and no optional row of its descriptor names the file as part
- **Files:** tools/memory-tree/kit.toml, tools/playbook/kit.toml, tools/roles/kit.toml
- **Commit:** 5db7f9cc5a774a5d8034323d26ae1359c1ab49c4
- **Rerun:** the leg's own command, `check_layers.py`, prints `78 allowed, 0 red; 0 contract red(s)` (PINNED, at 5db7f9cc). Each row's fallback was read at its site: a None or empty return, an UNARMED line, a named refusal, or a fixture that writes its own registry. The probes came from units 2, 7, 17 and 52 (DERIVED, `git log -S` per site)
- **Caused-by:** TOOL-dLinkedLibrary-17

"""node_home — a per-user state directory outside every repository, and the node's home (TOOL-dWellOiledMachine-61 S1).

The canonical copy, extracted at the second instance of a per-user state directory: runlog's store
and the node home. `<prefix>/lib/` is gov-internal and ships nothing, so each consumer carries the
block below INLINE, byte-identical, and `<prefix>/lib/resolve-python.test.sh`'s parity table reds a
copy that drifts. Two carry it: the runlog kit's `extract.py` and the runtime kit's `profile.py`.
"""


# >>> node_home_py — canonical copy: node_home.py in gov's lib dir (byte-identical; gated)
def resolve_user_state_dir(override_var, name, env=None, platform=None):
    """The per-user state directory `name`: `env[override_var]` where set, else the platform's
    per-user state dir + `name` — `LOCALAPPDATA` on Windows, `~/Library/Application Support` on macOS,
    `XDG_STATE_HOME` or `~/.local/state` elsewhere. Refuses by name rather than guessing, and refuses a
    RELATIVE override, which would put the state inside whatever tree the command ran in, where git can
    commit it. Raises ValueError naming the variable to set; spawns nothing."""
    import os
    import pathlib
    import sys
    env = os.environ if env is None else env
    plat = sys.platform if platform is None else platform
    override = env.get(override_var)
    if override:
        path = pathlib.Path(override)
        if not path.is_absolute():
            raise ValueError(f"{name}: {override_var} is relative ({override!r}); the directory is "
                             "absolute or its state lands in whatever tree the command ran in")
        return path
    if plat.startswith("win"):
        base = env.get("LOCALAPPDATA")
        if not base:
            raise ValueError(f"{name}: no directory resolves: LOCALAPPDATA is unset; set {override_var}")
        return pathlib.Path(base) / name
    home = env.get("HOME")
    if not home:
        raise ValueError(f"{name}: no directory resolves: HOME is unset; set {override_var}")
    if plat == "darwin":
        return pathlib.Path(home) / "Library" / "Application Support" / name
    xdg = env.get("XDG_STATE_HOME") or os.path.join(home, ".local", "state")
    return pathlib.Path(xdg) / name


def resolve_node_home(env=None, platform=None):
    """The node's one home outside every repository (I5): `GOV_NODE_HOME`, else the per-user state
    dir + `gov`. It holds `profile.toml`, `facts.toml` and `ledgers/`."""
    return resolve_user_state_dir("GOV_NODE_HOME", "gov", env, platform)
# <<< node_home_py

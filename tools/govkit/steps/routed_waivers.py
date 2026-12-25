"""routed_waivers.py — the upgrade step `memory-tree/routed-commit-waivers-retired` (TOOL-aLapsedWaiver-3).

    python <prefix>/govkit/steps/routed_waivers.py up|down|witness <target>

Its row is the memory-tree descriptor's `[[upgrade]]`. The routed-commits leg blocks only on commits that have not
landed, so the list of landed commits it excused, `.memory-tree.conf`'s `ROUTED_COMMIT_WAIVED`, is read by nothing.
The UP takes every assignment of the key out of the conf and keeps each other line byte for byte; no conf, or none
that assigns it, writes nothing. The DOWN puts the conf back byte for byte from the before-image. The WITNESS exits 0
where the conf assigns no such key or is absent, which is the step applied.

WHAT IT DOES NOT DO: write the debt file, which the target's next `regen.py --write` does by the target's own rules,
or take out a comment about the key.

Exit 0 done, 1 refused with nothing written, or for the witness the key still assigned, 2 a usage error.
"""

import importlib.util
import pathlib
import sys

STEP_ID = "memory-tree/routed-commit-waivers-retired"
CONF = ".memory-tree.conf"
KEY = "ROUTED_COMMIT_WAIVED"


def load_conf_to_policy():
    """The shared step helpers beside this file, imported by their path: the runner's `-I` drops
    this file's own directory from `sys.path`."""
    path = pathlib.Path(__file__).resolve().parent / "conf_to_policy.py"
    mod = sys.modules.get("conf_to_policy")
    if mod is not None and getattr(mod, "__file__", None) and pathlib.Path(mod.__file__).resolve() == path:
        return mod
    spec = importlib.util.spec_from_file_location("conf_to_policy", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["conf_to_policy"] = mod
    spec.loader.exec_module(mod)
    return mod


C2P = load_conf_to_policy()
Refusal = C2P.Refusal


def cmd_up(target: pathlib.Path) -> int:
    conf = target / CONF
    if not conf.is_file() or not C2P.check_assigned(conf.read_bytes(), KEY):
        print(f"routed-waivers: up · no {KEY} in {CONF} at {target.as_posix()}, so there is nothing to take out")
        return 0

    def derive_after(before):
        data = conf.read_bytes() if before is None else before[CONF]
        try:
            return {CONF: C2P.render_conf_rest(data, KEY)}
        except UnicodeDecodeError as e:
            raise Refusal(f"{CONF}: not UTF-8 ({e}), so its {KEY} cannot be taken out") from None

    after = C2P.STEPS.write_before_image(target, STEP_ID, derive_after)
    conf.write_bytes(after[CONF])  # the witness reads the line's absence
    print(f"routed-waivers: up · {CONF} kept, its {KEY} taken out; a landed commit that breaks a rule is filed by "
          f"the next `regen.py --write`")
    return 0


def cmd_down(target: pathlib.Path) -> int:
    restored = C2P.STEPS.write_from_before_image(target, STEP_ID)
    print(f"routed-waivers: down · restored {', '.join(restored) or 'nothing: no before-image, no up applied'}")
    return 0


def cmd_witness(target: pathlib.Path) -> int:
    conf = target / CONF
    held = conf.is_file() and C2P.check_assigned(conf.read_bytes(), KEY)
    print(f"routed-waivers: witness · {CONF} " + (f"assigns {KEY}: not applied" if held else
                                                 f"assigns no {KEY}, or is absent: applied"))
    return 1 if held else 0


def main(argv: list[str]) -> int:
    verbs = {"up": cmd_up, "down": cmd_down, "witness": cmd_witness}
    if len(argv) != 2 or argv[0] not in verbs:
        sys.stderr.write("usage: python routed_waivers.py up|down|witness <target>\n")
        return 2
    try:
        return verbs[argv[0]](pathlib.Path(argv[1]).resolve())
    except Refusal as e:
        sys.stderr.write(f"routed-waivers: {argv[0]} refused · {e}\n")
        return 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))

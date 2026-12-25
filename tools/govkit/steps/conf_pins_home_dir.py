#!/usr/bin/env python3
"""conf_pins_home_dir.py — the up and the down of each counted pin's `<entry>/<pin>-pin-to-ledger-2` step
(TOOL-dMendedShelf-5, TOOL-dKeyedImage-1).

    python <prefix>/govkit/steps/conf_pins_home_dir.py up|down <target> --key <KEY>

Each `-2` step succeeds the `<entry>/<pin>-pin-to-ledger` row of a COUNTED pin, retired to it by the
govkit registry's `[[retired]]` row: `ROW_DUPLICATE_PIN` and `RECORD_UNBOUND_PIN` in memory-tree's
descriptor, `DOSSIER_DECISIONS_EMPTY_PIN` in codebase-map's. The predecessor's program,
`conf_pins_to_ledger.py`, is frozen, since the other four pins' landed rows name it, so the correction lives here and
the row's witness stays the predecessor's verb.

THE UP. No conf, or no `<KEY>` line in it: the predecessor's up, which writes nothing. Otherwise the up
first creates the parent directory of the pin's population home where it is absent, the home read
through the ledger factory as the predecessor reads it: memory-tree's seed refuses a home whose
directory does not exist (`legacy_ledger.py`'s `check_home_admitted`, `no directory <parent>`) and
never makes one, a target from a release older than `memory/project` has none, and `write_after`'s
sibling temp file needs it too. Then it runs the predecessor's up unchanged, its module's
`derive_step_id` answering this step's own id for that one call, so the before-image is written at
`.governance/steps/<entry>/<pin>-pin-to-ledger-2.before.json`, the path the walk stages and the
rollback reads by the row's id. A down, or a refused up, leaves the directory empty, which git does
not track and a tree compare over files does not read.

THE DOWN restores every path the `-pin-to-ledger-2` image lists through `write_from_before_image`, and
with no such image restores nothing and exits 0. It never reads the predecessor's image: a rollback
to a commit between the predecessor's landing and this step's leaves the predecessor's work in
place, as that commit's tree expects.

Exit as the predecessor's up and down exit: 0 done, 1 refused naming why; 2 a usage error, a key that
is not a counted pin among them. WHAT IT DOES NOT CHECK: another caller importing the predecessor
module in this process during the up, which would read this step's id; this program is a one-shot
CLI and has no such caller.
"""

import importlib.util
import pathlib
import sys

PREDECESSOR = "conf_pins_to_ledger.py"


def load_predecessor():
    """The predecessor step's module, loaded by its path beside this file: the runner's `-I` drops this
    file's own directory from `sys.path`."""
    path = pathlib.Path(__file__).resolve().parent / PREDECESSOR
    mod = sys.modules.get("conf_pins_to_ledger")
    if mod is not None and pathlib.Path(getattr(mod, "__file__", "") or ".").resolve() == path:
        return mod
    spec = importlib.util.spec_from_file_location("conf_pins_to_ledger", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["conf_pins_to_ledger"] = mod
    spec.loader.exec_module(mod)
    return mod


def derive_own_id(pre, key):
    """The `-2` row's id: the predecessor's `derive_step_id`, suffixed."""
    return pre.derive_step_id(key) + "-2"


def cmd_up(pre, cr, target, key):
    conf_rel, population, _how = pre.PINS[key]
    conf = target / conf_rel
    if conf.is_file() and pre.C2P.check_assigned(conf.read_bytes(), key):
        (target / pre.read_registration(cr, population).home).parent.mkdir(parents=True, exist_ok=True)
    # The predecessor's cmd_up reads derive_step_id as a module global at call time, so the image
    # lands at this row's own id; restored in the finally, so no predecessor byte moves.
    own, was = derive_own_id(pre, key), pre.derive_step_id
    pre.derive_step_id = lambda _key: own
    try:
        return pre.cmd_up(cr, target, key)
    finally:
        pre.derive_step_id = was


def cmd_down(pre, target, key):
    restored = pre.STEPS.write_from_before_image(target, derive_own_id(pre, key))
    print("%s: down · restored %s" % (pre.SAY, ", ".join(restored) or "nothing: no before-image, no up applied"))
    return 0


USAGE = "usage: python conf_pins_home_dir.py up|down <target> --key <KEY>, KEY a counted pin\n"


def main(argv):
    pre = load_predecessor()
    args, key = list(argv), None
    if "--key" in args:
        i = args.index("--key")
        key = args[i + 1] if i + 1 < len(args) else None
        del args[i:i + 2]
    if len(args) != 2 or args[0] not in ("up", "down") or key not in pre.PINS or pre.PINS[key][2] != pre.COUNTED:
        sys.stderr.write(USAGE)
        return 2
    verb, target = args[0], pathlib.Path(args[1]).resolve()
    cr = None
    try:
        if verb == "down":
            return cmd_down(pre, target, key)
        cr = pre.load_conversion()
        return cmd_up(pre, cr, target, key)
    except (pre.Refusal, OSError, UnicodeDecodeError, ValueError) as exc:
        sys.stderr.write("%s: %s refused · %s\n" % (pre.SAY, verb, exc))
        return 1
    except Exception as exc:  # noqa: BLE001  the conversion module's own refusal type
        if cr is not None and isinstance(exc, cr.Refusal):
            sys.stderr.write("%s: %s refused · %s\n" % (pre.SAY, verb, exc))
            return 1
        raise


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))

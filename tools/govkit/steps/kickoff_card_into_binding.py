#!/usr/bin/env python3
"""kickoff_card_into_binding.py — the upgrade step `kickoff-manifest/card-into-binding` (TOOL-dWellOiledMachine-38 S5).

    python <prefix>/govkit/steps/kickoff_card_into_binding.py up|down|witness <target>

Its row is the kickoff-manifest descriptor's `[[upgrade]]`. The kickoff engine stores a session's orientation
card in the session binding `<git-common-dir>/gov/session-bindings/<sid>.md`, after its `<!-- card -->` line,
and the retired per-session card `<git-common-dir>/orientation/<sid>.md`, the row's one surface, is read only
as an upgrade step until the row's window closes. Both homes lie inside the target's git directory, where a
step's before-image may list no path, and a card lives one session, so no card is copied: the UP and the DOWN
write nothing and exit 0. The WITNESS exits 0 when the target's installed `manifest-check.sh` stores the card
through `session_binding.py put-card`, else 1 naming why.

WHERE. The checker is the kickoff kit's, found from the target by the step reader's `resolve_kit_dir`, else the
one `manifest-check.sh` the target tracks.

WHAT IT DOES NOT CHECK: that the target's runtime kit, which owns `put-card`, is installed; a card a session
started before the update still reads from the retired home.

Exit 0 done, 1 the witness does not hold, 2 a usage error.
"""

import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kickoff_facts_to_overlay import STEPS  # noqa: E402  the step reader, loaded by its path

STEP_ID = "kickoff-manifest/card-into-binding"
VERBS = ("up", "down", "witness")
KIT_HOME, CHECKER = "session-kickoff", "manifest-check.sh"
STORE_MARK = "put-card"


def resolve_checker(target) -> pathlib.Path | None:
    """The target's kickoff checker: the kit's by `resolve_kit_dir`, else the one the target tracks, else None."""
    try:
        return pathlib.Path(STEPS.resolve_kit_dir(KIT_HOME, CHECKER, target)) / CHECKER
    except LookupError:
        pass
    p = subprocess.run(["git", "-C", str(target), "ls-files", "--", CHECKER, f"*/{CHECKER}"], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=60)
    hits = [h for h in p.stdout.splitlines() if h] if p.returncode == 0 else []
    return pathlib.Path(target) / hits[0] if len(hits) == 1 else None


def check_witness(target) -> tuple[int, str]:
    checker = resolve_checker(target)
    if checker is None or not checker.is_file():
        return 1, f"no installed {CHECKER} resolves in {target}"
    if STORE_MARK not in checker.read_text(encoding="utf-8", errors="replace"):
        return 1, f"{checker.as_posix()} stores no card through session_binding.py {STORE_MARK}"
    return 0, f"{checker.as_posix()} stores the card through session_binding.py {STORE_MARK}"


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[0] not in VERBS:
        print(f"usage: kickoff_card_into_binding.py {'|'.join(VERBS)} <target>", file=sys.stderr)
        return 2
    verb, target = argv
    if verb != "witness":
        print(f"{STEP_ID}: {verb} · writes nothing: both card homes lie in the target's git directory, and a card "
              f"lives one session")
        return 0
    rc, why = check_witness(target)
    print(f"{STEP_ID}: witness · {'holds' if rc == 0 else 'does not hold'} · {why}")
    return rc


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    raise SystemExit(main(sys.argv[1:]))

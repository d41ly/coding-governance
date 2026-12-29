#!/usr/bin/env python3
"""kickoff_facts_moved.py — the upgrade step `kickoff-manifest/facts-to-overlay-2` (TOOL-aParaphrasedWitness-1).

    python <prefix>/govkit/steps/kickoff_facts_moved.py up|down|witness <target>

The step succeeds `kickoff-manifest/facts-to-overlay`, retired to it by the govkit registry's `[[retired]]`
row. The predecessor's witness held each `repo.kickoff.` unit's text to the bullets its before-image kept, so
a fact reworded or added after the move read as the step never applied, and gov first refused the landing
that carried it. Its program, `kickoff_facts_to_overlay.py`, is landed and frozen, so the correction is here.

THE UP is the predecessor's, run with its module's `STEP_ID` answering this step's id, so the before-image
lands at `.governance/steps/kickoff-manifest/facts-to-overlay-2.before.json`, the path the walk stages and
the rollback reads. Before it, `write_stopped_image` takes over the image of a predecessor's up that was
killed part way: only while the manifest, which that up writes last, still holds the image's before bytes,
and every other listed path holds its before bytes or its after hash. An up that finished is never taken
over, since a re-run over its image would write both files back over every edit made since.

THE DOWN is the predecessor's under the same id. It restores what the `-2` image lists, and with no such image
restores nothing and exits 0. It never reads the predecessor's image.

THE WITNESS exits 0 where there is nothing to move, as the predecessor reads it, and where the manifest's
`## §B` carries the facts bullet and no bullet the up would still move. It prints how many `repo.kickoff.`
units the overlay holds and judges none of them.

WHAT IT DOES NOT CHECK. A fact lost, reworded or invented after the move reads applied, and so does a `## §B`
whose facts bullet was typed by hand over facts nobody moved. An overlay the reader refuses counts the units
that parse. A predecessor's image that was committed before the take-over leaves its removal unstaged. The
swap of the predecessor's `STEP_ID` lasts the process: this program is a one-shot CLI with no other caller.

Exit 0 done or applied, 1 refused or not applied, naming why, 2 a usage error or the writer's
duplicate-tag refusal.
"""

import base64
import hashlib
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kickoff_facts_to_overlay as pre  # noqa: E402  the predecessor; `-I` drops this directory from the path

STEP_ID = "kickoff-manifest/facts-to-overlay-2"
OLD_ID = pre.STEP_ID  # read before `main` moves it


def write_stopped_image(target: pathlib.Path) -> None:
    """Move the before-image of a predecessor's up killed part way to this step's id; else do nothing."""
    own, old = pre.STEPS.derive_image_path(target, STEP_ID), pre.STEPS.derive_image_path(target, OLD_ID)
    if own.is_file() or not old.is_file():
        return
    pre.STEPS.read_image_paths(target, OLD_ID)  # refuses an image that does not parse, and a path outside
    held = json.loads(old.read_text(encoding="utf-8"))["paths"]
    manifest = pre.read_manifest_path(target)
    if manifest not in held:
        return
    for rel, was in held.items():
        path = target / rel
        now = path.read_bytes() if path.is_file() else None
        if now == (None if was["before"] is None else base64.b64decode(was["before"])):
            continue
        # The manifest is written last: past its before bytes, the up finished.
        if rel == manifest or (None if now is None else hashlib.sha256(now).hexdigest()) != was["after"]:
            return
    pre.STEPS.write_atomic(own, json.dumps({"step": STEP_ID, "paths": held}, indent=2, sort_keys=True) + "\n")
    old.unlink()
    print(f"{pre.SAY}: up · took over {old.relative_to(target).as_posix()}, the before-image of an up of "
          f"{OLD_ID} that was stopped part way")


def cmd_up(target: pathlib.Path) -> int:
    """The predecessor's up, after the take-over of its killed one."""
    write_stopped_image(target)
    return pre.cmd_up(target)


def cmd_witness(target: pathlib.Path) -> int:
    """The predecessor's first three answers, then applied, whatever the units say."""
    where = pre.read_where(target, "witness")
    if where is None:
        return 0
    rel, mpath, _write = where
    ov = pre.load_overlay()
    _lines, bullets = pre.parse_fact_bullets(mpath.read_bytes().decode("utf-8"))
    if not any(b[2].startswith(pre.FACTS_LEAD) for b in bullets):
        print(f"{pre.SAY}: witness · {pre.SECTION} of {rel} carries no facts bullet: not applied")
        return 1
    rows, kept, _refused = pre.derive_fact_plan(ov, target, bullets)
    if rows:
        print(f"{pre.SAY}: witness · {len(rows)} bullet(s) of {pre.SECTION} would move: not applied")
        return 1
    path = target / pre.OVERLAY
    units = ov.iu.parse_unit_rows(path.read_bytes().decode("utf-8"), pre.OVERLAY)[0] if path.is_file() else []
    facts = sum((u.tag or "").startswith(pre.TAG_HEAD) for u in units)
    print(f"{pre.SAY}: witness · {pre.SECTION} carries the facts bullet and {len(kept)} bullet(s) kept as guide "
          f"text; {facts} {pre.TAG_HEAD[:-1]} unit(s) in {pre.OVERLAY}, none judged: applied")
    return 0


def main(argv: list[str]) -> int:
    """One verb over one target, the predecessor's module answering this step's id from here on."""
    verbs = {"up": cmd_up, "down": pre.cmd_down, "witness": cmd_witness}
    if len(argv) != 2 or argv[0] not in verbs:
        sys.stderr.write(f"usage: python kickoff_facts_moved.py {'|'.join(verbs)} <target>\n")
        return 2
    pre.STEP_ID = STEP_ID  # its cmd_up and cmd_down read the global at call time
    try:
        return verbs[argv[0]](pathlib.Path(argv[1]).resolve())
    except pre.Refusal as e:
        sys.stderr.write(f"{pre.SAY}: {argv[0]} refused · {e}\n")
        return 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))

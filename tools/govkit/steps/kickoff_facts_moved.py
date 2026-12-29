#!/usr/bin/env python3
"""kickoff_facts_moved.py — the upgrade step `kickoff-manifest/facts-to-overlay-2` (TOOL-aParaphrasedWitness-1).

    python <prefix>/govkit/steps/kickoff_facts_moved.py up|down|witness <target>

The step succeeds `kickoff-manifest/facts-to-overlay`, retired to it by the govkit registry's `[[retired]]`
row. The predecessor's witness held each `repo.kickoff.` unit's text to the bullets its before-image kept, so
a fact reworded or added after the move read as the step never applied, and gov first refused the landing
that carried it. Its program, `kickoff_facts_to_overlay.py`, stays as it landed, so the correction is here.
This step runs that module's code. `step-rows-frozen` holds only the programs a live row's argv names, and the
row that named that one is retired, so no gate holds its bytes: an edit of it changes what this step does.

THE UP is the predecessor's, run with its module's `STEP_ID` answering this step's id, so the before-image
lands at `.governance/steps/kickoff-manifest/facts-to-overlay-2.before.json`, the path the walk stages and
the rollback reads. Before it, `remove_stopped_up` reads the image an earlier up left, this step's own or
else the predecessor's. A re-run over an image writes both files whole, so none is ever run over one that a
file has moved past. Only where the manifest, which an up writes last, holds its before bytes at the path
`manifest_path` answers, and the overlay is as the image found it or as its up left it, is that up undone, the
image removed and the up started fresh. The predecessor's image with the manifest past its before bytes is left
alone, and so is this step's with every file as its up left it. Anything else is refused, exit 1, nothing
written. The refusal names what differs and does not say whether that up finished, which the bytes cannot
show. Its one remedy serves either way: what is missing comes back from git or from the image's `before`, which
holds what was not committed when that up started, and a bullet the write command refuses stays in `## §B` behind
the facts bullet, which the refusal prints, since the witness reads bullets without that one as not applied.

A KILL during the undo converges on the next run, since each file is put back by a rename and the image goes
last. So does one after the up's new image, before or after its overlay write. One inside this up's overlay or
manifest write cuts that file short, and the next up, where it is reached, refuses naming it.

THE DOWN restores what the `-2` image lists, as the predecessor's does over its own, and never restores from
the predecessor's image. Its row declares `reverted = "down-exit"`, since the witness still holds over facts
the predecessor moved, so its exit is the verdict. With no image of either step it exits 1 where `## §B`
carries the facts bullet and the receipt records this step `applied` with no `via`. Two histories leave that:
an up of this step ran and its image is lost, or a walk stopped at this step, wrote nothing and passed later.
The refusal infers neither and names a way out of each. Otherwise it restores nothing and exits 0.
A receipt that is absent or does not parse records nothing, so it answers 0 there too; a rollback cannot meet
that, since its walk reads the receipt first.

THE WITNESS exits 0 where there is nothing to move, as the predecessor reads it, and where the manifest's
`## §B` carries the facts bullet and no bullet the up would still move. It prints how many `repo.kickoff.`
units the overlay holds and judges none of them.

WHAT IT DOES NOT CHECK. A fact lost, reworded or invented after the move reads applied, and so does a `## §B`
whose facts bullet was typed by hand over facts nobody moved, or a manifest a killed write cut before the first
bullet of `## §B` or after the facts bullet: the walk then stages that cut manifest. A manifest the
predecessor's killed up cut short is not seen by the up either, which reads it as moved on, nor is an overlay
that up cut short once the manifest was edited or renamed too. `git diff` of the manifest is the check after any
kill. An overlay the reader refuses counts the units that parse. The down answers 0 over a lost image where the
receipt says `failed`, or the predecessor's image is still there. A predecessor's image that was committed
before the undo leaves its removal unstaged. The swap of the predecessor's `STEP_ID` lasts the process: this
program is a one-shot CLI with no other caller.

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
RECEIPT = ".governance/install.json"


def check_facts_bullet(data: bytes) -> bool:
    """Whether `## §B` of a manifest's bytes carries the bullet an up leaves."""
    parsed = pre.parse_fact_bullets(data.decode("utf-8", "replace"))
    return parsed is not None and any(b[2].startswith(pre.FACTS_LEAD) for b in parsed[1])


def remove_stopped_up(target: pathlib.Path) -> None:
    """Undo an earlier up stopped before its manifest write, and remove its before-image; else do nothing, or
    refuse, writing nothing, where a re-run could lose what a file now holds."""
    own, old = pre.STEPS.derive_image_path(target, STEP_ID), pre.STEPS.derive_image_path(target, OLD_ID)
    image, step = (own, STEP_ID) if own.is_file() else (old, OLD_ID)
    if not image.is_file():
        return
    pre.STEPS.read_image_paths(target, step)  # refuses an image that does not parse, and a path outside
    held = json.loads(image.read_text(encoding="utf-8"))["paths"]
    manifest = next(p for p in held if p != pre.OVERLAY)  # an up lists the manifest, and the overlay or not
    before = {p: None if v["before"] is None else base64.b64decode(v["before"]) for p, v in held.items()}
    now = {p: (target / p).read_bytes() if (target / p).is_file() else None for p in held}
    moved = [p for p in held if now[p] != before[p]]
    if step == OLD_ID and manifest in moved:
        return  # its facts are the adopter's by now
    lost = [p for p in moved if (None if now[p] is None else hashlib.sha256(now[p]).hexdigest()) != held[p]["after"]]
    rel = pre.read_manifest_path(target)
    if rel in (None, manifest) and len(moved) == len(held) and not lost:
        return  # as this step's up left it
    name = image.relative_to(target).as_posix()
    if lost or manifest in moved or rel != manifest:
        why = [f"{p} is neither as {name} found it nor as its up left it" for p in lost]
        if rel != manifest:
            why.append(f"{name} lists the manifest {manifest}, and `manifest_path` answers {rel or 'none'}")
        write = pre.derive_write_command(target) or pre.WRITE_ANCHOR
        raise pre.Refusal(
            f"{'; '.join(why) or f'{manifest} is not as {name} found it, and {pre.OVERLAY} is'}; nothing was written. "
            f"Compare each named file with git and with its `before` in that image, base64 of what it held when that "
            f"up started, uncommitted edits too: put back what is missing that you did not remove, take out a row cut "
            f"short, keep your own edits, and leave a renamed file where it is. Run the update again. "
            f"Where it still stops here, take each bullet left in {pre.SECTION} of {rel or manifest} but the one "
            f"saying where the facts went: add it with {write} under a free tag unless {pre.OVERLAY} holds its "
            f"fact, then delete it, or leave it where that command refuses its text. Where a bullet stays and none "
            f"says where the facts went, put `{pre.derive_facts_bullet(write)}` in front of it. Run the update once "
            f"more")
    for p in moved:  # by a rename: a torn write here would read as an edit
        if before[p] is None:
            (target / p).unlink()
        else:
            pre.STEPS.write_atomic(target / p, before[p].decode("utf-8"))
    image.unlink()
    print(f"{pre.SAY}: up · undid an up of {step} that was stopped part way, put back "
          f"{', '.join(moved) or 'nothing'} and removed {name}")


def cmd_up(target: pathlib.Path) -> int:
    """The predecessor's up, once no stopped one is left under it."""
    remove_stopped_up(target)
    return pre.cmd_up(target)


def check_up_recorded(target: pathlib.Path) -> bool:
    """Whether the target's receipt records this step `applied` with no `via`: its up ran, or a walk stopped at it
    and a later one passed."""
    try:
        rows = pre.STEPS.read_step_states(json.loads((target / RECEIPT).read_text(encoding="utf-8")))
    except (OSError, ValueError, AttributeError, pre.Refusal):  # AttributeError: JSON that is no object
        return False
    return any(r["id"] == STEP_ID and r["state"] == "applied" and "via" not in r for r in rows)


def cmd_down(target: pathlib.Path) -> int:
    """The predecessor's down, refused where an up of this step may have run and no before-image says so."""
    own, old = pre.STEPS.derive_image_path(target, STEP_ID), pre.STEPS.derive_image_path(target, OLD_ID)
    if not own.is_file() and not old.is_file() and check_up_recorded(target):
        rel = pre.read_manifest_path(target)
        if rel and (target / rel).is_file() and check_facts_bullet((target / rel).read_bytes()):
            raise pre.Refusal(
                f"before-image {own.relative_to(target).as_posix()} absent, the receipt records this step applied, and "
                f"{pre.SECTION} of {rel} carries the facts bullet, so nothing was restored. Where an up of this step "
                f"ran, restore that image or undo the up's writes by hand. Where a walk stopped at this step, wrote "
                f"nothing and passed later, remove the row of {STEP_ID} from `steps` in {RECEIPT}. Then run the "
                f"rollback again")
    return pre.cmd_down(target)


def cmd_witness(target: pathlib.Path) -> int:
    """The predecessor's first three answers, then applied, whatever the units say."""
    where = pre.read_where(target, "witness")
    if where is None:
        return 0
    rel, mpath, _write = where
    ov = pre.load_overlay()
    data = mpath.read_bytes()
    if not check_facts_bullet(data):
        print(f"{pre.SAY}: witness · {pre.SECTION} of {rel} carries no facts bullet: not applied")
        return 1
    _lines, bullets = pre.parse_fact_bullets(data.decode("utf-8"))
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
    verbs = {"up": cmd_up, "down": cmd_down, "witness": cmd_witness}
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

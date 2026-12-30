#!/usr/bin/env python3
"""backlog_shards_to_builds.py — the upgrade step `memory-tree/backlog-shards-to-builds` (DEPL-dShippedRelease-17 S6).

    python <prefix>/govkit/steps/backlog_shards_to_builds.py up|down|witness <target> <the memory-tree kit's prefix there>

Its row is the memory-tree descriptor's `[[upgrade]]`. A backlog moves from one shard a family to one `BACKLOG.md` a build
by the target's own `migrate_backlog.py`, whose verbs this only names: two of the answers it takes are records a person
signs, so no run of gov's can make the move, and the row declares `needs-target`.

  UP       starts nothing and exits 3: it prints what to run, in order.
  DOWN     starts nothing and exits 3: the migration's rows have no before-image, so it names the commit to revert.
  WITNESS  exits 0 where the target's `.memory-tree.conf` puts asks in the builds, else 1 with the same lines `up` prints.
           The walk asks it first and puts them on the order it leaves, so a tree that has moved never sees one.

THE MODE is `backlog.read_conf`'s answer, the one reader of that key in gov's own copy of the kit, asked once in
`read_backlog_mode`. What a blank or absent key means is therefore decided there and nowhere here.

WHAT IT DOES NOT CHECK: that the shards are gone, or that the move left every ask with a home. The migration's own
conservation table answers both where it runs.

Exit 0 the witness holds · 1 it does not · 2 a usage error, or gov's copy of the kit or the target's conf does not read · 3 an
up or a down that is a recipe for a person, `RECIPE_EXIT`, which `govkit attend` reads as no failure (DEPL-dShippedRelease-78 S19).
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kickoff_facts_to_overlay import STEPS  # noqa: E402  the step reader, loaded by its path

STEP_ID = "memory-tree/backlog-shards-to-builds"
VERBS = ("up", "down", "witness")
GOV = pathlib.Path(__file__).resolve().parents[2]  # `{gov}`: the tool root this step ships in
KIT_HOME, READER, MIGRATION = "memory-tree", "backlog.py", "migrate_backlog.py"
CONF, MOVED = ".memory-tree.conf", "builds"


def read_backlog_mode(target) -> str:
    """Where `target`'s conf puts its asks, by gov's own copy of the kit's one reader of the key. A LookupError names a gov
    without that copy; a value the reader refuses is its own error, in its words."""
    sys.path.insert(0, str(STEPS.resolve_kit_dir(KIT_HOME, READER, GOV)))
    import backlog  # noqa: E402  the kit's row grammar and its reader of the mode
    import tree_lib  # noqa: E402  the kit's one parser of the conf's lines
    path = pathlib.Path(target) / CONF
    text = path.read_text(encoding="utf-8-sig") if path.is_file() else ""
    try:
        return backlog.read_conf(tree_lib.parse_conf(text, {})).mode
    except backlog.Problem as exc:
        raise ValueError(f"{CONF}: {exc}") from None


def resolve_migration(target, prefix) -> str:
    """The target's own `migrate_backlog.py`, as a path from its root: by its receipt, else where the kit lands at `prefix`."""
    target = pathlib.Path(target).resolve()
    try:
        return (STEPS.resolve_kit_dir(KIT_HOME, MIGRATION, target) / MIGRATION).resolve().relative_to(target).as_posix()
    except (LookupError, ValueError):
        return f"{prefix}/{KIT_HOME}/{MIGRATION}"


def render_recipe(target, prefix) -> str:
    """What a person runs in the target, from its root, a line each."""
    program = resolve_migration(target, prefix)
    return "\n".join((
        f"{STEP_ID}: your backlog is still one file a family, and the kits now keep one a build.",
        "Two answers of the move are yours to sign, so no update makes it. From the root of your repository:",
        f"  1. python {program} --plan --record <a build's folder, such as memory/builds/<slug>/build> --record-as <unit id>",
        "  2. read the records it wrote, sign the same-id verdicts and the triage verdicts, and save each as a file",
        f"  3. python {program} --write --as <slug> --signed same-id=<path> --signed triage=<path>",
        "  4. commit what it wrote, then run `govkit update --write` again: this step reads the conf and passes",
        "Add `--dry-run` to the third command to see what it would write."))


def main(argv: list[str]) -> int:
    """The step's three phases, by the first word -> the exit."""
    if len(argv) != 3 or argv[0] not in VERBS:
        print(f"usage: {pathlib.Path(__file__).name} {'|'.join(VERBS)} <target> <prefix>", file=sys.stderr)
        return 2
    verb, target, prefix = argv
    if verb == "witness":
        try:
            mode = read_backlog_mode(target)
        except (LookupError, OSError, ValueError) as exc:
            print(f"{STEP_ID}: refused · {exc}", file=sys.stderr)
            return 2
        if mode == MOVED:
            print(f"{STEP_ID}: witness · holds · {CONF} puts asks in the {MOVED}")
            return 0
    if verb == "down":
        print(f"{STEP_ID}: the move has no before-image, so nothing here undoes it. Find the commit in which {CONF} took "
              f"BACKLOG_MODE=\"{MOVED}\", and run `git revert <that commit>` in your repository.", file=sys.stderr)
        return STEPS.RECIPE_EXIT
    print(render_recipe(target, prefix), file=sys.stderr)
    return STEPS.RECIPE_EXIT if verb == "up" else 1


if __name__ == "__main__":
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    raise SystemExit(main(sys.argv[1:]))

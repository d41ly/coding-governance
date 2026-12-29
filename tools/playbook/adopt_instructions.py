#!/usr/bin/env python3
"""adopt_instructions.py — `core.py adopt instructions` (TOOL-dLinkedLibrary-23): an adopter's own harness
instruction files kept verbatim as legacy blocks in the charter's tail, every harness file wired at once, and
each paragraph ruled once by the owner.

    python <prefix>/playbook/core.py adopt instructions --build <slug> --unit <id>
    python <prefix>/playbook/core.py adopt instructions --build <slug> --unit <id> --rule <key> import|translate <tag>|retire --reason <text>
    python <prefix>/playbook/adopt_instructions.py --fixture --plant <case>
    python <prefix>/playbook/adopt_instructions.py --selftest

Its caller is `core.py adopt instructions`, which tests the owner proof once before it dispatches a `--rule`;
a direct run skips that proof, and the build lease refusal alone holds it, as `adopt_program.py`'s does.

THE CAPTURE. Each harness file `render_playbook.ALIAS_PATHS` names, in that order, that is a regular file and
not wiring (an `@AGENTS.md` import line, or the charter's own bytes, `write_entry_file`'s predicates) and that
holds a paragraph, is appended to the charter after the `gov:playbook` region as one legacy pair,
`<!-- gov:legacy src=<path> -->`, its bytes verbatim, a final newline added where they lack one, then
`<!-- /gov:legacy src=<path> -->`. Every pair is read back byte-equal before any file is removed; a mismatch
puts the charter back and removes nothing. A file already held by a pair is kept, never appended twice. Each
pair is one row of the `instructions-legacy` list, `<charter>#legacy:<path>`, its count the pair's
paragraphs, HEAD's sha and `seeded`, written by the ledger factory's `write_rows`. Then the charter scope is
rendered, so its lock row reads the new bytes and each alias copy of the charter follows them, and the
`entry-files` scope with no `--force`, over every captured alias and those `renderers.toml` assigns it: a
captured file is gone, so its wiring is written fresh, and one not captured is refused as before.

THE PROPOSALS. With no `--rule`, every paragraph still in a pair prints as its key `<src>#p<sha8>`
(`instruction_units.derive_paragraph_key`), its first `SHOWN` characters, and the three rulings: `import`,
`translate <tag>`, the gov unit sharing most words with it among the rows `instructions_edit.py list` reads,
and `retire`. Under `instructions.legacy = refuse` it prints `legacy — refuse: <n> paragraph(s) to rule
before the first landing`, since the charter scope's check reds every pair there.

THE RULING. `--rule <key> import|translate <tag>|retire --reason <text>` writes one `ruling` record through
`gov_record.py new ruling --imported-from <src>`, Subject the key and Ruling the choice, refusing a key a
ruling of the build already names, naming it. Then `import` adds the overlay unit
`repo.legacy.<src stem>.<n>`, an `adopter-rule` at level 0 holding the paragraph's text, and `translate` the
same carrying `amends=<tag>@<hash8>`, each through `instructions_edit.py add --manifest overlay`, whose
refusal removes the ruling record again; `retire` adds nothing. The paragraph then leaves its pair through
`render_playbook.set_region` and the row's count is the pair's paragraphs left; at none the pair and the
row go.

Exit 0 done, 1 a refused render or read-back, 2 a usage or ruling refusal, else the door's. WHAT IT DOES NOT
CHECK: whether a paragraph contradicts a gov unit, which the owner's ruling judges; a harness file reached
through a symbolic link, left to the `entry-files` scope.
"""
from __future__ import annotations

import contextlib
import io
import os
import pathlib
import re
import subprocess
import sys

sys.dont_write_bytecode = True
KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))
import instruction_units as iu  # noqa: E402
import render_playbook as rp  # noqa: E402
from policy_value import PolicyRefused, read_policy_value, resolve_kit_dir  # noqa: E402

SAY = "adopt"
VERB = "instructions"
RULINGS = ("import", "translate", "retire")   # the `ruling` kind's own values (§8 F5)
SHOWN = 80   # PINNED: the characters of a paragraph a proposal shows
KEY_RE = re.compile(r"(?P<src>.+)#p[0-9a-f]{8}(?:\.[1-9][0-9]*)?")   # a repeat's ordinal suffix (S16)
WORD_RE = re.compile(r"[a-z0-9]{3,}")


class Refused(Exception):
    """A refusal: its exit and its lines."""

    def __init__(self, code, *lines):
        super().__init__(lines[0] if lines else "")
        self.code, self.lines = code, list(lines)


def run_git(root, *args) -> str:
    return iu.run_git(root, *args)


def read_charter(root) -> tuple[str, pathlib.Path, str]:
    """`(charter rel, its path, its text)`; refused where the charter holds no `gov:playbook` region."""
    rel = iu.derive_instruction_tokens(root)["charter"]
    path = pathlib.Path(root) / rel
    if not path.is_file():
        raise Refused(2, f"{SAY}: refused · no {rel} to keep a legacy block in · remedy: render the charter first")
    text = path.read_bytes().decode("utf-8")
    try:
        rp.scan_pair(text.split("\n"), rp.REGION_OPEN, rp.REGION_CLOSE)
    except rp.RegionError as e:
        raise Refused(2, f"{SAY}: refused · {rel} holds no one gov:playbook region, so the block's place is a "
                         f"guess: {e}") from None
    return rel, path, text


def read_pairs(text) -> dict:
    pairs, reds = iu.read_legacy_pairs(text)
    if reds:
        raise Refused(1, *reds)
    return pairs


def read_registration(root):
    """`(the ledger factory, the list's registration)`; refused where no `[[ledger]]` row names the list."""
    import positional
    LL, reg, population = positional.read_list_registration(root, iu.derive_legacy_path(root))
    if reg is None:
        raise Refused(2, f"{SAY}: refused · no [[ledger]] registration names {iu.LEGACY_LIST}, so the population "
                         f"{population} has no header to write · remedy: install the playbook kit's descriptor")
    return LL, reg


def write_list_counts(root, counts) -> None:
    """The list's rows with each key of `counts` set to its count, a new key stamped HEAD's sha and `seeded`,
    a count of 0 dropping the row; every other row kept as written."""
    LL, reg = read_registration(root)
    held = LL.read_ledger(root, reg)[0] if pathlib.Path(root, reg.home).is_file() else {}
    rows = {k: tuple(v[:2]) for k, v in held.items()}
    for key, n in counts.items():
        if not n:
            rows.pop((key,), None)
        elif (key,) in rows:
            rows[(key,)] = (n, rows[(key,)][1])
        else:
            sha, why = LL.read_head_sha(root)
            if not sha:
                raise Refused(2, f"{SAY}: refused · {reg.home}: {why}, so no sha can be stamped")
            rows[(key,)] = (n, (sha, "seeded"))
    LL.write_rows(root, reg, dict(sorted(rows.items())))


def render_lines(said) -> list:
    return [f"  {ln}" for ln in said.splitlines() if ln.strip()]


def write_charter_tail(root, path, text, before) -> None:
    """`text` written as the charter, each alias copy holding `before` moved with it, then the charter scope
    rendered so its lock row reads the new bytes; Refused where the render refuses."""
    root = pathlib.Path(root)
    path.write_bytes(text.encode("utf-8"))
    if path == root / rp.CANON:
        rp.write_alias_copies(root, before)
    rc, said = iu.run_render(root, "--charter", path.relative_to(root).as_posix())
    if rc:
        raise Refused(1, *render_lines(said), f"{SAY}: refused · the charter's render after the legacy write "
                                              f"exited {rc}")


#: the charter's region markers, each with `check_marker_line`'s `labelled`: no captured body holds one (S14)
CHARTER_MARKS = ((rp.REGION_OPEN, False), (rp.REGION_CLOSE, False), (rp.REPO_OPEN, False), (rp.REPO_CLOSE, False),
                 (iu.LEGACY_OPEN, True), (iu.LEGACY_CLOSE, True))


def read_charter_blobs(root, rel) -> set:
    """The blob ids the charter `rel` held at any revision of HEAD's history; empty with no history."""
    try:
        out = run_git(root, "log", "--format=", "--raw", "--no-abbrev", "--", rel)
    except iu.LevelError:
        return set()
    return {b for ln in out.splitlines() if ln.startswith(":") for b in ln.split("\t")[0].split()[2:4]}


def check_stale_wiring(root, src, body, blobs) -> bool:
    """S13: `src` carries the `gov:playbook` marker pair, or the charter's bytes at a past revision."""
    lines = body.split("\n")
    if all(any(rp.check_marker_line(ln, m) for ln in lines) for m in (rp.REGION_OPEN, rp.REGION_CLOSE)):
        return True
    return run_git(root, "hash-object", "--", src).strip() in blobs


def derive_marker_line(body) -> tuple | None:
    """S14: `(line number, marker)` of `body`'s first line `check_marker_line` reads as a charter region
    marker, else None."""
    for n, ln in enumerate(body.split("\n"), 1):
        for mark, labelled in CHARTER_MARKS:
            if rp.check_marker_line(ln, mark, labelled):
                return n, mark
    return None


def write_legacy_pairs(root) -> tuple[list, list]:
    """S1, S3: each harness file captured into the charter's tail; a stale wiring file removed so the wiring
    writes it fresh, holding no pair (TOOL-dLinkedLibrary-52 S13); an untracked or ignored file (S15) and a body
    holding a charter region marker (S14) refused by name. -> `(captured and re-wired alias names, lines)`."""
    root = pathlib.Path(root)
    rel, path, text = read_charter(root)
    pairs, before = read_pairs(text), path.read_bytes()
    read_registration(root)   # refuse before any write
    captured, lines, blocks, want, rewired, blobs = [], [], [], {}, [], None
    for name, src in rp.ALIAS_PATHS.items():
        held = root / src
        if not os.path.lexists(held):
            continue
        if held.is_symlink() or not held.is_file():
            lines.append(f"{SAY}: kept · {src} is no regular file; the entry-files scope reads it")
            continue
        data = held.read_bytes()
        if rp.check_import_line(held) or data == before:
            continue
        if not run_git(root, "ls-files", "--", src).strip():
            lines.append(f"{SAY}: refused · {src} is untracked or ignored, and the capture reads tracked files "
                         f"only · remedy: commit it to keep its text, or remove it")
            continue
        blobs = read_charter_blobs(root, rel) if blobs is None else blobs
        if check_stale_wiring(root, src, data.decode("utf-8", "replace"), blobs):
            rewired.append(name)
            lines.append(f"{SAY}: re-wired · {src} is stale wiring, an old copy of {rel}, so no pair holds it")
            continue
        if src in pairs:
            lines.append(f"{SAY}: kept · {src} · its pair is in {rel} already, nothing appended")
            continue
        try:
            body = data.decode("utf-8")
        except UnicodeDecodeError as e:
            lines.append(f"{SAY}: kept · {src} is not UTF-8 ({e}); the entry-files scope refuses it")
            continue
        if not iu.derive_paragraphs(body):
            lines.append(f"{SAY}: kept · {src} holds no paragraph; the entry-files scope refuses it")
            continue
        marker = derive_marker_line(body)
        if marker:
            lines.append(f"{SAY}: refused · {src} line {marker[0]} is the region marker {marker[1]!r}, which would "
                         f"break {rel}'s regions · remedy: remove or reword that line, then capture again")
            continue
        body = body if body.endswith("\n") else body + "\n"
        blocks.append(f"{iu.LEGACY_OPEN} src={src} -->\n{body}{iu.LEGACY_CLOSE} src={src} -->\n")
        captured.append(name)
        want[src] = body
    if not captured:
        for name in rewired:   # removed only once nothing can be put back, so the wiring writes it fresh
            (root / rp.ALIAS_PATHS[name]).unlink()
        return rewired, lines
    tail = text if text.endswith("\n") else text + "\n"
    path.write_bytes((tail + "".join(blocks)).encode("utf-8"))
    got = iu.read_legacy_pairs(path.read_bytes().decode("utf-8"))[0]
    if any(src not in got or got[src][2] + "\n" != body for src, body in want.items()):
        path.write_bytes(before)
        raise Refused(1, f"{SAY}: refused · a legacy pair did not read back byte-equal, so {rel} is put back and "
                         f"no harness file is removed")
    for src in [*want, *(rp.ALIAS_PATHS[n] for n in rewired)]:
        (root / src).unlink()
    for src in want:
        lines.append(f"{SAY}: captured · {src} → {rel}{iu.LEGACY_KEY}{src} · "
                     f"{len(iu.derive_paragraphs(want[src]))} paragraph(s)")
    write_list_counts(root, {f"{rel}{iu.LEGACY_KEY}{src}": len(iu.derive_paragraphs(b)) for src, b in want.items()})
    write_charter_tail(root, path, path.read_bytes().decode("utf-8"), before)
    return captured + rewired, lines


def read_gov_units(root) -> list:
    """`[(pin, words)]` of every gov unit, the rows `instructions_edit.py list` prints, overlay rows apart."""
    import instructions_edit as ie
    units, tables, _faults = ie.read_tree_rows(root)
    return [(ie.derive_row_pin(u.tag, tables[u.path][u.index - 1]), set(WORD_RE.findall((u.text or "").lower())))
            for u in units if u.path != iu.OVERLAY]


def derive_translate_tag(text, units) -> str:
    """The tag of the unit of `units` sharing most words with `text`, the first on a tie; `<tag>` with none."""
    words = set(WORD_RE.findall(text.lower()))
    best = max(units, key=lambda u: len(words & u[1]), default=None)
    return best[0].rsplit("@", 1)[0] if best and words & best[1] else "<tag>"


def read_rulings(root, build) -> list:
    """Every `ruling` record of `build`, through the memory-tree kit's build-record reader."""
    iu.load_memory_tree_path()
    import adopt_program
    return adopt_program.read_build_records(root, build, "ruling")


def derive_pair_keys(src, body, ruled) -> dict:
    """`{key: paragraph text}` of a pair's paragraphs in document order, each key `derive_paragraph_keys`'
    under the keys `ruled` already (TOOL-dLinkedLibrary-52 S16)."""
    texts = [p for _s, _e, p in iu.derive_paragraphs(body)]
    return dict(zip(iu.derive_paragraph_keys(src, texts, ruled), texts))


def run_capture(root, build, unit) -> int:
    """No `--rule`: the capture, the wiring and the proposals."""
    captured, lines = write_legacy_pairs(root)
    for line in lines:
        print(line)
    rc = 0
    if captured:
        assigned = rp.derive_entry_aliases(pathlib.Path(root), None)
        names = [n for n in rp.ALIAS_PATHS if n in captured or n in assigned]
        rel = iu.derive_instruction_tokens(root)["charter"]
        rc, said = iu.run_render(root, "--charter", rel, "--render-scope", "entry-files", "--aliases", " ".join(names))
        print(f"{SAY}: wiring · entry-files {' '.join(names)}")
        for line in render_lines(said):
            print(line)
    rel, _path, text = read_charter(root)
    pairs = read_pairs(text)
    shown = {}
    if pairs:
        ruled = [r["fields"].get("Subject") or "" for r in read_rulings(root, build)]
        for src, (_o, _c, body) in pairs.items():
            shown.update(derive_pair_keys(src, body, ruled))
    if not pairs:
        print(f"{SAY}: legacy — none")
        return rc
    try:
        value = read_policy_value("instructions.legacy", root)[0][0]
    except PolicyRefused as e:
        raise Refused(2, f"{SAY}: refused · instructions.legacy · {e.line}") from None
    if value == "refuse":
        print(f"{SAY}: legacy — refuse: {len(shown)} paragraph(s) to rule before the first landing")
    else:
        print(f"{SAY}: legacy — {value}: {len(shown)} paragraph(s) held, each to rule once")
    units = read_gov_units(root)
    for key, para in shown.items():
        print(f"{SAY}: paragraph {key} · {' '.join(para.split())[:SHOWN]} · import | translate "
              f"{derive_translate_tag(para, units)} | retire")
    print(f"{SAY}: rule with: python {iu.derive_kit_rel('core.py')} adopt instructions --build {build} --unit {unit} "
          f"--rule <key> import|translate <tag>|retire --reason <text>")
    return rc


def write_ruling(root, build, unit, key, src, ruling, tag, reason) -> str:
    """The `ruling` record through the record door, imported from `src` where one is given; -> its path. Refused with
    the door's exit. `adopt_declarations.py` writes its rulings here too (DEPL-dShippedRelease-28)."""
    door = resolve_kit_dir("memory-tree", "gov_record.py", KIT_DIR) / "gov_record.py"
    title = f"{ruling} {key}" + (f" as {tag}" if tag else "")
    argv = [sys.executable, str(door), "new", "ruling", "--build", build, "--unit", unit, "--title", title,
            "--caused-by", unit, "--field", f"Subject={key}", "--field", f"Ruling={ruling}", "--field",
            "Ruled by=owner", "--field", f"Reason={reason}", *(["--imported-from", src] if src else [])]
    p = subprocess.run(argv, cwd=str(root), capture_output=True, text=True, encoding="utf-8", errors="replace",
                       stdin=subprocess.DEVNULL)
    said = (p.stdout + p.stderr).strip()
    m = re.search(r"^wrote (\S+)", p.stdout, re.M)
    if p.returncode or not m:
        raise Refused(p.returncode or 2, *[f"  {ln}" for ln in said.splitlines()],
                      f"{SAY}: refused · the ruling record of {key} is not written")
    return m.group(1)


def write_overlay_unit(root, build, unit, src, para, ruling, pin) -> str:
    """`import` or `translate`'s unit through `instructions_edit.py add --manifest overlay`, its `run_verb` called
    here over `root`, since its command line writes the tree its kit sits in; -> its tag."""
    import instructions_edit as ie
    stem = re.sub(r"[^a-z0-9-]+", "-", pathlib.PurePosixPath(src).name.lstrip(".").split(".")[0].lower()).strip("-")
    lead = f"repo.legacy.{stem}."
    units, _tables, _faults = ie.read_tree_rows(root)
    n = 1 + max([int(u.tag[len(lead):]) for u in units if u.tag.startswith(lead) and u.tag[len(lead):].isdigit()],
                default=0)
    tag = f"{lead}{n}"
    argv = ["add", "--manifest", "overlay", "--tag", tag, "--type", iu.ADOPTER_RULE, "--level", "0", "--text", para,
            "--build", build, "--unit", unit, "--mark", "semantic",
            *(["--edges", f"amends={pin}"] if ruling == "translate" else [])]
    out = io.StringIO()
    with contextlib.redirect_stdout(out):   # in this process, so its owner proof reads this standard error
        rc = ie.run_verb(argv, pathlib.Path(root))
    if rc:
        raise Refused(rc, *[f"  {ln}" for ln in out.getvalue().splitlines()],
                      f"{SAY}: refused · the instruction command did not add {tag}")
    return tag


def set_ruling(root, build, unit, key, ruling, tag, reason) -> int:
    """S7: one paragraph ruled: the record, the unit `import` or `translate` adds, the pair and its row."""
    root = pathlib.Path(root)
    m = KEY_RE.fullmatch(key or "")
    if not m:
        raise Refused(2, f"{SAY}: refused · --rule {key!r} is no paragraph key <src>#p<sha8>[.<n>]")
    if ruling not in RULINGS or (ruling == "translate") != bool(tag):
        raise Refused(2, f"{SAY}: refused · --rule <key> import|translate <tag>|retire, not {ruling!r}")
    if not (reason or "").strip():
        raise Refused(2, f"{SAY}: refused · --reason <text> is required: a ruling says why")
    records = read_rulings(root, build)
    import adopt_program
    first = [r["stem"] for r in records if r["fields"].get("Subject") == key]
    if first:
        raise Refused(2, f"{SAY}: refused · {key} is ruled already, by {first[0]}, and a paragraph takes one ruling")
    ruled = [r["fields"].get("Subject") or "" for r in records]   # before this ruling, so the keys stay dealt
    src = m.group("src")
    rel, path, text = read_charter(root)
    pair = read_pairs(text).get(src)
    paras = [p for k, p in derive_pair_keys(src, pair[2], ruled).items() if k == key] if pair else []
    if not paras:
        raise Refused(2, f"{SAY}: refused · {rel} holds no paragraph {key} · remedy: `adopt instructions` lists them")
    pin = None
    if ruling == "translate":
        pin = next((p for p, _w in read_gov_units(root) if p.rsplit("@", 1)[0] == tag), None)
        if pin is None:
            raise Refused(2, f"{SAY}: refused · translate {tag}: no gov unit carries that tag")
    try:
        adopt_program.check_lease(root, build)
    except ValueError as e:
        raise Refused(2, f"{SAY}: refused · {e}") from None
    record = write_ruling(root, build, unit, key, src, ruling, tag, reason.strip())
    print(f"{SAY}: wrote {record}")
    if ruling != "retire":
        try:
            print(f"{SAY}: unit {write_overlay_unit(root, build, unit, src, paras[0], ruling, pin)}")
        except Exception:   # no ruling stands without the unit it ruled
            run_git(root, "rm", "-q", "--cached", "--force", "--", record)
            (root / record).unlink(missing_ok=True)
            raise
    rel, path, text = read_charter(root)   # the instruction command re-rendered the region; the tail stands
    o, c, body = read_pairs(text)[src]
    lines, drop = body.split("\n"), set()
    spans = iu.derive_paragraphs(body)
    keys = iu.derive_paragraph_keys(src, [p for _s, _e, p in spans], ruled)
    for at, (s, e, _para) in enumerate(spans):
        if keys[at] == key:
            last = at == len(spans) - 1
            s = spans[at - 1][1] if last and at else s   # the last paragraph takes the blank lines above it
            e = e if last else spans[at + 1][0]           # any other the blank lines below it
            drop |= set(range(s, e))
    kept = [ln for i, ln in enumerate(lines) if i not in drop]
    left = len(iu.derive_paragraphs("\n".join(kept)))
    if left:   # the region contract's one writer, over this pair's own marker lines
        marks = (f"{iu.LEGACY_OPEN} src={src} -->", f"{iu.LEGACY_CLOSE} src={src} -->")
        new = rp.set_region(text, *marks, "\n".join(kept) + "\n")
    else:      # none left: the pair's lines go, markers and all
        whole = text.split("\n")
        del whole[o:c + 1]
        new = "\n".join(whole)
    write_charter_tail(root, path, new, path.read_bytes())
    write_list_counts(root, {f"{rel}{iu.LEGACY_KEY}{src}": left})
    print(f"{SAY}: ruled {key} {ruling} · {left} paragraph(s) left in {rel}{iu.LEGACY_KEY}{src}"
          + ("" if left else ", so the pair and its row are gone"))
    return 0


def read_flag(argv, flag, n=1):
    """The `n` values after `flag` in `argv`, or None where it is absent."""
    if flag not in argv:
        return None
    at = argv.index(flag)
    got = argv[at + 1:at + 1 + n]
    if len(got) < n or any(v.startswith("--") for v in got):
        raise Refused(2, f"{SAY}: refused · {flag} takes {n} value(s)")
    return got


def run_verb(argv, root) -> int:
    """`instructions --build <slug> --unit <id> [--rule ...]`."""
    build, unit = (read_flag(argv, f) for f in ("--build", "--unit"))
    if not build or not unit:
        raise Refused(2, f"{SAY}: refused · adopt instructions needs --build and --unit")
    rule = read_flag(argv, "--rule", 2)
    if rule is None:
        return run_capture(root, build[0], unit[0])
    at = argv.index("--rule") + 3   # `translate`'s tag follows the ruling
    tag = argv[at] if rule[1] == "translate" and at < len(argv) and not argv[at].startswith("--") else None
    reason = read_flag(argv, "--reason")
    return set_ruling(root, build[0], unit[0], rule[0], rule[1], tag, reason[0] if reason else "")


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    if argv == ["--selftest"]:
        return run_selftest()
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"]:
        return run_fixture(argv[2])
    if not argv or argv[0] != VERB:
        print(__doc__.split("\n\n")[1])
        return 2
    try:
        return run_verb(argv[1:], pathlib.Path(run_git(pathlib.Path.cwd(), "rev-parse", "--show-toplevel").strip()))
    except Refused as e:
        for line in e.lines:
            print(line)
        return e.code
    except (iu.LevelError, RuntimeError, ValueError, OSError) as e:   # RuntimeError: a list the factory refuses
        print(f"{SAY}: refused · {e}")
        return 2


# --------------------------------------------------------------------------------------------- the plants
FX_BUILD = "dAdoption"
FX_UNIT = "TOOL-dAdoption-1"
FX_UNIT_ARGS = ("--build", FX_BUILD, "--unit", FX_UNIT)
#: each harness file's bytes and its paragraphs (PINNED): a fenced block holding a blank line is one paragraph,
#: and the Copilot file lacks a final newline, which its pair gains
FX_HARNESS = {
    "CLAUDE.md": ("# Our rules\n\nMUST keep tabs, never spaces.\nWrap at 100.\n\n```sh\nmake\n\nmake test\n```\n", 3),
    "GEMINI.md": ("Answer in English.\n\nAsk before deleting a branch.\n", 2),
    ".github/copilot-instructions.md": ("Prefer small commits.\n\nName tests after behaviour.", 2),
}
FX_RENDERERS = ('[[target]]\npaths = ["AGENTS.md"]\nrenderer = "playbook:charter"\n\n[[target]]\n'
                'paths = ["CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"]\nrenderer = "playbook:entry-files"\n')
FX_ALIASES = "claude gemini copilot"
FX_POLICY = 'instructions.edit = "command-for-all"\n'


def write_fixture_tree(top, harness=FX_HARNESS, policy=FX_POLICY) -> pathlib.Path:
    """A scratch adopter under `top`: the instruction command's tree (`instructions_edit.build_tree`), a charter
    rendered from the slot template, the legacy list registered and empty, the adoption build the record door
    mints under, `harness`'s files, all committed as the install, and a remote whose `main` is that commit."""
    import gov_tag
    import instructions_edit as ie
    import positional
    iu.load_memory_tree_path()
    import record_kinds
    case = iu.Case(pathlib.Path(top), [])
    root = ie.build_tree(case, ie.GUARD_POINT)
    files = {iu.derive_kit_rel(iu.RENDERERS_TABLE): FX_RENDERERS, ".governance/deploy.toml": iu.SLOT_DEPLOY,
             iu.derive_template_rel(): iu.SLOT_TEMPLATE.format("reader.every"), ".governance/policy.toml": policy,
             ".memory-tree.conf": 'MEMORY_ROOT=memory\nCHARTER="AGENTS.md"\nFAMILIES="tooling:TOOL"\n',
             ".unattended.conf": 'RUN_CLAIMS="on"\n',
             iu.derive_tool_rel("govkit", "registry.toml"): positional.derive_fixture_ledger(["instructions-legacy"]),
             iu.GATE_LEGACY_REL: positional.derive_fixture_list("instructions-legacy", []),
             f"{record_kinds.derive_kit_rel()}/{record_kinds.REGISTRY}":
                 (pathlib.Path(record_kinds.__file__).parent / record_kinds.REGISTRY).read_text(encoding="utf-8"),
             f"memory/builds/{FX_BUILD}/README.md": f"---\nslug: {FX_BUILD}\n---\n\n# {FX_BUILD}\n",
             f"memory/builds/{FX_BUILD}/RUN.md": f"# {FX_BUILD} — run state\n",
             f"memory/builds/{FX_BUILD}/spec/2026-12-01-spec-{FX_UNIT}.md":
                 f"# {FX_UNIT} — the adoption\n\n**Status:** INPROGRESS · rev-1 · 2026-12-01 · node d · Tier-2 · base 0123abcd\n"}
    gov_tag.write_commit(root, files, "the adopter's tree")
    rc, said = iu.run_render(root)
    if rc:
        raise Refused(1, f"{SAY}: the fixture's charter did not render: {said}")
    gov_tag.write_commit(root, {rel: text for rel, (text, _n) in harness.items()}, "the install")
    remote = (pathlib.Path(top) / "r.git").as_posix()
    run_git(top, "init", "-q", "--bare", "--template=", remote)
    run_git(root, "remote", "add", "fx-remote", remote)
    write_remote_main(root)
    run_git(root, "symbolic-ref", "refs/remotes/fx-remote/HEAD", "refs/remotes/fx-remote/main")
    return root


def write_remote_main(root) -> None:
    """HEAD pushed as the remote's `main`: the compare base a shrink-only list is graded against, and the remote
    the record door reads the build lease from."""
    run_git(root, "push", "-q", "fx-remote", "HEAD:refs/heads/main")


def run_tool(root, script, *args) -> tuple[int, str]:
    """`(exit, output)` of `python <script> <args>` at `root`, no `GIT_` variable reaching it."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env["PYTHONIOENCODING"] = "utf-8"
    p = subprocess.run([sys.executable, str(script), *args], cwd=str(root), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=600)
    return p.returncode, (p.stdout + p.stderr).strip()


def run_capture_tool(root) -> tuple[int, str]:
    return run_tool(root, KIT_DIR / "core.py", "adopt", VERB, *FX_UNIT_ARGS)


def run_rule_tool(root, key, *ruling) -> tuple[int, str]:
    """A ruling through `core.run_adopt` in this process, standard error a terminal: the owner proof staged."""
    import core
    import instructions_edit as ie
    cwd = os.getcwd()
    try:
        os.chdir(root)
        with contextlib.redirect_stderr(ie.Terminal()):
            lines, rc = core.run_adopt([VERB, *FX_UNIT_ARGS, "--rule", key, *ruling, "--reason", "r"])
    finally:
        os.chdir(cwd)
    return rc, "\n".join(lines)


def read_fixture_pairs(root) -> dict:
    return iu.read_legacy_pairs((pathlib.Path(root) / "AGENTS.md").read_bytes().decode("utf-8"))[0]


def read_fixture_keys(root, src) -> list:
    ruled = [r["fields"].get("Subject") or "" for r in read_rulings(root, FX_BUILD)]
    return list(derive_pair_keys(src, read_fixture_pairs(root)[src][2], ruled))


def run_wiring_check(root) -> tuple[int, str]:
    """`adopt-playbook.sh --target <root> --check`, the charter scope's check every install's wiring leg runs."""
    script = KIT_DIR / "adopt-playbook.sh"
    bash = rp.resolve_bash(script)
    if bash is None:
        return 2, "no bash ran adopt-playbook.sh"
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    p = subprocess.run([bash, script.as_posix(), "--target", pathlib.Path(root).as_posix(), "--check"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                       env=env, timeout=600)
    return p.returncode, (p.stdout + p.stderr).strip()


def arm_three_harness(root, check):
    """AC1: one pair per file after the region, byte-equal, the scope's check green, one row per pair."""
    rc, said = run_capture_tool(root)
    text = (root / "AGENTS.md").read_bytes().decode("utf-8")
    pairs = read_fixture_pairs(root)
    check("the capture exits 0", rc == 0, said)
    check("one pair per file, in ALIAS_PATHS order, after the region", list(pairs) == list(FX_HARNESS)
          and text.index(rp.REGION_CLOSE) < text.index(iu.LEGACY_OPEN), str(list(pairs)))
    for src, (data, _n) in FX_HARNESS.items():
        body = pairs.get(src, (0, 0, ""))[2] + "\n"
        check(f"{src}'s body is its bytes", body == (data if data.endswith("\n") else data + "\n"), repr(body))
    rc, said = iu.run_render(root, "--check-render", "--scope", "entry-files")
    check("the entry-files scope's check is green", rc == 0, said)
    counts = iu.read_legacy_counts(root)
    check("one row per pair, its count the pair's paragraphs",
          counts == {f"AGENTS.md#legacy:{src}": n for src, (_d, n) in FX_HARNESS.items()}, str(counts))
    run_git(root, "add", "-A")
    iu.run_commit(root, "the capture")
    rc, said = run_wiring_check(root)
    check("the charter scope's check is green over the captured tree", rc == 0, said)


def arm_today(root, check):
    """AC2: the scope refuses each file before the capture, bytes kept; after it, the same command is green."""
    argv = ("--render-scope", "entry-files", "--aliases", FX_ALIASES)
    rc, said = iu.run_render(root, *argv)
    check("the scope refuses each of the three", rc == 1 and all(f"{src} exists and is not AGENTS.md wiring" in said
                                                                 for src in FX_HARNESS), said)
    check("the refusal names adopt instructions", "core.py adopt instructions" in said, said)
    check("each file's bytes kept", all((root / src).read_bytes() == d.encode("utf-8")
                                        for src, (d, _n) in FX_HARNESS.items()))
    rc, said = run_capture_tool(root)
    rc, said = iu.run_render(root, *argv)
    check("after the capture the same command, no --force, is green", rc == 0, said)


def arm_pair_join(root, check):
    """AC3: a row with no pair, then a count one above its pair's paragraphs, each red naming the key."""
    run_capture_tool(root)
    run_git(root, "add", "-A")
    iu.run_commit(root, "the capture")
    rc, said = run_wiring_check(root)
    check("green with no plant", rc == 0, said)
    held = iu.derive_legacy_path(root).read_bytes()
    write_list_counts(root, {"AGENTS.md#legacy:.cursorrules": 1})
    rc, said = run_wiring_check(root)
    check("a row with no pair is red naming it", rc == 1 and "AGENTS.md#legacy:.cursorrules is a row with no pair"
          in said, said)
    iu.derive_legacy_path(root).write_bytes(held)
    write_list_counts(root, {"AGENTS.md#legacy:CLAUDE.md": FX_HARNESS["CLAUDE.md"][1] + 1})
    rc, said = run_wiring_check(root)
    check("a count one above the pair's paragraphs is red naming it", rc == 1 and
          "AGENTS.md#legacy:CLAUDE.md holds 3 paragraph(s) and its row counts 4" in said, said)
    iu.derive_legacy_path(root).write_bytes(held)
    rc, said = run_wiring_check(root)
    check("green again without the plant", rc == 0, said)


def arm_gained_row(root, check):
    """AC3: a row added after the install commit reds the `ratchet (never gains)` leg naming it `gained`."""
    run_capture_tool(root)
    run_git(root, "add", "-A")
    iu.run_commit(root, "the capture")
    write_remote_main(root)
    ratchet = resolve_kit_dir("memory-tree", "ratchet.py", KIT_DIR) / "ratchet.py"
    rc, said = run_tool(root, ratchet, "never-gains")
    check("never gains is green at the install", rc == 0, said)
    write_list_counts(root, {"AGENTS.md#legacy:.cursorrules": 1})
    rc, said = run_tool(root, ratchet, "never-gains")
    check("a row added after the install is red, gained", rc == 1 and
          "instructions-legacy · gained · AGENTS.md#legacy:.cursorrules" in said, said)


def arm_strict(root, check):
    """AC4: under refuse the charter scope's check reds the pair until every paragraph is ruled."""
    rc, said = run_capture_tool(root)
    n = FX_HARNESS["CLAUDE.md"][1]
    check("the capture says what refuse owes", f"legacy — refuse: {n} paragraph(s) to rule before the first landing"
          in said, said)
    run_git(root, "add", "-A")
    iu.run_commit(root, "the capture")
    rc, said = run_wiring_check(root)
    check("the check is red naming AGENTS.md#legacy:CLAUDE.md", rc == 1 and "AGENTS.md#legacy:CLAUDE.md" in said, said)
    for key in read_fixture_keys(root, "CLAUDE.md"):
        rc, said = run_tool(root, KIT_DIR / "adopt_instructions.py", VERB, *FX_UNIT_ARGS, "--rule", key, "retire",
                            "--reason", "r")
        check(f"{key} retired", rc == 0, said)
    check("the pair and the row are gone", "CLAUDE.md" not in read_fixture_pairs(root)
          and not iu.read_legacy_counts(root), str(iu.read_legacy_counts(root)))
    run_git(root, "add", "-A")
    iu.run_commit(root, "the rulings")
    rc, said = run_wiring_check(root)
    check("green once every paragraph is ruled", rc == 0, said)


def arm_rule(root, check):
    """AC5: `core.py adopt instructions --rule <key> import`: the record, the unit, the pair and the row; a
    second ruling of the key refused naming the first; no owner proof, refused."""
    run_capture_tool(root)
    run_git(root, "add", "-A")
    iu.run_commit(root, "the capture")
    key = read_fixture_keys(root, "CLAUDE.md")[1]
    import core
    cwd = os.getcwd()
    try:
        os.chdir(root)
        with contextlib.redirect_stderr(io.StringIO()):   # no terminal, whatever stream this run was given
            lines, rc = core.run_adopt([VERB, *FX_UNIT_ARGS, "--rule", key, "import", "--reason", "r"])
    finally:
        os.chdir(cwd)
    check("no owner proof, refused", rc == 2 and "owner proof" in "\n".join(lines), "\n".join(lines))
    rc, said = run_rule_tool(root, key, "import")
    check("the ruling exits 0", rc == 0, said)
    iu.load_memory_tree_path()
    import adopt_program
    recs = adopt_program.read_build_records(root, FX_BUILD, "ruling")
    text = (root / recs[0]["path"]).read_text(encoding="utf-8") if recs else ""
    check("one ruling record, imported:CLAUDE.md, ruling import", len(recs) == 1 and
          "- **Origin:** imported:CLAUDE.md\n" in text and recs[0]["fields"].get("Ruling") == "import", text)
    overlay = (root / iu.OVERLAY).read_text(encoding="utf-8") if (root / iu.OVERLAY).is_file() else ""
    check("the overlay gains repo.legacy.claude.1 holding the paragraph", 'tag = "repo.legacy.claude.1"' in overlay
          and "MUST keep tabs, never spaces.\\nWrap at 100." in overlay, overlay)
    check("the pair loses the paragraph", key not in read_fixture_keys(root, "CLAUDE.md")
          and len(read_fixture_keys(root, "CLAUDE.md")) == FX_HARNESS["CLAUDE.md"][1] - 1)
    check("the row's count falls by one", iu.read_legacy_counts(root).get("AGENTS.md#legacy:CLAUDE.md")
          == FX_HARNESS["CLAUDE.md"][1] - 1, str(iu.read_legacy_counts(root)))
    rc, said = run_rule_tool(root, key, "retire")
    check("a second ruling of the key is refused naming the first", rc == 2 and recs and recs[0]["stem"] in said, said)


def arm_rerun(root, check):
    """AC6: a second capture appends nothing, and a harness file holding the charter's bytes is never captured."""
    run_capture_tool(root)
    before = (root / "AGENTS.md").read_bytes()
    (root / ".cursorrules").write_bytes(before)
    rc, said = run_capture_tool(root)
    check("a re-run appends nothing", rc == 0 and (root / "AGENTS.md").read_bytes() == before
          and "captured" not in said, said)
    check("a copy of the charter is never captured", (root / ".cursorrules").read_bytes() == before
          and ".cursorrules" not in read_fixture_pairs(root), said)


def write_fixture_commit(root, files, message) -> None:
    """`files` written at `root` and committed, so the capture reads them tracked."""
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(text.encode("utf-8"))
    run_git(root, "add", "-A")
    iu.run_commit(root, message)


def arm_stale_copy(root, check):
    """AC7 (TOOL-dLinkedLibrary-52 S13): an alias holding an old copy of the charter, its region markers and all,
    is re-wired with no pair, and the entry-files scope's check stays green."""
    copilot = ".github/copilot-instructions.md"
    write_fixture_commit(root, {copilot: (root / "AGENTS.md").read_bytes().decode("utf-8") + "An old line.\n"},
                         "an old charter copy")
    rc, said = run_capture_tool(root)
    check("the capture exits 0, re-wiring the copy", rc == 0 and f"re-wired · {copilot}" in said, said)
    check("no pair holds it, CLAUDE.md's does", copilot not in read_fixture_pairs(root)
          and "CLAUDE.md" in read_fixture_pairs(root), str(list(read_fixture_pairs(root))))
    check("it is the charter's copy now", (root / copilot).read_bytes() == (root / "AGENTS.md").read_bytes())
    rc, said = iu.run_render(root, "--check-render", "--scope", "entry-files")
    check("--check-render stays green", rc == 0, said)


def arm_ignored_file(root, check):
    """AC7 (S15): an ignored `.cursorrules` is refused by name, its bytes kept, and holds no pair."""
    write_fixture_commit(root, {".gitignore": ".cursorrules\n"}, "ignore the cursor rules")
    (root / ".cursorrules").write_bytes(b"Use tabs.\n")
    rc, said = run_capture_tool(root)
    check("refused by name", "refused · .cursorrules is untracked or ignored" in said, said)
    check("kept, with no pair", (root / ".cursorrules").read_bytes() == b"Use tabs.\n"
          and ".cursorrules" not in read_fixture_pairs(root), str(list(read_fixture_pairs(root))))


def arm_marker_body(root, check):
    """AC7 (S14): a body holding a charter region marker line is refused naming its line, and never written."""
    before = (root / "AGENTS.md").read_bytes()
    rc, said = run_capture_tool(root)
    check("refused naming the line", "refused · CLAUDE.md line 3 is the region marker '<!-- /gov:playbook -->'"
          in said, said)
    check("no body written", (root / "AGENTS.md").read_bytes() == before and (root / "CLAUDE.md").is_file(), said)


def arm_repeat_under_refuse(root, check):
    """AC8 (S16): two identical `---` paragraphs under `refuse` take the keys `<src>#p<hash>` and its `.2`, and
    ruling both, in either order, drains the pair to zero."""
    rc, said = run_capture_tool(root)
    run_git(root, "add", "-A")
    iu.run_commit(root, "the capture")
    at = run_git(root, "rev-parse", "HEAD").strip()
    import hashlib
    bare = f"CLAUDE.md#p{hashlib.sha256(b'---').hexdigest()[:8]}"
    check("the repeat's key carries .2 while the first stands unruled",
          read_fixture_keys(root, "CLAUDE.md") == [bare, bare + ".2"], said)
    for order in ((bare + ".2", bare), (bare, bare + ".2")):
        run_git(root, "reset", "-q", "--hard", at)
        run_git(root, "clean", "-fdq")
        for n, key in enumerate(order):
            rc, said = run_tool(root, KIT_DIR / "adopt_instructions.py", VERB, *FX_UNIT_ARGS, "--rule", key, "retire",
                                "--reason", "r")
            check(f"{key} ruled, {' then '.join(order)}", rc == 0, said)
            if not n:
                check(f"the other keeps {order[1]}", read_fixture_keys(root, "CLAUDE.md") == [order[1]],
                      str(read_fixture_keys(root, "CLAUDE.md")))
        check(f"drained to zero, {' then '.join(order)}", "CLAUDE.md" not in read_fixture_pairs(root)
              and not iu.read_legacy_counts(root), str(iu.read_legacy_counts(root)))


PLANTS = {"three-harness": arm_three_harness, "today": arm_today, "pair-join": arm_pair_join,
          "gained-row": arm_gained_row, "strict": arm_strict, "rule": arm_rule, "rerun": arm_rerun,
          "stale-copy": arm_stale_copy, "ignored-file": arm_ignored_file, "marker-body": arm_marker_body,
          "repeat-under-refuse": arm_repeat_under_refuse}
#: the plants whose adopter holds `CLAUDE.md` alone, under its policy
FX_REFUSE = FX_POLICY + 'instructions.legacy = "refuse"\n'
FX_ONE = {"strict": FX_REFUSE, "rule": FX_POLICY, "stale-copy": FX_POLICY, "ignored-file": FX_POLICY,
          "marker-body": FX_POLICY, "repeat-under-refuse": FX_REFUSE}
#: the plants whose `CLAUDE.md` is their own (TOOL-dLinkedLibrary-52 S14, S16)
FX_CLAUDE = {"marker-body": ("Rule one.\n\n<!-- /gov:playbook -->\n", 2), "repeat-under-refuse": ("---\n\n---\n", 2)}


def run_fixture(plant) -> int:
    """One plant over a scratch adopter under the temp folder: each expectation, then `held` or `MISSED`; exit 0
    held, 1 missed, 2 not built."""
    if plant not in PLANTS:
        print(f"{SAY}: no plant {plant!r}; the plants are {', '.join(PLANTS)}")
        return 2
    from check_layers import build_scratch_dir
    bad = []

    def check(case, held, said=""):
        print(f"{SAY}: fixture · {plant} · {case} · {'held' if held else 'MISSED'}")
        if not held:
            bad.append(f"{case}: {said[-600:]}")

    with build_scratch_dir(prefix="ai-") as top:
        try:
            harness = ({"CLAUDE.md": FX_CLAUDE.get(plant, FX_HARNESS["CLAUDE.md"])} if plant in FX_ONE
                       else FX_HARNESS)
            root = write_fixture_tree(top, harness, FX_ONE.get(plant, FX_POLICY))
            PLANTS[plant](root, check)
        except (Refused, subprocess.CalledProcessError, iu.LevelError, OSError, ValueError, KeyError) as e:
            print(f"{SAY}: fixture · {plant} · not built: {e}")
            return 2
    for why in bad:
        print(f"{SAY}: fixture · {plant} · MISSED {why}")
    print(f"{SAY}: fixture · {plant} · {'MISSED' if bad else 'held'}")
    return 1 if bad else 0


def run_selftest() -> int:
    """Every plant, each held; exit 0 every plant held, else 1."""
    failed = [f"{p} (exit {rc})" for p in PLANTS if (rc := run_fixture(p))]
    print(f"{SAY}: selftest · {len(PLANTS)} plant(s) · {'FAIL ' + ', '.join(failed) if failed else 'PASS'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

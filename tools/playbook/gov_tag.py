"""gov_tag — the one tag resolver, standing in for `gov tag` (PLAY-dOrderedCharter-19 S6, §8 F1).

    python gov_tag.py show|where|refs|check <address> [--json]
    python gov_tag.py bundle <address> [--inline --bytes <n>] [--under <dir>] [--json]
    python gov_tag.py anchors <path>
    python gov_tag.py namespaces --json
    python gov_tag.py check [--base <rev>] [--only type-registered|target-resolves]
    python gov_tag.py --rebuild | --gc | --list-positional
    python gov_tag.py --fixture --plant <case> [--set <key>=<value>]

`show` returns the tag's row, or its subtree as `tags.slice` says, or for a tag only a `retired` row holds that
row, its redirect; `where` prints `path:line`; `refs`
prints every citation of it, a build record's too; `check` runs the `retired`, `resolves` and `owned`
arms over the citations outside `<MEMORY_ROOT>/builds/`, and the shape check, the joins and the
name-check slot (PLAY-dOrderedCharter-10), and the `purpose` arm, the namespace rows' `owner` and
`purpose-source` and the chain registry joined to the design view (PLAY-dOrderedCharter-22), and the `positional` arm, the
tree's positional references against `positional-refs.txt` with every pinned line and symbol citation resolved
(PLAY-dOrderedCharter-26, `positional.py`), the list under `<MEMORY_ROOT>/project/` (PLAY-dOrderedCharter-72).
`bundle` prints the node and every inbound edge as ranges to pull, and `check --only` runs one edge arm alone (PLAY-dOrderedCharter-25, `tag_bundle.py`). `anchors`
prints each untagged `##` heading of one file outside fences and generated regions with its derived anchor,
`tags: anchor <line> <anchor>`, opening no index (TOOL-dTotalRecall-20). `namespaces --json` prints the kit's
own `namespaces.toml` as one JSON list, every row whole and unfiltered, opening no index either
(TOOL-dFurnishedOrders-29 S32). An address is a tag, `doc.<name>#<seg>`, or a
positional label `aliases.toml` maps. `--gc` collects the index rows of every extractor version no live
worktree derives (PLAY-dOrderedCharter-51 S5), as a build that adds a version does; it skips, naming it, a worktree that predates the registry,
holding none on disk or in its HEAD tree, and refuses when any other worktree's registry or conf cannot be
read (TOOL-aPrunedIndex-4). Every line opens `tags:`; `--json` is the only JSON.
Exit 0 green, 1 red, 2 a refusal (an unreadable registry, a refused policy read, a locked index).

The policy keys are read through `policy_value.read_policy_value`, the committed policy at its landed
revision. `--set` is honoured under `--fixture` only, so the leg cannot be relaxed past the policy file.
"""
from __future__ import annotations

import argparse
import functools
import io
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import types
import unittest.mock

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
sys.path.insert(0, str(KIT_DIR))

import instruction_units  # noqa: E402  PLAY-dOrderedCharter-72: the fixture's kit at this install's layout
import tag_index as ti  # noqa: E402
from policy_value import PolicyRefused, read_policy_value  # noqa: E402
import contextlib


# >>> remove_tree_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A TREE REMOVAL THAT NEVER SWALLOWS A READ-ONLY FILE (TOOL-dQuietDisk-9 S1). git writes its objects
# read-only, and on Windows an unlink of one raises, so `rmtree(..., ignore_errors=True)` left every
# fixture repository's objects in the temp folder. The hook clears the bit on the failing path and
# retries it once; a removal that still fails raises nothing and answers False, as `ignore_errors` did.
def remove_tree(path) -> bool:
    """`path` removed, read-only files included; True when it is gone. Never raises."""
    def set_writable(func, failed, _exc):
        try:
            os.chmod(failed, 0o700)
            func(failed)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=set_writable)
    except OSError:
        pass
    return not os.path.lexists(path)


@contextlib.contextmanager
def build_scratch_dir(prefix=None):
    """A fresh `tempfile.mkdtemp` directory for the `with` block, removed by `remove_tree` on exit."""
    made = tempfile.mkdtemp(prefix=prefix)
    try:
        yield made
    finally:
        remove_tree(made)
# <<< remove_tree_py


POSITIONAL_RE = re.compile(r"\b(BUILD-METHOD)(?:\.md)?`? (M\d+)\b|\b(HYGIENE)(?:\.md)?`? (check \d+)\b")


def resolve_repo_root() -> pathlib.Path:
    """The repository this kit sits in: the top of the worktree holding this file."""
    return pathlib.Path(ti.read_git(KIT_DIR, "rev-parse", "--show-toplevel").strip())


def derive_kit_rel(root: pathlib.Path) -> str:
    return ti.derive_rel_path(KIT_DIR, root)


def read_key(key, root, sets, reader):
    """`--set`'s value under the fixture, else the policy's: the caller passes its own literal read."""
    return sets[key] if key in sets else reader()


def derive_build_counts(state) -> str:
    """A build's summary: blobs parsed, extractor runs, and (blob, extractor) pairs skipped as fresh."""
    n = state["parsed"]
    return (f"{n} blob{'s' if n != 1 else ''} parsed, {sum(state['runs'].values())} extractor runs, "
            f"{sum(state['skipped'].values())} skipped as fresh")


def read_refs(con, tag) -> list[dict]:
    """Every citation of `tag`, `{path, line}` each: `refs`' rows, and a bundle's `cites` rows."""
    return [{"path": p, "line": n} for _t, p, n, *_ in ti.read_rows(con, ("span",), tag=tag)]


def read_retired_rows(con, tag) -> list[dict]:
    """`tag`'s `retired` rows, `show`'s fallback where no definition holds it. A retired row is a name and no
    prefix, so `tags.slice` does not reach it, and no other read serves it: nothing resolves it as live."""
    out = []
    for t, path, line, kind, blob, ex in ti.read_rows(con, ("retired",), tag=tag):
        end, text = ti.read_text_of(con, blob, ex, kind, line)
        out.append({"tag": t, "path": path, "line": line, "end_line": end, "kind": kind, "text": text})
    return out


def run_bundle_verb(con, root, kit_rel, address, aliases, *, sets, opts, as_json) -> int:
    """`bundle` (PLAY-dOrderedCharter-25 S1-S4): the node `show` resolves, then tag_bundle's manifest."""
    import tag_bundle
    mode = read_key("tags.bundle", root, sets, lambda: read_policy_value("tags.bundle", root)[0][0])
    budget = read_key("tags.bundle-rows", root, sets, lambda: read_policy_value("tags.bundle-rows", root)[0][0])
    try:
        budget = int(budget)
    except ValueError:
        print(f"tags: refused · tags.bundle-rows is '{budget}', which is no row count", file=sys.stderr)
        return 2
    nodes = ti.resolve_address(con, address, "leaf", aliases)
    if not nodes:
        print(f"tags: {address} resolves to no row", file=sys.stderr)
        return 1
    return tag_bundle.run_bundle(root, con, root / kit_rel / "namespaces.toml", nodes[0],
                                 read_refs(con, nodes[0]["tag"]), tool_root=pathlib.PurePosixPath(kit_rel).parent.as_posix(),
                                 mode=mode, budget=budget, inline=opts.get("inline", False), nbytes=opts.get("nbytes"),
                                 under=opts.get("under"), as_json=as_json)


def run_record_show(root, address, as_json) -> int:
    """`show <id>#<tag>` (TOOL-dTotalRecall-9 S5): the section memory-tree's `record_find.read_section`
    slices, the reader `record show` runs, printed as `show` prints a row."""
    ti.load_memory_tree()  # puts memory-tree, the finder's kit, on the path
    import record_find
    try:
        sec = record_find.read_section(root, address)
    except record_find.FindError as exc:
        print(f"tags: {address} resolves to no row ({exc})")
        return 1
    if as_json:
        print(json.dumps([{k: sec[k] for k in ("key", "tag", "path", "line", "end_line", "text")}], indent=2,
                         sort_keys=True))
        return 0
    print(f"tags: {address} · {sec['path']}:{sec['line']}-{sec['end_line']} · section")
    for ln in sec["text"].splitlines():
        print(f"tags:   {ln}")
    return 0


def run_kit_verb(root, verb, address, *, sets, as_json=False, base=None, kit_rel=None, opts=None) -> int:
    kit_rel = kit_rel or derive_kit_rel(root)
    opts = opts or {}
    ctx = ti.derive_context(root, root / kit_rel / "namespaces.toml")
    aliases = ti.read_aliases(root / kit_rel / "aliases.toml")
    con = ti.load_index(root)
    try:
        state = ti.load_view(con, root, ctx)
        if verb == "rebuild":
            print(f"tags: index {state['tree'][:12]} built, {derive_build_counts(state)}")
            return state["parsed"]
        if verb in ("show", "where", "refs", "bundle") and not address:
            print(f"tags: {verb} needs an address", file=sys.stderr)
            return 2
        head, hashed, _seg = address.partition("#") if verb == "show" else ("", "", "")
        if hashed and ti.parse_tag(head, {r["ns"] for r in ctx["namespaces"]})[1] is not None:
            return run_record_show(root, address, as_json)
        if verb == "show":
            slice_ = read_key("tags.slice", root, sets, lambda: read_policy_value("tags.slice", root)[0][0])
            rows = (ti.resolve_address(con, address, slice_, aliases)
                    or read_retired_rows(con, aliases.get(address, address)))
            if as_json:
                print(json.dumps(rows, indent=2, sort_keys=True))
            for r in rows if not as_json else ():
                print(f"tags: {r['tag']} · {r['path']}:{r['line']}-{r['end_line']} · {r['kind']}")
                for ln in r["text"].splitlines():
                    print(f"tags:   {ln}")
            if not rows:
                print(f"tags: {address} resolves to no row ({slice_})")
            return 0 if rows else 1
        if verb == "where":
            rows = ti.resolve_address(con, address, "leaf", aliases)
            if as_json:
                print(json.dumps([{"path": r["path"], "line": r["line"]} for r in rows]))
            for r in rows if not as_json else ():
                print(f"tags: {r['path']}:{r['line']}")
            if not rows:
                print(f"tags: {address} resolves to no row", file=sys.stderr)
            return 0 if rows else 1
        if verb == "refs":
            tag = aliases.get(address, address)
            rows = read_refs(con, tag)
            if as_json:
                print(json.dumps(rows))
            for r in rows if not as_json else ():
                print(f"tags: {r['path']}:{r['line']}")
            print(f"tags: {len(rows)} citation(s) of {tag}", file=sys.stderr)
            return 0
        if verb == "bundle":
            return run_bundle_verb(con, root, kit_rel, address, aliases, sets=sets, opts=opts, as_json=as_json)
        if opts.get("only"):  # one edge arm alone, so `check`'s own verdict prints no edge red twice
            import tag_bundle
            return tag_bundle.run_edge_arm(root, con, root / kit_rel / "namespaces.toml", opts["only"], base)
        return run_check(con, root, ctx, kit_rel, sets=sets, base=base, as_json=as_json, state=state)
    finally:
        con.close()


def run_gc(root, kit_rel) -> int:
    """`--gc`: the rows of every extractor version no live worktree derives leave the index, one line
    saying how many, after one line naming each worktree skipped as predating the registry; a worktree whose
    registry cannot be read refuses it, a TagError (exit 2), and so do a set no worktree yields a version to and
    a kit outside `root`, each in `read_live_versions`."""
    con = ti.load_index(root)
    try:
        rows, versions, skipped = ti.remove_dead_versions(con, root, kit_rel)
    finally:
        con.close()
    for top in skipped:
        print(f"tag-index — skipped: worktree {top} predates {pathlib.PurePosixPath(kit_rel, 'namespaces.toml')}")
    print(f"tag-index — collected: {rows} rows of {versions} versions")
    return 0


NAME_CHECK = "slot point.instruction.name-check"


def run_name_check(root, tags) -> tuple[list, str]:
    """S6, the name-check point: where the lexicon kit resolves, every shape-graded tag goes to its
    `lexicon.py --tags` in one call, which reads the namespace words from the registry itself (§8 F2).
    -> (reds, the slot line). No kit is the declared fallback; an answer it cannot give is red."""
    from policy_value import resolve_kit_dir
    try:
        lex = resolve_kit_dir("lexicon", "lexicon.py", KIT_DIR) / "lexicon.py"
    except LookupError:
        return [], f"{NAME_CHECK} · not-installed: the shape check stands alone"
    p = subprocess.run([sys.executable, str(lex), "--tags"], input="".join(f"{t}\n" for t in sorted(set(tags))),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(root))
    if p.returncode == 0:
        return [], f"{NAME_CHECK} · searched-empty"
    lines = [ln for ln in (p.stdout + p.stderr).splitlines() if ln.strip()]
    if p.returncode == 1:
        return [f"tags: name-check · {ln}" for ln in lines if ln.startswith("lexicon: tag ")], f"{NAME_CHECK} · filled"
    return [f"tags: name-check · the lexicon could not answer (exit {p.returncode}): {ln}" for ln in lines[-3:]], \
        f"{NAME_CHECK} · filled"


def run_purpose_check(con, root, ctx, chain, chain_rel) -> tuple[list, list, dict]:
    """The `purpose` arm (PLAY-dOrderedCharter-22 S5): the namespace rows' `owner` and `purpose-source`
    against the chain registry `chain`, read from `chain_rel`, then the registry joined to the design view,
    or one line saying there is no chain to read where the DESIGN_* keys are blank. An owner the registry
    does not hold prints one unarmed line (PLAY-dOrderedCharter-78 S3). -> (reds, lines, the summary's
    counts)."""
    reds, ns = ti.check_namespace_purpose(con, ctx, chain)
    from design_lib import read_design_conf  # memory-tree is on sys.path once derive_context has run
    c_reds, cs = ti.check_chain_registry(root, read_design_conf(root), chain, chain_rel)
    graded = ns["graded"]
    lines = [f"tags: purpose · owner '{o}' · unarmed: no build of {chain_rel}, {len(rows)} namespace row(s) "
             "not graded for it" for o, rows in sorted(ns["unarmed"].items())]
    lines += [f"tags: purpose · pending {n} · {src}" for n, src in ns["pending"]]
    lines.append(f"tags: purpose · {len(graded)} graded over {sum(graded.values())} members, "
                 f"{len(ns['path_only'])} path-only, pending {len(ns['pending'])}")
    if cs is None:
        lines.append("tags: purpose · no chain to read: the DESIGN_* keys are blank, so the chain registry is not "
                     "joined")
    else:
        lines.append(f"tags: purpose · {cs['rows']} registry rows joined to {cs['builds']} view builds, "
                     f"{len(cs['awaiting'])} rows awaiting PM-5's review")
    counts = {"graded": graded, "path_only": ns["path_only"], "pending": [list(p) for p in ns["pending"]],
              "unarmed": ns["unarmed"], "chain": cs}
    return reds + c_reds, lines, counts


def check_role_bindings(con, ctx) -> tuple[list, list]:
    """The role binding join (TOOL-dBoundRoles-14 S5): layer-roles widens the `rules:` binding both ways,
    so a unit's `role.` scope and each role's `rules` agree. The index holds no grouping of a unit's
    selectors, so each unit manifest the view's `tag` and `selector` rows name, by an extractor of
    UNIT_EXTRACTORS, is re-parsed through `parse_unit_rows` from `read_served_text`, one `Unit` one group.
    Red: a unit naming `role.<slot>` and `practice.<tag>` whose role's `rules` does not cite `<tag>`; and a
    role citing `<tag>` that no unit among those naming `practice.<tag>` and any `role.` selector selects.
    A unit naming a practice and no role binds every reader, so it is never a disagreement. While no unit
    read names a `role.` selector, one `unarmed` line and nothing graded. -> (reds, lines)."""
    paths = sorted({path for _t, path, _n, _k, _b, ex in ti.read_rows(con, ("tag", "selector"))
                    if ex in ti.UNIT_EXTRACTORS})
    bound = []  # (unit's name, its path:line, its role slots, its practice tags)
    for path in paths:
        for u in instruction_units.parse_unit_rows(ti.read_served_text(ctx, path), path)[0]:
            slots = {s[len("role."):] for s in u.scope if s.startswith("role.")}
            tags = {s[len("practice."):] for s in u.scope if s.startswith("practice.")}
            bound.append((u.tag or f"unit row {u.index}", f"{u.path}:{u.line}", slots, tags))
    if not any(slots for _u, _at, slots, _p in bound):
        return [], ["tags: join role bindings · unarmed: no unit read names a role. selector, so no binding "
                    "is graded"]
    extractor = next((r["extractor"] for r in ctx["namespaces"] if r["ns"] == "role"), None)
    roles = {}  # slot -> (path, line, its rules tags, ? stripped)
    for tag, path, line, kind, blob, ex in ti.read_rows(con, ("tag",), like="role.%"):
        if ex == extractor and tag not in roles:
            rules = ti.read_text_of(con, blob, ex, kind, line)[1]
            roles[tag[len("role."):]] = (path, line, {e.strip().rstrip("?") for e in rules.split(",") if e.strip()})
    reds, unit_pairs, role_pairs = [], 0, 0
    for name, at, slots, tags in bound:
        for slot in sorted(slots):
            for tag in sorted(tags):
                unit_pairs += 1
                if tag not in roles.get(slot, (None, None, set()))[2]:
                    reds.append(f"tags: {at} · role binding · unit {name} binds {tag} to role.{slot}, whose rules "
                                "does not cite it")
    for slot, (path, line, cites) in sorted(roles.items()):
        for tag in sorted(cites):
            role_pairs += 1
            held = [slots for _u, _at, slots, tags in bound if tag in tags and slots]
            if held and not any(slot in slots for slots in held):
                reds.append(f"tags: {path}:{line} · role binding · role.{slot} cites {tag}, and no role-bound unit "
                            f"of it selects role.{slot}")
    return reds, [f"tags: join role bindings · {unit_pairs} unit pairs and {role_pairs} role pairs graded over "
                  f"{len(bound)} units and {len(roles)} roles, {len(reds)} red"]


def run_check(con, root, ctx, kit_rel, *, sets, base, as_json, state) -> int:
    counts = ti.derive_namespace_state(con, ctx)
    armed = counts  # ns -> defined-tag count; 0 is unarmed
    bare_mode = read_key("tags.bare-refs", root, sets, lambda: read_policy_value("tags.bare-refs", root)[0][0])
    retired_mode = read_key("tags.retired-cites", root, sets,
                            lambda: read_policy_value("tags.retired-cites", root)[0][0])
    file_names = ti.read_view_file_names(con)
    reds, shaped = ti.check_tag_shape(con, ctx)
    family, f_lines = ti.derive_family_tags(con, ctx)  # TOOL-dDeclaredLoop-18 S5: one derivation, two readers
    j_reds, j_lines = ti.check_namespace_joins(con, ctx, file_names, every=instruction_units.EVERY, family=family)
    b_reds, b_lines = check_role_bindings(con, ctx)  # TOOL-dBoundRoles-14 S5: beside the joins, its reds the run's
    j_reds += b_reds
    j_lines += b_lines + f_lines
    s_reds, c = ti.check_resolves(con, ctx, bare_mode, armed, file_names, family=family)
    reds += j_reds + s_reds
    base_spans, base_sections, base_why = None, None, ""
    has_retired = con.execute(ti.VIEW_ROWS + " WHERE p.kind='retired' LIMIT 1").fetchone()
    if base is None:  # PLAY-dOrderedCharter-29 S8: the base's section rows are read on every run
        from_mt = ti.load_memory_tree()  # noqa: F841 - puts memory-tree on sys.path
        from coverage_join import resolve_compare_base
        base, base_why = resolve_compare_base(root)
    if base:
        base_tree = ti.read_git(root, "rev-parse", f"{base}^{{tree}}").strip()
        ti.load_view(con, root, ctx, tree=base_tree, overlay=False)
        if has_retired:
            base_spans = {(p, t) for t, p, *_ in ti.read_rows(con, ("span",))}
        base_sections = {t for t, *_ in ti.read_rows(con, ("section",))}
        ti.load_view(con, root, ctx)
    else:
        print(f"tags: retired: no base ({base_why}), so every citation reads as new and no section as vanished")
    aliases = ti.read_aliases(root / kit_rel / "aliases.toml")
    r_reds, warns, cited = ti.check_retired(con, ctx, retired_mode, base_spans, armed, base_sections, aliases)
    o_reds = ti.check_owned(con, ctx, root / kit_rel / "layers.toml")
    n_reds, slot = run_name_check(root, shaped)
    chain_rel = f"{ctx['memory_root']}/{ti.CHAIN_REGISTRY}"  # read once, for the two arms that grade owners
    chain = ti.read_chain_registry(root / chain_rel)
    p_reds, p_lines, purpose = run_purpose_check(con, root, ctx, chain, chain_rel)
    from edge_grammar import check_native_classes   # PLAY-dOrderedCharter-28 S2: the native-id classes
    x_reds, x_lines = check_native_classes(root, root / kit_rel / "namespaces.toml", {r["slug"] for r in chain})
    p_lines += x_lines
    from positional import check_positional, read_positional_mode  # PLAY-dOrderedCharter-26: the positional arm
    q_reds, q_lines, positional = check_positional(root, kit_rel, read_positional_mode(root, sets), ctx["memory_root"])
    p_lines += q_lines
    u_reds, u_lines = ti.check_unclosed(con, ctx)  # PLAY-dOrderedCharter-68: a fence that never closes
    p_lines += u_lines
    reds += r_reds + o_reds + n_reds + p_reds + x_reds + q_reds + u_reds
    tags = sum(counts.values())
    unread = con.execute("SELECT COUNT(*) FROM view_path WHERE path NOT LIKE '%.md'").fetchone()[0]
    summary = {
        "namespaces": len(counts), "tags": tags, "graded": c["graded"], "unresolved": c["unresolved"],
        "retired_cited": cited, "bare_refs": c["bare"], "records_not_graded": c["records"], "paths_not_markdown": unread,
        "shape_graded": len(shaped), "file_names_not_graded": c["file_names"], "name_check": slot,
        "unarmed": {ns: c["unarmed"].get(ns, 0) for ns, n in counts.items() if not n},
        "purpose": purpose, "positional": positional, "reds": reds, "warns": warns, "blobs_parsed": state["parsed"],
        "extractor_runs": sum(state["runs"].values()), "skipped_fresh": sum(state["skipped"].values()),
    }
    if as_json:
        print(json.dumps(summary, indent=2, sort_keys=True))
        return 1 if reds else 0
    for line in c["notes"] + j_lines + p_lines + warns + reds:
        print(line)
    print(f"tags: {slot}")
    print(f"tags: {len(counts)} namespaces, {tags} tags, {len(shaped)} shape-graded, {c['graded']} citations graded, "
          f"{c['unresolved']} unresolved, {cited} retired-cited, {c['bare']} bare refs; {c['file_names']} file names "
          f"not graded; {c['records']} in build records not graded; {unread} paths outside Markdown not read; "
          f"{derive_build_counts(state)}")
    for ns in summary["unarmed"]:
        print(f"tags: unarmed {ns} ({summary['unarmed'][ns]} not graded)")
    print(f"tags: {'RED' if reds else 'green'} · {len(reds)} red")
    return 1 if reds else 0


def read_positional(root, logs=None, files=None) -> list[str]:
    """`<path>\\t<ref>` for every positional reference in tracked Markdown that an alias row could key, less
    each in one of `logs`, the saved prompt logs, asked for here where none is given (TOOL-aScopedCheck-2). The
    hits are `positional.read_git_grep`'s, the one reader of `git grep` records, so a failed grep is a refusal
    and never a tree with no citation (TOOL-dGradedGrowth-3 S1). With `files`, the Markdown among them is read
    in place of the tracked Markdown (TOOL-aScopedCheck-1)."""
    import positional
    memory_root = positional.read_memory_root(root)
    if logs is None:
        logs = positional.read_prompt_logs(root, memory_root, files)
    hits = positional.read_git_grep(root, r"(BUILD-METHOD|HYGIENE)(\.md)?`? (M[0-9]+|check [0-9]+)", memory_root,
                                    ("*.md",), files=None if files is None else [f for f in files if f.endswith(".md")])
    return sorted({f"{path}\t{m.group(1) or m.group(3)} {m.group(2) or m.group(4)}"
                   for path, text in hits if path not in logs for m in POSITIONAL_RE.finditer(text)})


# ------------------------------------------------------------------------------------------ the fixture

FIXTURE_REGISTRY = '''[[namespace]]
ns = "doc"
owner = "fixture"
layer = "layer.instruction"
source = "the charter and memory/guides/*.md"
extractor = "tag_index:extract_doc"
role = "describes"
purpose-source = "AGENTS.md"
join-armed-by = "fixture"

[[namespace]]
ns = "practice"
owner = "fixture"
layer = "layer.instruction"
source = "every *.tags file"
extractor = "fixture_tags:extract_declared"
role = "describes"
purpose-source = "AGENTS.md"
join-armed-by = "fixture"

[[namespace]]
ns = "layer"
owner = "fixture"
layer = "layer.instruction"
source = "every *.tags file"
extractor = "fixture_tags:extract_declared"
role = "describes"
purpose-source = "AGENTS.md"
join-armed-by = "fixture"
'''
FIXTURE_UNIT_ROW = '''
[[namespace]]
ns = "unit"
owner = "fixture"
layer = "layer.instruction"
source = "every instructions.toml"
extractor = "instruction_units:extract_unit"
role = "selects"
purpose-source = "AGENTS.md"
join-armed-by = "fixture"
'''
#: PLAY-dOrderedCharter-22: the fixture's chain registry, its one build owning every fixture namespace
FIXTURE_CHAIN = '[[build]]\nslug = "fixture"\npurpose = "the fixture\'s own build"\n'
FIXTURE_EXTRACTOR = '''"""The fixture's declaring extractor: each line of a `*.tags` file is a tag, `retired <tag>` a retirement."""


def extract_declared(ctx, path, text=None):
    if text is None:
        return "" if path.endswith(".tags") else None
    rows = []
    for n, line in enumerate(text.splitlines(), 1):
        word = line.split()
        if len(word) == 2 and word[0] == "retired":
            rows.append((word[1], "retired", n, n, line))
        elif len(word) == 1:
            rows.append((word[0], "tag", n, n, line))
    return rows
'''
FIXTURE_LAYERS = '''[[layer]]
tag = "layer.instruction"
kind = "core"

[[layer]]
tag = "layer.exp"
kind = "expansion"
'''
ALIASES = '[[alias]]\nref = "ALPHA M5"\ntarget = "doc.alpha#m5-recall-and-reuse"\n'
GUIDE = "# Alpha\n\n## Intro\n\nthe intro text\n\n## M5 — Recall and reuse\n\nrecall first\n"
FIXTURE_KIT = instruction_units.derive_tool_rel(KIT_DIR.name)  # the fixture lays its kit out at this install's layout
#: PLAY-dOrderedCharter-68's two plants: a fence opened and never closed, then the citation it hides
UNCLOSED = "\n```\nand [doc.nope]\n"
PLANTS = ("none", "rebuild", "two-paths", "dirty", "one-commit", "slice", "retired", "retired-old",
          "retired-reminted", "bare", "bare-charter", "owned", "owned-core", "scope", "scope-guide",
          "bad-ns", "bad-seg", "long-tag", "ns-word", "unregistered-cite", "dead-selector", "unscoped-unit",
          "every-selector",
          "empty-ns", "escaped-word", "file-name", "new-extractor", "extractor-edit", "tagless", "schema",
          "no-owner", "ghost-owner", "no-purpose-source", "bad-purpose-source", "member-no-field", "kit-no-purpose", "pending-source",
          "registry-ghost", "registry-missing", "registry-joined", "new-no-purpose", "two-versions",
          "served-across", "positional-seed", "positional-new", "positional-stale", "positional-listed",
          "positional-symbol", "positional-pinned", "positional-pin", "positional-forked-before",
          "positional-edited-after", "positional-renamed-after", "positional-uncommitted", "positional-producer-new", "positional-producer-stale", "positional-log",
          "positional-line-break", "positional-log-listed", "positional-no-roles", "bundle-manifest", "bundle-fold",
          "bundle-rows-values", "bundle-inline", "bundle-mode-values", "bundle-unregistered-type",
          "bundle-dangling-target", "bundle-empty-sections", "unclosed-fence", "unclosed-record", "git-env",
          "toml-row", "dirty-rename", "charter-warm", "charter-dirty", "retired-section",
          "retired-section-aliased", "retired-section-reminted", "reference-row", "reference-no-h1",
          "foreign-native", "held-native", "positional-no-tree", "positional-absent", "dirty-revert",
          "worktree-recreate", "helper-edit", "held-open", "extractor-removed", "worktree-spelling",
          "positional-spec-revbump", "positional-bulk-move", "positional-archived", "positional-forked-return",
          "positional-grep-fails", "positional-files", "queued-writers",
          "policy-ns-word", "policy-catalogue", "policy-family", "loop-rows", "loop-bad-seg", "command-rows",
          "ns-word-leaf", "leg-rows", "pack-rows", "check-rows", "role-rows", "role-binding", "field-rows",
          "workflow-rows", "role-rows-adopter", "dead-versions", "named-probe", "released-rows",
          "released-cost", "gc-predates", "held-key", "repeat-heading",
          "memory-records", "hook-member", "point-member", "layer-point", "hook-filename",
          "edges-annotation", "edges-class-from", "edges-dossier", "edges-decision-row", "outside-kit",
          "shared-rows", "dead-on-build", "neighbour-version", "neighbour-kit")
#: TOOL-aPrunedIndex-17 S3: the plants `run_fixture` runs inside `set_git_held`; every other asks git each time
HELD_PLANTS = ("dead-versions", "named-probe", "released-rows", "released-cost", "gc-predates")
#: S1: the one full object id a held read names, alone or naming its tree, and every flag it may carry before its paths
HELD_ID_RE = re.compile(r"[0-9a-f]{40}(\^\{tree\})?")
HELD_FLAGS = frozenset({"--full-tree", "--name-only", "-r", "-z"})
#: TOOL-dTotalRecall-9's `memory-records`: a build record whose untagged `## Findings` repeats, a legacy spec, a class
#: record, a marker, and a guide citing a pocket kind no record file holds; `feature` declares nothing. The legacy
#: spec's third heading derives a tag over TAG_MAX_BYTES, which the shape arm passes over (TOOL-dTotalRecall-114 S26)
MEMORY_BUILD = "memory/builds/bFix"
MEMORY_RECORD = "2026-01-01-build-TOOL-bFix-1-research-1"
MEMORY_FILES = {
    f"{MEMORY_BUILD}/README.md": "# bFix\n",
    f"{MEMORY_BUILD}/build/{MEMORY_RECORD}.md": ("# research\n\n**Serves:** research TOOL-bFix-1\n\n## Findings\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                                                "the first findings\n\n## Findings\n\nthe second findings\n"),
    f"{MEMORY_BUILD}/spec/2026-01-01-spec-TOOL-bFix-1.md": ("# TOOL-bFix-1 — a fixture spec\n\n## 1. Goal\n\nthe goal\n\n"
                                                           "## 2. Scope (IN)\n\nthe scope\n\n## A heading whose derived anchor runs "
                                                           "past the byte cap the shape arm holds tags to\n\nlong\n"),
    "memory/gotchas/fixture-class.md": "---\nname: fixture-class\ndescription: a planted class\nkind: class\n---\n# c\n",
    "tools/corekit/marked.py": "# gov:fixture-mark\nx = 1\n",
}


def derive_memory_files() -> tuple[dict, str]:
    """`memory-records`' files: the plant's records and memory-tree's record-kind registry at the fixture's
    tool root, and the five memory namespace rows read from this kit's own registry (TOOL-dTotalRecall-9 S1)."""
    tree_lib, _ = ti.load_memory_tree()
    mt = pathlib.Path(tree_lib.__file__).parent
    text = (KIT_DIR / "namespaces.toml").read_bytes().decode("utf-8").replace("\r\n", "\n")
    rows = ["[[namespace]]" + r for r in text.split("[[namespace]]")[1:] if 'extractor = "record_extract:' in r]
    rows = [r.split("\n# ")[0].rstrip("\n") + "\n" for r in rows]
    files = dict(MEMORY_FILES)
    files[instruction_units.derive_tool_rel(mt.name, "record-kinds.toml")] = (
        (mt / "record-kinds.toml").read_bytes().decode("utf-8").replace("\r\n", "\n"))
    return files, "\n" + "\n".join(rows)


#: TOOL-dLinkedLibrary-17 S7: each `edges-*` plant's site, the `site` value of the edges it prints
EDGES_SITES = {"edges-annotation": "annotation", "edges-class-from": "class", "edges-dossier": "dossier",
               "edges-decision-row": "decision"}
#: the two review records a planted class's `from:` names, and the row id of the planted decision log
EDGES_REVIEWS = ("2026-01-01-review-TOOL-tFix-1-diff", "2026-01-02-review-TOOL-tFix-1-spec")


def read_map_ids() -> list | None:
    """The inventory ids the repository holding this kit claims in its map's `FOUNDATION.md`, the ids a planted
    dossier's `[claims]` table must hold, since only an adopter's extractors name them; None where it does not
    read."""
    import tomllib
    tree_lib, _ = ti.load_memory_tree()   # its one conf parser reads the map's conf, the same KEY=VALUE grammar
    try:
        host = resolve_repo_root()
        conf = {"MAP_ROOT": "memory/map"}
        if (host / ".codebase-map.conf").is_file():
            tree_lib.parse_conf((host / ".codebase-map.conf").read_text(encoding="utf-8"), conf)
        text = (host / conf["MAP_ROOT"] / "FOUNDATION.md").read_text(encoding="utf-8").replace("\r\n", "\n")
        return list(tomllib.loads(re.search(r"^```toml[ \t]*$(.*?)^```", text, re.M | re.S).group(1))["claims"])
    except (OSError, AttributeError, KeyError, ti.TagError, tomllib.TOMLDecodeError):
        return None


def derive_edges_files(plant) -> dict:
    """One `edges-*` plant's files (TOOL-dLinkedLibrary-17 S7). `edges-annotation`: a note spanning to its
    `gov:end` and an anchor heading a definition. `edges-class-from`: a class whose `from:` names three items of
    two review records, one reading `none — x`, and both records. `edges-dossier`: a foundation and the dossier
    `alpha`, one claimed key, a glob over one planted file and one decision, at the default map root; nothing
    where the host's map ids do not read. `edges-decision-row`: a log row writing two targets, and the spec of
    the second."""
    g = "gov" + ":"
    if plant == "edges-annotation":
        return {"src/alpha.py": (f"# {g}note feature.alpha — the alpha glue → layer.memory\nx = 1\ny = 2\n"
                                 f"# {g}end feature.alpha\n\n\n# {g}feature feature.alpha\ndef alpha():\n    return x + y\n")}
    if plant == "edges-class-from":
        head = "---\nname: {0}\ndescription: a planted class\nkind: class\nfrom: {1}\n---\n# {0}\n"
        items = f"{EDGES_REVIEWS[0]}#F3, {EDGES_REVIEWS[0]}#f4, {EDGES_REVIEWS[1]}#M1"
        return {"memory/gotchas/fixture-class.md": head.format("fixture-class", items),
                "memory/gotchas/fixture-none.md": head.format("fixture-none", "none — x"),
                **{f"memory/builds/tFix/reviews/{stem}.md": "# a planted review\n" for stem in EDGES_REVIEWS}}
    if plant == "edges-dossier":
        ids = read_map_ids()
        if ids is None:
            return {}

        def render_dossier(name, claimed, globs, decisions):
            claims = "".join(f"{i} = {json.dumps(claimed if n == 0 else [])}\n" for n, i in enumerate(ids))
            return (f'# {name}\n\n```toml\nfeature = "{name}"\ntitle = "the {name} fixture"\nstatus = "shipped"\n'
                    f'streams = ["fixture"]\ndecisions = {json.dumps(decisions)}\n\n[claims]\n{claims}\n'
                    f'[paths]\nglobs = {json.dumps(globs)}\n```\n')
        return {"memory/map/FOUNDATION.md": render_dossier("foundation", [], [], []),
                "memory/map/features/alpha.md": render_dossier("alpha", ["fixture-key"], ["src/alpha/*"], ["TOOL-tFix-1"]),
                "src/alpha/a.py": "x = 1\n"}
    return {"memory/DECISIONS.md": "# decisions — index\n\n- **TOOL-tFix-2** — a planted decision · decides=feature.alpha,TOOL-tFix-1\n",
            "memory/builds/tFix/spec/2026-01-01-spec-TOOL-tFix-1.md": "# TOOL-tFix-1 — a fixture unit\n"}


def run_edges_plant(root, plant, say, run_verb) -> int:
    """One `edges-*` plant over the fixture `build_tags_fixture` built with its files: the edges
    `edge_grammar.read_tree_edges` reads at the plant's site, each printed, graded by `check_edges` and
    resolved by `run_resolve` against the fixture's registry; `edges-decision-row` also runs `bundle
    feature.alpha`. 0 only when the site's edges are the ones its criterion names."""
    import edge_grammar as eg
    site = EDGES_SITES[plant]
    if plant == "edges-dossier" and not (root / "memory/map/features/alpha.md").is_file():
        say("UNARMED — the host's map FOUNDATION.md names no inventory id, so no dossier is planted")
        return 2
    edges, _refused = eg.read_tree_edges(root, None)
    mine = [e for e in edges if e["site"] == site]
    for e in mine:
        span = f"lines {e['line']}-{e['end_line']}" if "end_line" in e else f"line {e['line']}"
        say(f"{site} · {e['type']} · {e.get('source', e['path'])} · {e['path']} {span} · {','.join(e['targets'])}")
    reg = root / FIXTURE_KIT / "namespaces.toml"
    rc = eg.build_resolve_context(root, reg)
    try:
        reds = eg.check_edges(mine, eg.read_edge_types(), ti.read_namespaces(reg), rc["classes"])
        r_reds, counts = eg.run_resolve(mine, rc)
    finally:
        if rc["con"] is not None:
            rc["con"].close()
    for r in reds + r_reds:
        say(r)
    say(f"{len(mine)} {site} edge(s), {len(reds)} red, {counts['resolved']} target(s) resolved, "
        f"{len(r_reds)} unresolved, {counts['unarmed']} unarmed")
    got = sorted((e["type"], e.get("source", ""), e["path"], e["line"], e.get("end_line"), tuple(e["targets"])) for e in mine)
    if plant == "edges-annotation":
        want = sorted([("part-of", "", "src/alpha.py", 1, 4, ("feature.alpha",)),
                       ("implements", "src/alpha.py::alpha", "src/alpha.py", 7, None, ("feature.alpha",))])
    elif plant == "edges-class-from":
        want = [("found-by", "class.fixture-class", "memory/gotchas/fixture-class.md", 5, None, EDGES_REVIEWS)]
    elif plant == "edges-dossier":
        want = sorted([("part-of", "fixture-key", "memory/map/features/alpha.md", 1, None, ("feature.alpha",)),
                       ("part-of", "", "src/alpha/a.py", 1, None, ("feature.alpha",))])
    else:
        first = run_git(root, "rev-parse", "HEAD").strip()[:12]
        want = [("decides", "TOOL-tFix-2", "memory/DECISIONS.md", 3, None, ("feature.alpha", "TOOL-tFix-1", first))]
    ok = got == want and not reds and not r_reds
    if plant == "edges-decision-row":
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            brc = run_verb(root, "bundle", "feature.alpha", sets={})
        listed = [ln for ln in buf.getvalue().splitlines() if ln.startswith("tags:   memory/DECISIONS.md:") and " · decides · " in ln]
        say(f"bundle feature.alpha: rc={brc}, " + (f"lists {listed[0][len('tags:   '):]}" if listed else "lists NO decision row"))
        ok = ok and brc == 0 and len(listed) == 1
    say(f"{site} edges {'as' if ok else 'NOT as'} expected")
    return 0 if ok else 1


#: TOOL-dTotalRecall-10 S4's `repeat-heading`: one H2 repeated, then a heading whose own fold is the repeat's suffix
REPEAT_GUIDE = ("# Repeat\n\n## Findings\n\nthe first findings\n\n## Findings\n\nthe second findings\n\n"
                "## Findings 2\n\nthe third findings\n")
#: PLAY-dOrderedCharter-78 S4's two plants: a `family-id` native class over the fixture's own id grammar,
#: owned by a build the chain registry lacks, and by the one it holds
NATIVE_OWNERS = {"foreign-native": "dGhost", "held-native": "fixture"}
#: PLAY-dOrderedCharter-40's two plants: a fixture reference row, with its `h1` and without
REFERENCE_ROW = ('[[reference]]\nregistry = "doc.reference.fixture"\nh1 = "The fixture\'s reference page"\n'
                 'page = "help/reference/fixture.md"\n')
#: PLAY-dOrderedCharter-70 S3's `toml-row`: a list naming a tag above the row that carries it
TOML_ROWS = ('foundation = ["practice.b"]\n\n[[practice]]\ntag = "practice.a"\nline = "a"\n\n'
             '[[practice]]\ntag = "practice.b"\nline = "b"\n\n[practice.reach]\nbuild = "b"\n')
#: PLAY-dOrderedCharter-44's `extractor-edit`: the fixture extractor's module edited to stop yielding one tag
EDITED_EXTRACTOR = FIXTURE_EXTRACTOR.replace("elif len(word) == 1:",
                                             'elif len(word) == 1 and word[0] != "layer.memory.recall":')
#: PLAY-dOrderedCharter-55 S13's third version of the extractor, for the third worktree of `two-versions`
THIRD_EXTRACTOR = FIXTURE_EXTRACTOR.replace("elif len(word) == 1:",
                                            'elif len(word) == 1 and word[0] != "layer.memory":')
#: PLAY-dOrderedCharter-55 S15's `helper-edit`: the fixture extractor importing a helper module beside it
HELPED_EXTRACTOR = FIXTURE_EXTRACTOR.replace(
    "\n\n\ndef extract_declared",
    "\nimport os\nimport sys\n\nsys.path.insert(0, os.path.dirname(__file__))\n"
    "import fixture_helper  # noqa: E402,F401  the helper whose edit the version sees\n\n\ndef extract_declared")


#: TOOL-aSharedRows-1's `shared-rows`: an extractor that names a path and gives one tag relative to that name, and
#: the same with its naming half edited alone
NAMED_EXTRACTOR = '''def extract_named(ctx, path, text=None):
    if text is None:
        return "kind.page" if path.endswith(".page") else None
    return [("", "tag", 1, 1, text)]
'''
RENAMED_EXTRACTOR = NAMED_EXTRACTOR.replace("kind.page", "kind.leaf")
#: the fixture extractor giving each tag, at its line, another end line and another text
RETOLD_EXTRACTOR = FIXTURE_EXTRACTOR.replace('(word[0], "tag", n, n, line)', '(word[0], "tag", n, n + 1, line + " retold")')


def derive_fixture_row(ns, extractor, role="describes", layer="layer.instruction", purpose="AGENTS.md") -> str:
    """One fixture registry row (PLAY-dOrderedCharter-10's plants)."""
    return (f'\n[[namespace]]\nns = "{ns}"\nowner = "fixture"\nlayer = "{layer}"\nsource = "fixture"\n'
            f'extractor = "{extractor}"\nrole = "{role}"\npurpose-source = "{purpose}"\njoin-armed-by = "fixture"\n')


#: TOOL-dDeclaredLoop-18 S6: the policy catalogue and the loop definition as a fixture tree holds them
FIXTURE_CATALOGUE = instruction_units.derive_tool_rel("policy", "catalogue.toml")
FIXTURE_LOOP = instruction_units.derive_tool_rel("loop", "loop.toml")
#: TOOL-dWitnessedBar-12 S8: the leg manifest and two descriptors as a fixture tree holds them
FIXTURE_LEGS = instruction_units.derive_tool_rel("gate-legs.json")
FIXTURE_CHECK_KITS = {k: instruction_units.derive_tool_rel(k, "kit.toml") for k in ("memory-tree", "unattended")}
NUMBERED_CHECK = '\n[[numbered_check]]\nid = "23"\nleg = "{leg}"\n'
#: TOOL-dBoundRoles-14 S8: the roles kit's role files, read-key literal and workflow table as a fixture tree holds them
FIXTURE_AGENTS = instruction_units.derive_tool_rel("roles", "agents")
FIXTURE_ROLES_KIT = {k: instruction_units.derive_tool_rel("roles", k) for k in ("roles_lib.py", "workflows.toml")}


#: TOOL-dWellOiledMachine-20 S1, S3: the `hook` row on the fixture's core layer, minted anywhere, its purpose
#: source the fragment schema's reader; the `point` row; the point registry and the reader as a fixture tree holds them
HOOK_ROW = derive_fixture_row("hook", "tag_index:extract_hook", purpose="{prefix}/settings-merge.py") + \
    'minted = "anywhere"\n'
POINT_ROW = derive_fixture_row("point", "tag_index:extract_point", purpose="{prefix}/runtime/points.toml#purpose")
FIXTURE_POINTS = instruction_units.derive_tool_rel("runtime", "points.toml")
FIXTURE_SCHEMA_READER = instruction_units.derive_tool_rel("settings-merge.py")
POINT_ROWS = ('[[point]]\nname = "point.spawn-backends"\npurpose = "a way to start a role agent"\n'
              'contract = "a fixture contract"\n')
RECORD_HOME_ROW = ('\n[[point]]\nname = "point.memory.record-home"\npurpose = "records keyed by period"\n'
                   'contract = "a fixture contract"\n')


def derive_fragment(name) -> str:
    """A fixture hook fragment: settings-merge's five required keys, `name` on line 2."""
    return json.dumps({"name": name, "event": "PreToolUse", "matcher": "Bash", "marker": name,
                       "hook_path": f"{{here}}/{name}.js"}, indent=2) + "\n"


def derive_role_file(name, rules) -> str:
    """A fixture role file: its front matter's `name` and `rules`, the keys the extractor and the join read."""
    return f"---\nname: {name}\nrules: {rules}\n---\n\nthe {name} body\n"


#: the role binding plant's one manifest: `unit.beta` its `tag` line first, `unit.alpha` its `scope` first
BINDING_UNITS = ('[[unit]]\ntag = "unit.beta"\nscope = ["practice.verify", "role.gov-skeptic"]\n\n'
                 '[[unit]]\nscope = ["role.gov-builder", "practice.yagni"]\ntag = "unit.alpha"\n')
#: PLAY-dOrderedCharter-10 S8: each plant's registry rows and the files it adds to the base fixture
SHAPE_PLANTS = {
    "bad-ns": (FIXTURE_UNIT_ROW, {"tools/corekit/instructions.toml": '[[unit]]\ntag = "step.build"\n'}),
    "bad-seg": ("", {"tools/corekit/core.tags": "+layer.Memory\n"}),
    "long-tag": ("", {"tools/corekit/core.tags": "+layer." + "a" * 60 + "\n"}),
    "ns-word": (derive_fixture_row("repo", "fixture_tags:extract_declared"),
                {"tools/corekit/core.tags": "+practice.repo.x\n"}),
    "escaped-word": (derive_fixture_row("a.b", "fixture_tags:extract_declared"),
                     {"tools/corekit/core.tags": "+a.b.c\n"}),
    "unregistered-cite": ("", {"memory/guides/ALPHA.md": "+\nsee `layer.nowhere`\n"}),
    "dead-selector": (FIXTURE_UNIT_ROW + derive_fixture_row("reader", "tag_index:extract_reader", "selects"), {
        f"{FIXTURE_KIT}/readers.toml": '[[reader]]\ntag = "reader.one"\n\n[[reader]]\ntag = "reader.ghost"\n',
        "tools/corekit/instructions.toml": '[[unit]]\ntag = "unit.alpha"\nscope = ["reader.one"]\n',
        "tools/corekit/core.tags": "+layer.memory.lexicon\n"}),
    # PLAY-dOrderedCharter-88: a unit scoped `reader.every` is in every reader's load set, so each selects it
    "every-selector": (FIXTURE_UNIT_ROW + derive_fixture_row("reader", "tag_index:extract_reader", "selects"), {
        f"{FIXTURE_KIT}/readers.toml": '[[reader]]\ntag = "reader.every"\n\n[[reader]]\ntag = "reader.ghost"\n',
        "tools/corekit/instructions.toml": '[[unit]]\ntag = "unit.alpha"\nscope = ["reader.every"]\n'}),
    # PLAY-dOrderedCharter-75: a unit row with no `scope` leaves the `reader` join unarmed
    "unscoped-unit": (FIXTURE_UNIT_ROW + derive_fixture_row("reader", "tag_index:extract_reader", "selects"), {
        f"{FIXTURE_KIT}/readers.toml": '[[reader]]\ntag = "reader.every"\n',
        "tools/corekit/instructions.toml": '[[unit]]\ntag = "unit.alpha"\n'}),
    "empty-ns": (derive_fixture_row("kind", "tag_index:extract_kind"),
                 {f"{FIXTURE_KIT}/kinds.toml": "# declares nothing yet\n",
                  "memory/guides/ALPHA.md": "+\nsee `kind.x`\n"}),
    "file-name": (derive_fixture_row("kit", "tag_index:extract_kit", layer="layer.exp"),
                  {"memory/guides/ALPHA.md": "+\nedit `kit.toml`\n"}),
    # PLAY-dOrderedCharter-22: a guide with no H1 under `#h1`, and a source the fixture does not track yet
    "member-no-field": ("", {"memory/guides/BETA.md": "## Intro\n\nno title line\n"}),
    # DEPL-dShippedRelease-21 S4: a descriptor's own top-level field, one kit carrying it and one not
    "kit-no-purpose": (derive_fixture_row("kit", "tag_index:extract_kit", layer="layer.exp", purpose="#purpose"),
                       {"tools/corekit/kit.toml": 'id = "corekit"\npurpose = "a fixture kit"\nlayer = "layer.instruction"\n'}),
    "pending-source": (derive_fixture_row("reader", "tag_index:extract_reader", "selects",
                                          purpose="{prefix}/playbook/readers.toml#why"), {}),
    # PLAY-dOrderedCharter-40: a reference row's registry tag, graded by `doc`'s `#h1` on its own row
    "reference-row": ("", {f"{FIXTURE_KIT}/references.toml": REFERENCE_ROW}),
    "reference-no-h1": ("", {f"{FIXTURE_KIT}/references.toml": REFERENCE_ROW.replace(
        'h1 = "The fixture\'s reference page"\n', "")}),
    # TOOL-dDeclaredLoop-18 S6: the four namespaces' plants, each sibling kit's file at this install's layout
    "policy-ns-word": (derive_fixture_row("policy", "tag_index:extract_policy")
                       + derive_fixture_row("step", "tag_index:extract_step", "selects"),
                       {FIXTURE_CATALOGUE: '[[key]]\nname = "step.timeout"\n'}),
    "policy-catalogue": (derive_fixture_row("policy", "tag_index:extract_policy"), {}),  # the file: build_tags_fixture
    "policy-family": (derive_fixture_row("policy", "tag_index:extract_policy"), {
        FIXTURE_CATALOGUE: '[[key]]\nname = "tags.slice"\n\n[[key]]\nname = "review.<stage>"\n',
        "memory/guides/ALPHA.md": "+\nsee `policy.review.build` and `policy.review.build.nope`\n"}),
    "loop-rows": (derive_fixture_row("step", "tag_index:extract_step", "selects")
                  + derive_fixture_row("item", "tag_index:extract_item", "selects"),
                  {FIXTURE_LOOP: '[[step]]\ntag = "step.plan"\n\n[[item]]\ntag = "item.plan.exit"\n'}),
    "loop-bad-seg": (derive_fixture_row("step", "tag_index:extract_step", "selects"),
                     {FIXTURE_LOOP: '[[step]]\ntag = "step.Plan"\n'}),
    "command-rows": (derive_fixture_row("command", "tag_index:extract_command"), {
        "tools/corekit/kit.toml": '+\n[[command]]\nverb = "new"\nrun = "core.py new"\n',
        "memory/guides/ALPHA.md": "+\nsee `command.corekit.new` and `command.corekit.old`\n"}),
    # S10: the `ns-word` plant's name cut to one segment, legal in both twins
    "ns-word-leaf": (derive_fixture_row("repo", "fixture_tags:extract_declared"),
                     {"tools/corekit/core.tags": "+practice.repo\n"}),
    # TOOL-dWitnessedBar-12 S8: the leg manifest's tags, its pack values, and two kits' numbered checks
    "leg-rows": (derive_fixture_row("leg", "tag_index:extract_leg", "selects"), {FIXTURE_LEGS: json.dumps([
        {"name": "shell hygiene", "argv": ["bash", "a.sh"], "tag": "leg.gate-lint.shell-hygiene"},
        {"name": "memory hygiene", "argv": ["bash", "b.sh"], "tag": "leg.gov.memory-hygiene"}], indent=2)}),
    "pack-rows": (derive_fixture_row("pack", "tag_index:extract_pack", "selects"), {FIXTURE_LEGS: json.dumps([
        {"name": "a", "argv": ["bash", "a.sh"], "pack": "tags"}, {"name": "b", "argv": ["bash", "b.sh"], "pack": "tags"},
        {"name": "c", "argv": ["bash", "c.sh"], "pack": "ratchet"}], indent=2)}),
    "check-rows": (derive_fixture_row("check", "tag_index:extract_check"), {
        rel: f'id = "{kid}"\n\n[check]\nargv = ["bash", "check.sh"]\n' + NUMBERED_CHECK.format(leg=f"{kid} leg")
        for kid, rel in FIXTURE_CHECK_KITS.items()}),
    # TOOL-dBoundRoles-14 S8: two role files and a guide citing one and a misspelling; the binding join's two
    # directions over one manifest; the installed read-key literal and workflow table, a guide citing a misspelling
    "role-rows": (derive_fixture_row("role", "tag_index:extract_role", "selects"), {
        f"{FIXTURE_AGENTS}/gov-builder.agent.md": derive_role_file("gov-builder", "verify"),
        f"{FIXTURE_AGENTS}/gov-skeptic.agent.md": derive_role_file("gov-skeptic", "verify"),
        "memory/guides/ALPHA.md": "+\nsee `role.gov-builder` and `role.gov-buildr`\n"}),
    "role-binding": (FIXTURE_UNIT_ROW + derive_fixture_row("role", "tag_index:extract_role", "selects"), {
        f"{FIXTURE_AGENTS}/gov-builder.agent.md": derive_role_file("gov-builder", "verify"),
        f"{FIXTURE_AGENTS}/gov-skeptic.agent.md": derive_role_file("gov-skeptic", "verify"),
        f"{FIXTURE_KIT}/instructions.toml": BINDING_UNITS,
        "tools/corekit/core.tags": "+practice.verify\npractice.yagni\n"}),
    "field-rows": (derive_fixture_row("field", "tag_index:extract_field"),
                   {"memory/guides/ALPHA.md": "+\nsee `field.task.title` and `field.task.titel`\n"}),
    # TOOL-dBoundRoles-20 S1: the installed workflow table byte for byte beside an overlay holding one
    # repository entry, and a guide citing one gov entry and a misspelling
    "workflow-rows": (derive_fixture_row("workflow", "tag_index:extract_workflow"), {
        ti.OVERLAY_PATH: '[[workflow]]\ntag = "workflow.adopter.triage"\nname = "triage"\n',
        "memory/guides/ALPHA.md": "+\nsee `workflow.spec-write` and `workflow.spec-wrte`\n"}),
    # TOOL-dBoundRoles-43 S24 S25: one gov role file beside an overlay holding one repository role row, and an
    # actor patch's citation of that row's tag; the run then takes the overlay row out
    "role-rows-adopter": (derive_fixture_row("role", "tag_index:extract_role", "selects"), {
        f"{FIXTURE_AGENTS}/gov-builder.agent.md": derive_role_file("gov-builder", "verify"),
        ti.OVERLAY_PATH: '[[role]]\ntag = "role.adopter.' + 'triager"\nname = "triager"\n',
        "memory/guides/ALPHA.md": "+\nthe actor patch cites `role.adopter." + "triager`\n"}),
    # TOOL-dWellOiledMachine-20's four plants, its section 7 New arm: a fragment in the core kit and one in the expansion kit; the
    # registry and a citation of a point it lacks; a layer register declaring a point on a core row and using
    # another on the expansion row; and file names a `hook` citation must not read
    "hook-member": (HOOK_ROW, {
        FIXTURE_SCHEMA_READER: "# the fixture's fragment schema reader\n",
        "tools/corekit/scratch-guard.fragment.json": derive_fragment("scratch-guard"),
        "tools/expkit/exp-hook.fragment.json": derive_fragment("exp-hook")}),
    "point-member": (POINT_ROW, {FIXTURE_POINTS: POINT_ROWS, "memory/guides/ALPHA.md": "+\nsee `point.nowhere`\n"}),
    "layer-point": (POINT_ROW, {FIXTURE_POINTS: POINT_ROWS, f"{FIXTURE_KIT}/layers.toml": FIXTURE_LAYERS.replace(
        'kind = "core"\n', 'kind = "core"\ndeclares = ["point.memory.record-home"]\n').replace(
        'kind = "expansion"\n', 'kind = "expansion"\nuses = ["point.memory.nowhere"]\n')}),
    "hook-filename": (HOOK_ROW, {
        FIXTURE_SCHEMA_READER: "# the fixture's fragment schema reader\n",
        "tools/corekit/scratch-guard.fragment.json": derive_fragment("scratch-guard"),
        "tools/corekit/hook.sh": "#!/bin/sh\n", "tools/corekit/procmon-hook.js": "// a hook script\n",
        "memory/guides/ALPHA.md": "+\nrun hook.sh and procmon-hook.js, or `hook.sh` and `procmon-hook.js`\n"}),
}
#: PLAY-dOrderedCharter-22's registry plants: each edits the base registry's first row, `doc`'s
PURPOSE_PLANTS = {
    "no-owner": ('owner = "fixture"', 'owner = ""'),
    "ghost-owner": ('owner = "fixture"', 'owner = "dGhost"'),
    "no-purpose-source": ('purpose-source = "AGENTS.md"', 'purpose-source = ""'),
    "bad-purpose-source": ('purpose-source = "AGENTS.md"', 'purpose-source = "AGENTS.md#practices"'),
    "member-no-field": ('purpose-source = "AGENTS.md"', 'purpose-source = "#h1"'),
    "reference-row": ('purpose-source = "AGENTS.md"', 'purpose-source = "#h1"'),
    "reference-no-h1": ('purpose-source = "AGENTS.md"', 'purpose-source = "#h1"'),
}
#: PLAY-dOrderedCharter-22's chain plants: the fixture design's two builds, and each plant's registry rows
DESIGN_BUILDS = ("dFixtureOne", "dFixtureTwo")
CHAIN_PLANTS = {
    "registry-joined": [{"slug": b} for b in DESIGN_BUILDS],
    "registry-ghost": [{"slug": b} for b in DESIGN_BUILDS] + [{"slug": "dGhost", "purpose": "no view build"}],
    "registry-missing": [{"slug": DESIGN_BUILDS[0]}],
    "new-no-purpose": [{"slug": b} for b in DESIGN_BUILDS] + [{"slug": "dFixtureNew"}],
}


def derive_chain_text(rows) -> str:
    return "".join(f'[[build]]\nslug = "{r["slug"]}"\n' + (f'purpose = "{r["purpose"]}"\n' if "purpose" in r else "")
                   + "\n" for r in rows)


def write_chain_fixture(root, plant) -> None:
    """The chain plants' design, through memory-tree's `write_design_fixture` (two builds, its pin the
    baseline), then a commit declaring the four DESIGN_* keys at it, the namespace rows owned by the first
    build, and the plant's registry; `new-no-purpose` adds a view build no baseline row names."""
    ti.load_memory_tree()
    from design_lib import write_design_fixture
    record, view = "memory/builds/fixture/record.md", "memory/builds/fixture/view.md"
    repo = types.SimpleNamespace(record=record, view=view, builds=DESIGN_BUILDS,
                                 clause_ids=("cl-dFixtureOne-0001", "cl-dFixtureOne-0002", "cl-dFixtureTwo-0001"),
                                 write_commit=lambda files, msg: write_commit(root, files, msg), read_sha=lambda s: s)
    pin = write_design_fixture(repo)
    reg = f"{FIXTURE_KIT}/namespaces.toml"
    conf = (root / ".memory-tree.conf").read_text(encoding="utf-8")
    files = {".memory-tree.conf": conf + f'DESIGN_RECORD="{record}"\nDESIGN_BASELINE="{pin}"\nDESIGN_VIEW="{view}"\n'
                                         'DESIGN_NODES="memory/builds/fixture/nodes.py"\n',
             reg: (root / reg).read_text(encoding="utf-8").replace('owner = "fixture"', f'owner = "{DESIGN_BUILDS[0]}"'),
             "memory/project/chain.toml": derive_chain_text(CHAIN_PLANTS[plant])}
    if plant == "new-no-purpose":
        files[view] = (root / view).read_text(encoding="utf-8") + \
            "| dFixtureNew | `cl-dFixtureNew-0001` | the fixture's new build's clause | baseline |\n"
    write_commit(root, files, "the design declared, and the chain registry")


def write_files(root: pathlib.Path, files: dict) -> None:
    for rel, text in files.items():
        p = root / rel
        if text is None:
            p.unlink()
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))


def run_git(root, *args) -> str:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_AUTHOR_NAME="f", GIT_AUTHOR_EMAIL="f@f", GIT_COMMITTER_NAME="f", GIT_COMMITTER_EMAIL="f@f")
    p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, env=env,
                       encoding="utf-8", errors="replace")
    if p.returncode:
        raise ti.TagError(f"fixture: git {' '.join(args)}: {p.stderr.strip()}")
    return p.stdout


def write_commit(root, files: dict, msg: str) -> str:
    write_files(root, files)
    run_git(root, "add", "-A")
    run_git(root, "commit", "-q", "--allow-empty", "-m", msg)
    return run_git(root, "rev-parse", "HEAD").strip()


#: TOOL-aFaithfulMirror-1's child: the versions the kit of the worktree it runs in derives for each worktree of its
#: arguments, then the blobs that worktree's own build parsed, as one JSON line
KIT_CHILD = '''import json, os, pathlib, sys
rel, *tops = sys.argv[1:]
sys.path.insert(0, os.path.join(os.getcwd(), rel))
import tag_index as ti
registries = [pathlib.Path(top, rel, "namespaces.toml") for top in tops]
versions = [ti.derive_extractor_versions(ti.read_namespaces(r), r.parent) for r in registries]
root = pathlib.Path.cwd()
con = ti.load_index(root)
parsed = ti.load_view(con, root, ti.derive_context(root, root / rel / "namespaces.toml"))["parsed"]
con.close()
print(json.dumps([versions, parsed]))
'''


#: the known answer of `neighbour-version`: a playbook kit and a memory-tree of fixed bytes, no path of this install in
#: them, then the `INDEX_SCHEMA` number and the versions, conf key and versions digest that number's rules derive.
#: Each import reaches a module no other one does; `known_relative`, `known_dynamic` and memory-tree's `known_shared`
#: stay out. So the answer moves with each kind of import, each field `scan_static_names` walks and the order of `dirs`
KNOWN_KITS = {f"{home}/{name}": text for home, files in {
    "kit": {
        "tag_index.py": "import tree_lib\n",
        "known_extractor.py": '''import known_helper, known_shared, known_dotted.sub
from known_from import a
from known_from_dotted.sub import b
from .known_relative import c
__import__("known_dynamic")
def extract_known():
    import known_body
try:
    pass
except ImportError:
    import known_handlers
else:
    import known_orelse
finally:
    import known_finalbody
match a:
    case 1:
        import known_cases
''',
        "known_relative.py": "RELATIVE = 1\n",
        "known_shared.py": "SHARED = 1\n",
        "namespaces.toml": derive_fixture_row("known", "known_extractor:extract_known"),
    },
    "memory-tree": {
        "tree_lib.py": "ANCHOR = 1\n",
        "known_helper.py": "import known_deep\n",
        "known_shared.py": "SHARED = 2\n",
        **{f"known_{name}.py": f"{name.upper()} = 1\n" for name in (
            "deep", "dotted", "from", "from_dotted", "dynamic", "body", "handlers", "orelse", "finalbody", "cases")},
    },
}.items() for name, text in files.items()}
KNOWN_CONF = ("records", "CHARTER.md", "kits/known")
KNOWN_ANSWER = (5, {"tag_index:extract_citations": "8c251e32a645", "known_extractor:extract_known": "df12d0c01d9e"},
                "feacda7860b5", "5ddcefc45530")


def run_kit_child(where, tops) -> tuple:
    """`KIT_CHILD` run in the worktree `where` by that worktree's own copy of the kit, over the worktrees `tops`.
    -> ([its versions map for each], blobs parsed, its stderr). `-B`, so a module edited between two runs is
    never read from the bytecode of the last one."""
    p = subprocess.run([sys.executable, "-B", "-c", KIT_CHILD, FIXTURE_KIT, *map(str, tops)], cwd=where,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode:
        print(p.stderr, end="", file=sys.stderr)
        raise ti.TagError(f"fixture: the kit of {pathlib.Path(where).name} exited {p.returncode}")
    versions, parsed = json.loads(p.stdout)
    return versions, parsed, p.stderr


def build_tags_fixture(top: pathlib.Path, plant: str) -> pathlib.Path:
    """A scratch repository at `top`/repo: the conf, a charter, one guide, a three-row registry beside its
    extractor and a layer register, a core kit declaring `practice.*` and `layer.*`, an expansion kit, and
    then `plant`'s files. Returns the repository's root."""
    root = top / "repo"
    root.mkdir(parents=True)
    run_git(root, "init", "-q", "-b", "main")
    run_git(root, "config", "core.autocrlf", "false")
    kit = FIXTURE_KIT
    files = {
        ".memory-tree.conf": 'MEMORY_ROOT=memory\nCHARTER="AGENTS.md"\n',
        "AGENTS.md": "# Charter\n\n## Practices\n\nthe practices\n",
        "memory/guides/ALPHA.md": GUIDE,
        f"{kit}/namespaces.toml": FIXTURE_REGISTRY + (FIXTURE_UNIT_ROW if plant.startswith("scope") else ""),
        f"{kit}/fixture_tags.py": FIXTURE_EXTRACTOR,
        f"{kit}/layers.toml": FIXTURE_LAYERS,
        f"{kit}/aliases.toml": ALIASES,
        "tools/corekit/kit.toml": 'id = "corekit"\nlayer = "layer.instruction"\n',
        "tools/corekit/core.tags": "practice.land\npractice.memory\nlayer.memory\nlayer.memory.recall\n",
        "tools/expkit/kit.toml": 'id = "expkit"\nlayer = "layer.exp"\n',
        "tools/expkit/exp.tags": "",
        "memory/project/chain.toml": FIXTURE_CHAIN,
        # PLAY-dOrderedCharter-26: present and empty, so the arm is unarmed; under the memory root (dOC-72)
        "memory/project/positional-refs.txt": "",
    }
    if plant.startswith("positional-"):  # TOOL-dWitnessedBar-18 S5: both lists as gov registers them, no row
        import positional as pos
        files[instruction_units.derive_tool_rel("govkit", "registry.toml")] = pos.derive_fixture_ledger(
            ["positional-refs", "positional-producers"])
        files["memory/project/positional-refs.txt"] = pos.derive_fixture_list("positional-refs", [])
        files["memory/project/positional-producers.txt"] = pos.derive_fixture_list("positional-producers", [])
    if plant in PURPOSE_PLANTS:
        old, new = PURPOSE_PLANTS[plant]
        files[f"{kit}/namespaces.toml"] = files[f"{kit}/namespaces.toml"].replace(old, new, 1)
    if plant.startswith("bundle-"):  # PLAY-dOrderedCharter-25 S8: `practice` selects, and the case's sources
        import tag_bundle
        old, new = tag_bundle.PRACTICE_ROLE
        files[f"{kit}/namespaces.toml"] = files[f"{kit}/namespaces.toml"].replace(old, new, 1)
        files.update(tag_bundle.PLANT_FILES[plant])
    if plant in ("retired", "retired-old", "retired-reminted"):
        files["tools/corekit/core.tags"] += "retired practice.old\n"
    if plant == "retired-reminted":
        files["tools/corekit/core.tags"] += "practice.old\n"
    if plant == "retired-old":
        files["memory/guides/ALPHA.md"] = GUIDE + "\nsee `practice.old`\n"
    if plant == "bare":
        files["memory/guides/ALPHA.md"] = GUIDE + "\nkeep [land] and `memory`\n"
    if plant == "bare-charter":
        files["AGENTS.md"] += "\n- [land] — land once\n"
    if plant == "owned":
        files["tools/expkit/exp.tags"] = "layer.fixture-x\n"
    if plant == "owned-core":
        files["tools/corekit/core.tags"] += "layer.fixture-x\n"
    if plant.startswith("scope"):
        files["memory/builds/x/README.md"] = "# x\n\ncites [doc.nope] before it lands\n"
        files["tools/corekit/code.py"] = "x = doc.get(1)\n"
        files["memory/guides/ALPHA.md"] = GUIDE + "\nthe unit `unit.x` lands later\n"
        if plant == "scope-guide":
            files["memory/guides/ALPHA.md"] += "\nand [doc.nope]\n"
    if plant == "two-paths":
        files["memory/guides/BETA.md"] = GUIDE
    if plant == "repeat-heading":
        files["memory/guides/REPEAT.md"] = REPEAT_GUIDE
    if plant == "memory-records":
        extra, rows = derive_memory_files()
        files.update(extra)
        files[f"{kit}/namespaces.toml"] += rows
        files[".memory-tree.conf"] += 'FAMILIES="tooling:TOOL"\n'
        files["memory/guides/ALPHA.md"] = GUIDE + "\nthe pocket `record.witness` holds no record file\n"
    if plant in EDGES_SITES:  # TOOL-dLinkedLibrary-17 S7: feature.alpha declared, the shipped native classes, a family
        shipped = (KIT_DIR / "namespaces.toml").read_text(encoding="utf-8")
        files[".memory-tree.conf"] += 'FAMILIES="tooling:TOOL"\n'
        files[f"{kit}/namespaces.toml"] += (derive_fixture_row("feature", "fixture_tags:extract_declared", "selects")
                                            + "\n" + shipped[shipped.index("\n[[native]]") + 1:])
        files["tools/corekit/core.tags"] += "feature.alpha\n"
        files.update(derive_edges_files(plant))
    if plant == "unclosed-fence":
        files["memory/guides/ALPHA.md"] = GUIDE + UNCLOSED
    if plant == "unclosed-record":
        files["memory/builds/x/README.md"] = UNCLOSED
    if plant in NATIVE_OWNERS:
        files[".memory-tree.conf"] += 'DISCIPLINES="arch"\nFAMILIES="arch:ARCH"\n'
        files[f"{kit}/namespaces.toml"] += (f'\n[[native]]\nclass = "family-id"\nowner = "{NATIVE_OWNERS[plant]}"\n'
                                            'pattern = "id_grammar:grammar_for"\n'
                                            'resolver = "corpus_ids:--print-defined-ids"\n')
    if plant == "outside-kit":  # TOOL-dBridgedDrive-1: `practice` read from the kit's own file, by its path
        files[f"{kit}/namespaces.toml"] = files[f"{kit}/namespaces.toml"].replace(
            "fixture_tags:extract_declared", "tag_index:extract_practice", 1)
        files[f"{kit}/practices.toml"] = '[[practice]]\ntag = "practice.portable"\nline = "a"\n'
    if plant == "shared-rows":  # a third extractor, and a `*.tags` blob every version of the second reads alike
        files[f"{kit}/namespaces.toml"] += derive_fixture_row("kind", "fixture_named:extract_named")
        files.update({f"{kit}/fixture_named.py": NAMED_EXTRACTOR, "tools/corekit/one.page": "a page\n",
                      "tools/corekit/other.tags": "practice.other\n"})
    if plant == "neighbour-version":  # both running kits' modules, so a worktree can run its own copy of each
        mt = pathlib.Path(ti.load_memory_tree()[0].__file__).parent
        for rel, home in ((kit, KIT_DIR), (instruction_units.derive_tool_rel("memory-tree"), mt)):
            files.update({f"{rel}/{p.name}": p.read_bytes().decode("utf-8") for p in sorted(home.glob("*.py"))})
    if plant == "tagless":  # a blob the extractor reads and takes no row from
        files["tools/corekit/none.tags"] = "# declares nothing\n"
    if plant == "queued-writers":  # TOOL-aQueuedIndex-1 S5: a blob holding `pause` parses for 3 s
        files[f"{kit}/fixture_tags.py"] = FIXTURE_EXTRACTOR.replace(
            "    rows = []\n", '    rows = []\n    if "pause" in text: __import__("time").sleep(3)  # noqa: E701\n', 1)
    if plant in SHAPE_PLANTS:
        rows, extra = SHAPE_PLANTS[plant]
        files[f"{kit}/namespaces.toml"] += rows
        for rel, text in extra.items():  # a leading `+` appends to the base file
            files[rel] = files[rel] + text[1:] if text.startswith("+") else text
    if plant == "field-rows":  # TOOL-dBoundRoles-14: the installed workflow table byte for byte, and the read-key
        import ast            # literal cut whole out of the installed library, so no other line of it is graded
        from policy_value import resolve_kit_dir
        for name, rel in FIXTURE_ROLES_KIT.items():
            files[rel] = (resolve_kit_dir("roles", name, KIT_DIR) / name).read_bytes().decode("utf-8")
        lib = files[FIXTURE_ROLES_KIT["roles_lib.py"]].splitlines()
        node = next(n for n in ast.parse("\n".join(lib)).body if isinstance(n, ast.Assign)
                    and any(getattr(t, "id", None) == "READ_FAMILIES" for t in n.targets))
        files[FIXTURE_ROLES_KIT["roles_lib.py"]] = "\n".join(lib[node.lineno - 1:node.end_lineno]) + "\n"
    if plant == "workflow-rows":  # TOOL-dBoundRoles-20 S1: the installed workflow table, byte for byte
        from policy_value import resolve_kit_dir
        rel = FIXTURE_ROLES_KIT["workflows.toml"]
        files[rel] = (resolve_kit_dir("roles", "workflows.toml", KIT_DIR) / "workflows.toml").read_bytes().decode("utf-8")
    if plant == "policy-catalogue":  # TOOL-dDeclaredLoop-18: the installed policy kit's catalogue, byte for byte
        from policy_value import resolve_kit_dir
        files[FIXTURE_CATALOGUE] = (resolve_kit_dir("policy", "catalogue.toml", KIT_DIR)
                                    / "catalogue.toml").read_bytes().decode("utf-8")
    write_commit(root, files, "base")
    if plant in CHAIN_PLANTS:
        write_chain_fixture(root, plant)
    return root


def derive_held_key(repo, args):
    """The key a git read's answer is held under for one plant run, or None where that answer can move
    (TOOL-aPrunedIndex-17 S1): the common dir or top of a worktree whose `.git` entry stands at `repo`, or a
    `rev-parse` or `ls-tree` whose one revision is a full object id, every other element an allow-listed flag
    or a path after `--`."""
    args = tuple(args)
    if args in (("rev-parse", "--git-common-dir"), ("rev-parse", "--show-toplevel")):
        return (str(repo), args) if os.path.lexists(os.path.join(repo, ".git")) else None
    if not args or args[0] not in ("rev-parse", "ls-tree"):
        return None
    ids, paths = 0, False
    for arg in args[1:]:
        if paths:
            continue
        if arg == "--":
            paths = True
        elif HELD_ID_RE.fullmatch(arg):
            ids += 1
        elif arg not in HELD_FLAGS:
            return None
    return (str(repo), args) if ids == 1 else None


def read_held_git(repo, *args, held, reader):
    """`reader(repo, *args)`, answered from `held` where `derive_held_key` gives the read a key and stored there
    on its first success; a read that raises stores nothing, so it asks git again (S2)."""
    key = derive_held_key(repo, args)
    if key is None:
        return reader(repo, *args)
    if key not in held:
        held[key] = reader(repo, *args)
    return held[key]


@contextlib.contextmanager
def set_git_held():
    """`tag_index`'s two git readers, `read_git_stdout` and `git`, set to one `read_held_git` over a store the
    block owns, both put back on every exit by `patch.object`, the swap the loop kit's `guard.py` makes (S2);
    `tag_index.py` itself is never edited (section 3)."""
    held = functools.partial(read_held_git, held={}, reader=ti.read_git_stdout)
    with unittest.mock.patch.object(ti, "read_git_stdout", held), unittest.mock.patch.object(ti, "git", held):
        yield


def run_fixture(plant: str, sets: dict) -> int:
    if plant not in PLANTS:
        print(f"tags: no plant '{plant}': one of {', '.join(PLANTS)}", file=sys.stderr)
        return 2
    ti.load_memory_tree()  # PLAY-dOrderedCharter-69 S2: the caller's git variables aside for the whole plant
    from deviation_join import set_env_aside
    from tree_lib import GIT_ENV_LEAKS
    top = pathlib.Path(tempfile.mkdtemp(prefix="gt"))
    try:
        held = set_git_held() if plant in HELD_PLANTS else contextlib.nullcontext()
        with set_env_aside(GIT_ENV_LEAKS), held:
            root = build_tags_fixture(top, plant)
            return run_plant(root, top, plant, sets)
    finally:
        remove_tree(top)


def read_dump(root) -> list[str]:
    """The index rows the fixture worktree at `root` reads at its HEAD, at its own extractor versions."""
    ctx = ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml")
    tree = ti.read_git(root, "rev-parse", "HEAD^{tree}").strip()
    con = ti.load_index(root)
    try:
        return ti.read_index_rows(con, ctx, tree)
    finally:
        con.close()


def remove_index(root) -> None:
    """The index's tables reset in place through `load_index`'s one transaction, the file never unlinked
    (PLAY-dOrderedCharter-55 S16)."""
    ti.load_index(root, reset=True).close()


#: the two ledgers a version is served through (TOOL-aSharedRows-1)
LEDGERS = ("path_named", "blob_parsed")


def read_unnamed_count(con) -> int:
    """How many `blob_row` and `path_row` rows no ledger names: 0 after every sweep."""
    return sum(con.execute(f"SELECT COUNT(*) FROM {t} WHERE {k} NOT IN (SELECT {k} FROM {ledger})").fetchone()[0]
               for t, k, ledger in (("path_row", "named", "path_named"), ("blob_row", "rows", "blob_parsed")))


def read_step_count(con, read) -> tuple:
    """(the virtual-machine steps of `read()`, its result), counted on a second run: the progress handler
    fires while a statement compiles too, and the first run takes that cost (TOOL-aPrunedIndex-1)."""
    read()
    ticks = []
    con.set_progress_handler(lambda: ticks.append(1), 1)  # a falsy answer lets the statement run on
    try:
        result = read()
    finally:
        con.set_progress_handler(None, 1)
    return len(ticks), result


def run_plant(root, top, plant, sets) -> int:
    say = lambda *a: print("tags: plant " + plant + " · " + " ".join(map(str, a)))  # noqa: E731

    def run_verb(*args, **kw):  # every verb of a plant reads the fixture's own kit directory
        return run_kit_verb(*args, kit_rel=FIXTURE_KIT, **kw)
    if plant.startswith("positional-"):
        return run_positional_plant(root, top, plant, say, lambda: run_verb(root, "check", None, sets=sets))
    if plant in EDGES_SITES:
        return run_edges_plant(root, plant, say, run_verb)
    if plant == "neighbour-kit":
        return run_neighbour_plant(root, say)
    if plant.startswith("bundle-"):
        import contextlib
        import io
        import tag_bundle

        def run_captured(verb, address, more=None, as_json=False, **opts):  # -> (exit, printed lines), echoed
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                rc = run_verb(root, verb, address, sets={**sets, **(more or {})}, as_json=as_json, opts=opts)
            print(buf.getvalue(), end="")
            return rc, buf.getvalue().splitlines()
        return tag_bundle.run_bundle_plant(plant, run_captured, say, lambda files: write_files(root, files))

    def read_cold_dump():  # the rows a build from nothing writes for the same HEAD
        remove_index(root)
        run_verb(root, "rebuild", None, sets=sets)
        return read_dump(root)

    def print_equal(incremental, cold):
        say("incremental rows", "equal" if incremental == cold else "DIFFER from", "a cold build's")
        return incremental == cold
    # PLAY-dOrderedCharter-44's four: freshness keyed on blob, extractor and version, and the schema stamp
    if plant == "new-extractor":
        run_verb(root, "rebuild", None, sets=sets)
        reg = f"{FIXTURE_KIT}/namespaces.toml"  # a second extractor over the `*.tags` blobs that hold rows
        write_commit(root, {reg: (root / reg).read_text(encoding="utf-8")
                            + derive_fixture_row("kind", "fixture_again:extract_again"),
                            f"{FIXTURE_KIT}/fixture_again.py": FIXTURE_EXTRACTOR.replace("extract_declared",
                                                                                         "extract_again")},
                     "register a second extractor")
        run_verb(root, "rebuild", None, sets=sets)
        incremental = read_dump(root)
        rows = sum(1 for r in incremental if r.startswith("blob_row\t") and "\tfixture_again:extract_again\t" in r)
        say(f"the new extractor's rows over the old blobs: {rows}")
        return 0 if print_equal(incremental, read_cold_dump()) and rows else 1
    if plant == "extractor-edit":
        run_verb(root, "rebuild", None, sets=sets)
        write_commit(root, {f"{FIXTURE_KIT}/fixture_tags.py": EDITED_EXTRACTOR}, "edit the extractor")
        edited = "fixture_tags:extract_declared"
        con = ti.load_index(root)
        try:
            ctx = ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml")
            state = ti.load_view(con, root, ctx)
            # PLAY-dOrderedCharter-51 S2: the old version's rows stay for another worktree, and are not served
            old = con.execute(ti.VIEW_ROWS + " WHERE p.extractor=? AND p.tag='layer.memory.recall'",
                              (edited,)).fetchall()
            old = len(old)
        finally:
            con.close()
        others = {ex: n for ex, n in state["runs"].items() if ex != edited}
        say(f"{edited} re-ran over {state['runs'][edited]} blobs, {state['skipped'][edited]} skipped;",
            f"the others ran {sum(others.values())} times, {sum(state['skipped'].values())} skipped as fresh;",
            f"{old} rows of the old version served")
        fresh = state["runs"][edited] and not others and not state["skipped"][edited] and not old
        return 0 if print_equal(read_dump(root), read_cold_dump()) and fresh else 1
    if plant == "tagless":
        run_verb(root, "rebuild", None, sets=sets)
        write_commit(root, {"AGENTS.md": "# Charter\n\n## Practices\n\nchanged\n"}, "one file")
        first = run_verb(root, "rebuild", None, sets=sets)
        con = ti.load_index(root)
        with con:  # no change, and the tree walked again: only the ledger keeps the tagless blob unread
            con.execute("DELETE FROM tree_built")
        con.close()
        second = run_verb(root, "rebuild", None, sets=sets)
        say(f"{first} blob parsed after one file changed, {second} on a build with no change")
        return 0 if (first, second) == (1, 0) else 1
    if plant == "schema":
        run_verb(root, "rebuild", None, sets=sets)
        con = ti.load_index(root)
        with con:  # a file of unit 19's shape: no stamp, and a `parsed` sentinel among its blob rows
            con.execute("INSERT INTO blob_row VALUES (?,?,?,?,?,?)", (b"unit 19", "", "parsed", 0, 0, ""))
            con.execute("PRAGMA user_version = 0")
        con.close()
        run_verb(root, "rebuild", None, sets=sets)
        after = read_dump(root)
        con = ti.load_index(root)
        stamp = con.execute("PRAGMA user_version").fetchone()[0]
        con.close()
        say(f"stamped {stamp} after the build;")
        return 0 if print_equal(after, read_cold_dump()) and stamp == ti.INDEX_SCHEMA else 1
    # PLAY-dOrderedCharter-55's three: a helper's edit moves its importer's version, a schema rebuild under a
    # held reader, and a removed extractor's stored rows never served
    if plant == "helper-edit":
        helper, edited = f"{FIXTURE_KIT}/fixture_helper.py", "fixture_tags:extract_declared"
        write_commit(root, {f"{FIXTURE_KIT}/fixture_tags.py": HELPED_EXTRACTOR, helper: "EDITION = 1\n"},
                     "the extractor imports a helper")
        run_verb(root, "rebuild", None, sets=sets)
        write_commit(root, {helper: "EDITION = 2\n"}, "edit the helper alone")
        con = ti.load_index(root)
        try:
            state = ti.load_view(con, root, ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml"))
        finally:
            con.close()
        say(f"after the helper edit {edited} re-ran over {state['runs'][edited]} blobs,",
            f"{state['skipped'][edited]} skipped as fresh")
        return 0 if state["runs"][edited] and not state["skipped"][edited] else 1
    if plant == "held-open":
        import sqlite3
        run_verb(root, "rebuild", None, sets=sets)
        path = ti.derive_index_path(root)
        con = sqlite3.connect(str(path))
        con.execute("PRAGMA user_version = 0")  # a stale stamp, so the next open rebuilds
        con.commit()
        con.close()
        held = sqlite3.connect(str(path), timeout=ti.BUSY_TIMEOUT)
        held.execute("SELECT COUNT(*) FROM blob_row").fetchone()  # a reader holding the file across the rebuild
        try:
            run_verb(root, "rebuild", None, sets=sets)
            done = True
        except ti.TagError as exc:
            done = False
            say(f"the rebuild refused: {exc}")
        rows = held.execute("SELECT COUNT(*) FROM blob_row").fetchone()[0]
        stamp = held.execute("PRAGMA user_version").fetchone()[0]
        held.close()
        same = print_equal(read_dump(root), read_cold_dump())
        named = path.name == f"index-s{ti.INDEX_SCHEMA}.db" and path.is_file()
        say(f"the rebuild {'completed' if done else 'FAILED'} under a held reader, which reads {rows} blob rows",
            f"stamped {stamp}; the file is {path.name}")
        return 0 if done and rows and stamp == ti.INDEX_SCHEMA and named and same else 1
    # TOOL-aQueuedIndex-1 S5: two writers over one unbuilt tree, the second holding a view it served first
    if plant == "queued-writers":
        import ast
        import concurrent.futures
        import sqlite3
        import time
        # TOOL-aQueuedIndex-2 S2: every `with con:` block of the index module opens with the write lock
        blocks = [node for node in ast.walk(ast.parse(pathlib.Path(ti.__file__).read_text(encoding="utf-8")))
                  if isinstance(node, ast.With) and ast.unparse(node.items[0].context_expr) == "con"]
        bare = [node for node in blocks if ast.unparse(node.body[0]) != "con.execute('BEGIN IMMEDIATE')"]
        say(f"write blocks: {len(blocks) - len(bare)} of {len(blocks)} open with BEGIN IMMEDIATE")
        for node in bare:
            say(f"write block at line {node.lineno} does not open with BEGIN IMMEDIATE")
        run_verb(root, "rebuild", None, sets=sets)
        base = ti.read_git(root, "rev-parse", "HEAD^{tree}").strip()
        write_commit(root, {"tools/corekit/pause.tags": "pause\n"}, "a blob that parses for 3 s")
        ctx = ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml")
        path = ti.derive_index_path(root)
        con = ti.load_index(root)
        pool = concurrent.futures.ThreadPoolExecutor(max_workers=1)  # writer one; writer two is this thread
        state = None
        try:
            ti.load_view(con, root, ctx, tree=base, overlay=False)  # as run_check serves its base tree
            one = pool.submit(run_verb, root, "rebuild", None, sets=sets)
            # writer one is inside its write block once the lock reads held for 0.5 s: its per-open
            # `PRAGMA user_version` write holds it for milliseconds only
            deadline, since = time.monotonic() + 30, None
            while True:
                probe = sqlite3.connect(str(path), timeout=0)
                try:
                    probe.execute("BEGIN IMMEDIATE")
                    probe.rollback()
                    since = None
                except sqlite3.OperationalError:
                    since = since or time.monotonic()
                finally:
                    probe.close()
                if since and time.monotonic() - since >= 0.5:
                    break
                if time.monotonic() > deadline:
                    say("writer one never took the write lock")
                    return 1
                time.sleep(0.05)
            try:
                state = ti.load_view(con, root, ctx)
            except ti.TagError as exc:
                say(f"writer two refused: {exc}")
                return 1
        finally:
            con.close()
            pool.shutdown(wait=True)
        # TOOL-aQueuedIndex-2 S1: a waiter that rebuilt under the lock counts its blobs as runs or skipped
        a, b = one.result(), state["parsed"]
        runs, skipped = sum(state["runs"].values()), sum(state["skipped"].values())
        say(f"writer one parsed {a} blob(s); writer two parsed {b}, ran {runs} and skipped {skipped}")
        say(f"busy timeout {ti.BUSY_TIMEOUT} s")
        # S3: the green line prints last, and only once every check holds
        # TOOL-aQueuedIndex-3 S1: a full tree build measured 95 s, so a timeout below 600 brings the flake back
        green = (print_equal(read_dump(root), read_cold_dump()) and blocks and not bare
                 and a > 0 and b == runs == skipped == 0 and ti.BUSY_TIMEOUT >= 600)
        if green:
            say("both writers green")
        return 0 if green else 1
    if plant == "extractor-removed":
        reg, gone = f"{FIXTURE_KIT}/namespaces.toml", "fixture_again:extract_again"
        base_reg = (root / reg).read_text(encoding="utf-8")
        write_commit(root, {reg: base_reg + derive_fixture_row("kind", gone),
                            f"{FIXTURE_KIT}/fixture_again.py": FIXTURE_EXTRACTOR.replace("extract_declared",
                                                                                         "extract_again")},
                     "register a second extractor")
        run_verb(root, "rebuild", None, sets=sets)
        write_commit(root, {reg: base_reg, f"{FIXTURE_KIT}/fixture_again.py": None}, "remove it")
        run_verb(root, "rebuild", None, sets=sets)
        con = ti.load_index(root)
        try:
            stored = con.execute("SELECT COUNT(*) FROM blob_parsed l JOIN blob_row b ON b.rows=l.rows "
                                 "WHERE l.extractor=?", (gone,)).fetchone()[0]
        finally:
            con.close()
        dump = read_dump(root)
        served = sum(1 for r in dump if f"\t{gone}\t" in r)
        say(f"the removed extractor's stored rows: {stored}, served: {served};")
        return 0 if stored and not served and print_equal(dump, read_cold_dump()) else 1
    # PLAY-dOrderedCharter-69 S5: two child fixtures under an exported GIT_DIR act on their own scratch only
    if plant == "git-env":
        from deviation_join import set_env_aside
        linked = top / "linked"
        run_git(root, "worktree", "add", "-q", str(linked), "-b", "linked")
        index, sentinel = ti.derive_index_path(root), b"sentinel, not a database"
        index.parent.mkdir(parents=True, exist_ok=True)
        index.write_bytes(sentinel)
        git_dir = run_git(linked, "rev-parse", "--absolute-git-dir").strip()
        kids = ((KIT_DIR / "gov_tag.py", "two-versions"), (KIT_DIR / "edge_grammar.py", "resolve-tag"))
        with set_env_aside(GIT_DIR=git_dir):
            done = [subprocess.run([sys.executable, str(script), "--fixture", "--plant", kid], cwd=linked,
                                   capture_output=True, stdin=subprocess.DEVNULL) for script, kid in kids]
        bare, same = run_git(root, "config", "core.bare").strip(), index.read_bytes() == sentinel
        if all(d.returncode == 0 for d in done) and bare == "false" and same:
            say("both children green, core.bare false, the outer index unchanged")
            return 0
        for (script, kid), d in zip(kids, done):
            say(f"{script.name} --plant {kid} exited {d.returncode}:",
                (d.stdout + d.stderr).decode("utf-8", "replace").strip())
        say(f"core.bare {bare}, the outer index", "unchanged" if same else "CHANGED")
        return 1
    # PLAY-dOrderedCharter-51's two: each extractor version's rows kept apart, each worktree served its own
    if plant == "two-versions":
        other, third, edited = top / "wt2", top / "wt3", "fixture_tags:extract_declared"
        run_git(root, "worktree", "add", "-q", str(other), "-b", "two")
        write_commit(other, {f"{FIXTURE_KIT}/fixture_tags.py": EDITED_EXTRACTOR}, "edit the extractor in two")
        run_git(root, "worktree", "add", "-q", str(third), "-b", "three")  # PLAY-dOrderedCharter-55 S13
        write_commit(third, {f"{FIXTURE_KIT}/fixture_tags.py": THIRD_EXTRACTOR}, "edit the extractor in three")
        both = (root, other, third)
        cold = {}
        for where in both:  # each worktree's rows from nothing, the other's never built
            remove_index(root)
            run_verb(where, "rebuild", None, sets=sets)
            cold[where] = read_dump(where)
        remove_index(root)
        for where in both:
            run_verb(where, "rebuild", None, sets=sets)
        second = [run_verb(where, "rebuild", None, sets=sets) for where in both]
        same = [print_equal(read_dump(where), cold[where]) for where in both]
        gone = ti.derive_context(other, other / FIXTURE_KIT / "namespaces.toml")
        con = ti.load_index(root)
        try:
            held = con.execute("SELECT COUNT(DISTINCT version) FROM blob_parsed WHERE extractor=?",
                               (edited,)).fetchone()[0]
        finally:
            con.close()
        say(f"round 2 parsed {' and '.join(map(str, second))} blobs; {held} versions of {edited} held side by side")
        before = read_dump(root)
        run_git(root, "worktree", "remove", "--force", str(other))
        run_git(root, "worktree", "prune")
        rc = run_gc(root, FIXTURE_KIT)
        con = ti.load_index(root)
        try:
            left = sum(con.execute(f"SELECT COUNT(*) FROM {t} WHERE extractor=? AND version=?",
                                   (edited, gone["versions"][edited])).fetchone()[0]
                       for t in LEDGERS)
            left += read_unnamed_count(con)
            left += con.execute("SELECT COUNT(*) FROM tree_built WHERE versions=?", (gone["digest"],)).fetchone()[0]
        finally:
            con.close()
        kept = read_dump(root) == before
        say(f"two removed and pruned, --gc left {left} rows of its version;",
            "the live dump unchanged" if kept else "the live dump CHANGED")
        return 0 if all(same) and second == [0, 0, 0] and held == 3 and rc == 0 and not left and kept else 1
    if plant == "served-across":
        other = top / "wt2"
        run_git(root, "worktree", "add", "-q", str(other), "-b", "two")
        run_verb(root, "rebuild", None, sets=sets)
        write_files(other, {f"{FIXTURE_KIT}/fixture_tags.py": EDITED_EXTRACTOR})  # one tree, another version
        parsed, served = [], []
        for where in (other, root):  # one still serves the tag its version yields: the zero is not vacuous
            con = ti.load_index(where)
            try:
                ctx = ti.derive_context(where, where / FIXTURE_KIT / "namespaces.toml")
                parsed.append(ti.load_view(con, where, ctx)["parsed"])
                served.append(len(ti.resolve_address(con, "layer.memory.recall")))
            finally:
                con.close()
        say(f"two parsed {parsed[0]} blobs on the tree one built; served {served[0]} rows of one's version,",
            f"and one serves {served[1]}")
        return 0 if parsed[0] and not served[0] and served[1] else 1
    # TOOL-dBridgedDrive-1: what a kit outside the repository builds is served to no kit inside it, and `--gc`
    # collects it and leaves the inside build whole. The absolute kit path comes from a `relpath` that raises, as
    # between two drives, and the `..`-led one from a copy of the kit beside the repository
    if plant == "outside-kit":
        tag, reg = "practice.portable", f"{FIXTURE_KIT}/namespaces.toml"
        shutil.copytree(root / FIXTURE_KIT, top / FIXTURE_KIT)
        with unittest.mock.patch.object(os.path, "relpath", side_effect=ValueError("path is on mount 'C:'")):
            far = ti.derive_context(root, root / reg)
        beside, own = ti.derive_context(root, top / reg), ti.derive_context(root, root / reg)
        shapes = [os.path.isabs(far["kit"]), beside["kit"].split("/")[0] == "..", own["kit"] == FIXTURE_KIT]
        _pairs, digests, keys, _skipped = ti.read_live_versions(root, FIXTURE_KIT)
        same = (digests, keys) == ({own["digest"]}, {own["conf"]})
        say(f"kit paths {'as' if all(shapes) else 'NOT as'} staged;",
            f"the keys --gc derives {'equal' if same else 'DIFFER from'} the inside build's")
        ok = all(shapes) and same

        def measure_build(ctx):  # [the named paths under `ctx`'s conf key and any unnamed row, its built trees]
            con = ti.load_index(root)
            try:
                return [(read_unnamed_count(con) if t == "path_named" else 0) + con.execute(f"SELECT COUNT(*) FROM {t} WHERE {c}=?", (key,)).fetchone()[0]
                        for t, c, key in (("path_named", "conf", ctx["conf"]), ("tree_built", "versions", ctx["digest"]))]
            finally:
                con.close()
        for name, ctx in (("an absolute", far), ("a `..`-led", beside)):
            remove_index(root)
            con, found = ti.load_index(root), []
            try:
                for view in (ctx, own):
                    ti.load_view(con, root, view)
                    found.append(len(ti.resolve_address(con, tag)))
            finally:
                con.close()
            before, stored = read_dump(root), measure_build(ctx)  # none stored, and a zero after proves nothing
            rc, left = run_gc(root, FIXTURE_KIT), measure_build(ctx)
            kept = read_dump(root) == before
            held = found == [0, 1] and min(stored) > 0 and rc == 0 and left == [0, 0] and kept
            say(f"{name} kit built first: {tag} resolves to {found[0]} rows for it and {found[1]} for the kit inside;",
                f"--gc left {left[0]} of its {stored[0]} named paths and {left[1]} of its {stored[1]} built trees,",
                f"the inside build {'unchanged' if kept else 'CHANGED'};", "held" if held else "FAILED")
            ok = ok and held
        if ok:
            say("each kit served its own build")
        return 0 if ok else 1
    # TOOL-aPrunedIndex-4: `--gc` skips a worktree that predates the registry, naming it, and refuses a registry or
    # conf that should be there and cannot be read, and a set no worktree yields a version to
    if plant == "gc-predates":
        import contextlib
        import io
        edited, reg, conf = "fixture_tags:extract_declared", f"{FIXTURE_KIT}/namespaces.toml", ".memory-tree.conf"
        other, third, fourth = top / "wt2", top / "wt3", top / "wt4"

        def measure_version(version=None, key=None):  # one version's rows in the two ledgers, or one conf's
            con = ti.load_index(root)
            try:
                if key:
                    return con.execute("SELECT COUNT(*) FROM path_named WHERE conf=?", (key,)).fetchone()[0]
                return sum(con.execute(f"SELECT COUNT(*) FROM {t} WHERE extractor=? AND version=?", (edited, version))
                           .fetchone()[0] for t in LEDGERS)
            finally:
                con.close()

        def measure_unnamed():
            con = ti.load_index(root)
            try:
                return read_unnamed_count(con)
            finally:
                con.close()

        def run_collect(kit=FIXTURE_KIT):  # -> (the exit, or the refusal's text, the skipped lines), echoed
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf):
                    rc = run_gc(root, kit)
            except ti.TagError as exc:
                rc = str(exc)
            print(buf.getvalue(), end="")
            return rc, [ln for ln in buf.getvalue().splitlines() if ln.startswith("tag-index — skipped:")]

        def check_refused(rc, name):  # a refusal's text naming `name`
            return isinstance(rc, str) and name in rc
        run_verb(root, "rebuild", None, sets=sets)
        for where, branch in ((other, "two"), (third, "three"), (fourth, "four")):
            run_git(root, "worktree", "add", "-q", str(where), "-b", branch)
        write_commit(other, {f"{FIXTURE_KIT}/fixture_tags.py": EDITED_EXTRACTOR}, "edit the extractor in two")
        run_verb(other, "rebuild", None, sets=sets)
        dead = ti.derive_context(other, other / reg)["versions"][edited]
        before = read_dump(root)
        run_git(root, "worktree", "remove", "--force", str(other))
        run_git(root, "worktree", "prune")
        held = measure_version(dead)
        ok = held > 0
        say(f"step 1: two removed and pruned, {held} rows of its version dead")
        write_commit(third, {reg: None}, "three drops the registry")
        write_files(fourth, {reg: None})
        rc, _ = run_collect()
        ok2 = check_refused(rc, "/wt4 cannot be read") and measure_version(dead) == held
        say(f"step 2: {rc}; {measure_version(dead)} dead rows of {held};", "held" if ok2 else "FAILED")
        write_files(third, {reg: (root / reg).read_text(encoding="utf-8"),
                            f"{FIXTURE_KIT}/fixture_tags.py": THIRD_EXTRACTOR})
        run_verb(third, "rebuild", None, sets=sets)  # it adds a version while four cannot be read, so collects nothing
        ok = ok and measure_version(dead) == held
        run_git(fourth, "checkout", "-q", "--", reg)
        own = ti.derive_context(third, third / reg)["versions"][edited]
        mine = measure_version(own)
        rc, skipped = run_collect()
        ok3 = (rc == 0 and not skipped and measure_version(dead) == 0 and mine > 0 and measure_version(own) == mine
               and measure_unnamed() == 0)
        say(f"step 3: rc={rc}, {len(skipped)} skipped, {measure_version(dead)} dead rows,",
            f"{measure_version(own)} rows of three's of {mine};", "held" if ok3 else "FAILED")
        write_files(third, {reg: None})
        rc, skipped = run_collect()
        kept = read_dump(root) == before
        ok4 = (rc == 0 and len(skipped) == 1 and "/wt3 predates" in skipped[0] and measure_version(own) == 0
               and measure_unnamed() == 0 and kept)
        say(f"step 4: rc={rc}, {len(skipped)} skipped, {measure_version(own)} rows of three's version;",
            "the live dump unchanged" if kept else "the live dump CHANGED", "held" if ok4 else "FAILED")
        live = ti.derive_context(root, root / reg)["versions"][edited]
        rows = measure_version(live)
        rc, _ = run_collect("tools/nokit")
        ok5 = check_refused(rc, "tools/nokit/namespaces.toml") and rows > 0 and measure_version(live) == rows
        say(f"step 5: {rc}; {measure_version(live)} rows of one's version of {rows};", "held" if ok5 else "FAILED")
        write_commit(fourth, {conf: 'MEMORY_ROOT=memory\nCHARTER="CHARTER.md"\n',
                              "CHARTER.md": "# Charter\n\n## Practices\n\nfour's own charter\n"}, "four's charter")
        run_verb(fourth, "rebuild", None, sets=sets)
        key = ti.derive_context(fourth, fourth / reg)["conf"]
        named = measure_version(key=key)
        path, refusals, counts = fourth / conf, [], []
        for act in (path.unlink, path.mkdir, lambda: (path.rmdir(), path.write_bytes(b"CHARTER=\xff\xfe\n"))):
            act()  # deleted from disk, then a directory at its path, then bytes that do not decode
            refusals.append(run_collect()[0])
            counts.append(measure_version(key=key))
        run_git(fourth, "checkout", "-q", "--", conf)
        rc, _ = run_collect()
        counts.append(measure_version(key=key))
        on_four = sum(check_refused(r, "/wt4 cannot be read") for r in refusals)
        ok6 = named > 0 and on_four == 3 and rc == 0 and counts == [named] * 4
        say(f"step 6: {on_four} of 3 conf breaks refused on four, rc={rc} once restored;",
            f"{counts} rows of its conf key of {named};", "held" if ok6 else "FAILED")
        # an orphan worktree's listed HEAD is the all-zero sha, so each HEAD probe's `git ls-tree` fails
        fifth, counted = top / "wt5", (measure_version(live), measure_version(key=key))
        run_git(root, "worktree", "add", "-q", "--orphan", "-b", "five", str(fifth))
        rc, _ = run_collect()  # no registry and no conf on disk: the registry probe's git call fails
        moved = (measure_version(live), measure_version(key=key))
        ok7 = (check_refused(rc, "/wt5 cannot be read") and check_refused(rc, "namespaces.toml") and min(counted) > 0
               and moved == counted)
        say(f"step 7: {rc}; {moved} rows of one's version and four's conf key of {counted};",
            "held" if ok7 else "FAILED")
        shutil.copytree(root / FIXTURE_KIT, fifth / FIXTURE_KIT)  # the registry reads, uncommitted; still no conf
        rc, _ = run_collect()
        moved = (measure_version(live), measure_version(key=key))
        ok8 = check_refused(rc, "/wt5 cannot be read") and check_refused(rc, conf) and moved == counted
        say(f"step 8: {rc}; {moved} rows of one's version and four's conf key of {counted};",
            "held" if ok8 else "FAILED")
        if ok and ok2 and ok3 and ok4 and ok5 and ok6 and ok7 and ok8:
            say("refused on wt4, wt3 read and then skipped by name, refused on none, refused on a conf")
            return 0
        return 1
    # TOOL-aPrunedIndex-1: a whole-view read costs its own version's rows, a tag read its own tag's. What it does
    # not check: wall time, disk reads, and a planner holding `sqlite_stat` tables
    if plant == "dead-versions":
        import contextlib
        import io
        tag = "layer.memory"
        write_commit(root, {"memory/guides/ALPHA.md": GUIDE + f"\nsee `{tag}`\n"}, "cite a declared tag")

        def read_building(act):  # -> (what `act` returns, its stderr's building lines)
            buf = io.StringIO()
            with contextlib.redirect_stderr(buf):
                out = act()
            return out, [ln for ln in buf.getvalue().splitlines() if ln.startswith("tag-index — building:")]
        _parsed, first = read_building(lambda: run_verb(root, "rebuild", None, sets=sets))
        ctx = ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml")
        con = ti.load_index(root)
        try:
            ti.load_view(con, root, ctx)
            reads = {
                "read_defined": lambda: ti.read_defined(con),
                "definitions": lambda: ti.read_rows(con, ti.DEFINE_KINDS),
                "like": lambda: ti.read_rows(con, ti.DEFINE_KINDS, like="layer.%"),
                "namespace state": lambda: {ns: n for ns, n in ti.derive_namespace_state(con, ctx).items() if n},
                "span population": lambda: ti.read_population(con, ctx, namespaces=["layer"])[0],
            }
            before = {name: read_step_count(con, read) for name, read in reads.items()}
            read_ledger = lambda: con.execute("SELECT path FROM path_named").fetchall()  # noqa: E731
            bare = read_step_count(con, read_ledger)[0]
            con.execute("BEGIN IMMEDIATE")  # the dead pad: every named path under 40 versions nothing derives
            own = con.execute("SELECT * FROM path_named").fetchall()
            con.executemany("INSERT INTO path_named VALUES (?,?,?,?,?,?)",
                            [(ex, f"dead{n}-{v}", *rest) for n in range(40) for ex, v, *rest in own])
            padded = con.execute("SELECT COUNT(*) FROM path_named").fetchone()[0]
            con.execute("COMMIT")
            say(f"named paths: {len(own)} before the dead pad, {padded} after")
            ok = bool(own) and padded == 41 * len(own)
            after = {name: read_step_count(con, read) for name, read in reads.items()}
            for name, (steps, got) in before.items():
                held = bool(got) and after[name][1] == got and after[name][0] <= 2 * steps
                ok = ok and held
                say(f"{name}: {steps} steps before, {after[name][0]} after;", "held" if held else "FAILED")
            scan = read_step_count(con, read_ledger)[0]  # the red control: what a read of every version costs
            held = scan > 2 * bare and scan > 2 * after["read_defined"][0]
            ok = ok and held
            say(f"the ledger read whole: {bare} steps before the dead pad, {scan} after;",
                "held" if held else "FAILED")
            con.execute("DROP INDEX path_row_named")
            con.close()
            con, reopened = read_building(lambda: ti.load_index(root))
            back = con.execute("SELECT 1 FROM sqlite_master WHERE type='index' AND name='path_row_named'").fetchone()
            rows = con.execute("SELECT COUNT(*) FROM path_named").fetchone()[0]
            stamp = con.execute("PRAGMA user_version").fetchone()[0]
            held = bool(back) and rows == padded and stamp == ti.INDEX_SCHEMA
            ok = ok and held
            say(f"reopened: the named index {'back' if back else 'MISSING'}, {rows} named paths, stamp {stamp};",
                "held" if held else "FAILED")
            con.close()
            con, again = read_building(lambda: ti.load_index(root))
            held = [len(first), len(reopened), len(again)] == [0, 1, 0] and "path_row_named" in reopened[0]
            ok = ok and held
            say(f"building lines: {len(first)} at the first build, {len(reopened)} at the reopen,",
                f"{len(again)} on the complete file;", "held" if held else "FAILED")
            ti.load_view(con, root, ctx)
            steps, got = read_step_count(con, lambda: ti.read_rows(con, ("tag",), tag=tag))
            _tag, path, line, kind, blob, ex = got[0]
            key, = con.execute("SELECT named FROM path_row WHERE tag=? AND path=? AND blob=? AND extractor=? AND "
                               "line=?", (tag, path, blob, ex, line)).fetchone()
            con.execute("BEGIN IMMEDIATE")
            con.executemany("INSERT INTO path_row VALUES (?,?,?,?,?,?,?)",
                            [(key, path, blob, ex, f"layer.pad-{n}", kind, line) for n in range(500)])
            con.execute("COMMIT")
            more, same = read_step_count(con, lambda: ti.read_rows(con, ("tag",), tag=tag))
            held = same == got and more <= 2 * steps
            ok = ok and held
            say(f"one tag: {steps} steps before 500 rows of its own version, {more} after;",
                "held" if held else "FAILED")
        finally:
            con.close()
        if ok:
            say("reads cost their own version's rows")
        return 0 if ok else 1
    # TOOL-aPrunedIndex-2: a build's name probe is one seek under a dead pad and an own pad, and an overlay with no
    # blob reads no parse ledger. What it does not check: wall time, and a planner holding `sqlite_stat` tables
    if plant == "named-probe":
        import collections
        run_verb(root, "rebuild", None, sets=sets)
        ctx = ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml")
        versions, tree = ctx["versions"], ti.read_git(root, "rev-parse", "HEAD^{tree}").strip()
        steps, whole, written = {}, {}, {}
        con = ti.load_index(root)
        try:
            pairs = ti._derive_applicable(ctx, con.execute("SELECT path, blob FROM tree_path WHERE tree=?",
                                                           (tree,)).fetchall())
            for pad in ("no", "dead", "own"):
                if pad != "no":
                    con.execute("BEGIN IMMEDIATE")
                    stored = con.execute("SELECT * FROM path_named").fetchall()
                    if pad == "dead":  # the fixture's own rows under 50 versions nothing derives, on the probed paths
                        padded = [(ex, f"dead{n}-{v}", *rest) for n in range(50) for ex, v, *rest in stored]
                    else:  # the reading versions' rows at 20 new paths each
                        padded = [(ex, v, conf, f"pad{n}/{p}", *rest) for n in range(20)
                                  for ex, v, conf, p, *rest in stored if versions.get(ex) == v]
                    con.executemany("INSERT INTO path_named VALUES (?,?,?,?,?,?)", padded)
                    con.execute("COMMIT")
                    written[pad] = len(padded)
                steps[pad] = read_step_count(con, lambda: ti._write_path_rows(con, pairs, versions, ctx["conf"]))[0]
                # a primary key cannot be dropped, so the ledger read whole is what shows each pad would cost
                whole[pad] = read_step_count(con, lambda: con.execute("SELECT path FROM path_named").fetchall())[0]
                say(f"{len(pairs)} probes, {pad} pad: {steps[pad]} steps; the ledger read whole: {whole[pad]}")
            first = steps["no"]
            ok = (first > 0 and written["dead"] > 0 and written["own"] > 0
                  and steps["dead"] <= 1.1 * first and steps["own"] <= 1.1 * first
                  and whole["dead"] > 2 * whole["no"] and whole["own"] - whole["dead"] > 2 * whole["no"])
            say(f"pads: {written['dead']} dead rows, {written['own']} own rows;", "held" if ok else "FAILED")
            rows = con.execute("SELECT COUNT(*) FROM path_named").fetchone()[0]
            con.execute("DROP INDEX path_named_key")
            con.close()
            con = ti.load_index(root)
            back = con.execute("SELECT 1 FROM sqlite_master WHERE type='index' AND name='path_named_key'").fetchone()
            again = con.execute("SELECT COUNT(*) FROM path_named").fetchone()[0]
            stamp = con.execute("PRAGMA user_version").fetchone()[0]
            held = bool(back) and again == rows and stamp == ti.INDEX_SCHEMA
            ok = ok and held
            say(f"reopened: the named-path index {'back' if back else 'MISSING'}, {again} named paths of {rows},",
                f"stamp {stamp};", "held" if held else "FAILED")
            ledger = []
            for edit in (None, GUIDE + "\nedited\n"):  # a clean worktree, then one with one guide edited
                if edit:
                    write_files(root, {"memory/guides/ALPHA.md": edit})
                traced = []
                con.set_trace_callback(traced.append)
                try:
                    ti.build_overlay(root, ctx, con, {"parsed": 0, "runs": collections.Counter(),
                                                      "skipped": collections.Counter()})
                finally:
                    con.set_trace_callback(None)
                ledger.append(sum(1 for sql in traced if sql.lstrip().upper().startswith("SELECT")
                                  and "FROM blob_parsed" in sql and "JOIN" not in sql))  # the whole ledger's read
            held = ledger == [0, 1]
            ok = ok and held
            say(f"the overlay read blob_parsed {ledger[0]} time(s) clean, {ledger[1]} with one guide edited;",
                "held" if held else "FAILED")
        finally:
            con.close()
        if ok:
            say(f"ledger reads {ledger[0]} and {ledger[1]}; the probe within a tenth under every pad")
        return 0 if ok else 1
    # TOOL-aPrunedIndex-24: unit 17's held-answer rules, each read through the module's globals at run time. What
    # it does not check: a held read spec 17's eleven do not list, and a held answer going stale inside a plant
    if plant == "held-key":
        oid, sub = ti.read_git(root, "rev-parse", "HEAD").strip(), root / "memory"  # `memory` holds no `.git`
        reads = [(root, ("rev-parse", "--git-common-dir")), (sub, ("rev-parse", "--git-common-dir")),
                 (root, ("rev-parse", "--show-toplevel")), (sub, ("rev-parse", "--show-toplevel")),
                 (root, ("rev-parse", "HEAD^{tree}")), (root, ("worktree", "list", "--porcelain")),
                 (root, ("ls-tree", "--full-tree", "--name-only", oid, "--", "x")),
                 (root, ("rev-parse", oid + "^{tree}")), (root, ("diff", "--name-only", "HEAD")),
                 (root, ("hash-object", oid)), (root, ("rev-parse", oid, "HEAD"))]
        keys = [derive_held_key(at, args) is not None for at, args in reads]
        ok = keys == [True, False, True, False, False, False, True, True, False, False, False]
        say(f"keys: {keys};", "held" if ok else "FAILED")
        bad, good = ("rev-parse", "0" * 40 + "^{tree}"), ("rev-parse", oid + "^{tree}")
        before = (ti.read_git_stdout, ti.git)
        with set_git_held(), unittest.mock.patch.object(subprocess, "Popen", wraps=subprocess.Popen) as popen:
            keyed = all(derive_held_key(root, args) is not None for args in (bad, good))  # before any spawn
            raised = 0
            for _ in range(2):
                try:
                    ti.read_git(root, *bad)
                except ti.TagError:
                    raised += 1
            failing = popen.call_count
            answers = {ti.read_git(root, *good) for _ in range(2)}
            spawned = popen.call_count - failing
        back = (ti.read_git_stdout, ti.git) == before
        held = keyed and raised == 2 and failing == 2 and spawned == 1 and len(answers) == 1 and back
        ok = ok and held
        say(f"a failing read: {raised} reads, {failing} spawn{'s' * (failing != 1)};",
            f"a held read: 2 reads, {spawned} spawn{'s' * (spawned != 1)},",
            f"{'one answer' if len(answers) == 1 else 'answers DIFFER'};",
            f"readers {'put back' if back else 'LEFT SWAPPED'};", "held" if held else "FAILED")
        flags = sorted(HELD_FLAGS)
        held = (flags == ["--full-tree", "--name-only", "-r", "-z"]
                and all(derive_held_key(root, ("ls-tree", f, oid)) is not None for f in flags))
        ok = ok and held
        say(f"flags read: {' '.join(flags)};", "held" if held else "FAILED")
        if ok:
            say("held keys as listed, failures asked again, every flag read")
        return 0 if ok else 1
    # PLAY-dOrderedCharter-70's four: a TOML row placed on its own line, a staged rename, and a conf edit
    if plant == "toml-row":
        rows = [r[:4] for r in ti.derive_tag_rows(TOML_ROWS, "practice")]
        want = [("practice.a", "tag", 4, 5), ("practice.b", "tag", 8, 9)]
        say(f"rows {rows}", "on their own lines" if rows == want else f"NOT on their own lines, wanted {want}")
        return 0 if rows == want else 1

    def read_paths(where, address):  # the paths `address` resolves to in `where`'s view, overlay included
        con = ti.load_index(where)
        try:
            ti.load_view(con, where, ti.derive_context(where, where / FIXTURE_KIT / "namespaces.toml"))
            return sorted({r["path"] for r in ti.resolve_address(con, address)})
        finally:
            con.close()
    def read_served(where, address):  # the text `address` serves in `where`'s view, overlay included
        con = ti.load_index(where)
        try:
            ti.load_view(con, where, ti.derive_context(where, where / FIXTURE_KIT / "namespaces.toml"))
            return "\n".join(r["text"] for r in ti.resolve_address(con, address))
        finally:
            con.close()
    # TOOL-aSharedRows-1: a set of rows is stored once, whatever version gave it, and a worktree is served its own
    if plant == "shared-rows":
        edited, named = "fixture_tags:extract_declared", f"{FIXTURE_KIT}/fixture_named.py"
        two, three = top / "wt2", top / "wt3"
        for where, branch in ((two, "two"), (three, "three")):
            run_git(root, "worktree", "add", "-q", str(where), "-b", branch)

        def read_stored():  # -> (the `blob_row` and `path_row` counts, {key: blob} of the stored `blob_row` sets)
            con = ti.load_index(root)
            try:
                counts = [con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("blob_row", "path_row")]
                return counts, dict(con.execute("SELECT b.rows, l.blob FROM blob_parsed l JOIN blob_row b "
                                                "ON b.rows=l.rows"))
            finally:
                con.close()
        run_verb(root, "rebuild", None, sets=sets)
        before, _keys = read_stored()
        write_files(two, {f"{FIXTURE_KIT}/fixture_tags.py": FIXTURE_EXTRACTOR + "# one comment line more\n"})
        run_verb(two, "rebuild", None, sets=sets)
        after, keys = read_stored()
        version = ti.derive_context(two, two / FIXTURE_KIT / "namespaces.toml")["versions"][edited]
        con = ti.load_index(root)
        try:
            ledgers = [con.execute(f"SELECT COUNT(*) FROM {t} WHERE extractor=? AND version=?", (edited, version))
                       .fetchone()[0] for t in LEDGERS]
        finally:
            con.close()
        ok = before == after and min(before) > 0 and min(ledgers) > 0
        say(f"step 1: blob_row and path_row {before} before the second build, {after} after; {ledgers} ledger rows of",
            "its version;", "held" if ok else "FAILED")
        write_files(three, {f"{FIXTURE_KIT}/fixture_tags.py": THIRD_EXTRACTOR})
        run_verb(three, "rebuild", None, sets=sets)
        _counts, more = read_stored()
        gained = {blob for key, blob in more.items() if key not in keys}
        tagged = {b: ti.read_git(root, "cat-file", "blob", b).splitlines()
                  for b, p in (ln.split()[2:] for ln in ti.read_git(root, "ls-tree", "-r", "HEAD").splitlines())
                  if p.endswith(".tags")}
        want = {b for b, lines in tagged.items() if "layer.memory" in lines}
        others = {b for b, lines in tagged.items() if lines} - want
        held = gained == want and bool(want) and bool(others)
        ok = ok and held
        say(f"step 2: {len(gained)} blobs gained rows, {len(want)} of {len(tagged)} .tags blobs differ;",
            "held" if held else "FAILED")
        before, _keys = read_stored()
        write_files(two, {named: RENAMED_EXTRACTOR})
        run_verb(two, "rebuild", None, sets=sets)
        after, _keys = read_stored()
        found = [[len(read_paths(where, t)) for t in ("kind.page", "kind.leaf")] for where in (root, two)]
        held = after[0] == before[0] and after[1] > before[1] and found == [[1, 0], [0, 1]]
        ok = ok and held
        say(f"step 3: the naming half edited, blob_row and path_row {before} then {after}; page and leaf resolve to",
            f"{found[0]} for one and {found[1]} for two;", "held" if held else "FAILED")

        def read_told(where):  # -> `practice.land` in `where`: `read_text_of`'s answer, and every row of the two joins
            con = ti.load_index(where)
            try:
                ti.load_view(con, where, ti.derive_context(where, where / FIXTURE_KIT / "namespaces.toml"))
                (_tag, _path, line, kind, blob, ex), = ti.read_rows(con, ("tag",), tag="practice.land")
                return ti.read_text_of(con, blob, ex, kind, line), con.execute(
                    f"SELECT b.end_line, b.text {ti.VIEW_JOIN}{ti.TEXT_JOIN} WHERE p.tag='practice.land'").fetchall()
            finally:
                con.close()
        # the second worktree stores its text last: with no version in a join, the first's lower rowid is served
        write_files(two, {f"{FIXTURE_KIT}/fixture_tags.py": RETOLD_EXTRACTOR})
        told = [read_told(where) for where in (root, two)]
        held = told == [(row, [row]) for row in ((1, "practice.land"), (2, "practice.land retold"))]
        ok = ok and held
        say(f"step 4: one tag, kind and line at two texts; one is served {told[0]}, two {told[1]};",
            "held" if held else "FAILED")
        dumps = [read_dump(where) for where in (root, two, three)]
        for where, dump in zip((root, two, three), dumps):
            remove_index(root)
            run_verb(where, "rebuild", None, sets=sets)
            ok = print_equal(dump, read_dump(where)) and ok
        if ok:
            say("equal answers stored once, and each served its own")
        return 0 if ok else 1
    # TOOL-aSharedRows-1 S6: the build that adds a version collects the dead ones, with no write lock held over the
    # live read, and a worktree it cannot read costs the collection and never the build
    if plant == "dead-on-build":
        import contextlib
        import io
        import sqlite3
        reg, module = f"{FIXTURE_KIT}/namespaces.toml", f"{FIXTURE_KIT}/fixture_tags.py"
        edited, calls, hook, bad = "fixture_tags:extract_declared", [], [None], []
        conf = ".memory-tree.conf"
        two, three, four = top / "wt2", top / "wt3", top / "wt4"
        real_live = ti.read_live_versions

        def read_live(*args):  # counts the call, and says whether another connection could take the write lock
            probe = sqlite3.connect(str(ti.derive_index_path(root)), timeout=0)
            try:
                probe.execute("BEGIN IMMEDIATE")
                probe.rollback()
                calls.append(True)
            except sqlite3.OperationalError:
                calls.append(False)
            finally:
                probe.close()
            answer = real_live(*args)
            act, hook[0] = hook[0], None
            if act and calls[-1]:  # under a held lock the other worktree's build would wait out the busy timeout
                act()
            return answer

        def derive_own(where, at=None):
            return ti.derive_context(where, (at or where) / reg)

        def run_build(where, ctx=None):  # -> (blobs parsed, live reads made, the collection's lines, rows of a tag)
            ctx, seen, buf, con = ctx or derive_own(where), len(calls), io.StringIO(), ti.load_index(where)
            try:
                with contextlib.redirect_stderr(buf):
                    parsed = ti.load_view(con, where, ctx)["parsed"]
                tags = len(ti.resolve_address(con, "practice.land"))
            finally:
                con.close()
            print(buf.getvalue(), end="")
            return parsed, len(calls) - seen, [ln for ln in buf.getvalue().splitlines() if "collected" in ln], tags

        def read_stored():  # -> (every ledger row, {(table, rowid, row)}, the unnamed rows)
            con = ti.load_index(root)
            try:
                return ({(t, *r) for t in LEDGERS for r in con.execute(f"SELECT * FROM {t}")},
                        {(t, *r) for t in ("blob_row", "path_row") for r in con.execute(f"SELECT rowid, * FROM {t}")},
                        read_unnamed_count(con))
            finally:
                con.close()

        def read_versions():  # the versions of the edited extractor each ledger holds
            con = ti.load_index(root)
            try:
                return [{v for (v,) in con.execute(f"SELECT version FROM {t} WHERE extractor=?", (edited,))}
                        for t in LEDGERS]
            finally:
                con.close()

        def write_edition(where, n):  # the extractor with a comment moved: a version of its own, equal answers
            write_files(where, {module: FIXTURE_EXTRACTOR + f"# edition {n}\n"})
            return derive_own(where)["versions"][edited]

        def write_charter(name):  # the conf naming another charter: a conf key no other worktree derives
            write_files(root, {conf: f'MEMORY_ROOT=memory\nCHARTER="{name}"\n'})
            return derive_own(root)["conf"]

        def read_confs(ledgers):  # {conf key: the extractors with a `path_named` row under it}
            out: dict = {}
            for r in ledgers:
                if r[0] == "path_named":
                    out.setdefault(r[3], set()).add(r[1])
            return out

        def check_step(step, held, *words):
            bad.extend([] if held else [step])
            say(f"step {step}:", *words, "held" if held else "FAILED")
        with unittest.mock.patch.object(ti, "read_live_versions", read_live):
            _parsed, made, lines, _tags = run_build(root)
            first = derive_own(root)["versions"][edited]
            check_step(1, (made, lines) == (0, []) and read_versions() == [{first}] * 2, f"{made} live reads;")
            run_git(root, "worktree", "add", "-q", str(two), "-b", "two")
            write_files(two, {module: EDITED_EXTRACTOR})
            gone = derive_own(two)["versions"][edited]
            _parsed, made, lines, _tags = run_build(two)
            check_step(2, (made, lines) == (1, []) and read_versions() == [{first, gone}] * 2,
                       f"{made} live read, {len(lines)} lines;")
            run_git(root, "worktree", "remove", "--force", str(two))
            run_git(root, "worktree", "prune")
            write_commit(root, {"memory/guides/BETA.md": GUIDE.replace("the intro text", "a later guide")}, "a guide")
            parsed, made, lines, _tags = run_build(root)
            check_step(3, parsed > 0 and (made, lines) == (0, []) and read_versions() == [{first, gone}] * 2,
                       f"{parsed} blobs parsed, {made} live reads, the dead version still stored;")
            run_git(root, "worktree", "add", "-q", str(three), "-b", "three")
            write_files(three, {reg: None, module: THIRD_EXTRACTOR})  # its version is none the first ever built
            before = read_stored()[0]
            second = write_edition(root, 1)
            _parsed, made, lines, tags = run_build(root)
            check_step(4, tags == 1 and made == 1 and len(lines) == 1 and "/wt3 cannot be read" in lines[0]
                       and lines[0].startswith("tag-index — collected nothing:") and bool(before)
                       and before <= read_stored()[0] and read_versions() == [{first, gone, second}] * 2,
                       f"{tags} row answered, {lines}, {len(before - read_stored()[0])} ledger rows gone;")
            run_git(three, "checkout", "-q", "--", reg)
            lost = write_charter("LOST.md")  # its rows at the other extractors' live versions, which only its key clears
            run_build(root)
            run_git(root, "checkout", "-q", "--", conf)
            ledgers, before, _unnamed = read_stored()
            strays = read_confs(ledgers).get(lost, set()) - {edited}
            third = write_edition(root, 2)
            parsed, made, lines, _tags = run_build(root)
            ledgers, after, unnamed = read_stored()
            confs = set(read_confs(ledgers))
            texts = {r[3] for r in after if r[0] == "blob_row"}  # the tags stored, the extractor's own among them
            check_step(5, parsed > 0 and made == 1 and len(lines) == 1 and " rows of 3 versions" in lines[0]
                       and read_versions() == [{third}] * 2 and not unnamed and "layer.memory" in texts
                       and after <= before and strays and confs == {derive_own(root)["conf"]},
                       f"{lines}, {unnamed} unnamed rows,", f"{len(after - before)} of {len(after)} rows written again,",
                       f"a dead conf's rows of {len(strays)} live extractors", "stand;" if lost in confs else "gone;")
            same = [print_equal(read_dump(root), read_cold_dump())]
            run_git(root, "worktree", "add", "-q", str(four), "-b", "four")
            write_edition(root, 3)
            fourth = []

            def write_fourth():  # another worktree stores a version while the live read is out
                fourth.append(write_edition(four, 4))
                run_build(four)
            hook[0] = write_fourth
            run_build(root)
            stands = [bool(fourth) and fourth[0] in held for held in read_versions()]
            parsed, _made, _lines, _tags = run_build(four)
            check_step(6, all(stands) and parsed == 0, f"four's version stands {stands}, its next build parsed {parsed};")
            same.append(print_equal(read_dump(root), read_cold_dump()))
            own = write_edition(root, 5)
            write_charter("OWN.md")  # the third and the fourth derive the committed conf's key, so not that one
            ctx = derive_own(root)
            write_edition(root, 6)
            run_git(root, "checkout", "-q", "--", conf)
            _parsed, made, lines, tags = run_build(root, ctx)
            stands = [own in held for held in read_versions()]
            kept = ctx["conf"] in read_confs(read_stored()[0]) and ctx["conf"] != derive_own(root)["conf"]
            check_step(7, all(stands) and kept and tags == 1 and made == 1 and len(lines) == 1,
                       f"the build's own version stands {stands}, its conf's rows {kept}, {tags} row answered;")
            shutil.copytree(root / FIXTURE_KIT, top / FIXTURE_KIT)
            write_files(top, {module: FIXTURE_EXTRACTOR + "# edition 7\n"})
            before = read_stored()[0]
            _parsed, made, lines, _tags = run_build(root, derive_own(root, top))
            after = read_stored()[0]
            check_step(8, made == 1 and len(lines) == 1 and lines[0].startswith("tag-index — collected nothing:")
                       and "outside the repository" in lines[0] and before < after, f"{lines},",
                       f"{len(before - after)} ledger rows gone;")
            held = []
            for n, text in enumerate(('[namespace]\nns = "x"\n', 'namespace = ["x"]\n', "namespace = 0\n"), 8):
                write_files(three, {reg: text})  # TOML of the wrong shape: a refusal, never a traceback
                write_edition(root, n)
                before = read_stored()[0]
                _parsed, made, lines, tags = run_build(root)
                held.append(tags == 1 and made == 1 and len(lines) == 1 and "/wt3 cannot be read" in lines[0]
                            and lines[0].startswith("tag-index — collected nothing:") and before < read_stored()[0])
            check_step(9, all(held) and held, f"{sum(held)} of {len(held)} mis-shaped registries named, each build answered;")
        say(f"the write lock free at {sum(calls)} of {len(calls)} live reads")
        if not bad and all(same) and all(calls) and calls:
            say("dead versions left with the build that added one")
            return 0
        return 1
    # TOOL-aFaithfulMirror-1: the versions one worktree derives for another are that one's own, the right answer always
    # a child's of the worktree in question. What it does not check: kits differing in more than one module, a
    # receipt that renames memory-tree, and the node's own worktrees
    if plant == "neighbour-version":
        import import_walk
        mt = instruction_units.derive_tool_rel("memory-tree")
        lib, own = f"{mt}/tree_lib.py", "fixture_tags:extract_declared"
        # by absolute path a-wt's playbook kit sorts before z-wt's memory-tree; inside each one memory-tree is first
        one, two = tops = top / "a-wt", top / "z-wt"
        for where, branch in ((one, "one"), (two, "two")):
            run_git(root, "worktree", "add", "-q", str(where), "-b", branch)
        base, bad = (root / lib).read_bytes().decode("utf-8"), []

        def check_step(step, held, *words):
            bad.extend([] if held else [step])
            say(f"step {step}:", *words, "held" if held else "FAILED")

        def read_ledgers(pairs):  # -> every ledger row at the (extractor, version) `pairs`
            con = ti.load_index(root)
            try:
                return {(t, *r) for t in LEDGERS for ex, version in pairs for r in
                        con.execute(f"SELECT * FROM {t} WHERE extractor=? AND version=?", (ex, version))}
            finally:
                con.close()
        pairs = [(str(kit / FIXTURE_KIT / "tag_index.py"), [str(kit / FIXTURE_KIT), str(lib_of / mt)])
                 for kit in tops for lib_of in tops]
        import_walk.scan_static_names.cache_clear()
        found = {import_walk.derive_closure_version([src], dirs) for src, dirs in pairs}
        parses = import_walk.scan_static_names.cache_info().misses  # read before the closures below are walked again
        texts = {pathlib.Path(p).read_text(encoding="utf-8")
                 for src, dirs in pairs for p in import_walk.derive_module_closure(src, dirs)}
        check_step(1, len(found) == 1 and parses == len(texts) > 0,
                   f"the four pairings of the two kits give {', '.join(sorted(found))};",
                   f"{parses} parses of {len(texts)} distinct texts;")
        for where in tops:
            write_files(where, {lib: base + f"# {where.name}\n"})
        (a_own, a_for_z), a_parsed, _err = run_kit_child(one, tops)
        (z_for_a, z_own), z_parsed, _err = run_kit_child(two, tops)
        moved = sorted(ex for ex in a_own if a_own[ex] != z_own[ex])
        check_step(2, a_for_z == z_own and z_for_a == a_own and min(a_parsed, z_parsed) > 0 and own in a_own
                   and moved == ["tag_index:extract_citations", "tag_index:extract_doc"],
                   f"a-wt reads z-wt {'right' if a_for_z == z_own else 'WRONG'}, z-wt reads a-wt",
                   f"{'right' if z_for_a == a_own else 'WRONG'}; their own differ at {', '.join(moved)};",
                   f"{a_parsed} and {z_parsed} blobs parsed;")
        left = {(ex, a_own[ex]) for ex in moved}
        before, dead = read_ledgers(z_own.items()), read_ledgers(left)
        write_files(one, {lib: base + "# a-wt again\n"})
        _versions, _parsed, err = run_kit_child(one, tops)
        lines = [ln for ln in err.splitlines() if "collected" in ln]
        gone, stale = before - read_ledgers(z_own.items()), read_ledgers(left)
        _versions, parsed, _err = run_kit_child(two, tops)
        check_step(3, bool(before) and bool(dead) and not gone and not stale and parsed == 0 and len(lines) == 1
                   and " collected: " in lines[0] and " of 2 versions" in lines[0],
                   f"{len(gone)} of {len(before)} ledger rows of z-wt gone, {len(stale)} of {len(dead)} left at the",
                   f"versions a-wt left, {len(lines)} collection line; z-wt's next build parsed {parsed};")
        write_files(two, {lib: base + "def (\n"})
        registry = two / FIXTURE_KIT / "namespaces.toml"
        try:
            ti.derive_extractor_versions(ti.read_namespaces(registry), registry.parent)
            told = "no refusal"
        except ti.TagError as exc:
            told = str(exc)
        check_step(4, "tree_lib.py" in told, f"{told};")
        write_files(top / "known", {".git": "", **KNOWN_KITS})  # `.git` ends the search for a receipt here
        registry = top / "known" / "kit" / "namespaces.toml"
        versions = ti.derive_extractor_versions(ti.read_namespaces(registry), registry.parent)
        conf = ti.derive_conf_key(*KNOWN_CONF)
        answer = (ti.INDEX_SCHEMA, versions, conf, ti.derive_versions_digest(versions, conf))
        held = answer == KNOWN_ANSWER
        check_step(5, held, f"the known answer of schema {ti.INDEX_SCHEMA} derived;" if held else
                   f"derived {answer}, pinned {KNOWN_ANSWER}: move INDEX_SCHEMA and pin the new values;")
        if bad:
            return 1
        say("each worktree read as it reads itself")
        return 0
    # TOOL-aPrunedIndex-3: a build clears only the rows of what it let go of, an overlay keys an edit by the
    # bytes it parses, and a replaced edit's rows wait for `--gc`. What the two do not check: wall time, disk
    # reads, and a planner holding `sqlite_stat` tables
    if plant in ("released-rows", "released-cost"):
        alpha, beta = "memory/guides/ALPHA.md", "memory/guides/BETA.md"
        ctx = ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml")

        def measure_rows(con, where="", args=()):  # the rows of each ledger
            return [con.execute(f"SELECT COUNT(*) FROM {t} {where}", args).fetchone()[0] for t in LEDGERS]

        def derive_texts(files):  # {path: the word its intro holds}
            return {p: GUIDE.replace("the intro text", w) for p, w in files.items()}
    if plant == "released-rows":
        import functools
        other, gone, zero, bad = top / "wt2", top / "wt3", [0, 0], []
        add = lambda *v: [sum(x) for x in zip(*v)]  # noqa: E731
        lost_queries = (  # a held pair named with no parse ledger row, and a held guide's ledger row unnamed
            "SELECT COUNT(*) FROM path_named p JOIN (SELECT path, blob FROM tree_path UNION SELECT path, blob FROM "
            "dirty_path) h ON h.path=p.path AND h.blob=p.blob WHERE NOT EXISTS (SELECT 1 FROM blob_parsed b "
            "WHERE b.blob=p.blob AND b.extractor=p.extractor AND b.version=p.version)",
            "SELECT COUNT(*) FROM (SELECT path, blob FROM tree_path UNION SELECT path, blob FROM dirty_path) h "
            "JOIN blob_parsed b ON b.blob=h.blob WHERE h.path LIKE 'memory/guides/%' AND NOT EXISTS (SELECT 1 "
            "FROM path_named p WHERE p.path=h.path AND p.blob=h.blob AND p.extractor=b.extractor AND "
            "p.version=b.version)")

        def read_left():  # -> (each ledger's rows the full sweep would clear now, the two lost counts, the unnamed)
            con = ti.load_index(root)
            try:
                con.execute("BEGIN IMMEDIATE")
                lost = [con.execute(q).fetchone()[0] for q in lost_queries] + [read_unnamed_count(con)]
                before = measure_rows(con)
                ti.remove_unheld_rows(con)
                left = [b - a for b, a in zip(before, measure_rows(con))]
                lost[2] += read_unnamed_count(con)
                con.rollback()
                return left, lost
            finally:
                con.close()

        def check_step(step, want=zero, rebuild=(root,)):  # a step's line; `want` None reads `lost` alone
            for where in rebuild:
                run_verb(where, "rebuild", None, sets=sets)
            left, lost = read_left()
            ok = (want is None or left == want) and not any(lost)
            bad.extend([] if ok else [step])
            say(f"step {step}:", "left not read" if want is None else f"left {left}, wanted {want};",
                f"lost {lost}", "" if ok else "FAILED")

        def read_edit(where):  # the rows of each ledger held by the blob ALPHA holds in `where` now
            blob = ti.read_git(where, "hash-object", "--", alpha).strip()
            con = ti.load_index(root)
            try:
                return measure_rows(con, "WHERE blob=?", (blob,))
            finally:
                con.close()

        def read_intro(con):
            return [(r["path"], r["text"]) for r in ti.resolve_address(con, "doc.alpha#intro")]
        write_text = lambda where, word, path=alpha: write_files(where, derive_texts({path: word}))  # noqa: E731

        def write_commit_texts(files):
            return write_commit(root, derive_texts(files), "texts")
        write_commit(root, {beta: GUIDE}, "a twin")
        run_verb(root, "rebuild", None, sets=sets)
        write_commit_texts({alpha: "apart"})
        check_step(1)
        for where, branch in ((other, "two"), (gone, "three")):
            run_git(root, "worktree", "add", "-q", str(where), "-b", branch)
        write_commit_texts({alpha: "e1"})
        check_step(2)
        write_text(other, "e1")
        write_text(gone, "f1", beta)
        check_step(3, rebuild=(other, gone))
        write_commit_texts({alpha: "f1"})
        check_step(4)
        write_commit_texts({alpha: "f2"})
        check_step(5)
        run_git(root, "worktree", "remove", "--force", str(gone))
        run_git(root, "worktree", "prune")
        write_commit_texts({alpha: "c6"})
        check_step(6)
        write_text(root, "g1")
        run_verb(root, "rebuild", None, sets=sets)
        reader = ti.load_index(root)
        try:
            ti.load_view(reader, root, ctx)
            served = read_intro(reader)
            check_step(7, rebuild=())
            g1, e1 = read_edit(root), read_edit(other)
            write_text(root, "g2")
            check_step(8, g1)
            g2 = read_edit(root)
            run_git(other, "checkout", "-q", "--", alpha)
            write_commit(other, {"AGENTS.md": "# Charter\n\n## Practices\n\nchanged in two\n"}, "two commits")
            check_step(9, add(g1, e1), rebuild=(other,))
            still = read_intro(reader)
        finally:
            reader.close()
        kept = bool(served) and "g1" in served[0][1] and still == served
        bad.extend([] if kept else ["the open view"])
        say("the open view of step 7", "still served g1" if kept else f"served {still}, not {served}")
        run_git(root, "checkout", "-q", "--", alpha)
        write_commit_texts({beta: "g1"})
        check_step(10, add(g2, e1, [g1[0], 0]))
        write_commit_texts({beta: "b11"})
        check_step(11, add(g2, e1, [g1[0], 0]))
        write_text(root, "g1")
        check_step(12, add(g2, e1))
        run_git(root, "checkout", "-q", "--", alpha)
        con = ti.load_index(root)
        with con:  # one row in each table at the live version, for a blob nothing holds, under a key of its own
            con.execute("BEGIN IMMEDIATE")
            for t, c in (("path_named", "extractor,version,conf,'no/where.md','nohold',x'00'"),
                         ("path_row", "x'00','no/where.md','nohold',extractor,tag,kind,line"),
                         ("blob_row", "x'00',tag,kind,line,end_line,text"),
                         ("blob_parsed", "'nohold',extractor,version,x'00'")):
                con.execute(f"INSERT INTO {t} SELECT {c} FROM {t} LIMIT 1")
        con.close()
        write_commit_texts({alpha: "c13"})
        check_step(13, add(g1, g2, e1, [1, 1]))
        run_git(other, "checkout", "-q", "--detach", "main")
        run_gc(root, FIXTURE_KIT)
        check_step(14)
        dumps = [print_equal(read_dump(root), read_cold_dump())]
        # steps 15 and 16: a save staged before the read, after it and at the write lock, then a read that fails
        hook, fired, real_read, target = [None], [], pathlib.Path.read_bytes, root / alpha

        def read_bytes(self):
            act = hook[0]
            if act is None or self != target:
                return real_read(self)
            if act[0] == "fail":
                raise PermissionError(13, "held by another process (planted)", str(self))
            if act[0] == "before the read":
                hook[0] = None
                act[1]()
                return real_read(self)
            if act[0] == "after the read":
                hook[0] = None
                data = real_read(self)
                act[1]()
                return data
            return real_read(self)

        def run_lock_save(sql):  # the trace callback: the staged save as the overlay takes the write lock
            if hook[0] and hook[0][0] == "at the lock" and sql.strip() == "BEGIN IMMEDIATE":
                act, hook[0] = hook[0], None
                act[1]()
        pathlib.Path.read_bytes = read_bytes
        texts, races = {}, []
        try:
            for i, kind in enumerate(("before the read", "after the read", "at the lock")):
                first, second = f"race{i}a", f"race{i}b"
                write_text(root, first)
                hook[0] = (kind, functools.partial(lambda k, w: (write_text(root, w), fired.append(k)), kind, second))
                con = ti.load_index(root)
                con.set_trace_callback(run_lock_save)
                try:
                    ti.load_view(con, root, ctx)
                finally:
                    hook[0] = None
                    con.close()
                for word, rival in ((first, second), (second, first)):
                    write_text(root, word)
                    text = read_served(root, "doc.alpha#intro")
                    texts[word] = read_edit(root)
                    races.append(word in text and rival not in text)
                    say(f"step 15: the save {kind}, {word} put back:", "served as itself" if races[-1] else
                        f"SERVED {text!r}")
            check_step(15, None, rebuild=())
            write_text(root, "k1")
            hook[0] = ("fail", None)
            con = ti.load_index(root)
            try:
                before = measure_rows(con) + con.execute("SELECT * FROM dirty_path ORDER BY 1, 2").fetchall()
                try:
                    ti.load_view(con, root, ctx)
                    refused = ""
                except ti.TagError as exc:
                    refused = str(exc)
                moved = before != measure_rows(con) + con.execute("SELECT * FROM dirty_path ORDER BY 1, 2").fetchall()
            finally:
                hook[0] = None
                con.close()
        finally:
            pathlib.Path.read_bytes = real_read
        failed = alpha in refused and not moved
        say("step 16: the failed read", f"refused, naming {alpha}," if alpha in refused else "NOT REFUSED,",
            "no row moved" if not moved else "ROWS MOVED")
        target.write_bytes(GUIDE.encode("utf-8").replace(b"the intro text", b"bytes \xff here"))
        try:
            run_verb(root, "rebuild", None, sets=sets)
            raw, untexted = read_edit(root), not read_served(root, "doc.alpha")
        except ti.TagError as exc:
            say(f"step 16: the bytes that are not UTF-8 REFUSED: {exc}")
            raw, untexted = [0, 0], False
        say(f"step 16: the bytes that are not UTF-8 hold {raw} ledger rows,", "no text" if untexted else "A TEXT")
        write_text(root, "h3")
        check_step(16, add(*texts.values(), raw))
        run_git(root, "checkout", "-q", "--", alpha)
        write_commit_texts({alpha: "race2a", beta: "k1"})
        run_git(other, "checkout", "-q", "--detach", "main")
        run_verb(root, "rebuild", None, sets=sets)  # the revert recorded first, so its edit is one `--gc` collects
        run_gc(root, FIXTURE_KIT)
        check_step(17)
        dumps.append(print_equal(read_dump(root), read_cold_dump()))
        counted = all(all(n) for n in (g1, g2, e1, *texts.values(), raw)) and untexted
        ok = (not bad and all(dumps) and len(races) == 6 and all(races) and len(fired) == 3 and failed
              and counted)
        if ok:
            say("only replaced edits left, and nothing lost")
        else:
            say(f"FAILED: steps {bad}, dumps {dumps}, races {races} of saves {fired}, failed read {failed},",
                f"counts g1 {g1} g2 {g2} e1 {e1} raw {raw}")
        return 0 if ok else 1
    if plant == "released-cost":
        tables = ("path_row", "path_named", "blob_row", "blob_parsed")

        def measure_window(con, run):  # -> (steps from the tree_built insert to its COMMIT, tables deleted from)
            on, n, seen = [False], [0], set()

            def read_statement(sql):  # the trace callback: the window opens at the tree_built insert
                sql = " ".join(sql.split())
                if sql.startswith("INSERT OR REPLACE INTO tree_built"):
                    on[0] = True
                elif sql == "COMMIT":
                    on[0] = False
                if on[0]:
                    seen.update(t for t in tables if sql.startswith(f"DELETE FROM {t} "))

            def add_step():
                n[0] += on[0]
                return 0
            con.set_trace_callback(read_statement)
            con.set_progress_handler(add_step, 1)
            try:
                run()
            finally:
                con.set_trace_callback(None)
                con.set_progress_handler(None, 1)
            return n[0], len(seen)

        def measure_full_sweep(con):  # the full sweep's steps, in a block rolled back
            con.execute("BEGIN IMMEDIATE")
            try:
                return read_step_count(con, lambda: ti.remove_unheld_rows(con))[0]
            finally:
                con.rollback()
        run_verb(root, "rebuild", None, sets=sets)
        out, full, pad = [], [], 0
        for word in ("one", "two"):
            write_commit(root, derive_texts({alpha: word}), word)
            con = ti.load_index(root)
            try:
                if word == "two":  # one held file's rows under 40 further version names, in both ledgers
                    with con:
                        con.execute("BEGIN IMMEDIATE")
                        for i in range(40):
                            for t, c in (("path_named", "extractor,?,conf,path,blob,named"),
                                         ("blob_parsed", "blob,extractor,?,rows")):
                                pad += con.execute(f"INSERT INTO {t} SELECT {c} FROM {t} WHERE blob IN (SELECT blob "
                                                   "FROM tree_path WHERE path='AGENTS.md') AND version NOT LIKE "
                                                   "'dead%'", (f"dead{i}",)).rowcount
                full.append(measure_full_sweep(con))
                out.append(measure_window(con, lambda: ti.load_view(con, root, ctx)))
            finally:
                con.close()
        ok = (out[0][1] == out[1][1] == len(tables) and 0 < out[1][0] <= 2 * out[0][0] and full[1] > 2 * full[0] and pad > 0)
        say(f"the build's sweep: {out[0][0]} steps, then {out[1][0]} after {pad} padded rows; tables deleted from:",
            f"{out[0][1]} and {out[1][1]}; the full sweep: {full[0]} steps, then {full[1]};",
            "held" if ok else "FAILED")
        if ok:
            say("a sweep costs what was released")
        return 0 if ok else 1
    # PLAY-dOrderedCharter-49 AC41: a dirty row leaves with its edit, and a worktree re-created at a gone
    # one's path inherits none of its rows
    if plant == "dirty-revert":
        write_files(root, {"memory/guides/ALPHA.md": GUIDE.replace("the intro text", "edited, then reverted")})
        dirty = read_served(root, "doc.alpha#intro")
        run_git(root, "checkout", "--", "memory/guides/ALPHA.md")
        clean = read_served(root, "doc.alpha#intro")
        ok = "edited, then reverted" in dirty and "the intro text" in clean and "edited" not in clean
        say("the edit served while dirty" if "edited" in dirty else "the edit NOT served while dirty",
            "· the committed text served once reverted" if ok else "· the reverted edit STILL SERVED")
        return 0 if ok else 1
    if plant == "worktree-recreate":
        other = top / "wt2"
        run_git(root, "worktree", "add", "-q", str(other), "-b", "two")
        write_files(other, {"memory/guides/ALPHA.md": GUIDE.replace("the intro text", "the gone tree's edit")})
        before = read_served(other, "doc.alpha#intro")
        run_git(root, "worktree", "remove", "--force", str(other))
        run_git(root, "worktree", "add", "-q", str(other), "two")
        after = read_served(other, "doc.alpha#intro")
        ok = "the gone tree's edit" in before and "the intro text" in after and "gone tree" not in after
        say("the re-created worktree serves the committed text" if ok else "the re-created worktree INHERITS a row")
        return 0 if ok else 1
    # PLAY-dOrderedCharter-55 S21: a worktree read under a second spelling of its path keeps its dirty rows
    # through another worktree's sweep, and a pruned worktree's rows leave
    if plant == "worktree-spelling":
        other, gone = top / "wt2", top / "wt3"
        for where, branch in ((other, "two"), (gone, "three")):
            run_git(root, "worktree", "add", "-q", str(where), "-b", branch)
            write_files(where, {"memory/guides/ALPHA.md": GUIDE.replace("the intro text", f"edited in {where.name}")})
        real = ti.read_git(other, "rev-parse", "--show-toplevel").strip()
        # the second spelling: a git that prints the caller's own, the drive letter's case swapped and the
        # slashes turned back, which this host's git never prints (deviation 557)
        spelled = (real[0].swapcase() + real[1:]).replace("/", "\\") if real[1:2] == ":" else real
        read_git = ti.read_git

        def read_git_spelled(where, *args):
            out = read_git(where, *args)
            return spelled + "\n" if args == ("rev-parse", "--show-toplevel") and out.strip() == real else out
        ti.read_git = read_git_spelled
        try:
            mine = read_served(other, "doc.alpha#intro")
        finally:
            ti.read_git = read_git
        read_served(gone, "doc.alpha#intro")
        run_git(root, "worktree", "remove", "--force", str(gone))
        run_git(root, "worktree", "prune")
        write_commit(root, {"AGENTS.md": "# Charter\n\n## Practices\n\nchanged\n"}, "a commit the sweep follows")
        run_verb(root, "rebuild", None, sets=sets)
        con = ti.load_index(root)
        try:
            held = dict(con.execute("SELECT worktree, COUNT(*) FROM dirty_path GROUP BY worktree").fetchall())
        finally:
            con.close()
        kept = held.get(ti.derive_worktree_key(spelled), 0)
        left = sum(n for wt, n in held.items() if wt.endswith("/wt3"))
        say(f"{real} read as {spelled}: served its own edit" if "edited in wt2" in mine else "NOT served its edit",
            f"· {kept} dirty rows kept under its key after the sweep, {left} of the pruned worktree's left")
        return 0 if "edited in wt2" in mine and kept and not left else 1
    if plant == "dirty-rename":
        run_verb(root, "rebuild", None, sets=sets)
        run_git(root, "mv", "memory/guides/ALPHA.md", "memory/guides/BETA.md")
        alpha, beta = read_paths(root, "doc.alpha"), read_paths(root, "doc.beta")
        say(f"after a staged rename doc.alpha resolves to {alpha} and doc.beta to {beta}")
        return 0 if not alpha and beta == ["memory/guides/BETA.md"] else 1
    if plant in ("charter-warm", "charter-dirty"):
        run_verb(root, "rebuild", None, sets=sets)
        conf = {".memory-tree.conf": 'MEMORY_ROOT=memory\nCHARTER="CHARTER2.md"\n',
                "CHARTER2.md": "# Charter two\n\n## Practices\n\nthe second charter\n"}
        if plant == "charter-warm":
            write_commit(root, conf, "the charter moves")
            run_verb(root, "rebuild", None, sets=sets)
            same = print_equal(read_dump(root), read_cold_dump())
        else:
            write_commit(root, {"CHARTER2.md": conf["CHARTER2.md"]}, "a second charter, not yet named")
            run_verb(root, "rebuild", None, sets=sets)
            write_files(root, {".memory-tree.conf": conf[".memory-tree.conf"]})
            run_verb(root, "rebuild", None, sets=sets)
            same = print_equal(read_dump(root), read_cold_dump())
        paths = read_paths(root, "doc.charter")
        say(f"doc.charter resolves to {paths}")
        return 0 if same and paths == ["CHARTER2.md"] else 1
    if plant == "rebuild":
        run_verb(root, "rebuild", None, sets=sets)
        first = read_dump(root)
        remove_index(root)
        run_verb(root, "rebuild", None, sets=sets)
        second = read_dump(root)
        say(f"{len(first)} rows, then {len(second)} rows from nothing:", "dumps equal" if first == second else "dumps DIFFER")
        return 0 if first == second and first else 1
    if plant == "two-paths":
        run_verb(root, "rebuild", None, sets=sets)
        write_commit(root, {"memory/guides/BETA.md": None}, "drop one path")
        run_verb(root, "rebuild", None, sets=sets)
        same = print_equal(read_dump(root), read_cold_dump())
        rc = run_verb(root, "where", "doc.alpha#intro", sets=sets)
        return 0 if same and rc == 0 else 1
    if plant == "memory-records":  # TOOL-dTotalRecall-9 AC1, AC2: the five namespaces over the fixture's records
        run_verb(root, "rebuild", None, sets=sets)
        con = ti.load_index(root)
        try:
            ti.load_view(con, root, ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml"))
            state = ti.derive_namespace_state(con, ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml"))
            goal = [r[1] for r in ti.read_rows(con, ("section",), tag="section.goal")]
            keyed = [f"{t}={x}" for t, x in con.execute(
                f"SELECT p.tag, b.text {ti.VIEW_JOIN}{ti.TEXT_JOIN} WHERE p.kind='record' AND p.path LIKE ?",
                (f"{MEMORY_BUILD}/build/%",))]
        finally:
            con.close()
        say("state", *(f"{ns} {state.get(ns, 0)}" for ns in ("record", "section", "feature", "class", "marker")))
        say("section.goal", *goal)
        say("record rows", *keyed)
        rc = run_verb(root, "show", f"{MEMORY_RECORD}#section.findings-2", sets=sets)
        rc |= run_verb(root, "show", "record.witness", sets=sets)
        return rc | run_verb(root, "check", None, sets=sets)
    if plant == "repeat-heading":  # TOOL-dTotalRecall-10 S4: each repeat its own address, none graded unique
        run_verb(root, "rebuild", None, sets=sets)
        con = ti.load_index(root)
        try:
            ti.load_view(con, root, ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml"))
            rows = sorted(ti.read_rows(con, ("section",), like="doc.repeat#%"), key=lambda r: r[2])
        finally:
            con.close()
        segs = [r[0].split("#", 1)[1] for r in rows]
        served = read_served(root, "doc.repeat#findings-2")
        body = [line for line in served.splitlines() if line.strip() and not line.startswith("#")]
        say("sections", *segs)
        say("findings-2 serves", *body)
        rc = run_verb(root, "check", None, sets=sets)
        ok = segs == ["findings", "findings-2", "findings-2-2"]
        return 0 if ok and "the second findings" in served and "the first findings" not in served and rc == 0 else 1
    if plant == "dirty":
        other = top / "wt2"
        run_git(root, "worktree", "add", "-q", str(other), "-b", "two")
        write_files(root, {"memory/guides/ALPHA.md": GUIDE.replace("the intro text", "edited in one")})
        write_files(other, {"memory/guides/ALPHA.md": GUIDE.replace("the intro text", "edited in two")})
        ok = True
        for where, mine, theirs in ((root, "edited in one", "edited in two"), (other, "edited in two", "edited in one")):
            con = ti.load_index(where)
            try:
                ctx = ti.derive_context(where, where / FIXTURE_KIT / "namespaces.toml")
                ti.load_view(con, where, ctx)
                text = "\n".join(r["text"] for r in ti.resolve_address(con, "doc.alpha#intro"))
            finally:
                con.close()
            seen = mine in text and theirs not in text
            ok &= seen
            say(pathlib.Path(where).name, "serves its own edit" if seen else "SERVES ANOTHER'S", "· index",
                ti.derive_index_path(where).as_posix())
        same = ti.common_git_dir(root) == ti.common_git_dir(other)
        say("both worktrees share one index" if same else "the worktrees hold TWO indexes")
        return 0 if ok and same else 1
    if plant == "one-commit":
        run_verb(root, "rebuild", None, sets=sets)
        write_commit(root, {"AGENTS.md": "# Charter\n\n## Practices\n\nchanged\n"}, "one file")
        return 0 if run_verb(root, "rebuild", None, sets=sets) == 1 else 1
    if plant == "slice":
        return run_verb(root, "show", "layer.memory", sets=sets)
    if plant == "retired":
        base = run_git(root, "rev-parse", "HEAD").strip()
        write_commit(root, {"memory/guides/ALPHA.md": GUIDE + "\nsee `practice.old`\n"}, "cite a retired tag")
        return run_verb(root, "check", None, sets=sets, base=base)
    if plant.startswith("retired-section"):  # PLAY-dOrderedCharter-29 S8: `## Intro` gone between base and tip
        base = run_git(root, "rev-parse", "HEAD").strip()
        reminted = plant.endswith("reminted")
        guide = GUIDE.replace("## Intro\n", "") + ("\n## Intro.\n\nthe slug minted again\n" if reminted else "")
        files = {"memory/guides/ALPHA.md": guide}
        if plant != "retired-section":
            files[f"{FIXTURE_KIT}/aliases.toml"] = (
                ALIASES + '\n[[alias]]\nref = "doc.alpha#intro"\ntarget = "doc.alpha#m5-recall-and-reuse"\n')
        write_commit(root, files, "a section retired")
        return run_verb(root, "check", None, sets=sets, base=base)
    if plant in ("retired-old", "retired-reminted"):
        return run_verb(root, "check", None, sets=sets, base=run_git(root, "rev-parse", "HEAD").strip())
    if plant in ("dead-selector", "file-name"):  # the plant's exit, then its second half's on one line
        rc = run_verb(root, "check", None, sets=sets)
        if plant == "dead-selector":
            write_commit(root, {f"{FIXTURE_KIT}/readers.toml": '[[reader]]\ntag = "reader.one"\n'}, "no ghost")
            half = "without reader.ghost"
        else:
            run_git(root, "mv", "tools/corekit/kit.toml", "tools/corekit/corekit.kit.toml")
            run_git(root, "mv", "tools/expkit/kit.toml", "tools/expkit/expkit.kit.toml")
            write_commit(root, {}, "no tracked kit.toml")
            half = "no tracked kit.toml"
        say(f"{half}: rc={run_verb(root, 'check', None, sets=sets)}")
        return rc
    if plant == "reference-row":  # PLAY-dOrderedCharter-40: the registry tag resolves to its row, the arm green
        rc = run_verb(root, "show", "doc.reference.fixture", sets=sets)
        checked = run_verb(root, "check", None, sets=sets)
        say(f"show: rc={rc}, check: rc={checked}")
        return 1 if rc or checked else 0
    if plant == "loop-rows":  # TOOL-dDeclaredLoop-18: each loop tag resolves to its own table's row, the check green
        rcs = [run_verb(root, "where", t, sets=sets) for t in ("step.plan", "item.plan.exit")]
        checked = run_verb(root, "check", None, sets=sets)
        say(f"where: rc={rcs[0]} {rcs[1]}, check: rc={checked}")
        return 1 if any(rcs) or checked else 0
    if plant == "leg-rows":  # TOOL-dWitnessedBar-12 AC3: a leg tag resolves to its manifest row, the check green
        rc = run_verb(root, "where", "leg.gate-lint.shell-hygiene", sets=sets)
        checked = run_verb(root, "check", None, sets=sets)
        say(f"where: rc={rc}, check: rc={checked}")
        return 1 if rc or checked else 0
    if plant == "role-rows-adopter":  # TOOL-dBoundRoles-43 AC24 AC25: the overlay row a member, the citation green,
        adopter = "role.adopter." + "triager"  # then the row taken out and the citation red naming its path and line
        con = ti.load_index(root)
        try:
            ti.load_view(con, root, ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml"))
            members = sorted({r[0] for r in ti.read_rows(con, ("tag",), like="role.%")})
        finally:
            con.close()
        checked = run_verb(root, "check", None, sets=sets)
        say(f"members {' '.join(members)}, check: rc={checked}")
        write_commit(root, {ti.OVERLAY_PATH: "# no repository role\n"}, "the overlay row taken out")
        removed = run_verb(root, "check", None, sets=sets)
        say(f"with the overlay row taken out: rc={removed}")
        return 1 if adopter not in members or checked or not removed else 0
    if plant == "role-binding":  # TOOL-dBoundRoles-14 AC2: both directions red, then gov-builder citing yagni alone
        rc = run_verb(root, "check", None, sets=sets)
        write_commit(root, {f"{FIXTURE_AGENTS}/gov-builder.agent.md": derive_role_file("gov-builder", "yagni")},
                     "gov-builder cites yagni alone")
        say(f"with gov-builder citing yagni alone: rc={run_verb(root, 'check', None, sets=sets)}")
        return rc
    if plant in ("pack-rows", "check-rows", "role-rows", "field-rows", "workflow-rows"):  # the members, then the check
        ns = plant.split("-")[0]

        def read_members(rows=False):  # the namespace's defined tags in the fixture's view, distinct or every row
            con = ti.load_index(root)
            try:
                ti.load_view(con, root, ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml"))
                tags = [r[0] for r in ti.read_rows(con, ("tag",), like=f"{ns}.%")]
                return tags if rows else sorted(set(tags))
            finally:
                con.close()
        checked = run_verb(root, "check", None, sets=sets)
        members = read_members()
        say(f"members {' '.join(members)}, check: rc={checked}")
        if plant == "field-rows":  # TOOL-dBoundRoles-14 AC3: each member once, a key several workflows share too
            every = read_members(rows=True)
            say(" · ".join(f"{t} {every.count(t)}" for t in ("field.task.title", "field.input.spec",
                                                            "field.stage.spec-writer", "field.stage.skeptic")))
        if plant in ("role-rows", "field-rows", "workflow-rows"):  # TOOL-dBoundRoles-14 AC1 AC3, -20 AC1: the check's exit
            return checked
        if plant == "pack-rows":
            return 1 if checked or members != ["pack.ratchet", "pack.tags"] else 0
        write_commit(root, {rel: (root / rel).read_text(encoding="utf-8").split("\n[[numbered_check]]")[0]
                            for rel in FIXTURE_CHECK_KITS.values()}, "no numbered check")
        empty = run_verb(root, "check", None, sets=sets)
        left = read_members()
        say(f"without [[numbered_check]]: {len(left)} members, check: rc={empty}")
        return 1 if checked or empty or left or members != ["check.memory-tree.23", "check.unattended.23"] else 0
    if plant == "policy-catalogue":  # the index's members and families against this plant's own parse of the bytes
        import tomllib
        checked = run_verb(root, "check", None, sets=sets)
        names = [r["name"] for r in tomllib.loads((root / FIXTURE_CATALOGUE).read_text(encoding="utf-8"))["key"]]
        held = [n for n in names if "<" in n or "*" in n]
        literal, prefixes = len(names) - len(held), len({re.split(r"\.(?:<|\*)", n)[0] for n in held})
        con = ti.load_index(root)
        try:
            ti.load_view(con, root, ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml"))
            members = len(ti.read_rows(con, ("tag",), like="policy.%"))
            families = len(ti.read_rows(con, ("family",), like="policy.%"))
        finally:
            con.close()
        say(f"{members} members of {literal} literal names, {families} families of {prefixes} prefixes")
        return 0 if members == literal > 0 and families == prefixes > 0 and not checked else 1
    if plant in ("hook-member", "point-member"):  # TOOL-dWellOiledMachine-20 AC1 AC2: the members, a show, the check
        ns, address = ("hook", "hook.scratch-guard") if plant == "hook-member" else ("point", "point.spawn-backends")
        con = ti.load_index(root)
        try:
            ti.load_view(con, root, ti.derive_context(root, root / FIXTURE_KIT / "namespaces.toml"))
            members = sorted({r[0] for r in ti.read_rows(con, ("tag",), like=f"{ns}.%")})
        finally:
            con.close()
        rc = run_verb(root, "show", address, sets=sets)
        checked = run_verb(root, "check", None, sets=sets)
        say(f"members {' '.join(members)}, show: rc={rc}, check: rc={checked}")
        want = ["hook.exp-hook", "hook.scratch-guard"] if plant == "hook-member" else ["point.spawn-backends"]
        return 1 if rc or members != want else checked
    if plant == "layer-point":  # TOOL-dWellOiledMachine-20 AC5: a declared word with no row reds, then its row lands
        rc = run_verb(root, "check", None, sets=sets)
        write_commit(root, {FIXTURE_POINTS: POINT_ROWS + RECORD_HOME_ROW}, "the declared point's row")
        say(f"with its row added: rc={run_verb(root, 'check', None, sets=sets)}")
        return rc
    if plant in ("pending-source", "new-no-purpose"):  # PLAY-dOrderedCharter-22: the source lands, the row gains a purpose
        rc = run_verb(root, "check", None, sets=sets)
        if plant == "pending-source":
            write_commit(root, {f"{FIXTURE_KIT}/readers.toml": '[[reader]]\ntag = "reader.every"\n'},
                         "the source lands")
            half = "readers.toml landed with a member lacking why"
        else:
            rows = CHAIN_PLANTS[plant][:-1] + [{"slug": "dFixtureNew", "purpose": "a build the baseline does not name"}]
            write_commit(root, {"memory/project/chain.toml": derive_chain_text(rows)}, "the new row's purpose")
            half = "with a purpose"
        say(f"{half}: rc={run_verb(root, 'check', None, sets=sets)}")
        return rc
    return run_verb(root, "check", None, sets=sets)


#: PLAY-dOrderedCharter-26 S8: the positional plants' code file and its citations, spelled in parts so this
#: file holds no file:line citation and no pinned line of its own
POS_CODE = "tools/corekit/code.py"
POS_MOD = "one = 1\ntwo = 2\nthree = 3\n"
POS_SYMBOLS = {
    "tools/corekit/mod.py": "DELTA = 1\n\n\ndef alpha():\n    pass\n\n\nclass Beta:\n    def gamma(self):\n        pass\n",
    "tools/corekit/run.sh": "#!/usr/bin/env bash\nepsilon() {\n  :\n}\n",
    "tools/corekit/app.js": "function zeta() {}\nconst eta = 1\n",
}


def derive_cite(n, oid=None) -> str:
    return f"{POS_CODE}{'@' + oid if oid else ''}:{n}"


#: TOOL-aScopedCheck-2: the planted saved prompt log, and the three files beside it that carry no marker of their own
PROMPT_STEM = "memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1"
BRIEF_PATH, FOLD_PATH, QUOTE_PATH, LOG_PATH = (f"{PROMPT_STEM}-{n}.md" for n in ("brief", "fold", "quote", "2-spec-writer"))
#: one fault of each citation kind the pin checks read: a line, a section, a pinned line and a symbol
LOG_FAULTS = f"see {derive_cite(1)}, per BUILD-METHOD M9, {derive_cite(1, '0' * 8)} and `{POS_CODE}#ghost`"


def derive_handoff_files(text) -> dict:
    """{path: text}: a brief, its fold, a file quoting a handoff's marker inside a fence, and the saved prompt log
    opening with that marker, `text` a line of each."""
    marker = (f"<!-- gov:handoff role=gov-spec-writer build=x unit=PLAY-x-1 item=- path={LOG_PATH} "
              f"role-sha={'0' * 12} task-sha={'0' * 12} -->")
    return {BRIEF_PATH: f"{text}\n", FOLD_PATH: f"### brief:goal\n\n{text}\n",
            QUOTE_PATH: f"```\n{marker}\n```\n\n{text}\n", LOG_PATH: f"{marker}\n\n## Task\n\n{text}\n"}


def write_forked_record(root, kit, records: dict) -> None:
    """PLAY-dOrderedCharter-47 S4's history: `records`, path to text, committed on a branch forked before the
    check's module lands on main, then that branch merged."""
    run_git(root, "checkout", "-q", "-b", "side")
    write_commit(root, records, "a record on a branch forked before the check")
    run_git(root, "checkout", "-q", "main")
    write_commit(root, {f"{kit}/positional.py": "# the check\n"}, "the check lands")
    run_git(root, "merge", "-q", "--no-ff", "side", "-m", "the side branch merged")


#: TOOL-aGoodNeighbour-1's `neighbour-kit`: one build of a worktree by its own copy of the kit, in a process of its own
NEIGHBOUR_BUILD = '''import json, pathlib, sys
sys.path.insert(0, sys.argv[1])
import tag_index as ti
root = pathlib.Path(sys.argv[2])
ctx = ti.derive_context(root, ti.KIT_DIR / "namespaces.toml")
con = ti.load_index(root)
try:
    parsed = ti.load_view(con, root, ctx)["parsed"]
    rows = len(ti.resolve_address(con, "practice.land"))
finally:
    con.close()
print(json.dumps([parsed, rows, ctx["versions"]]))
'''


def run_neighbour_plant(root, say) -> int:
    """TOOL-aGoodNeighbour-1's six steps: worktrees whose kits differ build in turn over the one index, and none
    loses the rows its own kit stores. Each holds the shipped modules a build loads, and only a process running
    that worktree's copies derives its versions here: never this process's kit. 0 only when every step held."""
    kit_dir, mt_dir = FIXTURE_KIT, instruction_units.derive_tool_rel("memory-tree")
    shipped_mt = pathlib.Path(ti.load_memory_tree()[0].__file__).parent
    module, tree_lib = f"{kit_dir}/fixture_tags.py", f"{mt_dir}/tree_lib.py"
    shipped = {f"{kit_dir}/{n}": (KIT_DIR / n).read_text(encoding="utf-8") for n in ("tag_index.py", "policy_value.py")}
    shipped.update({f"{mt_dir}/{n}": (shipped_mt / n).read_text(encoding="utf-8")
                    for n in ("tree_lib.py", "id_grammar.py", "import_walk.py")})
    tops, edits, bad = {}, [], []

    def write_worktree(name):  # linked, holding the kit untracked, and spelled as the live read spells it
        run_git(root, "worktree", "add", "-q", str(root.parent / name), "-b", name)
        tops[name] = next(t for t, _head in ti.read_worktree_heads(root) if t.endswith(f"/{name}"))
        write_files(pathlib.Path(tops[name]), shipped)

    def write_edit(name, rel):  # one comment line of its own on the module's end: a version no other edit gives
        edits.append(rel)
        with open(pathlib.Path(tops[name]) / rel, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(f"# edit {len(edits)}\n")

    def run_build(name):  # -> (blobs parsed, rows of a tag, {extractor: version}, the collection's lines)
        p = subprocess.run([sys.executable, "-B", "-X", "utf8", "-c", NEIGHBOUR_BUILD, f"{tops[name]}/{kit_dir}",
                            tops[name]], cwd=tops[name], capture_output=True, text=True, encoding="utf-8",
                           stdin=subprocess.DEVNULL)
        print(p.stderr, end="")
        if p.returncode:
            raise ti.TagError(f"fixture: the build of {tops[name]} by its own kit failed")
        return (*json.loads(p.stdout), [ln for ln in p.stderr.splitlines() if "collected" in ln])

    def read_ledgers():  # every ledger row
        con = ti.load_index(root)
        try:
            return {(t, *r) for t in LEDGERS for r in con.execute(f"SELECT * FROM {t}")}
        finally:
            con.close()

    def read_holders(version):  # the ledgers holding a row of the citation extractor at `version`
        con = ti.load_index(root)
        try:
            return [t for t in LEDGERS if con.execute(f"SELECT 1 FROM {t} WHERE extractor=? AND version=? LIMIT 1",
                                                      (ti.CITATIONS, version)).fetchone()]
        finally:
            con.close()

    def check_step(step, held, *words):
        bad.extend([] if held else [step])
        say(f"step {step}:", *words, "held" if held else "FAILED")

    def check_kept(step, name, lines, staged, *words):  # `lines`: a collection refused would keep any row
        parsed, tags, _versions, _lines = run_build(name)
        refused = any("collected nothing" in ln for ln in lines)
        check_step(step, staged and not refused and parsed == 0 and tags == 1, *words,
                   *(["the collection refused,"] if refused else []),
                   f"{name}'s next build parsed {parsed} blobs and answered {tags} row;")

    def check_refused(step, *named):  # `one` adds a version while `two` cannot be read: nothing goes, `two` is named
        write_edit("one", module)
        before = read_ledgers()
        _parsed, tags, _versions, lines = run_build("one")
        gone = len(before - read_ledgers())
        check_step(step, len(lines) == 1 and lines[0].startswith("tag-index — collected nothing:") and before
                   and f"worktree {tops['two']} cannot be read" in lines[0] and all(w in lines[0] for w in named)
                   and not gone and tags == 1, f"{len(lines)} lines, {gone} ledger rows gone, {tags} row answered;")

    write_worktree("one")
    write_worktree("two")
    # 1: the collector sorts last and its memory-tree bytes differ
    first = run_build("one")[2]
    write_edit("two", tree_lib)
    _parsed, _tags, versions, lines = run_build("two")
    check_kept(1, "one", lines, versions != first, f"the version maps {'differ' if versions != first else 'are EQUAL'},")
    # 2: the collector sorts first, so the bytes alone are at fault
    run_build("two")
    write_edit("one", module)
    check_kept(2, "two", run_build("one")[3], True)
    # 3: equal memory-tree bytes, so the order alone is at fault; `one`'s tag_index.py differs, or `two` would
    # derive the very versions `one` stored and count them live as its own
    write_files(pathlib.Path(tops["two"]), {tree_lib: shipped[tree_lib]})
    write_edit("one", f"{kit_dir}/tag_index.py")
    first = run_build("one")[2]
    write_edit("two", module)
    _parsed, _tags, versions, lines = run_build("two")
    same = all((pathlib.Path(tops["one"]) / rel).read_bytes() == (pathlib.Path(tops["two"]) / rel).read_bytes()
               for rel in shipped if rel.startswith(f"{mt_dir}/"))
    apart = versions[ti.CITATIONS] != first[ti.CITATIONS]
    check_kept(3, "one", lines, same and apart, f"memory-tree files {'equal' if same else 'DIFFER'},",
               f"tag_index versions {'differ' if apart else 'are EQUAL'},")
    # 4: a version only a removed worktree derived still leaves; the collector's memory-tree bytes differ again
    write_worktree("three")
    write_edit("three", tree_lib)
    dead = run_build("three")[2][ti.CITATIONS]
    held = read_holders(dead)
    run_git(root, "worktree", "remove", "--force", tops["three"])
    run_git(root, "worktree", "prune")
    run_build("two")
    write_edit("one", tree_lib)
    lines = run_build("one")[3]
    left = read_holders(dead)
    check_kept(4, "two", lines, held == list(LEDGERS) and not left,
               f"three's version in {len(held)} ledgers, then in {len(left)},")
    # 5: a kit that finds no memory-tree, and 6: one that lacks a module its registry names
    run_build("two")
    mt = pathlib.Path(tops["two"]) / mt_dir
    mt.rename(mt.with_name("moved"))
    check_refused(5, "memory-tree")
    mt.with_name("moved").rename(mt)
    run_build("two")
    write_files(pathlib.Path(tops["two"]), {module: None})
    check_refused(6, f"{tops['two']}/{module}")
    if not bad:
        say("each worktree kept the rows its own kit stores")
    return 1 if bad else 0


def run_positional_plant(root, top, plant, say, check) -> int:
    """S8's seven plants, PLAY-dOrderedCharter-47's forked-before plant, PLAY-dOrderedCharter-53's three
    per-line plants and PLAY-dOrderedCharter-48's two producer plants over the fixture's own lists. `check` runs the fixture's whole `check`, whose
    `positional` arm each plant moves; a plant of several steps returns 0 only when every step held. Every
    `positional` call reads the fixture's memory root, `memory` (PLAY-dOrderedCharter-72)."""
    import positional as pos
    kit, guide, mem = FIXTURE_KIT, "memory/guides/ALPHA.md", "memory"
    list_path = pos.derive_list_path(root, mem)

    def read_rows():
        return pos.read_list(root, list_path) or []
    if plant in ("positional-no-tree", "positional-absent"):  # PLAY-dOrderedCharter-78 S5
        gone = list_path.parent.glob("*") if plant == "positional-no-tree" else [list_path]
        write_commit(root, {p.relative_to(root).as_posix(): None for p in gone}, "the list removed")
        if plant == "positional-no-tree":
            list_path.parent.rmdir()
        return check()
    if plant == "positional-seed":
        write_commit(root, {POS_CODE: POS_MOD, "AGENTS.md": "# Charter\n\nsee HYGIENE check 5\n",
                            guide: GUIDE + f"\nsee {derive_cite(1)}, {derive_cite('2-3')} and {derive_cite(1)} again\n",
                            "memory/guides/BETA.md": f"# Beta\n\nread BUILD-METHOD M5, and {derive_cite(1)}\n",
                            "memory/project/positional-refs.txt": pos.derive_fixture_list(
                                "positional-refs", ["AGENTS.md\tHYGIENE check 5"])}, "citations")
        pos.run_seed(root, mem)
        want = {"AGENTS.md\tHYGIENE check 5", f"{guide}\t{derive_cite(1)}", f"{guide}\t{derive_cite('2-3')}",
                f"memory/guides/BETA.md\t{derive_cite(1)}", "memory/guides/BETA.md\tBUILD-METHOD M5"}
        got = read_rows()
        same = sorted(got) == sorted(want)
        say("seed: the list holds every expected row and no other" if same else f"seed: the list DIFFERS: {got}")
        again = pos.run_seed(root, mem)
        say(f"a second seed: rc={again}")
        rc = check()
        return 0 if same and again == 1 and rc == 0 else 1
    if plant in ("positional-new", "positional-stale", "positional-listed"):
        two = f" and {derive_cite(2)}"
        cited = GUIDE + f"\nsee {derive_cite(1)}" + (two if plant == "positional-stale" else "") + ", per BUILD-METHOD M5\n"
        write_commit(root, {POS_CODE: POS_MOD, guide: cited}, "citations")
        pos.run_seed(root, mem)
        if plant == "positional-listed":
            return check()
        if plant == "positional-new":
            write_files(root, {guide: cited + f"\nand {derive_cite(2)}, per BUILD-METHOD M9\n"})
            rc = check()
            write_files(root, {guide: cited})
            say(f"without the plants: rc={check()}")
            return rc
        before = len(read_rows())
        write_files(root, {guide: cited.replace(two, "")})
        rc1 = check()
        stale = rc1 == 1 and any(r.endswith(derive_cite(2)) for r in read_rows())
        say(f"removed: rc={rc1}, stale {'named' if stale else 'NOT named'}")
        pos.run_shrink(root, mem)
        after, rc2 = len(read_rows()), check()
        say(f"after shrink: {after - 1} rows, rc={rc2}")  # the M5 row aside
        write_files(root, {guide: cited.replace(two, f" and {derive_cite(3)}")})
        pos.run_shrink(root, mem)
        again, rc3 = len(read_rows()), check()
        say(f"a new citation planted: shrink left {again - 1} rows, rc={rc3}")
        return 0 if stale and after == before - 1 and rc2 == 0 and again == after and rc3 == 1 else 1
    if plant == "positional-symbol":
        cites = (("mod.py", "alpha"), ("mod.py", "Beta.gamma"), ("mod.py", "DELTA"), ("run.sh", "epsilon"),
                 ("app.js", "zeta"), ("app.js", "eta"))
        live = "".join(f"see `tools/corekit/{p}#{s}`\n" for p, s in cites)
        ghost = "tools/corekit/mod.py#ghost"
        others = f"\n<!-- usage: script:{ghost} -->\n\nescaped ``{ghost}``\n\nand `tools/corekit/kit.toml#ghost`\n"
        files = dict(POS_SYMBOLS, **{guide: GUIDE + "\n" + live + f"and `{ghost}`\n" + others,
                                    "memory/builds/x/record.md": f"`{ghost}`\n",
                                    "tools/corekit/extra.toml": f'purpose-source = "{ghost}"\n',
                                    "tools/corekit/cites.py": f'GHOST = "{ghost}"\n'})
        write_commit(root, files, "symbol citations")
        rc = check()
        write_files(root, {guide: GUIDE + "\n" + live + others})
        say(f"without the live ghost: rc={check()}")
        return rc
    if plant == "positional-pinned":
        write_commit(root, {POS_CODE: POS_MOD}, "the code")
        blob = run_git(root, "rev-parse", "--short=8", f"HEAD:{POS_CODE}").strip()
        commit = run_git(root, "rev-parse", "--short=8", "HEAD").strip()
        good = f"\nsee {derive_cite(2, blob)} and {derive_cite(3, commit)}\n"
        bad = f"\nand {derive_cite(1, '0' * 8)} and {derive_cite(9, blob)}\n"
        write_commit(root, {guide: GUIDE + good + bad, "memory/builds/x/record.md": f"{derive_cite(1, '0' * 8)}\n"},
                     "pins")
        rc = check()
        write_files(root, {guide: GUIDE + good})
        say(f"without the live bad pins: rc={check()}")
        return rc
    if plant in ("positional-log", "positional-log-listed"):  # TOOL-aScopedCheck-2: a saved prompt log is graded nowhere
        def run_named():
            """(the check's exit, the lines naming the log), its output echoed."""
            with contextlib.redirect_stdout(io.StringIO()) as out:
                rc = check()
            print(out.getvalue(), end="")
            return rc, [ln for ln in out.getvalue().split("\n") if LOG_PATH in ln]
        write_commit(root, {POS_CODE: POS_MOD, **derive_handoff_files(LOG_FAULTS)}, "a log and the files beside it")
        if plant == "positional-log":
            rc, named = run_named()
            say(f"the log named in {len(named)} lines")
            return rc
        logs = pos.read_prompt_logs(root, mem)
        pos.write_list(root, list_path, pos.read_file_line_rows(root, mem, logs) | pos.read_section_rows(root, logs)
                       | {f"{LOG_PATH}\t{derive_cite(1)}", f"{LOG_PATH}\tBUILD-METHOD M9"})
        rc1, named = run_named()
        noted = len(named) == 2 and all(ln.startswith("positional — listed log: ") for ln in named)
        pos.run_shrink(root, mem)
        rc2, kept = run_named()
        say(f"listed: rc={rc1}, the note {'printed' if noted else 'absent'}; "
            f"after shrink: rc={rc2}, the note {'printed' if kept else 'absent'}")
        return 0 if (rc1, noted, rc2, kept) == (0, True, 0, []) else 1
    if plant == "positional-line-break":  # TOOL-dGradedGrowth-3 S5: a record ends at a newline and nowhere else
        write_commit(root, {guide: GUIDE + "\nper BUILD-METHOD M1\u2028and HYGIENE check 2\n",
                            "memory/guides/BETA.md": "# Beta\n\nper BUILD-METHOD M3\rand HYGIENE check 4\n"},
                     "a Unicode break and a lone carriage return")
        return check()
    if plant == "positional-no-roles":  # TOOL-dGradedGrowth-3 S6: a saved prompt log, and no roles kit to read it through
        import policy_value
        files, found = derive_handoff_files(LOG_FAULTS), policy_value.resolve_kit_dir

        def resolve_without_roles(home, anchor, here):
            """`resolve_kit_dir` in an install that holds every kit but the roles kit."""
            if home == "roles":
                raise LookupError(f"no {home} kit holding {anchor} in this install: the plant refuses it")
            return found(home, anchor, here)
        write_commit(root, {POS_CODE: POS_MOD, **{p: files[p] for p in (BRIEF_PATH, FOLD_PATH)}}, "a brief and its fold")
        pos.run_seed(root, mem)
        ti.load_roles_lib.cache_clear()
        try:
            with unittest.mock.patch.object(policy_value, "resolve_kit_dir", resolve_without_roles):
                rc = check()
                say(f"the tree without a log: rc={rc}")
                if rc:
                    return 1
                write_commit(root, {LOG_PATH: files[LOG_PATH]}, "a saved prompt log")
                return check()
        finally:
            ti.load_roles_lib.cache_clear()
    record, cite = "memory/builds/x/build/record.md", "see x.py:{}\n"
    if plant == "positional-spec-revbump":  # PLAY-dOrderedCharter-55 S24: a spec added before the check, bumped after
        spec = "memory/builds/x/spec/spec.md"
        write_forked_record(root, kit, {spec: cite.format(1)})
        write_commit(root, {spec: cite.format(1) + cite.format(3)}, "the spec's rev bump cites a line")
        return check()
    if plant == "positional-archived":  # TOOL-aFlattenedSeed-4: archive/ is frozen as builds/ is
        write_forked_record(root, kit, {"memory/archive/x/record.md": cite.format(1)})
        return check()
    if plant == "positional-forked-return":  # TOOL-dGradedGrowth-12 S1: a grandfathered line at git's own number
        write_forked_record(root, kit, {record: "a line cut\rby a lone carriage return\n" + cite.format(1)})
        return check()
    if plant == "positional-grep-fails":  # TOOL-dGradedGrowth-12 S2: a grep git fails is no empty answer
        run_git(root, "config", "grep.threads", "none")  # git's own failure, and of `git grep` alone
        try:
            say(f"the section reader answered {len(read_positional(root))} rows")
        except ti.TagError as exc:
            say(f"the section reader refused: {exc}")
        return check()
    if plant == "positional-files":  # TOOL-aScopedCheck-1: a run over named files prints for them what the whole run does
        # both files sit under a producer pathspec, so the producers limb reads them too
        first, second, fresh = "skills/ONE.md", "skills/TWO.md", "memory/builds/x/build/new.md"
        role, directive = "skills/NEW.md", "- cite it by file:line\n"
        faults = (f"\nsee {derive_cite(2)}, per BUILD-METHOD M9\n\nand {derive_cite(1, '0' * 8)}\n\n"
                  "and `tools/corekit/mod.py#ghost`\n\n" + directive)
        stale = {f"memory/project/{name}.txt": pos.derive_fixture_list(name, [f"{p}\t{gone}" for p in (first, second)])
                 for name, gone in (("positional-refs", derive_cite(3)), ("positional-producers", "- a line it lost"))}
        # the check is landed, so an untracked record reaches blame
        write_commit(root, dict(POS_SYMBOLS, **stale, **{
            f"{kit}/positional.py": "# the check\n", POS_CODE: POS_MOD, first: "# One\n" + faults,
            second: "# Two\n" + faults}), "seven faults in each of two files")
        # the first file now matches an ignore rule and is tracked, which `git grep --untracked` alone passes over
        write_files(root, {".gitignore": "ONE.md\n"})

        def run_named(*names):
            """(the arm's exit over `names`, or over the whole tree with none, its lines), the output echoed."""
            files = pos.resolve_named_files(root, [root / n for n in names]) if names else None
            with contextlib.redirect_stdout(io.StringIO()) as out:
                rc = pos.run_check(root, kit, {"tags.positional": "shrink-only"}, files)
            print(out.getvalue(), end="")
            return rc, out.getvalue().split("\n")
        whole = [ln for ln in run_named()[1] if first in ln]
        rc1, lines = run_named(first)
        got, other = [ln for ln in lines if first in ln], sum(second in ln for ln in lines)
        say(f"the named run: rc={rc1}, " + (f"the red lines the whole run gives that file, {len(got)} of {len(whole)}"
                                            if got == whole else f"its lines DIFFER from the whole run's: {got}")
            + f"; the second file named in {other}")
        write_files(root, {fresh: f"see {derive_cite(1)}\n", role: f"# New\n\n{directive}"})
        rc2, lines = run_named(fresh, role)
        read, told = (any(ln.startswith(f"tags: positional · {red}") for ln in lines) for red in (
            f"unlisted · {fresh} · {derive_cite(1)}", f"producer · {role}:3 · {directive.strip()}"))
        say(f"the untracked files: rc={rc2}, the record's citation {'unlisted' if read else 'NOT unlisted'}, "
            f"the producer line {'red' if told else 'NOT red'}")
        rc3, _lines = run_named(POS_CODE)  # no Markdown is named, so the section reader is given no path
        say(f"the code file alone: rc={rc3}")
        # each name is one the resolver must refuse; the deleted file, still tracked, is caught by `is_file` alone
        ignored, outside, accepted = "memory/ONE.md", top / "outside.md", []
        write_files(root, {ignored: "ignored\n", outside: "outside\n", second: None})
        names = ("no-such.md", "skills", ignored, outside, second)
        for name in names:
            with contextlib.suppress(ti.TagError):
                pos.resolve_named_files(root, [root / name])
                accepted.append(str(name))
        say(f"the bad names refused: {len(names) - len(accepted)} of {len(names)}" + "".join(
            f"; ACCEPTED {name}" for name in accepted))
        return 0 if (rc1, rc2, rc3, other, len(got)) == (1, 1, 0, 0, 7) and got == whole and read and told \
            and not accepted else 1
    if plant == "positional-bulk-move":  # PLAY-dOrderedCharter-55 S25: three records moved, a line edited in each
        filler = "".join(f"a line of record {{n}} that the move keeps, the {w}\n" for w in
                         ("first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth"))
        old = {n: filler.format(n=n) + cite.format(1) + cite.format(2) for n in (1, 2, 3)}
        write_forked_record(root, kit, {f"memory/builds/x/build/r{n}.md": t for n, t in old.items()})
        moved = {f"memory/builds/x/build/r{n}.md": None for n in old}
        moved.update({f"memory/builds/x/reviews/r{n}.md": t.replace(cite.format(2), cite.format(4 + n))
                      for n, t in old.items()})
        write_commit(root, moved, "three records moved, a line edited in each")
        return check()
    if plant in ("positional-edited-after", "positional-renamed-after", "positional-uncommitted"):
        # PLAY-dOrderedCharter-53 S4: the pre-fork record edited, renamed, or edited and left uncommitted after the merge
        write_forked_record(root, kit, {record: cite.format(1)})
        if plant == "positional-renamed-after":
            run_git(root, "mv", record, "memory/builds/x/build/moved.md")
            write_commit(root, {}, "the record renamed after the merge")
            return check()
        appended = {record: cite.format(1) + cite.format(3)}
        if plant == "positional-uncommitted":
            write_files(root, appended)
        else:
            write_commit(root, appended, "a citation appended after the merge")
        return check()
    if plant == "positional-forked-before":  # PLAY-dOrderedCharter-47 S4: a branch forked before the check lands
        after = "memory/builds/x/build/after.md"
        write_forked_record(root, kit, {record: cite.format(1)})
        rc1 = check()
        write_commit(root, {after: cite.format(2)}, "a record after the merge")
        rc2 = check()
        write_commit(root, {after: None}, "the post-merge record removed")
        run_git(root, "checkout", "-q", "side")  # moved on its own branch, so its add is not the check's either
        write_commit(root, {record: None, instruction_units.derive_tool_rel("notes.md"): cite.format(1)},
                     "the record moved outside the records")
        run_git(root, "checkout", "-q", "main")
        run_git(root, "merge", "-q", "--no-ff", "side", "-m", "the move merged")
        rc3 = check()
        say(f"the pre-fork record: rc={rc1}; a record after the merge: rc={rc2}; "
            f"the pre-fork record moved under tools: rc={rc3}")
        return 0 if (rc1, rc2, rc3) == (0, 1, 1) else 1
    if plant in ("positional-producer-new", "positional-producer-stale"):  # PLAY-dOrderedCharter-48 S5
        role = instruction_units.derive_tool_rel("roles", "agents", "gov-x.agent.md")
        write_commit(root, {role: "# gov-x\n\n- cite it by file:line\n"}, "a role source")
        if plant == "positional-producer-new":
            rc = check()
            write_files(root, {role: "# gov-x\n\n- cite it by `path#symbol`, never by file:line\n"})
            say(f"re-pointed to a stable form: rc={check()}")
            return rc
        seeded = pos.run_producers(root, kit, mem, seed=True)
        rc1, again = check(), pos.run_producers(root, kit, mem, seed=True)
        write_files(root, {role: "# gov-x\n\n- cite it by `path#symbol`\n"})
        rc2 = check()
        say(f"kept: rc={rc1}; a second seed: rc={again}; the kept line re-pointed: rc={rc2}")
        return 0 if (seeded, rc1, again, rc2) == (0, 0, 1, 1) else 1
    # positional-pin: the unlisted citation re-pinned, and a file outside the repository refused
    write_commit(root, {POS_CODE: POS_MOD, guide: GUIDE + f"\nsee {derive_cite(2)}\n"}, "a citation")
    blob = run_git(root, "rev-parse", "--short=8", f"HEAD:{POS_CODE}").strip()
    pinned = pos.run_pin(root, mem, root / guide)
    text = (root / guide).read_text(encoding="utf-8")
    rc = check()
    ok = pinned == 0 and derive_cite(2, blob) in text and derive_cite(2) + "\n" not in text and rc == 0
    say(f"pin {'rewrote the citation to the blob at HEAD' if ok else 'did NOT rewrite the citation'}; check: rc={rc}")
    outside = top / "outside.md"
    outside.write_text(f"see {derive_cite(2)}\n", encoding="utf-8")
    out_rc = pos.run_pin(root, mem, outside)
    kept = outside.read_text(encoding="utf-8") == f"see {derive_cite(2)}\n"
    say(f"pin outside the repository: rc={out_rc}, {'nothing written' if kept else 'the file WRITTEN'}")
    return 0 if ok and out_rc == 1 and kept else 1


#: TOOL-dTotalRecall-20 §4 "The anchors verb": a heading already carrying an authored `[<tag>] `, and the two
#: marker lines of a generated region, whose headings a writer re-renders and so are never tagged
AUTHORED_TAG_RE = re.compile(r"\[[^\]\s]+\] ")
GEN_REGION_RE = re.compile(r"<!-- (/?)gen:(\S+) -->")


def print_heading_anchors(path) -> int:
    """`anchors <path>` (TOOL-dTotalRecall-20 §4): one `tags: anchor <line> <anchor>` line per unfenced `##`
    heading of the file at `path` outside a generated region whose text opens no `[<tag>] `, its anchor the
    one `derive_anchor` gives it with one `seen` set, seeded with the authored `[section.<seg>]` tags'
    anchors (TOOL-dTotalRecall-43 S44), over every unfenced `##` heading in document order, as
    `extract_doc` walks them, so a repeated heading takes `-2` and `-3`. It opens no index and reads no
    policy key. Exit 0, or 2 with a `tags: refused` line where the path does not read."""
    try:
        text = pathlib.Path(path or "").read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"tags: refused · anchors {path}: {exc}", file=sys.stderr)
        return 2
    # TOOL-dTotalRecall-43 S44: the authored tags' anchors seed `seen` before any heading derives one
    seen = ti.read_authored_anchors(line[3:].strip() for _n, line in ti.scan_unfenced(text) if line.startswith("## "))
    region = None
    for n, line in ti.scan_unfenced(text):
        hit = GEN_REGION_RE.fullmatch(line.strip())
        if hit and region is None and not hit[1]:
            region = hit[2]
        elif hit and hit[1] and hit[2] == region:
            region = None
        if not line.startswith("## "):
            continue
        head = line[3:].strip()
        anchor = ti.derive_anchor(head, seen)
        if anchor and region is None and not AUTHORED_TAG_RE.match(head):
            print(f"tags: anchor {n} {anchor}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="gov_tag.py", description="the tag resolver (gov tag)")
    ap.add_argument("verb", nargs="?", choices=("show", "where", "refs", "check", "bundle", "anchors", "namespaces"))
    ap.add_argument("address", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--base")
    ap.add_argument("--inline", action="store_true", help="bundle: inline each row's content under --bytes")
    ap.add_argument("--bytes", type=int, dest="nbytes", metavar="N", help="bundle: the byte budget --inline fills")
    ap.add_argument("--under", metavar="DIR", help="bundle: list one folded group's rows unfolded")
    ap.add_argument("--only", choices=("type-registered", "target-resolves"), help="check: run one edge arm alone")
    ap.add_argument("--rebuild", action="store_true")
    ap.add_argument("--gc", action="store_true")
    ap.add_argument("--list-positional", action="store_true")
    ap.add_argument("--fixture", action="store_true")
    ap.add_argument("--plant", default="none")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    a = ap.parse_args(argv)
    sets = {}
    for item in a.set:
        key, eq, value = item.partition("=")
        if not eq:
            ap.error(f"--set takes <key>=<value>, not {item}")
        sets[key] = value
    if sets and not a.fixture:
        print("tags: --set is honoured under --fixture only", file=sys.stderr)
        return 2
    try:
        if a.fixture:
            return run_fixture(a.plant, sets)
        if a.verb == "anchors":
            return print_heading_anchors(a.address)
        if a.verb == "namespaces":
            if not a.json:
                ap.error("namespaces prints JSON alone: pass --json")
            print(json.dumps(ti.read_namespaces(KIT_DIR / "namespaces.toml")))
            return 0
        root = resolve_repo_root()
        if a.list_positional:
            for row in read_positional(root):
                print(row)
            return 0
        if a.gc:
            return run_gc(root, derive_kit_rel(root))
        if a.rebuild:
            remove_index(root)
            run_kit_verb(root, "rebuild", None, sets={})
            return 0
        if not a.verb:
            ap.error("a verb, --rebuild, --gc, --list-positional or --fixture")
        if (a.inline or a.nbytes is not None or a.under) and a.verb != "bundle" or a.only and a.verb != "check":
            ap.error("--inline, --bytes and --under are bundle's flags, --only is check's")
        opts = {"inline": a.inline, "nbytes": a.nbytes, "under": a.under, "only": a.only}
        return run_kit_verb(root, a.verb, a.address, sets={}, as_json=a.json, base=a.base, opts=opts)
    except PolicyRefused as exc:
        print(f"tags: refused · {exc.key} · {exc.line}", file=sys.stderr)
        return 2
    except ti.TagError as exc:
        print(f"tags: refused · {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

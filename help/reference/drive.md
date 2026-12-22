<!-- gov:rendered from tools/playbook/references.toml doc.reference.drive; edit the registry, not this page -->
<!-- unit: unit.drive-table -->
# Drive

## `drive.start.main`
<!-- usage: drive:drive.start.main e30d9df2 -->
a new task from the owner; a resumed or compacted session, which re-reads its card before it acts; another harness without gov's hooks, which writes no card, so the kickoff runs by hand; a build is requested: it runs unattended by default, its committed README at BASE being the mandate; only when the owner asks to attend a build; an `intake` message read at an item boundary, framed for the role its `for:` line names

```text
/session-kickoff
/unattended <slug>
/build
python <prefix>/roles/handoff.py render --role gov-prompt-writer --build <slug> --for <role> --input question=<the message body> --part pointer
```

## `drive.bookkeeping.main`
<!-- usage: drive:drive.bookkeeping.main b3bdaf92 -->
a record, an index or the run state changed

```text
python <prefix>/memory-tree/gen_build_index.py --write
```

## `drive.research.gov-researcher`
<!-- usage: drive:drive.research.gov-researcher 73e64b8b -->
a design choosing between candidates no seam decides

```text
python <prefix>/memory-recall/query.py "<question>" --terms "<8-14 words>"
```

## `drive.handoff.main`
<!-- usage: drive:drive.handoff.main fc91ca9e -->
work leaving this session for another; a unit's work is offered with unit_holder.py offer instead

```text
python <prefix>/roles/handoff.py send --to build:<slug> --build <slug> --for <role> --input question=<file>
```

## `drive.orient.gov-orienter`
<!-- usage: drive:drive.orient.gov-orienter 23129e9e -->
once per session, before the first unit opens

```text
/session-kickoff
```

## `drive.reuse.gov-reuse-scout`
<!-- usage: drive:drive.reuse.gov-reuse-scout e3e223b6 -->
a new behaviour about to be designed

```text
python <prefix>/codebase-map/house_index.py
```

## `drive.spec-write.gov-spec-writer`
<!-- usage: drive:drive.spec-write.gov-spec-writer a5fa7dbf -->
a build whose units lack a spec or hold a thin one

```text
Workflow <prefix>/workflows/unattended-build.js
```

## `drive.spec-review.gov-reviewer`
<!-- usage: drive:drive.spec-review.gov-reviewer 0f65719a -->
a spec audit the build or its project declares

```text
Workflow <prefix>/workflows/tier2-review.js
```

## `drive.spec-review.gov-skeptic`
<!-- usage: drive:drive.spec-review.gov-skeptic 747de422 -->
a finding handed on to refute

```text
Workflow <prefix>/workflows/tier2-review.js
```

## `drive.build.gov-builder`
<!-- usage: drive:drive.build.gov-builder 34b53236 -->
a unit whose spec is READY

```text
python <prefix>/roles/handoff.py render --role gov-builder --build <slug> --unit <id> --part pointer
```

## `drive.closing-review.main`
<!-- usage: drive:drive.closing-review.main 89580cd5 -->
before any review, for the bug classes a diff can hit

```text
python <prefix>/memory-tree/gotchas.py --for-diff <base>..<head>
```

## `drive.closing-review.gov-reviewer`
<!-- usage: drive:drive.closing-review.gov-reviewer 48bb388b -->
the last unit terminal, over the cumulative diff

```text
Workflow <prefix>/workflows/tier2-review.js
```

## `drive.closing-review.gov-synthesizer`
<!-- usage: drive:drive.closing-review.gov-synthesizer 58df15ea -->
the verified findings, merged into one report

```text
Workflow <prefix>/workflows/tier2-review.js
```

## `drive.gate-bar.main`
<!-- usage: drive:drive.gate-bar.main e3f03708 -->
the close or the push boundary: the pre-push hook runs the full bar

```text
bash <prefix>/push-main.sh
```

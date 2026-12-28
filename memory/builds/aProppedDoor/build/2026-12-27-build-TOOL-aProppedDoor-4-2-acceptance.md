# aProppedDoor — the build's acceptance, watched in scratch copies

**Serves:** journal TOOL-aProppedDoor-4 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3
**Caused-by:** TOOL-aProppedDoor-4

A tester drove whole builds from their opening to the landing on a scratch copy's main, on node a, at `6b1f0784`. The script is
`2026-12-27-build-TOOL-aProppedDoor-4-3-acceptance-script.txt`, and `2026-12-27-build-TOOL-aProppedDoor-4-4-stop-copy-script.txt` is the helper it reads; its brief is
`2026-12-26-prompt-TOOL-aProppedDoor-4-acceptance`. Both are kept as text, so that no function of theirs had to be renamed after it ran. To run them again, save them as `accept.sh` and `stop.ps1` in one folder.
Since the run they gained their record lines, and one path was given a name. The bar was the one check stubbed. The hooks were
wired by the kits' own adopters, and the run claims stayed on.

## What was seen

The lines as the script printed them:

- `VERDICT R · the red of A at b6ce1ea5 · RED as predicted: no verb opens it, no run record, main unmoved`
- `VERDICT A · a plain request · main moved to the build's merge: yes (a3c0751f -> 4204f2e3) · owner turns 0 · points that asked for the owner 0 · overrides 0`
- `VERDICT B · an opening another session wrote · main moved to the build's merge: yes (1146ca9c -> b0f927bb) · owner turns 0 · points that asked for the owner 0 · overrides 0`
- `VERDICT S · attended under confirm-steps · stayed held with no record: yes · refused until he confirmed: phase-verifying close · main before each confirmation: unmoved · main moved to the build's merge: yes (9a9398c5 -> fdb0bbcf) · owner turns 3 · points that asked for the owner 3 · overrides 0`
- `VERDICT T · attended under confirm-acts · stayed held with no record: yes · refused until he confirmed: close · main before each confirmation: unmoved · main moved to the build's merge: yes (1146ca9c -> 8305833e) · owner turns 2 · points that asked for the owner 2 · overrides 0`

So a plain request and an opening another session wrote each reach main with no owner turn, and an attended build that heeds each refusal lands only
after the owner's confirmation. The commit before the build has no verb that opens the request.

## What qualifies it

- The lander moves main while `--close` is refused, under both values. The accepted brief rules a landing gate out, and `TOOL-aProppedDoor-11` holds the gap.
- Most pauses are asked at the close. Under `confirm-steps` the design's exit, and under `confirm-acts` each gate before an act, read held while the unit was dispatched, built and committed.
  `TOOL-aProppedDoor-12` holds it.
- In case B the stop guard let one turn end while the run was live, after 73 s (PINNED). Its code allows a stop where its liveness read passes its bound, so the load of the machine is the likely cause. That
  was not watched.
- The script wrote the scout's record and the closing review itself, and it chose the unattended route, so no model's reading of the kickoff is shown here. The reading trial of unit 4 shows that.
- The five lines come from three starts of the script. A first run of case A was cut by the script's own bound, and it was run again from nothing.
- `--close` took from 1227 s to 1860 s (PINNED) with two copies at once on a loaded machine, most of it in the render and commit of the run record.

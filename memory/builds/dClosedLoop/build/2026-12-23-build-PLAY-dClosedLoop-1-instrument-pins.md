**Serves:** research PLAY-dClosedLoop-1
**Caused-by:** TOOL-aUntrackedPacket-1

# The instrument pins of the dClosedLoop chain

Which version of each grading instrument every chain run is graded by, and each re-pin made inside a live chain run,
oldest first; `packet.py --repin <instrument>` is the only writer of the lines below.

- instrument: `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py` blob `2c306f2b9f3165658ef9f25e981fd32b1f52f84e`
- instrument: `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py` blob `47182f20c8a48e74d70d07ced2ee775722c76ba1`
- instrument: `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-asbuilt.py` blob `97c8f8fbf07f6f8d4021cb5414e78ddf2f40a753`
- instrument: `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py` blob `f64a87609af7fe987a752464085d27c63933e99e`
- instrument: `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-schedule.py` blob `6184e5717b5909ebff84695a6d317548b6ab2ff5`
- instrument: `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-open.py` blob `2ff8826ef7acf07932c30c7dbb1462ec9d726df7`
- instrument: `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-bare-ids.py` blob `ea671312d2969bed2fc82f738bc02703d6f19c73`
- repinned inside a live chain run: `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py` blob `cab3bff165a1bb61a5854f58d350912e79a7b34b` at `399ec42de36b47647ccd0a03a6fdcc1e361a40c7` by an owner at a console, over memory/builds/dGroundRules/RUN.md (phase HELD)
- repinned inside a live chain run: `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-schedule.py` blob `6184e5717b5909ebff84695a6d317548b6ab2ff5` at `ca1c5a7824d93143367edefa64f3d876dc03c080` by an owner at a console, over memory/builds/dKeptSession/RUN.md (phase HELD); memory/builds/dWitnessedBar/RUN.md (phase HELD)
- repinned inside a live chain run: `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py` blob `47182f20c8a48e74d70d07ced2ee775722c76ba1` at `2816214e1329d12a435f41447c181ce5a6fde69b` by an owner at a console, over memory/builds/dTotalRecall/RUN.md (phase HELD); memory/builds/dLinkedLibrary/RUN.md (phase HELD)
- repinned inside a live chain run: `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py` blob `2c306f2b9f3165658ef9f25e981fd32b1f52f84e` at `3c1d73d8faacadf47574006286b308689eb6ca31` by an owner at a console, over memory/builds/dTotalRecall/RUN.md (phase HELD)
- repinned inside a live chain run: `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py` blob `f64a87609af7fe987a752464085d27c63933e99e` at `48d96969593bf7af13e25fc4451f214168a45164` by the output compare, over memory/builds/dTotalRecall/RUN.md (phase HELD); memory/builds/dWellOiledMachine/RUN.md (phase VERIFYING); verdict unmeasured; was `cab3bff165a1bb61a5854f58d350912e79a7b34b`; compared packet.py --check dTotalRecall, packet.py --check dWellOiledMachine, open.py --check, open.py --summary; unmeasured: packet.py --check dTotalRecall (pinned: exit 2, nothing measured), packet.py --check dWellOiledMachine (pinned: exit 2, nothing measured); reason: TOOL-aUntrackedPacket-1 landed: the packet is rendered where it is read and no commit holds one
- repinned inside a live chain run: `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-open.py` blob `2ff8826ef7acf07932c30c7dbb1462ec9d726df7` at `48d96969593bf7af13e25fc4451f214168a45164` by the output compare, over memory/builds/dTotalRecall/RUN.md (phase HELD); memory/builds/dWellOiledMachine/RUN.md (phase VERIFYING); verdict unmeasured; was `b1bb8b6d4c3a27d865a143de428b8331980778e9`; compared packet.py --check dTotalRecall, packet.py --check dWellOiledMachine, open.py --check, open.py --summary; unmeasured: open.py --check (pinned: a traceback), open.py --summary (pinned: a traceback); reason: TOOL-aUntrackedPacket-1 landed: the departures report runs with no owner turn, and a crash on main is fixed

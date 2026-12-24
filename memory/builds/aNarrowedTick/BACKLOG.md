# aNarrowedTick — asks

## Asks
- TOOL-aNarrowedTick-3 · filed 2026-12-23 · A SCOPED START STILL TAKES ABOUT A MINUTE ON A LOADED NODE. run.py starts the named build alone, and the tick under it took 61 to 71 s in four dry runs at full machine load (PINNED 2026-12-23), 49 s of the 61 in one driver call, --lease status build. A trace of that call shows no single slow step: it is dozens of process starts of about a second each · accept the call starts fewer processes, and a real start on a node with a second live build answers inside a minute
- TOOL-aNarrowedTick-4 · filed 2026-12-23 · THE TICK OWN RAISES CARRY NO SESSION ID. resume-tick.sh runs owner_items.py raise restarts and decide with none, and the driver then writes no mail for want of a session id, so under a scheduled tick the restart-limit item reaches nobody. run_session_stop already names absent for its own call · accept a tick started with no session id posts the restarts item, and the decide pass posts what it owes
- TOOL-aNarrowedTick-5 · filed 2026-12-23 · THE FLEET TAG IS READ FROM THE WORKING FOLDER FIRST. resolve_fleet_tag of tools/unattended/lib-unattended.sh finds the playbook kit relative to the folder it runs in before its own install, so a tick started from another checkout reads that checkout registry · accept the tag comes from the install the script belongs to, from any working folder
- TOOL-aNarrowedTick-6 · filed 2026-12-23 · THE DRIVER PRINTS THE REMOTE URL WITH ITS CREDENTIAL. A failed fetch ends the driver output with git own line, a password in the URL included, and the tick prints it on standard output and in its beat line. The health log no longer holds it since TOOL-aNarrowedTick-2 · accept a planted credential in the remote URL reaches no output line of the driver or the tick
- TOOL-aNarrowedTick-7 · filed 2026-12-23 · THE OWNER FIXTURES CANNOT HOLD THEIR CEILING ON A LOADED NODE. The five stopped cases of owner_fixture.py summed 3090 s at full load against the 1200 s ceiling of the leg (PINNED 2026-12-23), and the leg was not run whole · accept the held leg runs once on a quiet node and either fits its ceiling or has the slow cases split out

## Dispositions
- KEEP · TOOL-aNarrowedTick-3 · carried open past this build's close: it stands outside the two asks this build answers
- SEV · TOOL-aNarrowedTick-3 · MED · the owner waits, and no wrong build is started
- CLOSED · TOOL-aNarrowedTick-4 · by TOOL-dMendedMail-9 · the tick hands GOV_MAIL_SENDER=node to the restarts raise and to the decide pass, so both post with no session id; its AC4 and AC5 observe the two
- SEV · TOOL-aNarrowedTick-4 · HIGH · a build that spent its restarts tells no owner
- KEEP · TOOL-aNarrowedTick-5 · carried open past this build's close: it stands outside the two asks this build answers
- SEV · TOOL-aNarrowedTick-5 · LOW · both checkouts normally hold one registry
- KEEP · TOOL-aNarrowedTick-6 · carried open past this build's close: it stands outside the two asks this build answers
- SEV · TOOL-aNarrowedTick-6 · MED · only a remote whose URL holds a credential is affected
- KEEP · TOOL-aNarrowedTick-7 · carried open past this build's close: it stands outside the two asks this build answers
- SEV · TOOL-aNarrowedTick-7 · MED · a held suite, so no boundary runs it

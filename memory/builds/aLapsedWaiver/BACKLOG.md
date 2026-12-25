# aLapsedWaiver — asks

## Asks
- TOOL-aLapsedWaiver-4 · filed 2026-12-25 · HAND THE REMOTE TO THE GOV-FIRST WALK. In a clone with two remotes, no `GOV_REMOTE` and the govkit deployer beside the lander, `push-main.sh --prepare` is refused. It detaches HEAD and starts the gov-first walk, whose upgrade steps run in the clean environment of `build_step_env` in `tools/govkit/upgrade_steps.py`. That environment drops `GOV_REMOTE`, so a witness that asks the remote ladder is told to choose a remote. Found by the fix pass of TOOL-aLapsedWaiver-2, which hands the remote to the merge and the regeneration and left the walk alone. This repository has one remote and does not meet it · accept in such a clone `--prepare` walks the steps and prepares the merge, and an arm holds it

## Dispositions
- SEV · TOOL-aLapsedWaiver-4 · LOW · it refuses loudly, names the variable, and needs two remotes beside a deployer
- KEEP · TOOL-aLapsedWaiver-4 · older than this build and outside its scope, so it stays open past the build's close

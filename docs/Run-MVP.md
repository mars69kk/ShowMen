# Run the mock-first MVP (T01/T03/T04/T06/T07/T08/T09)
This is simulated fixture execution, not a physical demo. No robot motion backend is enabled. No Node, sudo, Antigravity or hardware needed.

From Ubuntu WSL inside the project:
    uv sync --extra vision
    uv run pytest -q
    uv run uvicorn ingenuity.app:app --host 127.0.0.1 --port 8000

Open http://localhost:8000. Reset fixture, save draft, confirm, run. Gold: select Gold and explicitly enable simulated hook. Silver: attached handle. Bronze: run, judge moves blue while parked, reconcile/resume, run again. No-tool should terminate unresolved. Logs in ignored run-logs/. Each process starts a new mock session; no cross-restart physical recovery.

## Optional Gemini
Use the authorized account at https://aistudio.google.com/apikey; do not share or commit key. In same WSL shell:
    uv sync --extra gemini
    read -rsp "Gemini key: " GEMINI_API_KEY; echo
    export GEMINI_API_KEY
    uv run --extra gemini python -m ingenuity.gemini

Select the exact eligible model ID from account access and organizer confirmation:
    export GEMINI_HYDROGEN_MODEL='REPLACE_WITH_VERIFIED_ID'
    # optionally export GEMINI_CARBON_MODEL='REPLACE_WITH_VERIFIED_ID'
    uv run --extra gemini python -m ingenuity.gemini
    INGENUITY_GEMINI=1 uv run --extra gemini uvicorn ingenuity.app:app --host 127.0.0.1 --port 8000

Gemini selects a candidate index only, never a motion coordinate. Photo extraction uses structured output with explicit human confirmation; no silent mock substitution if model inference fails. Model access is unverified here. Only approved photo content should leave the machine.

## RUA station (read-only only)
https://pypi.org/project/hebbian-rua/0.1.11/ publishes CPython >=3.12/glibc >=2.39 Linux x86_64 wheels.
https://github.com/Hebbian-Robotics/rua/blob/main/examples/python/README.md documents StationClient.state() with arm disabled.
On an existing compatible, disabled station under operator approval:
    uv sync --extra rua
    uv run --extra rua python -m ingenuity.rua_probe
    uv run --extra rua rua --help

Set HEBBIAN_STATION_URL locally only if required by station operator. This probe does not acquire a lease or enable the robot. RUA motion execution and independent physical camera verification remain unimplemented pending local calibrated skills, actual SDK/station verification and operator validation. Do not run upstream auto-enable examples. No competition physical eligibility claim until verified.

## Evidence
CI covers simulated fixture paths, unknown execution, stale observations, model rejection, stop and API. No actual physical results, camera accuracy, real model access, browser automation or lockfile verified yet. Dependency versions are pinned at direct dependency level; run uv lock locally and review lock before committing. Mock fixture is symbolic rather than physics simulation; no simulated motion geometry.

## Independent camera-frame verification and RUA compile-only
An operator can capture a frame from the existing RUA station (arm parked, no lease acquired by this command):
    mkdir -p local-calibration
    uv run --extra rua rua camera list
    uv run --extra rua rua camera snapshot overhead --out local-calibration/actual.jpg

Replace overhead with the actual configured camera name. Use a local JSON calibration with actual image width/height and non-overlapping left/middle/right rectangles [x0,y0,x1,y1]. Use a separate goal JSON with three distinct colors. These files are local and excluded from Git.
    uv run --extra vision python -m ingenuity.vision local-calibration/actual.jpg local-calibration/roi.json local-calibration/goal.json

The offline verifier reports color match, mismatch or unknown and deliberately does not claim physical completion or image freshness. Validate color thresholds under actual lighting.

To compile an existing, operator-prepared station-native ActionSequenceRequest JSON:
    uv run --extra rua python -m ingenuity.rua_compile local-calibration/skill.json local-calibration/compiled.json

This uses the documented StationClient.compile_action_sequence and ProgramCompiled contracts: https://github.com/Hebbian-Robotics/rua/blob/main/docs/control-model.md . No lease or motion. The artifact is for local inspection; no default coordinates are provided. Real execution still requires operator-approved geometry and station checks, supervised RUA dispatch, fresh observations and actual test evidence.

For the experimental separate operator-supervised direct-task bridge, see [Supervised-Direct.md](Supervised-Direct.md). It is not the mock graph's physical backend and is not validated on hardware.

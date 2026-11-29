# Run the mock-first MVP (T01/T03/T04/T06/T07/T08/T09)
This is simulated fixture execution, not a physical demo. No robot motion backend is enabled. No Node, sudo, Antigravity or hardware needed.

From Ubuntu WSL inside the project:
    uv sync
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

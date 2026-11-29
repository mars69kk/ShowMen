# Operator-supervised physical direct-task bridge (experimental)
Physical operation is not validated. This separate CLI is not the mock Workbench and never enables the arm or creates default motion. It is a possible Bronze integration path only, not a Gold or Silver implementation. Actual RUA SDK contracts reviewed against release source commit 23d18db526adbd965adf64425ac27c6a8aeabe7f. Actual station and model access are not available in this development session.

Prerequisites: local operator, existing calibrated single-arm RUA station, verified camera timestamps/lighting, known start pose, power cutoff, clear swept volume, actual independently reviewed station-native ActionSequenceRequest sequence(s), matching physical arrangement, approved Gemini account. Do not use arbitrary sample joint coordinates. Never use the tool without local review and supervision. No physical commands in CI.

## Local manifest
All inputs and outputs must be inside ignored local-calibration/. Create a local manifest with these fields (not a ready-to-run configuration):
- operator: named local operator
- calibration_id: current local calibration identifier
- camera: actual RUA camera name
- goal: left/middle/right distinct blue/yellow/green colors, operator confirmed
- sequences: 1–4 objects, each with sequence_id, source (relative local-calibration/... path), sha256 (sha256sum of exact reviewed JSON), description (scene and effect of the reviewed direct task), strategy: direct.

Every sequence must be a complete locally validated direct task for the specified goal, not model-generated commands. The goal photo can be interpreted in the Workbench first; the operator must explicitly copy the confirmed goal into the local manifest. Supply a locally calibrated ROI JSON as described in Run-MVP.md.

## Readiness and compilation
    uv sync --extra rua --extra gemini --extra vision
    uv run --extra rua python -m ingenuity.rua_probe

Set the locally authorized Gemini key and verified model IDs. Only run the next command on an existing operator-enabled, stationary station with clear interlocks and no existing lease. The default mode requires explicit approval of cloud image transmission, calls Gemini to select a reviewed direct-task sequence, then compiles without dispatch:
    uv run --extra rua --extra gemini --extra vision python -m ingenuity.physical local-calibration/manifest.json local-calibration/roi.json

The compiler is not a proof of physical safety. Operator must inspect artifact and actual geometry, validate station version and camera freshness, and perform manual rehearsal before considering dispatch. An opt-in execution flag exists only for locally approved testing; do not use it until the named operator explicitly authorizes the physical session. The CLI asks for interactive approval, takes a non-stealing lease with required camera, checks state and revision, journals intent before dispatch, and never automatically replays. It obtains a fresh post-run frame, independently compares slot colors, and requires operator confirmation. A missing/failed/unknown result leaves a persistent latch. Resolve it with local station records and documented operator recovery; do not bypass it or replay the uncertain action. Software cancellation is best-effort and not an E-stop.

Physical verification is untested; color thresholds and camera time synchronization must be validated at station. The simulator graph, software stop UI and physical CLI are intentionally separate; UI cannot command robot. No claim of physical completion or eligibility until actual authorized run succeeds.

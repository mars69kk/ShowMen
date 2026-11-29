# Product requirements v0.3
## Users and jobs
Operator/collaborator: show a desired assembly, confirm the interpreted goal, watch execution, pause/stop and understand what succeeded. Engineer: inspect scene, graph, selected model, tool registry, evidence, calibration and failures; test in simulation. Modes share state and do not grant permissions.

## Competition user journey
1. Show a photo or supported demonstration; Gemini converts it to a stable goal (e.g. blue/yellow/green slots). User confirms goal.
2. Observe live workspace. Directly accessible components can be picked and placed. Yellow sits in a sliding carrier outside direct grasp but within a validated tool-assisted retrieval geometry.
3. Model selects a rounded detachable hook from available tools without a hardcoded colour-to-tool rule. Executor checks reach, tool geometry and preconditions; acquires, engages, pulls, verifies, returns tool, grasps component and places it.
4. Independent vision compares all slots with the confirmed goal. If a judge changes a supported location while robot parked and dispatch inhibited, reobserve and replan; correct if feasible. Otherwise request assistance.

| ID | Priority | Requirement | Acceptance |
|---|---|---|---|
| R01 | P0 | RUA + Gemini integration | Actual model response and RUA execution trace; no mock presented as physical |
| R02 | P0 | Teach once | Structured target slots retained across new observations; confirmation visible |
| R03 | P0 | Observe | Fresh image plus robot state/revisions; stale or missing observations block movement |
| R04 | P0 | Baseline direct execution | Calibrated pick/place, verified outcome; aim 9/10 in rehearsal |
| R05 | P0 | Independent verification | Compare deterministic slot occupancy/colour; missing/ambiguous result cannot pass |
| R06 | P0 | Stop and reconcile | Dispatch inhibited; no motion retries after timeout; operator-authorized resume only |
| R07 | P1 | Detached tool retrieval | Model selects feasible hook approach; acquire/use/return tool verified; aim 4/5 |
| R08 | P1 | Resourceful alternative | Direct vs blocked scene yields appropriate choice; missing suitable tool produces unresolved state |
| R09 | P1 | ReWork | Detect a wrong or displaced block and correct within validated limits; aim 4/5 |
| R10 | P1 | Adaptive graph | Deterministic routing, Hydrogen/Carbon selectable, escalation trace and bounded budgets |
| R11 | P1 | Workbench | One screen with input, camera, goal vs observed, task status, pause/stop, simple graph |
| R12 | P2 | Extra multimodal UI | PTT voice, spoken responses, video upload, annotation if already feasible |

## Product horizon (not today's acceptance)
General-purpose desktop workbench, calm collaborator and expandable engineer view; natural voice with push-to-talk fallback, live/video-file teaching, photo upload/capture/annotation, digital and later physical pointing, hands-free operation, approved reusable workflows and skills, simulation, remote collaboration and multiple robot adapters. Retain learning only with explicit authorization. Motor policy learning, heterogeneous robot coordination and remote control are deferred. Local-first means physical control stays local; Gemini cloud inference may transmit approved observations.

## Definition of done
Real RUA and Gemini use documented; operator confirms readiness; final outcome independently verified; at least three consecutive integrated rehearsals before choosing primary demo if time permits; submission package and accessible repo verified. Any missed target explicitly recorded. No claims of general-purpose dexterity.

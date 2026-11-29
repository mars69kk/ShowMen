# Architecture v0.3 — local-first greenfield

## Decisions
ADR-01: Greenfield Python/uv, Pydantic, OpenCV, FastAPI and minimal local web UI; choose compatible versions from official SDK documentation. Prefer simple HTML/JS or existing installed React tooling if ready. No upstream application dependency. ADR-02: One graph runtime, four logical state views, not separate services. ADR-03: RUA owns physical execution; model proposes skills, never directly controls motors. ADR-04: deterministic verification, action journal and bounded recovery. ADR-05: Hydrogen tactical/Carbon strategic, configurable single-model fallback. ADR-06: simulator/mocks explicit and isolated from physical mode.

```mermaid
flowchart TD
 A[Photo / demo / chat] --> B[TeachOnce: canonical goal]
 B --> C[Observe and update world]
 C --> D{Goal verified?}
 D -->|Yes| Z[Verified complete]
 D -->|No| E{Valid plan or simple decision?}
 E -->|Known valid plan| H[Validate skill]
 E -->|Routine| F[Hydrogen or available Gemini]
 E -->|Complex| G[Carbon if available]
 F -->|Supported| H
 F -->|Recoverable ambiguity| G
 G --> H
 H -->|Accepted| I[Single RUA executor]
 H -->|Rejected| K[Reconcile and bounded recovery]
 I --> J[Fresh physical evidence]
 J -->|Expected effect verified| C
 J -->|Mismatch / unknown| K
 K -->|Allowed, reobserved| C
 K -->|Unresolved| L[Pause / request assistance]
```
Any stop, invalid calibration, sensor loss, uncertain execution, or boundary violation interrupts dispatch; the stop path is outside the LLM loop. Only operator-authorized reconciliation can resume.

## Logical graph views
Goal: immutable/versioned requirements with slot/object relations; explicit confirmation. World: observed objects, positions/zones, candidate affordances, timestamps, calibration and robot revision; model hypotheses distinguished from measured facts. Strategy: supported action proposals, route and rationale summary, bound to scene revision. Execution: validated skills, action IDs, observed outcomes, stop/recovery state and terminal status. Store local JSONL audit events and latest structured state; no graph database.

## Proposed application contracts (map to documented SDK)
- GoalSpec: goal_id, version, requirements[{slot_id, object_class}], source_ref, confirmed_at.
- WorldSnapshot: observation_id, captured_at, calibration_id, robot_revision, scene_revision, robot_mode, objects[{id, zone, pose_if_calibrated, evidence_ref, status}], held_tool, unknown_fields. RUA separate camera/state reads may not be synchronized; use structured observation when supported, otherwise check time skew and take fresh data at stationary checkpoints.
- SkillProposal: goal_id, scene_revision, skill_id, object_id, target_zone, tool_id?, rationale_summary, expected_effect. No model-generated coordinates unless calibrated and bounded; model coordinates alone never authorize motion.
- ActionRecord: unique action_id, skill, revision, requested_at, admitted_at, dispatch_status (not_sent/sent/acknowledged/unknown), result_ref, evidence_ref, verified_status. Persist intent before send; duplicate detection is local, not a claim of exactly-once hardware execution.
- VerifierResult: satisfied[], missing[], mismatch[], unknown[], evidence_ref; terminal complete only if every requirement is satisfied and evidence is fresh.
- RobotAdapter: read-only observe(), validate(proposal), execute(admitted_action), stop(), reconcile(). These are application contracts, not invented SDK methods. Map to actual installed RUA APIs. Validate command lease, preconditions, swept geometry and revision before dispatch. Acquire one lease; no parallel actuation.
- Workbench: GET state, submit goal, confirm goal, pause/stop, resume request, events stream (implement on chosen local framework). Backend validates all commands. Stop is privileged, latched; UI reflects actual robot acknowledgement. No direct browser-to-motor API.

## Failure semantics
State machine: IDLE → OBSERVING → PLANNING → AWAITING_APPROVAL (where required) → VALIDATING → EXECUTING → VERIFYING → OBSERVING or COMPLETE; PAUSED/STOPPED/FAILED/UNKNOWN_EXECUTION are explicit. On uncertainty never resend; stop, inspect physical state and journal; obtain approval if recoverable. Replan from new observations, retain goal, discard stale proposals. Tool engagement/release and post-action state require evidence, not just gripper closure. Local safety limits cannot be overridden by model.

## Deployment
Prefer existing station host and trusted local connection. WSL2 if Windows and RUA compatible; do not disturb working calibration. No public robot endpoints. Frontend may run locally in browser; local backend holds secrets. No remote command gateway for hackathon. Future extensions add adapters, permissions, durable skills and simulation parity; separate from proprietary unrelated proprietary projects.

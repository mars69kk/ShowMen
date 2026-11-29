# Task.md — competition critical path (29 Nov 2026 SGT)
Status: mock implementation has started; see docs/Implementation-Status.md for verified progress and physical blockers. The following clock cutoffs are suggested, not commitments. If a cutoff has passed, simplify immediately; protect 17:00 deadline. Team roles: L (product/architecture/pitch), R (robotics/local operator), A (AI/backend), V (vision/UI). Assign real names at stand-up. Only R dispatches physical tests.

| ID | Priority | Owner | Depends | Work and acceptance |
|---|---|---|---|---|
| G0 | P0 | L/A | — | Confirm team/briefing rules, repo visibility/judge access, environment and provenance; empty repo is valid. Record readiness. |
| T01 | P0 | A | G0 | Scaffold typed Python project, local mock adapter, tests, documented Gemini/RUA interfaces, versions and commit. |
| T02 | P0 | R/V | G0 | Confirm station, camera, calibration, cutoff, local operator and clear workspace; run supervised direct baseline only after approval. |
| T03 | P0 | A/V | T01 | Persist canonical goal; map observations and independent slot comparison; test mismatch/unknown. |
| T04 | P0 | A/R | T01,T03 | Minimal graph and single executor, stop latch, action journal, bounded recovery; mock baseline verified; physical gate separate. |
| T05 | P1 | R | T02 | Validate lightweight hook and carrier in separate mechanical trial; grasp, engagement, pull, return; confirm 4/5 target. |
| T06 | P1 | A/R | T04,T05 | Integrate model selection between direct and hook methods; validate preconditions and checkpoints. |
| T07 | P1 | A/V | T04 | Add discrepancy recovery; verify with judge-controlled scene change while parked. |
| T08 | P1 | A | T01 | Probe both Gemini models separately; enable adaptive routing if compatible; fallback to working Gemini 4. |
| T09 | P1 | V | T03,T04 | Build minimal UI; show goal/actual, camera, graph summary, stop/status and evidence. |
| T10 | P0 | L/R/V | T04 | Test scenarios and collect logs, freeze winning path; three consecutive integrated rehearsals target. |
| T11 | P0 | L | T10 | Record real video, review IP and upload publicly; verify length, repository access, team one-liner and paragraph. |
| T12 | P0 | L | T11 | Submit by 16:45 target, 17:00 hard deadline. Prepare finals if selected. |

## Gates (suggested)
- By 13:00: G0, baseline RUA/Gemini and basic goal/verification viable. If no baseline motion, focus solely on direct task. Parallelize UI and model mocks, not hardware.
- By 14:00: detached hook mechanical test shows at least 4/5 reliable trials or downgrade to directly graspable carrier handle. If hook not safe, do not attempt further. Carbon access not a blocker.
- By 15:00: integrated task and recovery; if hook integration unreliable, use verified fallback. Capture benchmark evidence only if time.
- 15:30: freeze feature changes. By 16:15 record and upload; by 16:45 submit and confirm receipt. 17:00 hard stop. 18:00 finals: 3 min pitch + 2 min Q&A if shortlisted.

## Fallbacks
F1 detached hook; F2 direct handle pull (still affordance-based, not detached tool use); F3 TeachOnce + ReWork direct manipulation; F4 transparent recorded physical baseline if live staging unavailable (subject to rules). Simulation alone must be labeled and not misrepresented; confirm eligibility if no physical success.

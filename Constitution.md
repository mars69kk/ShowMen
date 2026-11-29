# Project constitution v0.3

## Mission and boundaries
Make robot teaching natural and physical work resourceful: infer a desired outcome from an example, select a feasible approach, execute it through RUA, verify its physical effect, and adapt when the world changes. The competition feature is selection and use of a detached tool; not unrestricted invention or training a new motor policy. Start with one SO-101 and a tabletop microfactory.

## Non-negotiables
- Competition eligibility: Gemini 4 and Hebbian RUA SDK in the actual physical execution path; exactly four team members; submit by 17:00 SGT. Confirm live briefing, team agreement, permitted pre-existing work and repository access with organizers. Public video required; public repository required per organizer clarification reported by team on 29 Nov. Additional afternoon rules and any open-source license requirement remain pending.
- Greenfield Ingenuity AI only. No dependency on or import of external application. Track original contributions and third-party license notices; confirm team and organizer approval for the competition entry. Do not misrepresent contributions or submit duplicate team entries.
- Standalone hackathon IP; no unrelated proprietary projects source, prompts, mission-contract design or proprietary datasets. Public standalone hackathon repository authorized. No open-source license is granted by this design package; ownership and licensing of future contributions remain subject to team agreement, organizer requirements and third-party terms. Publish only competition material; other design files require approval. A public video can disclose IP.
- One local operator and one command authority per robot; no parallel physical commands. Clear work area, physical power cutoff, approved calibration, verified poses and tool clearance, conservative hardware limits. No unattended motion. Safety is not certified.
- Every new or changed physical plan is checked; model output cannot override safety. No arbitrary model-generated motor code, auto-enable, automatic replay of uncertain motion, or unbounded retry. Stop inhibits dispatch and invalidates queued work; resume requires fresh observations and authorization.
- Completion requires independent verification of the canonical goal; missing/ambiguous evidence means unknown or incomplete. No fake telemetry, undisclosed simulation or claims of achieved results without logs.
- Optimize reliability before latency, latency before cosmetic breadth. One small local runtime; no microservices, enterprise orchestration, new model training or graph database today.

## Priority and change control
P0 baseline and correctness; P1 detached hook and model-driven selection; P2 richer UI, voice, second model and optional evaluation breadth. Dual model desirable but never blocks a working single-Gemini graph. Changes to physical scope, authorization, IP or submission strategy require human approval; record decisions in Task.md. Freeze features no later than 15:30 SGT; protect recording and upload time.

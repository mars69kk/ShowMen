# Ingenuity AI / ShowMen — design package v0.3
**29 November 2026 | Proposed competition baseline | PUBLIC HACKATHON EDITION**

**Product:** Ingenuity AI — Show once. Find another way. Verify the result.
**Team:** ShowMen. **Repository:** `mars69kk/ShowMen` (public competition repository; owner authorized publication).

This branch adds a mock-first runnable Workbench to the standalone greenfield design. No dependency on external application or its repository. No live model credentials or physical execution verified. See [Run the MVP](docs/Run-MVP.md) and [implementation status](docs/Implementation-Status.md). Public repository is required per organizer clarification reported by the team on 29 Nov. Additional afternoon rules are pending. Only standalone competition material is authorized for publication. Build new application from documented RUA/Gemini interfaces.

## Start here
1. Read [Constitution](Constitution.md), [Task](Task.md) and [Antigravity setup](docs/Antigravity-Setup.md).
2. Open the authorized target checkout in Antigravity; copy documents selectively, never overwrite an existing file without reviewing diffs. Read [AGENTS](AGENTS.md) explicitly and use [bootstrap prompt](templates/Antigravity-Bootstrap.md).
3. Run readiness checks; record results in [readiness checklist](templates/Readiness.md). Start mock-first implementation under the master prompt; unresolved hardware checks block real motion only.
4. Build direct pick/place and verification first, then detached hook retrieval. Default to simulation or mocks, physical motion only under local operator supervision.

## Documents
| File | Purpose |
|---|---|
| Constitution.md | Scope, non-negotiables, IP and evidence rules |
| PRD.md | User stories, requirements, acceptance criteria |
| Architecture.md | Runtime graph, state, routing, interfaces and decision records |
| AGENTS.md | Antigravity/agent workspace instructions |
| Task.md | Dependency-ordered competition backlog and cutoffs |
| Security.md | Security, physical operation and DevSecOps |
| docs/Integration.md | Greenfield implementation and RUA adapter seam |
| docs/Physical-Demo.md | Props, mechanical feasibility, rehearsal and fallbacks |
| docs/UI-UX.md | Desktop workbench, screen states and progressive roadmap |
| docs/Models-and-Skills.md | Model contracts, routing and validated skills |
| docs/Evaluation.md | Tests, acceptance gates and measurement |
| docs/CI-CD.md | Git and local-first build/release practices |
| docs/Antigravity-Setup.md | Environment and access readiness |
| docs/Submission.md | Judging rubric, video and pitch |
| docs/Sources.md | Official references and uncertainties |
| config/routing.example.yaml | Proposed routing policy, not a runnable config |
| templates/Readiness.md | Readiness and approval tracker |
| templates/Antigravity-Bootstrap.md | Master build prompt |
| templates/Run-Log.csv | Blank physical test record |

All names, thresholds and interface definitions are proposals unless marked verified. No achieved performance is asserted. Follow the live organizer briefing if it differs from the published HQ.

## Development
Start with [Antigravity master prompt](ANTIGRAVITY-MASTER-PROMPT.md). Use [Issues](https://github.com/mars69kk/ShowMen/issues), [pull requests](https://github.com/mars69kk/ShowMen/pulls) and [Actions](https://github.com/mars69kk/ShowMen/actions). Public edition v0.3 includes standalone hackathon material only. No open-source license selected pending team/organizer terms.

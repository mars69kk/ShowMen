# Greenfield integration and adapter boundary
Repository: https://github.com/mars69kk/ShowMen. Independent project; no external team source import, reconciliation, dependency or reference runtime. Inspect actual SDK examples rather than inventing API calls. Use Antigravity Robotics plugin for development and simulation only; RUA must be used for actual competition robot execution.
## Build order
1. Scaffold Python project, local UI and tests; define canonical goal, world snapshot, skill proposal, action record and verifier result. Mock adapter default; fixture images for slot comparison.
2. Implement deterministic graph state, routing and bounded retry, dispatch inhibition and unknown-state recovery. Unit-test all gates with mock backend; test no motion can reach hardware in mock/CI.
3. Create Gemini adapter with validated structured responses; probe Carbon and Hydrogen separately if authorized and available. Single eligible Gemini fallback. Keep model calls isolated from actuator access.
4. Create RUA adapter using verified installed interfaces; read-only station/camera inspection first, then separate human-approved direct pick/place test. Enforce single lease, preconditions, scene revisions and tool clearance.
5. Add detached tool skills behind disabled-by-default feature flag; independent mechanical validation before model-driven integration. Retain direct handle fallback and original TeachOnce/ReWork fallback. Use same verifier and Workbench across all three.
## Discovery record
Capture environment versions, documented RUA call references, model ID/probe results, repo SHA, readiness status, test commands and physical prerequisites. Missing hardware/API credentials block physical/API claims, not mock development. No network credentials in logs. Do not switch to physical mode without a local operator.

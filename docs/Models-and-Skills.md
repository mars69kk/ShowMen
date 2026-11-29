# Models, graph routing and skill contracts

Use actual Gemini 4 access confirmed on station; Hydrogen ID `gemini-4-hydrogen` documented for Interactions API; Carbon ID and availability must be probed from current official docs and credentials. Do not assume Antigravity subscription provides application API quota. Implement a Gemini adapter; keep model config and credentials separate. Probe read-only text and image/structured tool response before integration. No arbitrary model-generated control code. Model proposals and concise decision summaries only.

Router: if goal verified, no inference; reuse still-valid plan if scene and preconditions unchanged; routine goal/scene/known skill decisions use Hydrogen if available; novel recoverable constraint or invalid strategy may use Carbon directly or escalate once. If only Carbon available, use it throughout. If only Hydrogen available and eligible, use it throughout. Sensor failure, invalid calibration, unsupported unsafe motion and operator stop are non-inference blocking conditions. Budget per task configurable; defaults are illustrative 12 model calls, 2 escalations, 1 recoverable retry per skill, plus operator-set deadline. Timeout never triggers automatic physical replay. Track calls, actual token use, model latency and outcome.

## Skill contract
ID, supported robot/tool/zone, prerequisites, input schema, verified effects, postconditions, known limitations, motion validation and operator approval policy, failure handling. Only registry-listed enabled skills are available to the model. Start with observe, pick, place, inspect, remove_wrong, pick_hook, engage_loop, pull_carrier, return_hook. Model sees semantic IDs and evidence; physical adapter resolves approved geometry. Never infer force or clearance from model confidence.

| Skill | Precondition | Independent effect check |
|---|---|---|
| pick/place | object/target localized, approach and path validated | object held/released and target occupancy |
| pick_hook | compatible tool/rack and approved grasp | hook observed held, gripper state corroborates |
| engage_loop | held hook, loop localized, tool sweep approved | visible engagement or reliable sensor evidence; ambiguous means stop |
| pull_carrier | engagement confirmed, clear validated path | carrier in pickup zone and no unexpected state |
| return_hook | rack available and approved approach | hook seated/released, no tool still held |
| remove_wrong | mismatch verified and reject zone available | wrong slot cleared |

No hardcoded mapping from yellow object to hook. Goal and observation prompt supplies scene revision, entities, features, eligible skills and constraints. Ask for JSON skill proposals plus short evidence-based reason; validate against schema and world state. Distinguish predicted affordances from measured geometry. Models cannot mutate goal without operator confirmation. Reobserve after contact-sensitive actions. If no feasible method, report incomplete.

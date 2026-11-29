# Workbench UX — preliminary specification

Desktop-first, calm collaboration surface; engineering detail expandable. Do not start full Figma or Mobbin research in the critical path today. Build a simple greenfield UI; avoid recreating RUA station setup. Design for 1280px laptop and demo screen; avoid navigation mid-demo. Primary design tokens: neutral background, accessible contrast, restrained status colour plus text/icons, consistent 8px spacing; no status by colour alone.

## Primary screen
Header: Ingenuity AI / ShowMen; explicit physical vs simulation mode, robot connectivity, current authority, operator state. Left: task conversation and example attachment, goal preview and confirmation, optional PTT. Center: real live camera with observation timestamp, overlay only on verified frame, annotated target and selected tool. Right: desired vs observed goal, discrepancy count and current step; graph summary and expandable routing trace (model, reason summary, result, elapsed time). Persistent motion controls: pause dispatch / stop motion / authorized resume, actual ack status and cutoff reminder. Footer or drawer: evidence, test count, error messages. No fake video or metrics.

## States
Disconnected (no motion); uncalibrated (blocked); observing; goal awaiting confirmation; ready; executing; verifying; recovery proposed; paused/stopped; unknown execution; unresolved; verified complete. On stale image, mark stale and block motion. On stop, show dispatch blocked immediately and distinguish confirmed robot stopped from unknown acknowledgement. Resume only with reconciliation and authorization. Engineer mode does not confer permissions. Clarification dialog for ambiguous photo/pointing. Confirmation should display actual goal, not model prose alone.

## Scope
P0 text/photo using standalone demo input, live camera, actual goal/outcome, stop/status, minimal trace. P1 visual tool decision summary and ReWork evidence. P2 push-to-talk, speech output, digital pointing and video import if tested. Later: natural hands-free sessions, live teaching, video review, annotation, reusable skill studio, simulation/benchmarking, learning from demonstrations, remote collaboration, multiple robots. Avoid claiming new motor skills learned from video. Media requires consent and retention settings.

## Mobbin/Figma later
Research actual screens for multimodal composer, voice listening/interruption, camera capture, task progress, failure states and graph inspector; use robotics references outside Mobbin as needed. Then create low-fi workbench, two mode variants, component states, interactive journey and handoff after scope freeze/IP decision. No design files created by this package.

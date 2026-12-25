---
name: ae-spine-fx
description: "Design and troubleshoot After Effects VFX for Spine, including CC Smear, viscous liquid, tintable glows, frame-by-frame PNG, trail registration, one-shot impacts and environmental loops. Use for mật ong, sóng sánh, FBF, slash and glow requests."
---

# Effects that belong to the art

Identify the approved silhouette, light direction, palette, physical material, occluders, peak frame, exit and delivery scale. Distinguish a request for a prompt or analysis from a request to edit a project. A color-only change preserves alpha and shape.

- For timing, alpha, registration and render queues use the [handoff workflow](references/handoff.md).
- For honey, drips, spurts, joining sections and fluid masks use [liquids](references/liquid.md).
- For ink, glints, motion trails, environmental lighting and variants use [effect recipes](references/looks.md).
- For visual diagnosis, art direction and AE graph choices use [reference analysis](references/reference.md).

Inspect the active AE project first. Prefer the available project integration. For JSX, use the correct application version, check property names and value types, keep changes undoable and isolate test renders. Never close a user's active project to run a batch. Run `scripts/inspect_comp.jsx` via File → Scripts → Run Script File to show a read-only summary of a selected composition and effects on selected layers.

Integrate on a working copy. Compare the actual rendered sequence in the intended Spine blend mode. Distinguish editable AE layers, baked frames and remaining Spine controls. A comp preview cannot confirm an engine result.

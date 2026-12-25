# From layered art to an editable skeleton

## Inventory before renaming

Record document resolution, canvas origin, export scale and Photoshop layer IDs with full paths. Capture a reference composite and one solo pass per independently moving element. Inspect hidden groups, masks, clipped adjustments, layer effects, locked items, blending and smart objects. A composite can look correct even if the rear half of a joint has a hole.

Keep the original PSD. On a copy, preserve meaningful export tags, sorting, visibility and transforms. Separate groups that define structure from drawable leaves. Use a pattern such as environment_02_lantern_left_glass or actor_front_arm_r_02. State whether left/right means the character or the viewer. Name duplicates by function or side, then add stable indices. Avoid relying on traversal order in the next export.

Compute the final skin, slot, attachment and output file path according to the actual exporter. Check skin/slot/name collisions and case-insensitive path collisions separately. A unique parent group does not guarantee unique exported leaves. Keep intentional skin placeholders. Do not ignore art to suppress an error. Supply a rename map with stable IDs and verify the export log.

## Layout

- Separate root motion, placement, body mass and local pivots. Give editable component controls short role names. Rig hinges at the point of support. Parent fingertips through their own joints. Group effects by draw depth and source.
- Keep a clean import snapshot. For a structured setup baseline preserve requested hierarchy, skins and slot ownership, with animation and advanced rigging omitted as agreed. Compare setup and first visible frame. A zero-time key may be needed to prevent a one-frame flash.
- For variants, share the placeholder when behavior and geometry agree. Exchange the attachment per skin. Keep offsets local to the asset. If an alternate silhouette needs a new mesh, check the bind pose and animated envelope before sharing deforms. Switch skins during playback to catch default fallbacks and persistent attachments.
- For a reskin compare peak, extreme tilt, full extension and last frame on every skin. Include a previously hidden foreground pass. Check background mask, z-order and tint on both dark and light art.

For a flattened image, mark hidden anatomy or blocked surfaces as unknown. Request missing views only if required. Preserve supplied art when the task is rigging. Never invent missing layers and present them as original.

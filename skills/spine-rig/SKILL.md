---
name: spine-rig
description: "Prepare PSD layers, rig Spine 2D skeletons, repair mesh padding or image registration, and build reusable skins. Use for Photoshop to Spine, trim, resize, linked meshes, skin swaps and deformation failures."
---

# Preserve registration through changes

Confirm scope, active save, units, editor/runtime versions, image root, skeleton, selected skins and canvas. Establish a baseline using the approved crop in setup and representative animated poses. Write to a sibling revision by default. Do not touch the source VFX library.

1. For Photoshop handoff and skeleton organization follow [layer and skin preparation](references/prepare.md).
2. For canvas edits, mesh extension or a resize dialog follow [mesh operations](references/mesh.md). Keep a reversible old-to-new mapping.
3. Before changing a shared asset, expand all paths and sequences across skins. Check linked parents, weights, deform keys, clipping and draw order. Read [production cases](references/production.md) for batches, world-space cuts and moving masks.
4. Export through the installed Spine version with required nonessential data. Import to a fresh file. Verify the reopened native data and render actual motion. Report affected attachments and any editor-only data you could not preserve.

If the brief is only to inspect a rig, return a table of controls, functions, attachment paths, dependencies, key ranges and handoff risks. Rig structure or regular spacing alone cannot establish the generating model or a percentage of AI authorship.

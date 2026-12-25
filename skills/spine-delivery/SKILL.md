---
name: spine-delivery
description: "Audit Spine 4.2 JSON assets, optimize textures for actual display, export mask-aligned video and package editable Spine files. Use for resize, missing images, loops, review libraries, ZIP or delivery QA."
---

# Ship the saved revision

Identify the active title and latest saved path. Compare the saved version to the intended edit. Indicate when unsaved work is excluded. Keep originals intact and stage into a fresh directory. Use Spine and runtime versions that match the export. Preserve nonessential data for editing. Never append to an existing native project by accident.

- For density decisions and fidelity checks read [texture optimization](references/textures.md).
- Use `python scripts/texture_plan.py measurements.json` to calculate candidate sizes from measured screen edges or triangles. This reads supplied measurements and leaves textures unchanged.
- For playback, review libraries, H.264 and delivery read [render and handoff](references/render.md).
- For large searchable packs and portable caches follow [preview libraries](references/library.md).
- Run `python scripts/audit.py rig.json images` from this skill folder on a fresh 4.2 JSON export with nonessential data. It checks loose PNG paths, numbered sequence frames, image header dimensions and basic structure. Missing files and mismatches fail. Unreferenced candidates are informational. The scan cannot see runtime paths created externally.
- For an explicitly scoped Spine + images package, add `--project Demo.spine --zip Demo.zip` only after matching the JSON and native revision, reviewing any extra assets, and verifying the relative image root. The archive includes the named native file and referenced PNGs only. Audio, external runtime-only files and exported data need separate handling. Reopen the extracted copy before declaring delivery verified.

Report before/after PNG bytes, total pixels, file counts, test scope and visible compromises. Keep a full-size source for future use.

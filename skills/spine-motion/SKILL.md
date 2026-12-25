---
name: spine-motion
description: "Direct, key and polish Spine character animation, title reveals, follow-through, loops and transitions. Use for motion briefs, excessive keys, graph feedback and timing corrections. Vietnamese cues include diễn anim, nhịp, key thừa and chuyển pose."
---

# Animate by beats

Confirm the active project, skeleton, skin, scale, fps and requested clips. A screenshot identifies a subject but a saved file identifies the editable revision. Respect a discussion-only request. For edits, preserve the approved original and work in a versioned copy.

1. Describe the action as a short cause-and-effect sentence. Mark the start, changes of intent, contacts, dominant accent and final pose on a frame ruler. Record any immovable frames before changing timing.
2. Block the center of mass and the prop or gaze that tells the story. Check the silhouette at actual game size with foreground occluders. Approve one representative motion before multiplying variants when requested.
3. Apply the [five Graph decisions](references/graph.md) while authoring and again when polishing. Use [performance notes](references/performance.md) for faces, gait, hands and overlapping motion. Use [staging](references/staging.md) for titles, environments and prop depth.
4. Compare the evaluated action in Playback, the extrema and tangents in Graph, and the role of every cluster in Dopesheet. Inspect at normal speed and step through the fast parts. Reopen the new project and check skin changes, transitions and loop boundaries.
5. State what changed and what remains uncertain. If only data inspection was possible, label playback unverified.

For exported Spine 4.2 JSON run `python scripts/review_keys.py rig.json --fps 30` from this skill folder. It flags triples to inspect. A flag is never permission to delete a key.

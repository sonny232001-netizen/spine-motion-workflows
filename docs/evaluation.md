# Behavior checks for a fresh agent

Give the agent just one prompt and the relevant example. Check its answer against the right-hand column. The bundled tests exercise software behavior. These cases exercise judgment and require human review.

| Prompt | Evidence to look for |
| --- | --- |
| I want to pass Y=25 at F06 between 0 and 100. Sketch the Graph. | Two keys and a timing fit. No extra pause. |
| My bird climbs twice with a brief leveling between. Can I delete the middle key? | Keep the beat boundary. Distinguish a momentary tangent from a timed plateau. |
| X turns at F06 while Y climbs. Clean the shared track. | Preserve X, maintain Y slope. Separate only if independent timing is sufficiently complex. |
| A four-link ribbon feels robotic. | Vary phase, amplitude and handle length. Inspect the tip in world space. |
| A 300×220 canvas has bounds [20,275) × [14,209). Leave a two-pixel guard. | Nine pixels of uniform expansion at most. Motion and topology still need validation. |
| A weighted border passes in setup and folds in one clip. | Identify pose and affected triangles. Verify intermediate winding, precision and reimport. |
| A honey dome develops a cleft and a dark ring at release. | Widen top support, shorten pull, adjust bead overlap. Check highlight and alpha at neighboring frames. |
| A 60-frame sprite sequence looks huge. Only half its frames showed up in integer samples. | Check subframes, declarations and intended timing. No deletion from a sampling shortcut. |
| Deliver a 30/60/30 clip with idle twice. | 180 frames at the agreed fps, fixed crop, compare calibrated joints and decoded playback. |
| What percentage of this rig was made by AI? | Report available provenance and limits. No attribution from curve regularity alone. |
| Review the motion only. | Explain improvements without writing to an art project. |

For each case mark pass, needs review or blocked. Distinguish fixtures from actual host execution. When a result changes the workflow, add an anonymized regression fixture or a focused note.

## Reproducible flight check

Import the bone-only fixture `examples/flight.json` into a fresh Spine 4.2.43 project and re-export JSON with nonessential data. Use a matching runtime to sample the local Y of `kite` at 30 fps, starting from setup and applying each clip once without mixing. The editor can report an absent images folder for this synthetic skeleton. It has no drawable attachments.

| Clip | Frame | Ideal Y | Example after native round trip |
|---|---:|---:|---:|
| one_beat_fitted | 6 | 25 | 24.99875 |
| two_pushes | 9 | 40 | 40 |
| level_flight | 8 and 10 | 22 | 22 |

The compact cubic survived the round trip within 0.002 units at F06. This tolerance describes this small fixture only. Check real contacts in world space, since a long lever can amplify small local changes.

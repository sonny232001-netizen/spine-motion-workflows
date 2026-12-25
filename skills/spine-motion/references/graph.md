# Five Graph decisions

## 1. Identify beats before counting keys

For one beat A→C, B can be a timing target. If Y stays monotonic and B describes only the distance covered by a certain frame, key A and C. Adjust the outgoing handle of A and incoming handle of C until the trajectory reaches B on time.

At F00 start Y=0. At F06 target Y=25. At F12 end Y=100. Use handles (4, 0) and (8, 33⅓) in the frame/value graph. The ideal cubic has linear time and Y=100t². At t=0.5 it passes through 25. For a 30 fps Spine 4.2 single-axis timeline convert handle times to seconds, giving [0.133333, 0, 0.266667, 33.333333]. Check the editor's sampled result. With nonlinear time handles, solve x(t)=target time before reading y(t).

For **two deliberate beats**, keep B even when A, B and C rise in order. A bird climbs, levels briefly and pushes upward again. Flatten the vertical tangents at the shared beat and let X keep advancing. An exact plateau from F08 through F13 needs two equal-height keys at the boundaries and a flat segment. A pause in Y can coexist with forward motion.

Protect changes of direction, planted contacts, a held gaze, hard cuts, launches and landings. For a flowing oscillation, alternate real peaks and troughs. Vary height and spacing with force and drag. Do not add a reversal just to make a straight journey wavy.

## 2. Keep related channels together

Default to joined Translate. Use Separate only for a complex movement with independent channel timing. If X turns at a shared key while Y continues to rise, keep the slope of Y continuous. Different counts alone are insufficient reason to split. Evaluate the actual XY path, including inherited motion. A straight world-space fall under a moving parent can require compensating local X.

## 3. Make reversals soft unless force demands a corner

At a smooth peak or valley, start with horizontal handles on the turning axis. Shorten the handles if the object floats at the turn. Check the slope on approach and exit, including the loop seam. At impact preserve the incoming speed until contact. A crisp stop or directed rebound can need independent tangents. A horizontal tangent alone creates no timed hold.

## 4. Give each moving child its own response

Time the leading mass first. For each trailing part choose an extremum, delay, amplitude and handle length according to weight, stiffness and remaining travel. A trial three-link chain might peak at F08, F10 and F13. Inspect the tip in world space. Parent movement can already supply most of the arc. Avoid a second unmotivated kick.

## 5. Deliver faithful motion and an editable Graph together

- Playback shows weight, screen trajectory, release, contacts and readable emotion.
- Graph shows the direction of travel, hidden overshoot, false stops and continuity of speed.
- Dopesheet shows the timing structure, axis coupling and any unnecessary clusters.

When editing a suspected redundant B, keep a reference. Refit A→C, compare at B and between keys, inspect child tips and compare at normal speed. Restore B if any intended beat, contact, hold or path is lost. Record the reason. A key-count target cannot validate the result. Never apply continuous fits to attachments, events, sequence indices or stepped holds.

For Spine 4.2 exported curves, the outgoing key owns the segment. A Bezier uses absolute time/value pairs per animated component. Preserve unwrapped spins, explicit holds and the installed version's timeline representation. Never paste normalized easing constants into absolute fields.

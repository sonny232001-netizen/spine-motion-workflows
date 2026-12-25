# Production handoff cases

## A batch of character variants

Create a manifest with one row per actor and columns for source, target dimensions, visible body extent, profile direction, skeleton, skin, clip names and output folder. Inspect outliers such as a five-pixel eyelid or mismatched profile crop. Do a pilot on one full body and one cropped portrait. Compare the eye line, shoulder width, palm socket and prop contact at the target size. Preserve each actor's asymmetry. Avoid stretching a half-length painting into a fabricated walk cycle.

In a scale brief, "reduce by 25 percent" means multiply each dimension by 0.75. "Reduce to 25 percent" means 0.25. A 3× pass followed by 2× and a 25 percent reduction gives 4.5× the original linear size and about 20.25× as many pixels. Work from the cleanest available original. Inspect tiny features and alpha edges. Keep a revision per batch and avoid repeated sharpening.

## Weighted mesh over a moving mask

Inspect the slot bone and each influence actually driving the border. A mask vertex near a moving thumb may share the wrong finger's weight. Check all visible poses and the subframes around contact. An overlay aligned only at setup can detach when the parent rotates or scales. Carry the rim's real weight field or match its world-space movement. Check clipping start and end slots against actual draw order.

## One world-space slice through many layers

Transform each painted surface into a common pose. Define a shared cut line with a signed distance. For a crossed edge, interpolate both UV and bind position using the same fraction. Preserve the two facing boundaries. Make the rim and thin side wall follow the same pivots. Inspect negative scale and concave islands. If cutting on a deformed frame, solve back into bind space and check the split against the uncut pose first. Do not assume a UV column on each layer describes the same cut.

## Diagnostic handoff

Record the exact failing state, including clip, skin, frame and which parent controls the attachment. Distinguish missing resources from hidden slots. Preserve a static reference for verifying artwork and a moving reference for timing. For manual finishing, name controls by function and keep the neutral edit surface accessible. Hand over authoring sources separately from a requested export-only package.

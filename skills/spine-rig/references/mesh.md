# Texture space, padding and mesh integrity

## Distinguish three operations

1. **Uniformly resampled image** with the same content proportions. Keep normalized UVs and mesh vertices. For a region, set its new pixel dimensions and multiply local scale on each axis by old size / actual new size. Recheck before adding compensation if the editor already applied it.
2. **Trim or new canvas** with painted pixels unchanged. For old UV (u,v) and new crop origin (L,T) in original pixels, use u'=(uW−L)/W' and v'=(vH−T)/H'. Negative origins add margin. Apply in source texture coordinates before atlas rotation. Leave mesh bind geometry unchanged. For a centered region in Y-up coordinates, the new center relative to the old center is (L+W'/2−W/2, H/2−T−H'/2). Apply local scale and rotation to that offset, then add it to attachment translation. Check asymmetric trims on a bright landmark.
3. **Expanded animated hull**. This adds vertices and changes topology. A resize prompt alone cannot do it.

For Spine's image resize dialog, match the option text to the actual edit. Proportional resampling generally follows Stretch. Centered transparent margin edits generally need Keep size. Neither option alone solves arbitrary off-center registration. If a prior choice is wrong, compare against a saved pre-change version with its matching textures before further edits.

## Bound the request

Report per image four available margins using the union of protected pixels and required UV extent in source coordinates. With half-open bounds [x0,x1) and [y0,y1), the uniform ceiling is floor(min(x0,y0,W−x1,H−y1)−guard), clamped to zero. Example 300×220, bounds [20,275) × [14,209), guard 2 gives 9 px. State which edge limits the change. Protect feathered alpha, linked children, animated sampling and all sequence frames. A canvas ceiling is only a geometric upper bound.

## Extend carefully

- Preserve the existing faces and original bind values. Buffer the hull in image pixels, then triangulate the new band with the old polygon as a hole. Keep constraints on the old boundary. Resolve narrow concavities, crossings and enclosed pockets before import. Drop unused exterior points.
- Place outer hull vertices first for the target format. Remap all original indices, edges, hull count and sparse deform offsets. Weighted offsets correspond to influences. Update linked meshes together. Account for edge indexing conventions in the exported version.
- Interpolate weights from the adjacent original triangle or edge, normalize and solve per-influence local coordinates with inverse bind matrices. Guard against singular transforms. Round-trip through native precision before accepting.
- Compare old vertices in world space across all visible animation poses. Sample between frames, especially in narrow bands, mirrored poses and sharp bends. Compare each triangle's winding to its baseline, accounting for intentional global reflection. Track near-zero area too. Report first failed clip, frame, skin and triangle. Fix local binding or reduce only the failing extension. If a pocket changes original topology, reject that candidate.

Verify on the actual attachment in the reopened editor. A tool can show outer padding while the runtime still samples an old linked mesh, atlas trim or another skin. Match paths, timestamps, UV set, scale, selected skin and pose before debugging the triangulator.

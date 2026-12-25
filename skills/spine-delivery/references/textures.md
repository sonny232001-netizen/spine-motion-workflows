# Choose a texture budget

## Measure first

Fix the target pixel dimensions and crop. A 3840-wide stage delivered at 1920 has a baseline factor of 0.5 before zoom or letterboxing. Include root scale exactly once. Evaluate all relevant skins, setup, transitions, clip variants, extrema and visible subframes. Include linked consumers and gameplay zoom. A fast sequence can use drawings that never appear at integer samples. Preserve the entire declared range.

For a region, measure both screen edge lengths and divide by their respective source pixel lengths. For a mesh triangle, build U from its two UV edge vectors in source pixels and P from the same two edges in screen pixels. The largest singular value of P·inverse(U) measures maximum local magnification. Flag degenerate source triangles. Review tiny outliers separately so a malformed sliver does not silently dictate the budget. Use the most demanding intended consumer of a shared texture.

A starting resize fraction is min(1, peak magnification × margin). Try 1.2–1.5 as a margin, increasing it for faces, lettering and fine ink. For instance, a 1000 px edge that reaches 400 px on screen can try 520 px at 1.3. A peak above one already stretches the source. Any further reduction there trades detail for size. Label that decision. Never infer that an unseen attachment is safe to remove.

## Change and compensate

The planner accepts a JSON array. Each entry has a unique `source` label, `size` as [width,height], optional `frames`, and the samples from all uses combined. Supply `screen_edges` as pairs of lengths corresponding to source X and Y. For meshes provide `triangles` as objects with `source_px` and `screen_px`, each three [x,y] points in corresponding order. Set `coverage_complete` to true only after checking variants, subframes and target zoom. Unknown coverage keeps full resolution. Apply the reported scale multiplier only to regions.

1. Rank by total pixels over every frame, then by encoded bytes. A long sequence of transparent canvases can dominate memory. Resolve duplicates by decoded RGBA and usage semantics. Preserve independent paintable sources if requested.
2. For every sequence, use identical dimensions and one crop origin. Resample translucent edges with alpha-aware filtering. Try lossless PNG first, then palette tests for suitable graphics. Watch for color banding, alpha quantization and changing palettes that flicker. Inspect gradients against both light and dark backgrounds.
3. For proportional canvas resampling preserve normalized UVs, triangle topology, bind positions, weights and deform offsets. Set attachment dimensions to the actual rounded output sizes. Compensate region scale by old/new dimensions on each axis. Do not double compensate editor adjustments. An off-center crop instead needs UV and center compensation.
4. Re-import to a fresh project and export it again. Compare resolved sequence filenames, ordered visible slots, bone world positions, alpha, draw order, mesh vertices, winding and duration. Render before and after with identical settings and inspect edge crops at 100%. Include a scene at real play size and the hardest zoom.

## Report distinct costs

Encoded bytes measure download size. Sum of width × height × 4 gives a rough loose RGBA8 memory figure. Packed page dimensions, mipmaps, compression, upload policy and batching determine real device cost. Atlas trim reduces empty borders but can change registration if offset data is lost. Check packed page count, duplicate region names, rotation, offsets and PMA in the actual engine. A small ZIP alone does not establish frame time.

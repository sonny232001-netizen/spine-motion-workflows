# AE to Spine

1. Inventory sources and dependencies. Resolve frame interpretation before remapping. Confirm bit depth, color management, alpha interpretation and available effects. Work in a new project or duplicate the approved comp and each nested comp that will change. Duplicating a parent can still leave a shared child.
2. Work in integer frames. Sample local time k/fps. For N unique frames the delivery interval is [0,N). Only include N in a diagnostic render to compare endpoint states. When a supplied 30-frame set has identical F00 and F29, decide whether the held boundary is intentional before changing period. Preserve the requested duration. Check parent time remap, child work area, offsets and the actual last drawn image.
3. For a 24→30 fps adaptation choose between preserving wall time, replaying each drawing or deliberate retiming. State the choice. Keep the launch, peak and contact frames explicit. With 60→30 fps, inspect odd and even samples for a lost one-frame accent. Never blend crisp drawings by accident.
4. Render transparent RGBA on a common canvas. If a PNG template is absent, inspect installed templates. TIFF Sequence with Alpha followed by lossless PNG conversion is a useful fallback. Confirm alpha mode visually on black and white. Inspect the alpha channel directly for holes and unintended border clipping.
5. Use a single union crop and guard across the sequence. Preserve pivot, naming prefix, start number, padding digits, count and fps. For differing source anchors, align by the wick, grip, impact point or wave base before sizing. Match the painted extent rather than the file rectangle. Position joins inside opaque art for the entire motion.
6. In Spine, use a sequence attachment with the intended delay, phase and reset. For a source anchor at (x,y) in a W×H canvas with extra margins L,T,R,B, map its new UV to ((x+L)/(W+L+R),(y+T)/(H+T+B)). Extend geometry if the effect must draw outside old bounds. Preserve the old bind area.
7. Preview the full entry, two loops and exit. Check inherited alpha, attachment state, active skin, index at all joins and draw order. A one-frame-late hide can extend a clip and shift every other sequence. Keep the final hide within the frame budget.

## White additive pass

Over opaque black, build a neutral intensity pass containing the painted source and its glow. Use that rendered intensity as alpha, with straight RGB white. Avoid multiplying an already attenuated pass twice. Check intermediate alpha values in the feather and RGB in fully transparent pixels if a white source is required. Test the target packer, since it may premultiply or bleed colors. Tint per skin in the slot and apply intensity once in the blend pipeline.

## Diagnosis

A bright rectangle suggests matte or alpha interpretation trouble. A hard angular clip near a beam may be a tight precomp, a mesh boundary or a clipping attachment. Inspect each stage separately. Expand overscan before softening edges. A Levels property reporting CUSTOM_VALUE can be a histogram. Inspect match names and select writable numeric controls on that build. Never rely on an effect index copied from another setup.

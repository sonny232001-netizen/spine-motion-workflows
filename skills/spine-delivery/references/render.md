# Render, compare and deliver

## Choose the camera

Read the stage mask in world space, account for root transform and render scale, and pin a single crop across clips. For an axis-aligned crop with a top-left raster origin, x=(worldX−left)×scale and y=(top−worldY)×scale. Apply crop translations to the export origin, including padding. A moving or nonrectangular mask requires a matte or a separately specified camera. Do not recenter on each frame's visible bounds. Preserve legitimate black fades and transparent holds.

## Frame accounting

At 30 fps, 30 entry + twice 60 loop + 30 exit gives 180 frames or 6 seconds. For three skins with 150 unique frames each, concatenate in the requested order for 450 frames or 15 seconds. Compare the evaluated loop endpoint to its start, then check the final delivered frame to first-frame step against adjacent motion. Include transitions across attachments, curves, draw order, constraints, sequence delay and parent transforms. Compare both position and direction. A symmetry such as a half-turn may be visually seamless despite different local coordinates.

Export through the version-matched editor. A common 4.2 CLI pattern is `Spine -u VERSION -i INPUT -o FRESH.spine -r` for JSON import and `Spine -u VERSION -i FRESH.spine -o OUTPUT_DIR -e SETTINGS.json` for export. Check installed help and create settings with the target version. Verify skeleton count after import. A native round trip can lose editor-only state, so keep the original.

## Video

For straight-alpha RGBA over black with evenly sized, numbered frames, run from a staging folder with FFmpeg available. This example assumes the crop is already fixed and dimensions are even.

```sh
ffmpeg -n -framerate 30 -start_number 0 -i frame_%05d.png -frames:v 180 -vf "format=gbrap,premultiply=inplace=1,format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1" -c:v libx264 -crf 16 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart review.mp4
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,avg_frame_rate,nb_read_frames,duration review.mp4
```

Composite straight alpha once. Already premultiplied material needs its own path. Merely dropping alpha can turn a soft light into a solid disk. Decode representative full-resolution frames with the right matrix, then apply the same crop, background and downsampling to both references. Inspect the beginning, impact, seams and tail. Check count, dimensions, fps and duration. State when the final composite or native editor was unavailable.

## Portable handoff and large libraries

Keep one top-level folder. Include editable project and relative images. Include export, PSD, AE or video only when requested. Check ZIP integrity, extract to an empty path and inspect missing images on a different root. For a portable review library store relative source paths, skeleton, animation, skin, duration, a static thumbnail and a short proxy. Load visible thumbnails lazily. Play only the hovered clip and pause it on exit. Invalidate stale proxies when the source, referenced assets or export configuration change. A review cache is separate from editable production data.

"""Plan one density-based resample per texture or uniformly sized sequence."""
import argparse
import json
import math
from pathlib import Path


def triangle_gain(uv, xy):
    """UV in source pixels, XY in target pixels. Return the largest singular value."""
    def columns(points):
        (a,b),(c,d),(e,f) = points
        return c-a, e-a, d-b, f-b
    a,b,c,d = columns(uv)
    x,y,z,w = columns(xy)
    det = a*d-b*c
    if abs(det) < 1e-8:
        raise ValueError("Degenerate triangle in source UVs")
    m,n,p,q = (x*d-y*c)/det, (y*a-x*b)/det, (z*d-w*c)/det, (w*a-z*b)/det
    return (math.hypot(m+q,p-n) + math.hypot(m-q,p+n))/2


def plan(entries, margin=1.3):
    """One entry per shared source. Unknown coverage is left at full size."""
    if not math.isfinite(margin) or margin < 1:
        raise ValueError("Use a finite margin of at least 1")
    seen = set()
    for entry in entries:
        name = entry["source"]
        if name in seen:
            raise ValueError(f"Group all uses of {name} into one entry")
        seen.add(name)
        w,h = entry["size"]
        frames = entry.get("frames", 1)
        if any(type(n) != int or n < 1 for n in (w,h,frames)):
            raise ValueError("Expected positive integer source dimensions and frame count")
        samples = []
        for sx,sy in entry.get("screen_edges", []):
            if any(not math.isfinite(v) or v < 0 for v in (sx,sy)):
                raise ValueError("Check screen edge lengths")
            samples.append(max(sx/w,sy/h))
        for tri in entry.get("triangles", []):
            samples.append(triangle_gain(tri["source_px"],tri["screen_px"]))
        if any(not math.isfinite(v) for v in samples):
            raise ValueError("Non-finite magnification")
        peak = max(samples,default=0)
        safe = entry.get("coverage_complete") is True and peak > 0
        fraction = min(1,peak*margin) if safe else 1
        nw,nh = max(1,math.ceil(w*fraction)),max(1,math.ceil(h*fraction))
        yield dict(source=name, peak=peak, size=[nw,nh],
                   region_scale_multiplier=[w/nw,h/nh],
                   rgba8_bytes_saved=4*frames*(w*h-nw*nh),
                   status="review" if safe else "keep until coverage checked")


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("measurements",type=Path)
    cli.add_argument("--margin",type=float,default=1.3)
    args=cli.parse_args()
    data=json.loads(args.measurements.read_text(encoding="utf-8-sig"))
    print(json.dumps(list(plan(data,args.margin)),indent=2))

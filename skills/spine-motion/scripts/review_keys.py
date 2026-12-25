"""Read-only review of exported Spine 4.2 transform timelines."""
import argparse
import json
from pathlib import Path

CHANNELS = {"translate": ("x", "y"), "scale": ("x", "y"), "shear": ("x", "y"),
            "rotate": ("value",)}
for prefix in ("translate", "scale", "shear"):
    for suffix in "xy":
        CHANNELS[prefix + suffix] = ("value",)


def inspect(rig, fps=30):
    if fps <= 0:
        raise ValueError("fps must be positive")
    for clip, anim in rig["animations"].items():
        for bone, tracks in anim.get("bones", {}).items():
            for kind, keys in tracks.items():
                if kind not in CHANNELS:
                    continue
                default = 1 if kind.startswith("scale") else 0
                for a, b, c in zip(keys, keys[1:], keys[2:]):
                    times = [k.get("time", 0) for k in (a, b, c)]
                    if not times[0] < times[1] < times[2]:
                        raise ValueError(f"Check key order in {clip}/{bone}/{kind}")
                    if any(k.get("curve") == "stepped" for k in (a, b)):
                        continue
                    rising = []
                    protected = []
                    for channel in CHANNELS[kind]:
                        p, q, r = [k.get(channel, default) for k in (a, b, c)]
                        if p == q == r:
                            continue
                        if (q-p)*(r-q) > 0:
                            rising.append(channel)
                        else:
                            protected.append(channel)
                    if not rising:
                        continue
                    yield dict(clip=clip, bone=bone, track=kind,
                               frame=round(times[1]*fps, 3),
                               inspect=rising, keep_for=protected,
                               decision="keep shared key" if protected else "check beat",
                               bezier=any(isinstance(k.get("curve"), list) for k in (a, b)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rig", type=Path)
    parser.add_argument("--fps", type=float, default=30)
    parser.add_argument("--clip", help="Exact animation name")
    parser.add_argument("--bone", help="Exact bone name")
    parser.add_argument("--limit", type=int, default=30, help="Show first N matches, 0 shows all")
    args = parser.parse_args()
    if args.fps <= 0 or args.limit < 0:
        parser.error("Choose positive fps and a nonnegative limit")
    rig = json.loads(args.rig.read_text(encoding="utf-8-sig"))
    rows = [item for item in inspect(rig, args.fps)
            if (args.clip is None or args.clip == item["clip"])
            and (args.bone is None or args.bone == item["bone"])]
    print(json.dumps(dict(matches=len(rows), items=rows[:args.limit or None]), indent=2))

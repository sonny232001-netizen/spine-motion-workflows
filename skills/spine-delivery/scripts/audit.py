"""Offline structural audit and optional ZIP for loose Spine 4.2 PNG projects."""
import argparse
import json
from pathlib import Path, PurePosixPath
import struct
import zipfile
import zlib


def relative(name):
    parts = name.split("/")
    if any(p in ("", ".", "..") or ":" in p or "\\" in p or
           p.endswith((" ", ".")) for p in parts):
        raise ValueError(f"Unsafe relative path: {name!r}")
    return PurePosixPath(name)


def dimensions(path):
    with path.open("rb") as stream:
        header = stream.read(33)
    if len(header) != 33 or header[:16] != b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR":
        raise ValueError(f"Invalid PNG header: {path.name}")
    if zlib.crc32(header[12:29]) != int.from_bytes(header[29:], "big"):
        raise ValueError(f"Bad IHDR checksum: {path.name}")
    size = struct.unpack(">II", header[16:24])
    if min(size) < 1:
        raise ValueError("Empty PNG dimensions")
    return size


def references(rig):
    if not rig["skeleton"]["spine"].startswith("4.2."):
        raise ValueError("Use a Spine 4.2 export with nonessential data")
    skins = {s["name"]: s.get("attachments", {}) for s in rig["skins"]}
    files, spelling = {}, {}
    for skin, slots in skins.items():
        for slot, entries in slots.items():
            for key, data in entries.items():
                typ = data.get("type", "region")
                if typ not in ("region", "mesh", "linkedmesh"):
                    continue
                if typ == "linkedmesh":
                    parent = data.get("skin", "default")
                    if data["parent"] not in skins.get(parent, {}).get(slot, {}):
                        raise ValueError(f"Unresolved linked mesh {skin}/{slot}/{key}")
                prefix = data.get("path", data.get("name", key))
                seq = data.get("sequence")
                size = data["width"], data["height"]
                if seq is not None:
                    if not (1 <= seq["count"] <= 100000 and 0 <= seq.get("digits", 0) <= 16):
                        raise ValueError(f"Check sequence length or padding: {prefix}")
                    suffixes = (str(i+seq.get("start", 1)).zfill(seq.get("digits", 0))
                                for i in range(seq["count"]))
                else:
                    suffixes = [""]
                for suffix in suffixes:
                    name = str(relative(prefix + suffix + ".png"))
                    if spelling.setdefault(name.casefold(), name) != name:
                        raise ValueError(f"Case collision: {name}")
                    if files.setdefault(name, size) != size:
                        raise ValueError(f"Conflicting dimensions: {name}")
    return files


def audit(rig, folder):
    folder = Path(folder).resolve(strict=True)
    expected = references(rig)
    if not folder.is_dir() or not expected:
        raise ValueError("Expected a populated image folder and drawable references")
    existing = {p.relative_to(folder).as_posix() for p in folder.rglob("*")
                if p.is_file() and p.suffix.lower() == ".png"}
    errors, pixels, total = [], 0, 0
    for name, size in sorted(expected.items()):
        path = folder / name
        if name not in existing:
            errors.append(f"Missing or wrong case: {name}")
            continue
        if not path.resolve().is_relative_to(folder):
            raise ValueError(f"Path escapes image folder: {name}")
        actual = dimensions(path)
        if actual != size:
            errors.append(f"{name} requires {size}, got {actual}")
        pixels += actual[0]*actual[1]
        total += path.stat().st_size
    return dict(referenced=len(expected), bytes=total, pixels=pixels,
                rgba8_bytes=pixels*4, errors=errors,
                unreferenced=sorted(existing.difference(expected)))


def package(rig, images, project, target):
    report = audit(rig, images)
    if report["errors"]:
        raise ValueError("Resolve missing images and sizes before packaging")
    if rig["skeleton"].get("images") not in ("images", "images/", "./images", "./images/"):
        raise ValueError("Rebase the native project to ./images/ first")
    if project.suffix.lower() != ".spine" or not project.is_file() or not project.stat().st_size:
        raise ValueError("Provide the matching, saved .spine file")
    if target.suffix.lower() != ".zip":
        raise ValueError("Use a new .zip path")
    root = str(relative(project.stem))
    with zipfile.ZipFile(target, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.write(project, f"{root}/{project.name}")
        for name in sorted(references(rig)):
            archive.write(images/name, f"{root}/images/{name}")
    with zipfile.ZipFile(target) as archive:
        if archive.testzip() is not None or len(archive.infolist()) != report["referenced"]+1:
            raise ValueError("Archive verification failed")
    return report


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("json", type=Path)
    cli.add_argument("images", type=Path)
    cli.add_argument("--project", type=Path)
    cli.add_argument("--zip", type=Path)
    args = cli.parse_args()
    if bool(args.project) != bool(args.zip):
        cli.error("Use --project and --zip together")
    try:
        rig = json.loads(args.json.read_text(encoding="utf-8-sig"))
        report = (package(rig, args.images, args.project, args.zip)
                  if args.zip else audit(rig, args.images))
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile) as problem:
        cli.error(str(problem))
    print(json.dumps(report, indent=2))
    raise SystemExit(1 if report["errors"] else 0)

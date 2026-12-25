from pathlib import Path
from tempfile import TemporaryDirectory
import importlib.util
import json
import re
import struct
import sys
import unittest
import zipfile
import zlib

ROOT = Path(__file__).resolve().parents[1]


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


installer = module("installer", "install.py")
audit = module("audit", "skills/spine-delivery/scripts/audit.py")
graph = module("graph", "skills/spine-motion/scripts/review_keys.py")


def png():
    def chunk(t, buf):
        return struct.pack(">I",len(buf))+t+buf+struct.pack(">I",zlib.crc32(t+buf))
    header = struct.pack(">IIBBBBB",1,1,8,6,0,0,0)
    return (b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",header) +
            chunk(b"IDAT",zlib.compress(bytes([0,255,180,40,255])))+chunk(b"IEND",b""))


class Tools(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.images = self.root / "images"
        self.images.mkdir()
        self.art = {"path":"fx_", "width":1,"height":1,
                    "sequence":{"count":2, "start":0, "digits":2}}
        self.entries = {"splash":self.art}
        self.rig = {"skeleton":{"spine":"4.2.43", "images":"./images/"},
                    "skins":[{"name":"default","attachments":{"slot":self.entries}}]}
        for name in ("fx_00.png","fx_01.png","unused.png"):
            (self.images/name).write_bytes(png())

    def test_installation(self):
        self.assertEqual(len(installer.install(self.root, installer.TARGETS, True)),8)
        self.assertFalse((self.root/".agents").exists())
        dests = installer.install(self.root, installer.TARGETS)
        for path in dests:
            content = (path/"SKILL.md").read_text(encoding="utf8")
            self.assertTrue(content.startswith("---\nname: "+path.name+"\ndescription: "))
            for link in re.findall(r"\]\(([^)]+)\)", content):
                self.assertTrue((path/link).is_file(),link)
        with self.assertRaises(FileExistsError):
            installer.install(self.root, installer.TARGETS)

    def test_preflight(self):
        installer.install(self.root, ["claude"])
        with self.assertRaises(FileExistsError):
            installer.install(self.root, installer.TARGETS)
        self.assertFalse((self.root/".agents").exists())

    def test_graph(self):
        fixture = json.loads((ROOT/"examples/flight.json").read_text())
        results = list(graph.inspect(fixture))
        self.assertEqual(results[0]["frame"],6)
        self.assertEqual(results[1]["clip"],"two_pushes")
        self.assertEqual(results[1]["decision"],"check beat")
        self.assertEqual(results[2]["keep_for"],["x"])
        self.assertEqual([x["keep_for"] for x in results[3:]], [["y"], ["y"]])
        self.assertNotIn("one_beat_fitted", [r["clip"] for r in results])
        curve = fixture["animations"]["one_beat_fitted"]["bones"]["kite"]["translatey"][0]["curve"]
        self.assertAlmostEqual((3*curve[1]+3*curve[3]+100)/8,25,places=5)

    def test_stepped(self):
        rig = {"animations":{"a":{"bones":{"q":{"rotate":[{"curve":"stepped"},
               {"time":1,"value":1},{"time":2,"value":2}]}}}}}
        self.assertEqual(list(graph.inspect(rig)),[])

    def test_sequence_and_missing(self):
        r = audit.audit(self.rig,self.images)
        self.assertEqual(r["rgba8_bytes"],8)
        self.assertEqual(r["unreferenced"],["unused.png"])
        (self.images/"fx_00.png").rename(self.images/"lost.png")
        self.assertIn("fx_00.png",audit.audit(self.rig,self.images)["errors"][0])
        self.art["height"]=2
        self.assertEqual(len(audit.audit(self.rig,self.images)["errors"]),2)

    def test_wrong_path(self):
        for bad in ["../outside","/outside","a:b","a\\b","sub/../jump"]:
            self.art["path"]=bad
            with self.assertRaises(ValueError):
                audit.references(self.rig)

    def test_collisions(self):
        self.entries["variant"]=dict(self.art,path="FX_")
        with self.assertRaises(ValueError):
            audit.references(self.rig)
        self.entries["variant"]=dict(self.art,height=2)
        with self.assertRaises(ValueError):
            audit.references(self.rig)

    def test_zip(self):
        project = self.root/"Sample.spine"
        project.write_bytes(b"test-only placeholder")
        out = self.root/"sample.zip"
        audit.package(self.rig,self.images,project,out)
        with zipfile.ZipFile(out) as z:
            self.assertEqual(set(z.namelist()),{"Sample/Sample.spine",
                "Sample/images/fx_00.png","Sample/images/fx_01.png"})
        with self.assertRaises(FileExistsError):
            audit.package(self.rig,self.images,project,out)

    def test_bad_image(self):
        (self.images/"fx_00.png").write_bytes(b"invalid")
        with self.assertRaises(ValueError):
            audit.audit(self.rig,self.images)


if __name__ == "__main__":
    unittest.main()

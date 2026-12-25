import importlib.util
import json
from pathlib import Path
import unittest

root=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("density",root/"skills/spine-delivery/scripts/texture_plan.py")
density=importlib.util.module_from_spec(spec)
spec.loader.exec_module(density)


class Density(unittest.TestCase):
    def test_demo(self):
        samples=json.loads((root/"examples/coverage.json").read_text())
        mist,ribbon,unseen=list(density.plan(samples))
        self.assertEqual(mist["size"],[520,260])
        self.assertEqual(mist["rgba8_bytes_saved"],4*30*(500000-520*260))
        self.assertEqual(ribbon["size"],[800,400])
        self.assertEqual(unseen["rgba8_bytes_saved"],0)

    def test_shear(self):
        s=[[0,0],[1,0],[0,1]]
        self.assertAlmostEqual(density.triangle_gain(s,[[1,1],[2,1],[2,2]]),(1+5**0.5)/2)
        self.assertAlmostEqual(density.triangle_gain(s,[[1,1],[1,3],[4,1]]),3)
        with self.assertRaises(ValueError):
            density.triangle_gain([[0,0],[1,0],[2,0]],s)

    def test_duplicates(self):
        obj={"source":"leaf","size":[80,120]}
        with self.assertRaises(ValueError):
            list(density.plan([obj,obj]))

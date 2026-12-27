"""Run only metric definitions from the public notebook on synthetic arrays."""
import ast
import json
import unittest
from pathlib import Path
import numpy as np

NOTEBOOK = Path(__file__).resolve().parents[1] / "BARAM2026_physics_forward_validation_LightGBM.ipynb"
nb = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
definitions = [node for cell in nb["cells"] if cell["cell_type"] == "code"
               for node in ast.parse("".join(cell["source"])).body
               if isinstance(node, ast.FunctionDef) and node.name in {"group_metric","competition_metric"}]
assert len(definitions) == 2
namespace = {"np":np,"TARGET_COLS":["a","b","c"],"CAPACITY_KWH":{"a":100,"b":100,"c":100}}
exec(compile(ast.Module(body=definitions,type_ignores=[]),str(NOTEBOOK),"exec"),namespace)
group_metric = namespace["group_metric"]
competition_metric = namespace["competition_metric"]

class MetricTests(unittest.TestCase):
    def test_perfect_prediction_and_excluded_low_generation(self):
        result=group_metric([50,9],[50,999],100)
        self.assertEqual(result["score"],1)
        self.assertEqual(result["n_eval"],1)

    def test_compensation_thresholds(self):
        result=group_metric([50,50,50],[56,58,59],100)
        self.assertAlmostEqual(result["ficr"],7/12)

    def test_missing_prediction_cannot_improve_score(self):
        with self.assertRaisesRegex(ValueError,"non-finite"):
            group_metric([50,50],[50,np.nan],100)
        self.assertEqual(group_metric([50,9],[50,np.nan],100)["n_eval"],1)

    def test_invalid_capacity_and_shape(self):
        for capacity in (0,-1,np.inf,np.nan):
            with self.assertRaises(ValueError):
                group_metric([50],[50],capacity)
        with self.assertRaises(ValueError):
            group_metric([[50]],[[50]],100)
        with self.assertRaises(ValueError):
            competition_metric([[50,50]],[[50,50]])

    def test_three_group_aggregate(self):
        self.assertEqual(competition_metric([[50,50,50]],[[50,50,50]])["score"],1)

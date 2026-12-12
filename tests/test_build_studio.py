"""Exercise the public Studio builder without requiring browser dependencies."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "scripts" / "build_studio.py"
TEMPLATE = ROOT / "studio.html"
TAG = '<script id="li-plan" type="application/json">'


class StudioBuilderTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.output = Path(temp.name) / "nested" / "测试 studio.html"
        self.input = Path(temp.name) / "plan.json"

    def build(self, *args, ok=True):
        result = subprocess.run(
            [sys.executable, BUILDER, self.output, *args],
            text=True, capture_output=True,
        )
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), str(self.output.resolve()))
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)

    def make_plan(self, icon, states):
        self.input.write_text(json.dumps({"icon": icon, "states": states}), encoding="utf-8")

    def embedded_plan(self):
        html = self.output.read_text(encoding="utf-8")
        self.assertEqual(html.count(TAG), 1)
        before, rest = html.split(TAG)
        payload, after = rest.split("</script>", 1)
        self.assertTrue(after.startswith("\n</head>"))
        self.assertNotIn("<", payload)
        self.assertEqual(before + after[1:], TEMPLATE.read_text(encoding="utf-8"))
        return json.loads(payload)

    def test_plain_export_is_an_exact_copy(self):
        self.build()
        self.assertEqual(self.output.read_bytes(), TEMPLATE.read_bytes())

    def test_single_state_with_override_and_untrusted_label(self):
        state = {"id": "only", "label": '静息</ScRiPt><script>alert("x")</script>', "pose": "idle"}
        self.make_plan("unrecognized", [dict(state, source="private", needsReview=True)])
        self.build("--plan", self.input, "--icon", "heart")
        self.assertEqual(self.embedded_plan(), {"icon": "heart", "states": [state]})

    def test_more_than_six_states_can_share_poses(self):
        rows = [{"id": str(i), "label": f"第{i}步", "pose": "active"} for i in range(9)]
        self.make_plan("update", rows)
        self.build("--plan", self.input)
        self.assertEqual(self.embedded_plan(), {"icon": "update", "states": rows})

    def test_invalid_input_preserves_previous_output(self):
        self.build()
        state = {"id": "a", "label": "A", "pose": "idle"}
        for icon, states in [
            ("unknown", [state]), ("cloud", []), ("mail", [None]),
            ("lock", [state, state]), ("bell", [dict(state, pose="invalid")]),
            ("paper", [dict(state, label=" ")]), ("drop", [dict(state, id=None)]),
        ]:
            with self.subTest(icon=icon):
                self.make_plan(icon, states)
                self.build("--plan", self.input, ok=False)
                self.assertEqual(self.output.read_bytes(), TEMPLATE.read_bytes())

    def test_reject_output_that_would_overwrite_the_plan(self):
        self.make_plan("heart", [{"id": "on", "label": "收藏", "pose": "success"}])
        original = self.input.read_bytes()
        self.output = self.input
        self.build("--plan", self.input, ok=False)
        self.assertEqual(self.input.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()

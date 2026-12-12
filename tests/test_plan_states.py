"""Run from the skill root with python3 -m unittest discover -s tests."""
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from plan_states import plan_states


def labels(plan):
    return [row["label"] for row in plan["states"]]


class StatePlanTests(unittest.TestCase):
    def test_catalog_parity(self):
        code = (ROOT / "assets/living-icon.js").read_text(encoding="utf-8")
        for name, count in dict(cloud=4, bulb=2, paper=3, mail=5, heart=2,
                               drop=3, bell=3, lock=2, update=4).items():
            with self.subTest(icon=name):
                block = re.search(r"\b" + name + r":\{((?:\w+:\[.*?\],?)+)\}", code)
                self.assertIsNotNone(block)
                captions = re.findall(r"(\w+):\['([^']*)','([^']*)'\]", block[1])
                plan = plan_states(name)
                self.assertEqual(plan["count"], count)
                self.assertEqual([s["pose"] for s in plan["states"]], [c[0] for c in captions])
                self.assertEqual(labels(plan), [c[1] for c in captions])
                self.assertEqual(labels(plan_states(name, lang="en")), [c[2] for c in captions])

    def test_names_take_priority(self):
        names = ["到达", "离开", "重试", "更新中", "更新失败", "已更新", "延期"]
        plan = plan_states("update", states=names, count=2)
        self.assertEqual(labels(plan), names)
        self.assertEqual(plan["states"][5]["pose"], "success")
        self.assertEqual(len({s["id"] for s in plan["states"]}), 7)
        self.assertTrue(plan["notes"])
        self.assertFalse(any(s["needsReview"] for s in plan["states"]))

    def test_exact_count_and_partial_input(self):
        for n in [1, 2, 3, 6, 7, 12]:
            self.assertEqual(len(plan_states("paper", count=n)["states"]), n)
        plan = plan_states("heart", count=7, states=["未收藏"])
        self.assertEqual(labels(plan)[:2], ["未收藏", "已收藏"])
        self.assertEqual(plan["states"][-1]["source"], "placeholder")
        self.assertTrue(all(r["needsReview"] for r in plan["states"][1:]))

    def test_business_context_overrides_artwork(self):
        cases = [("装饰，无交互", 1), ("本地收藏", 2), ("异步收藏，失败可重试", 4),
                 ("异步收藏，需要排队，失败可重试", 5), ("异步收藏，无失败", 3)]
        for scene, count in cases:
            self.assertEqual(plan_states("heart", scene=scene)["count"], count)
        self.assertEqual(plan_states(scene="local favorite", lang="en")["icon"], "heart")
        self.assertEqual(labels(plan_states("bell", scene="toggle", lang="en")), ["Off", "On"])
        self.assertNotIn("排队中", labels(plan_states("mail", scene="无需排队")))

    def test_realistic_favorite_prompts(self):
        for lang, local, remote, review in [
            ("zh-CN", "本地收藏，点一次收藏、再点一次取消", "收藏需要同步服务器，提交中，提交失败可重试",
             "请先判断状态，给我看预览"),
            ("en", "Local favorite. Tap to save, tap again to remove.",
             "Favorites sync to the server. Show submitting and retry on submission failure.",
             "Determine the states and show a preview."),
        ]:
            for text, poses in [(local, ["idle", "success"]), (remote, ["idle", "active", "success", "error"])]:
                plan = plan_states(scene=text + " " + review, lang=lang)
                self.assertEqual(plan["icon"], "heart")
                self.assertEqual([s["pose"] for s in plan["states"]], poses)

    def test_minimal_unknown_and_product_mode(self):
        self.assertEqual(plan_states(scene="奇怪的新设计")["count"], 1)
        self.assertEqual(plan_states("mail", mode="product")["count"], 1)
        plan = plan_states("heart", mode="product", scene="本地收藏")
        self.assertEqual(plan["count"], 2)
        self.assertTrue(all(s["needsReview"] for s in plan["states"]))

    def test_sync_does_not_duplicate_idle(self):
        plan = plan_states(scene="云同步，等待、正在同步、已同步、同步失败")
        self.assertEqual(labels(plan), ["等待同步", "同步中", "已同步", "同步失败"])
        rows = plan_states(states=["下载中", "下载完成", "下载失败"])["states"]
        self.assertEqual([row["pose"] for row in rows], ["active", "success", "error"])

    def test_cli(self):
        command = [sys.executable, str(ROOT / "scripts/plan_states.py")]
        result = subprocess.check_output(command + ["--states", "首次，二次", "Last one"])
        self.assertEqual(labels(json.loads(result)), ["首次", "二次", "Last one"])
        for invalid in [["--count", "0"], ["--count", "-1"], ["--states", "A,,B"]]:
            self.assertEqual(subprocess.run(command + invalid, capture_output=True).returncode, 2)


if __name__ == "__main__":
    unittest.main()


import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from danca_atelie.core import DEMO, chart_svg, plan, summary
from danca_atelie.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestPlan(unittest.TestCase):
    def test_demo_plan(self):
        p = plan(DEMO)
        self.assertEqual(p["sessions"], 24)
        self.assertEqual(p["rehearsalHours"], 36)
        self.assertEqual(p["budget"], 2210)
        self.assertEqual([ph["sessions"] for ph in p["phases"]], [6, 12, 6])
        self.assertEqual(p["casting"], {"leads": 2, "soloists": 3, "ensemble": 7})
        self.assertEqual(p["warnings"], [])

    def test_warnings(self):
        p = plan({"theme": "X", "dancers": 30, "minutes": 60, "weeks": 2,
                  "sessionsPerWeek": 2, "props": []})
        for code in ("tight_schedule", "large_cast", "no_props", "long_piece"):
            self.assertIn(code, p["warnings"])

    def test_rejects_invalid(self):
        with self.assertRaises(ValueError):
            plan({"dancers": 0, "weeks": 8, "sessionsPerWeek": 3, "minutes": 25})
        with self.assertRaises(ValueError):
            plan([])

    def test_summary_and_chart(self):
        p = plan(DEMO)
        s = summary(p)
        self.assertEqual(s["metrics"]["sessions"], 24)
        self.assertEqual(len(s["items"]), 3)
        self.assertEqual(chart_svg(p), chart_svg(p))
        self.assertIn("Build", chart_svg(p))
        json.dumps(s)

    def test_page_trilingual(self):
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE)
        self.assertIn('localStorage.getItem("ara1354-lang") || "en"', PAGE)
        self.assertIn('localStorage.setItem("ara1354-lang"', PAGE)
        self.assertIn('<html lang="en">', PAGE)
        for key in ('"title":', '"subtitle":', '"run":', '"m_sessions":',
                    '"w_tight_schedule":', '"footer":'):
            self.assertEqual(PAGE.count(key), 3, key)

    def test_readmes_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("README.pt-BR.md", text)
            self.assertIn("README.es.md", text)
            self.assertIn("assets/demo.gif", text)

if __name__ == "__main__":
    unittest.main()

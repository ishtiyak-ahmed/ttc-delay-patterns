"""Offline checks for the v2 website manuscript and rendering contract."""
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT = ROOT / "website/content/ttc-case-study-v2.md"
APP = ROOT / "website/src/App.tsx"


class WebsiteV2ContentTests(unittest.TestCase):
    def test_final_manuscript_has_exact_six_section_sequence(self):
        text = MANUSCRIPT.read_text()
        headings = re.findall(r"^# (0[1-6] — .+)$", text, re.MULTILINE)
        self.assertEqual(headings, [
            "01 — Project Overview",
            "02 — Data & Methodology",
            "03 — Data Enrichment & Validation",
            "04 — Analytical Findings",
            "05 — Discussion & Limitations",
            "06 — Conclusion & Next Steps",
        ])

    def test_publication_preserves_manuscript_and_renders_new_sources(self):
        app=APP.read_text()
        self.assertIn("../content/ttc-publication.md?raw",app)
        self.assertIn("../content/technical-notes.md?raw",app)
        self.assertIn("body(s.body,s.id)",app)
        self.assertTrue(MANUSCRIPT.is_file())

    def test_pending_portfolio_and_authentic_final_captures_remain_explicit(self):
        import json
        app=APP.read_text();captures=json.loads((ROOT/'website/src/data/report-captures.json').read_text())
        self.assertIn('Portfolio URL has not yet been supplied',app)
        self.assertEqual([c['id'] for c in captures],[1,2,3])
        self.assertTrue(all(c['file'] and c['verified'] for c in captures))
        self.assertIn('Enlarge original capture',app)
        self.assertNotIn('capture pending',app)
        self.assertNotIn('DashboardPlaceholder',app)


if __name__ == "__main__":unittest.main()

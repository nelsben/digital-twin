"""Checks for the filled month-1 scorecard in the Fernhill sample: the file
exists and is fully filled, every This month cell carries a label, measured
cells carry a date, the decision rows are as agreed, and every link resolves.

Standard library only. Run with: python3 -m unittest tests.test_sample_fernhill_scorecard
(or: python3 -m unittest discover -s tests)
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARD = (ROOT / "engagements" / "sample-fernhill" / "personas"
        / "account-executive" / "scorecards" / "month-1.md")
TEMPLATE = ROOT / "starter-kit" / "templates" / "pilot" / "scorecard.md"
LAYERS = ("Adoption", "Quality", "Value", "Safety")
LABELS = ("measured:", "illustrative:", "not available:", "not applicable:")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def read():
    return CARD.read_text(encoding="utf-8")


def headings(text):
    return re.findall(r"^#+ (.+?)\s*$", text, re.M)


def section_rows(text, heading):
    """Data rows (cells lists) of the first table under a '## heading'."""
    m = re.search(r"^## " + re.escape(heading) + r"\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    rows = []
    for line in (m.group(1) if m else "").splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(cells)
    return rows[2:]  # drop header and separator


def template_measures():
    text = TEMPLATE.read_text(encoding="utf-8")
    names = []
    for layer in LAYERS:
        for row in section_rows(text, layer):
            names.append(re.sub(r"^\[|\]\([^)]*\)$", "", row[0]))
    return names


class Month1ScorecardTest(unittest.TestCase):
    def test_file_exists(self):
        self.assertTrue(CARD.is_file())

    def test_no_fill_in_or_html_comment(self):
        text = read()
        self.assertNotIn("FILL IN", text)
        self.assertNotIn("<!--", text)
        self.assertNotIn("-->", text)

    def test_headings(self):
        found = headings(read())
        for heading in ("Per task", "Decision this month", "Actions"):
            self.assertIn(heading, found)
        for layer in LAYERS:
            self.assertTrue(any(layer in h for h in found), layer)

    def test_all_measures_present(self):
        measures = template_measures()
        self.assertEqual(len(measures), 13)
        text = read()
        for name in measures:
            self.assertIn(name, text)

    def test_this_month_cells_are_labelled(self):
        text = read()
        for layer in LAYERS:
            rows = section_rows(text, layer)
            self.assertTrue(rows, layer)
            for row in rows:
                self.assertEqual(len(row), 7, row)
                self.assertTrue(row[4].startswith(LABELS), row[4])

    def test_measured_cells_carry_a_2026_date(self):
        text = read()
        count = 0
        for layer in LAYERS:
            for row in section_rows(text, layer):
                if row[4].startswith("measured:"):
                    count += 1
                    self.assertRegex(row[4], r"2026-\d\d-\d\d")
        self.assertGreater(count, 0)

    def test_per_task_and_decision_rows(self):
        text = read()
        for heading in ("Per task", "Decision this month"):
            rows = section_rows(text, heading)
            self.assertEqual(len(rows), 2, heading)
            self.assertTrue(rows[0][0].startswith("S1"), rows[0][0])
            self.assertTrue(rows[1][0].startswith("S2"), rows[1][0])
        decisions = section_rows(text, "Decision this month")
        self.assertIn("stay", decisions[0][1].lower())
        self.assertIn("move up one level", decisions[1][1].lower())

    def test_relative_links_resolve(self):
        for target in LINK.findall(read()):
            if re.match(r"[a-z]+:", target):
                continue
            path = target.split("#")[0]
            if path:
                self.assertTrue((CARD.parent / path).exists(), target)

    def test_notice_near_top(self):
        self.assertIn("invented", "\n".join(read().splitlines()[:10]))


if __name__ == "__main__":
    unittest.main()

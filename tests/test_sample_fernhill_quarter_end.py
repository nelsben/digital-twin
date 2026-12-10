"""Checks for the quarter-end review in the Fernhill sample: the file exists
and is short, the notice is near the top, the seven sections come in order,
every figure cell carries a label, measured cells carry a date, the only dates
are the three measurement dates, the decision and action rows are as agreed,
every relative link resolves, and the README lists the file.

Standard library only. Run with: python3 -m unittest tests.test_sample_fernhill_quarter_end
(or: python3 -m unittest discover -s tests)
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "engagements" / "sample-fernhill"
REVIEW = FOLDER / "quarter-end-review.md"
README = FOLDER / "README.md"
LABELS = ("measured:", "illustrative:", "forecast:", "not available:", "not applicable")
SECTIONS = (
    "Before and after",
    "The two weeks at level 2",
    "What it costs to run",
    "Is the return there",
    "Decisions for the sponsor",
    "Actions from month 1",
    "Hand-over pack",
)
DATES = {"2026-12-03", "2026-12-06", "2026-12-10"}
BANNED = ("leverage", "unlock", "seamless", "robust", "streamline", "empower",
          "journey", "solution")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def read():
    return REVIEW.read_text(encoding="utf-8")


def section_rows(text, heading):
    """Data rows (cell lists) of the first table under a '## heading'."""
    m = re.search(r"^## " + re.escape(heading) + r"\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    rows = []
    for line in (m.group(1) if m else "").splitlines():
        if line.startswith("|"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows[2:]  # drop header and separator


class QuarterEndReviewTest(unittest.TestCase):
    def test_file_exists_and_is_short(self):
        self.assertTrue(REVIEW.is_file())
        self.assertLess(len(read().splitlines()), 130)

    def test_notice_near_top(self):
        self.assertIn("invented", "\n".join(read().splitlines()[:10]))

    def test_no_fill_in_or_html_comment(self):
        text = read()
        self.assertNotIn("FILL IN", text)
        self.assertNotIn("<!--", text)
        self.assertNotIn("-->", text)

    def test_sections_in_order(self):
        found = re.findall(r"^## (.+?)\s*$", read(), re.M)
        self.assertEqual(found, list(SECTIONS))

    def test_before_and_after_rows_are_labelled(self):
        rows = section_rows(read(), "Before and after")
        self.assertEqual(len(rows), 7)
        for row in rows:
            self.assertEqual(len(row), 5, row)
            self.assertTrue(row[1].startswith(LABELS), row[1])
            self.assertTrue(row[3].startswith(LABELS), row[3])

    def test_measured_cells_carry_a_date(self):
        text = read()
        cells = [c for line in text.splitlines() if line.startswith("|")
                 for c in line.strip().strip("|").split("|") if c.strip().startswith("measured:")]
        paras = [p.strip() for p in re.split(r"\n\s*\n", text)
                 if p.strip().startswith("measured:")]
        self.assertTrue(cells)
        self.assertTrue(paras)
        for item in cells + paras:
            self.assertRegex(item, r"2026-\d\d-\d\d")

    def test_only_the_three_measurement_dates(self):
        self.assertEqual(set(re.findall(r"2026-\d\d-\d\d", read())), DATES)

    def test_decision_rows(self):
        rows = section_rows(read(), "Decisions for the sponsor")
        self.assertEqual(len(rows), 3)
        for row in rows:
            self.assertEqual(len(row), 4, row)
            self.assertIn("Maren Holt", row[-1])

    def test_action_rows(self):
        self.assertEqual(len(section_rows(read(), "Actions from month 1")), 5)

    def test_relative_links_resolve(self):
        targets = LINK.findall(read())
        self.assertTrue(targets)
        for target in targets:
            if re.match(r"[a-z]+:", target):
                continue
            path = target.split("#")[0]
            if path:
                self.assertTrue((REVIEW.parent / path).exists(), target)

    def test_no_banned_words(self):
        text = read().lower()
        for word in BANNED:
            self.assertNotRegex(text, r"\b" + word, word)
        self.assertNotRegex(text, r"\b(agent|bot)s?\b")
        self.assertNotIn("!", text)

    def test_readme_links_the_review(self):
        self.assertIn("quarter-end-review.md", README.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

"""Checks that the Fernhill scorecard and quarter-end review say what the
re-read and the re-run of the morning-list checks showed: the old causes and
the old status are gone, and the corrected causes, the re-run counts and the
done action are present.

Standard library only. Run with: python3 -m unittest tests.test_sample_fernhill_corrections
(or: python3 -m unittest discover -s tests)
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "engagements" / "sample-fernhill"
REVIEW = FOLDER / "quarter-end-review.md"
SCORECARD = (FOLDER / "personas" / "account-executive" / "scorecards"
             / "month-1.md")


def section_rows(text, heading):
    """Data rows (cell lists) of the first table under a '## heading'."""
    m = re.search(r"^## " + re.escape(heading) + r"\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    rows = []
    for line in (m.group(1) if m else "").splitlines():
        if line.startswith("|"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows[2:]  # drop header and separator


class ScorecardCorrectionsTest(unittest.TestCase):
    def setUp(self):
        self.text = SCORECARD.read_text(encoding="utf-8")

    def test_old_causes_are_gone(self):
        self.assertNotIn("the day list was not shown as a card", self.text)
        self.assertNotIn("one run started without pulling new data", self.text)

    def test_corrected_causes_are_present(self):
        self.assertIn("did a dry run, with no model call and nothing pushed", self.text)


class QuarterEndCorrectionsTest(unittest.TestCase):
    def setUp(self):
        self.text = REVIEW.read_text(encoding="utf-8")

    def test_old_phrases_are_gone(self):
        for phrase in (
            "it started the run when the data pull had not happened in 3 of 3",
            "the day list was not shown as its card",
            "two still fail in 3 of 3",
            "not yet good enough to move up",
        ):
            self.assertNotIn(phrase, self.text, phrase)

    def test_corrected_phrases_are_present(self):
        for phrase in (
            "the undo request passed in 3 of 3 runs",
            "2.38 for 24 more runs after the fixes",
            "on the fixed version of the plugin",
            "each passed in 3 of 3",
        ):
            self.assertIn(phrase, self.text, phrase)

    def test_fourth_action_row_is_done(self):
        rows = section_rows(self.text, "Actions from month 1")
        self.assertGreaterEqual(len(rows), 4)
        row = rows[3]
        self.assertTrue(row[0].startswith("Fix the three failed morning-list checks"), row[0])
        self.assertTrue(row[2].startswith("done; measured: 2026-12-10"), row[2])


if __name__ == "__main__":
    unittest.main()

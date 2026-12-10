"""The Fernhill sample is built and packaged as a draft (OPS-84): the two pilot
artifacts (S1, S2) are drafted with no FILL IN left, the kit's check passes on
the persona folder, and the package wrote a deploy checklist.

Standard library only. Run with: python3 -m unittest tests.test_sample_fernhill_build
(or: python3 -m unittest discover -s tests)
"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CUSTOMER = ROOT / "engagements" / "sample-fernhill"
PERSONA = CUSTOMER / "personas" / "account-executive"
BUILD_JSON = PERSONA / "build" / "build.json"
DEPLOY_MD = CUSTOMER / "build" / "deploy.md"
CLI = (
    ROOT
    / "partner-kit"
    / "plugins"
    / "twin-consultant"
    / "scripts"
    / "twincard"
    / "cli.py"
)
PILOT = ("S1", "S2")


def load_build():
    return json.loads(BUILD_JSON.read_text(encoding="utf-8"))


def artifacts_by_task(build):
    found = {}
    for art in build["artifacts"]:
        found[art.get("id")] = art
    return found


class FernhillBuildTest(unittest.TestCase):
    def test_build_json_lists_an_artifact_for_s1_and_s2(self):
        self.assertTrue(BUILD_JSON.is_file(), "build/build.json is missing")
        found = artifacts_by_task(load_build())
        for task in PILOT:
            self.assertIn(task, found, "no artifact for " + task)

    def test_s1_and_s2_are_not_scaffolded(self):
        found = artifacts_by_task(load_build())
        for task in PILOT:
            self.assertNotEqual(found[task]["status"], "scaffolded", task)

    def test_no_listed_file_for_s1_or_s2_holds_fill_in(self):
        found = artifacts_by_task(load_build())
        for task in PILOT:
            files = found[task]["files"]
            self.assertTrue(files, task + " lists no file")
            for entry in files:
                rel = entry["path"] if isinstance(entry, dict) else entry
                path = ROOT / rel
                self.assertTrue(path.is_file(), "missing file " + str(path))
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("FILL IN", text, str(path))

    def test_kit_check_exits_zero_on_the_persona_folder(self):
        result = subprocess.run(
            [sys.executable, str(CLI), "check", str(PERSONA)],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_package_wrote_the_deploy_checklist(self):
        self.assertTrue(DEPLOY_MD.is_file(), "build/deploy.md is missing")


if __name__ == "__main__":
    unittest.main()

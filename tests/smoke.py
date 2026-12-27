"""Offline smoke tests. Only fictional input is used."""
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/application-desk"


def run_measure(sample, *options):
    return subprocess.run([sys.executable, "-B", str(SKILL / "scripts/measure.py"), *options],
                          text=True, input=sample, capture_output=True)


class ApplicationDeskTests(unittest.TestCase):
    def test_count_and_boundary(self):
        example = "We co-designed a café.\n"
        run = run_measure(example, "--limit", "4")
        self.assertEqual(run.returncode, 0)
        self.assertEqual(json.loads(run.stdout)["words"], 4)
        self.assertEqual(run_measure(example, "--limit", "3").returncode, 1)

    def test_characters(self):
        run = run_measure("共同\n学习\n", "--unit", "characters", "--limit", "5")
        self.assertEqual(json.loads(run.stdout)["characters"], 5)
        self.assertEqual(run.returncode, 0)

    def test_timing(self):
        run = run_measure("x " * 121, "--wpm", "120", "--unit", "seconds", "--limit", "60")
        self.assertEqual(run.returncode, 1)
        self.assertEqual(json.loads(run.stdout)["estimated_seconds"], 60.5)

    def test_invalid(self):
        self.assertEqual(run_measure("   ").returncode, 2)
        self.assertEqual(run_measure("hello", "--wpm", "0").returncode, 2)

    def test_skill_is_self_contained(self):
        entry = SKILL / "SKILL.md"
        visited = set()
        pending = [entry]
        while pending:
            doc = pending.pop()
            if doc in visited:
                continue
            visited.add(doc)
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if "://" in link:
                    continue
                target = (doc.parent / link.split("#")[0]).resolve()
                self.assertIn(SKILL, target.parents)
                if target.suffix == ".md":
                    pending.append(target)
        self.assertEqual(visited, set(SKILL.rglob("*.md")))

    def test_links(self):
        for doc in [ROOT/"AGENTS.md", ROOT/"CLAUDE.md", ROOT/"README.md", *SKILL.rglob("*.md")]:
            for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if "://" not in target:
                    path = (doc.parent / target.split("#")[0]).resolve()
                    self.assertTrue(path.is_file(), (doc, target))
                    self.assertIn(ROOT, path.parents)

    @unittest.skipUnless((ROOT / ".git").exists(), "requires Git checkout")
    def test_private_data_stays_local(self):
        for name in ["private/case/notes.md", "private/case/answers.md", "uploads/cv.pdf",
                     "applications/pitch.txt", ".env"]:
            subprocess.run(["git", "check-ignore", "-q", name], cwd=ROOT, check=True)
        names = subprocess.check_output(["git", "ls-files", "--", "private", "applications",
                                         "profiles", "uploads", "drafts", "outputs", "work"], cwd=ROOT)
        self.assertFalse(names)


if __name__ == "__main__":
    unittest.main()

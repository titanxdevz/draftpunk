import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/blog-writter"
CLI = SKILL / "scripts/blog.py"


class SkillTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.folder = Path(scratch.name)
        self.post = self.folder / "blog.md"
        self.post.write_text("# One queue\n\nThree arrivals.", encoding="utf8")
        self.archive = self.folder / "demo.zip"

    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, CLI, *args], capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result

    def test_examples_round_trip(self):
        for slug, count in [("geyser-floodgate", 7), ("openclaw-ubuntu", 8)]:
            folder = ROOT / "examples" / slug
            target = self.folder / (slug + ".zip")
            self.cli("pack", folder / "blog.md", target)
            with zipfile.ZipFile(target) as z:
                self.assertEqual(len(z.namelist()), count + 1)
                self.assertIn("images/cover.png", z.namelist())
                for name in z.namelist():
                    self.assertEqual(z.read(name), (folder / name).read_bytes())

    def test_prompt_bundle_does_not_include_other_files(self):
        args = ("pack", self.post, self.archive, "--prompt-only")
        self.cli(*args, success=False)
        (self.folder / "image-prompts.md").write_text("Draw a narrow gate.")
        (self.folder / "notes.txt").write_text("unpublished")
        self.cli(*args)
        with zipfile.ZipFile(self.archive) as z:
            self.assertEqual(set(z.namelist()), {"blog.md", "image-prompts.md"})
        self.cli(*args, success=False)

    def test_missing_cover_and_missing_assets(self):
        self.cli("pack", self.post, self.archive, success=False)
        self.post.write_text("# Post\n\n![Cover](images/cover.png)")
        self.cli("pack", self.post, self.archive, "--no-cover", success=False)
        self.assertFalse(self.archive.exists())

    def test_figure_and_references(self):
        fig = self.folder / "images/cover.svg"
        self.cli("figure", fig, "A & B", "First|One < two", "Last|Two")
        self.post.write_text("# Queue\n\n![Queue](images/cover.svg)")
        self.cli("pack", self.post, self.archive)
        rows = [
            json.loads(line)
            for line in (SKILL / "references/posts.jsonl")
            .read_text(encoding="utf8")
            .splitlines()
        ]
        self.assertEqual(len({r["url"] for r in rows}), 35)
        self.assertIn(b"G5 | tutorial", self.cli("find", "tutorial").stdout)


if __name__ == "__main__":
    unittest.main()

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from typer.testing import CliRunner

import build
from ci import intent_checks


class SkillSizeTests(unittest.TestCase):
    def build_skill(self, root: Path, body: str):
        own, dist = root / "own", root / "dist"
        skill = own / "demo"
        skill.mkdir(parents=True)
        # Frontmatter and supporting files have separate budgets from the body.
        (skill / "SKILL.md").write_text("---\r\nname: demo\r\ndescription: " + "d" * 17_000 + "\r\n---\r\n\r\n" + body + "\n\n")
        (skill / "REFERENCE.md").write_text("reference " * 3_000)
        dist.mkdir()
        (dist / "previous.txt").write_text("previous build")
        with (
            patch.object(build, "OWN", own),
            patch.object(build, "DIST", dist),
            patch.object(build, "CACHE", root / "cache"),
            patch.object(build, "load", return_value={}),
        ):
            result = CliRunner().invoke(build.app, ["build"])
        return result, dist

    def test_build_accepts_the_limit_in_unicode_characters_and_keeps_references(self):
        with tempfile.TemporaryDirectory() as tmp:
            result, dist = self.build_skill(Path(tmp), "🙂" * 16_000)
            self.assertEqual(result.exit_code, 0, result.output)
            self.assertIn("🙂" * 16_000, (dist / "demo/SKILL.md").read_text())
            self.assertEqual((dist / "demo/REFERENCE.md").read_text(), "reference " * 3_000)

    def test_oversized_body_fails_without_replacing_the_previous_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            result, dist = self.build_skill(Path(tmp), "x" * 16_001)
            self.assertEqual(result.exit_code, 1, result.output)
            self.assertIn("16,001", result.output)
            self.assertIn("supporting files", result.output)
            self.assertEqual((dist / "previous.txt").read_text(), "previous build")
            self.assertFalse((dist / "demo").exists())

    def test_build_accepts_crlf_body_normalized_by_bloks_folder_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            result, dist = self.build_skill(Path(tmp), "x\r\n" * 6_000)
            self.assertEqual(result.exit_code, 0, result.output)
            self.assertIn(b"x\r\n" * 6_000, (dist / "demo/SKILL.md").read_bytes())

    def test_intent_checks_reject_removed_or_changed_upstream_licenses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base, dist = root / "base", root / "dist"
            for tree in (base, dist):
                (tree / "demo").mkdir(parents=True)
                (tree / "demo/SKILL.md").write_text("---\nname: demo\ndescription: Demo\n---\nInstructions.\n")
            original = "MIT license and upstream attribution\n"
            (base / "demo/LICENSE").write_text(original)
            upstream = build.Upstream(repo="acme/skills", rev="a" * 40, license="MIT",
                                      license_file="LICENSE", paths={"demo": "skills/demo"})
            built = intent_checks.BuiltSkills(dist, base, {"acme": upstream})
            for content in (None, "Other license\n", original):
                with self.subTest(content=content):
                    if content is not None:
                        (dist / "demo/LICENSE").write_text(content)
                    problems = intent_checks.run_checks(built)
                    self.assertEqual(bool(problems), content != original, problems)
                    if problems:
                        self.assertIn("LICENSE", " ".join(problems))

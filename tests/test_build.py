import base64
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


BUILD = Path(__file__).resolve().parents[1] / "kamishibai" / "scripts" / "build.py"
PAGES = '<section class="page"><figure class="koma"><script type="text/mermaid">flowchart LR\nA --> B</script></figure></section>'


class BuildTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.work = Path(directory.name)
        (self.work / "pages.html").write_text(PAGES, encoding="utf-8")

    def run_builder(self, *arguments, mermaid_url=None):
        env = os.environ.copy()
        env.pop("MERMAID_URL", None)
        if mermaid_url is not None:
            env["MERMAID_URL"] = mermaid_url
        return subprocess.run(
            [sys.executable, "-E", "-S", str(BUILD), *arguments],
            cwd=self.work,
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )

    def test_normal_build_preserves_users_build_py(self):
        existing = self.work / "build.py"
        original = b"raise RuntimeError('This script belongs to the user')\n"
        existing.write_bytes(original)

        result = self.run_builder("pages.html", "漫画", "manga.html")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(PAGES, (self.work / "manga.html").read_text(encoding="utf-8"))
        self.assertEqual(existing.read_bytes(), original)

    def test_static_build_embeds_local_javascript_and_keeps_diagram_source(self):
        mermaid = self.work / "local-mermaid.js"
        mermaid.write_text('globalThis.mermaid = { label: "テスト用の </script>" };', encoding="utf-8")

        result = self.run_builder("pages.html", "漫画", "manga.html", "--static", mermaid_url=mermaid.name)

        self.assertEqual(result.returncode, 0, result.stderr)
        offline = (self.work / "manga.static.html").read_text(encoding="utf-8")
        encoded = base64.b64encode(mermaid.read_bytes()).decode("ascii")
        self.assertIn(f';base64,{encoded}"', offline)
        self.assertNotIn(f'src="{mermaid.name}"', offline)
        self.assertIn(PAGES, offline)

    def test_missing_mermaid_reports_failure_and_preserves_static_html(self):
        existing = self.work / "manga.static.html"
        original = b"<!doctype html><title>Previous edition</title>"
        existing.write_bytes(original)

        result = self.run_builder("pages.html", "漫画", "manga.html", "--static", mermaid_url="missing-mermaid.js")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing-mermaid.js", result.stderr)
        self.assertEqual(existing.read_bytes(), original)

    def test_check_validates_pages_without_creating_output(self):
        source = self.work / "pages.html"
        for description, pages, valid in (
            ("完成した原稿", PAGES, True),
            ("空のコマ", PAGES.replace("flowchart LR\nA --> B", "  \n"), False),
            ("ページなし", '<script type="text/mermaid">flowchart LR\nA --> B</script>', False),
        ):
            with self.subTest(description=description):
                source.write_text(pages, encoding="utf-8")
                result = self.run_builder("--check", source.name)
                self.assertEqual(result.returncode == 0, valid, result.stderr)
                self.assertEqual(list(self.work.iterdir()), [source])

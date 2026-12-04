import base64
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
SAMPLES = ("oauth2", "billing", "inventory-reservation")
MERMAID = ROOT / "kamishibai" / "assets" / "mermaid-12.4.1"


def sample_folders():
    for sample in SAMPLES:
        folder = EXAMPLES / sample
        yield sample, "ja", folder
        yield sample, "en", folder / "en"


class Slides(HTMLParser):
    def __init__(self, document):
        super().__init__()
        self.pages = []
        self.sources = []
        self.language = None
        self.current_page = None
        self.in_diagram = False
        self.feed(document)
        self.close()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "html":
            self.language = attrs.get("lang")
        if "src" in attrs:
            self.sources.append((tag, attrs["src"]))
        if tag == "section" and "page" in attrs.get("class", "").split():
            self.current_page = []
            self.pages.append(self.current_page)
        if tag == "script" and attrs.get("type") == "text/mermaid":
            if self.current_page is None:
                raise ValueError("ページの外に図の原稿がある")
            self.in_diagram = True
            self.current_page.append("")

    def handle_data(self, data):
        if self.in_diagram:
            self.current_page[-1] += data

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_diagram = False
        if tag == "section":
            self.current_page = None


class SlidesTest(unittest.TestCase):
    def test_editions_preserve_each_two_page_story(self):
        for sample, language, folder in sample_folders():
            manuscript = (folder / "pages.html").read_text(encoding="utf-8")
            original = Slides(manuscript)
            editions = [folder / f"{sample}-manga-offline.html"]
            if sample == "oauth2":
                editions.append(folder / "oauth2-manga.html")
            for edition in editions:
                with self.subTest(edition=edition.name, language=language):
                    self.assertEqual([len(page) for page in original.pages], [1, 1])
                    document = edition.read_text(encoding="utf-8")
                    self.assertTrue(manuscript in document, "完成版に原稿全文が含まれていない")
                    slides = Slides(document)
                    self.assertEqual(slides.language, language)
                    self.assertEqual(slides.pages, original.pages)

    def test_offline_edition_includes_library_and_notices(self):
        library = (MERMAID / "mermaid.min.js").read_bytes()
        for sample, language, folder in sample_folders():
            with self.subTest(sample=sample, language=language):
                document = (folder / f"{sample}-manga-offline.html").read_text(encoding="utf-8")
                sources = Slides(document).sources
                self.assertTrue(all(src.startswith("data:") for _, src in sources), "配布版に外部ファイルの参照がある")
                scripts = [src for tag, src in sources if tag == "script"]
                self.assertEqual(len(scripts), 1)
                header, encoded = scripts[0].split(",", 1)
                self.assertTrue(header.endswith(";base64"))
                self.assertTrue(base64.b64decode(encoded, validate=True) == library, "配布版のMermaidが付属JSと異なる")
                for name in ("LICENSE", "THIRD_PARTY_NOTICES"):
                    notice = (MERMAID / name).read_text(encoding="utf-8").strip()
                    self.assertTrue(notice in unescape(document), f"配布版に {name} の全文がない")


if __name__ == "__main__":
    unittest.main()

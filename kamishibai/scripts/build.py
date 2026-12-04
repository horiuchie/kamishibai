#!/usr/bin/env python3
"""漫画のページを検査し、スライド形式の HTML を作る。"""
from __future__ import annotations

import argparse
import base64
import html
from html.parser import HTMLParser
from http.client import HTTPException
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import urljoin, urlsplit
from urllib.request import url2pathname, urlopen

ASSETS = Path(__file__).resolve().parent.parent / "assets"
MERMAID_VERSION = "12.4.1"
VENDOR = ASSETS / f"mermaid-{MERMAID_VERSION}"
CDN = f"https://cdn.jsdelivr.net/npm/mermaid@{MERMAID_VERSION}/dist/mermaid.min.js"
LANGUAGES = ("ja", "en")


class MangaPages(HTMLParser):
    def __init__(self):
        super().__init__()
        self.page_count = 0
        self.diagrams = []
        self.in_diagram = False

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "section" and "page" in (attributes.get("class") or "").split():
            self.page_count += 1
        if tag == "script":
            self.in_diagram = attributes.get("type") == "text/mermaid"
            if self.in_diagram:
                self.diagrams.append("")

    def handle_data(self, data):
        if self.in_diagram:
            self.diagrams[-1] += data

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_diagram = False


def check_pages(pages: str) -> tuple[int, int]:
    parser = MangaPages()
    parser.feed(pages)
    parser.close()
    if not parser.page_count:
        sys.exit("エラー: section.page が1つもない。")
    if not parser.diagrams:
        sys.exit("エラー: Mermaid のコマが1つもない。")

    for number, source in enumerate(parser.diagrams, 1):
        source = source.strip()
        if not source:
            sys.exit(f"エラー: コマ {number} の Mermaid 原稿が空。")
        front_matter = re.match(r"^---[ \t]*\r?\n(.*?)^---[ \t]*\r?$", source, re.M | re.S)
        settings = [front_matter[1]] if front_matter else []
        settings.extend(re.findall(r"%%\{\s*(?:init|initialize)\s*:(.*?)\}%%", source, re.S))
        for setting in settings:
            looks = re.findall(r"""(?:^|[,{])[ \t]*["']?look["']?\s*:\s*["']?([\w-]+)""",
                               setting, re.M)
            for look in looks:
                if look != "handDrawn":
                    sys.exit(f"エラー: コマ {number} に look: {look} が指定されている。handDrawn を指定すること。")
    return parser.page_count, len(parser.diagrams)


def mermaid_data_url(source: str | None, output_dir: Path) -> str:
    default_script = VENDOR / "mermaid.min.js"
    try:
        if source:
            url = urlsplit(urljoin(output_dir.resolve().as_uri() + "/", source))
            if url.scheme in ("https", "http"):
                with urlopen(url.geturl(), timeout=30) as response:
                    payload = response.read()
            elif url.scheme == "file" and url.netloc in ("", "localhost"):
                payload = Path(url2pathname(url.path)).read_bytes()
            else:
                raise ValueError("ローカルファイルまたは HTTP(S) の URL を指定すること")
        else:
            payload = default_script.read_bytes()
    except (OSError, HTTPException, ValueError) as error:
        sys.exit(f"Mermaid を読み込めなかった: {source or default_script} ({error})")
    if not payload.strip():
        sys.exit(f"Mermaid を読み込めなかった: {source or default_script} が空。")
    return "data:text/javascript;base64," + base64.b64encode(payload).decode("ascii")


def mermaid_notices() -> str:
    notices = []
    for name in ("LICENSE", "THIRD_PARTY_NOTICES"):
        notice = (VENDOR / name).read_text(encoding="utf-8")
        notices.append(f"{name}\n{html.escape(notice, quote=False)}")
    return '<template id="mermaid-notices"><pre>\n' + "\n".join(notices) + "</pre></template>"


def build(pages: str, title: str, out: Path, static: bool, lang: str = "ja") -> None:
    if lang not in LANGUAGES:
        raise ValueError(f"Unsupported reader language: {lang}")
    template = (ASSETS / "slides.html").read_text(encoding="utf-8")
    template = template.replace("{{LANG}}", lang)
    source = os.environ.get("MERMAID_URL")

    def document(script_url: str, notices: str) -> str:
        return (template.replace("{{MERMAID}}", html.escape(script_url))
                .replace("{{TITLE}}", html.escape(title))
                .replace("<!-- MERMAID NOTICES -->", notices)
                .replace("<!-- PAGES -->", pages))

    out.write_text(document(source or CDN, ""), encoding="utf-8")
    print("wrote", out)
    if static:
        target = out.with_name(out.stem + ".static.html")
        # 前回配布した HTML は、新しい1ファイルが完成してから置き換える。
        with tempfile.TemporaryDirectory(dir=target.parent) as staging:
            candidate = Path(staging) / target.name
            url = mermaid_data_url(source, out.parent)
            candidate.write_text(document(url, mermaid_notices()), encoding="utf-8")
            candidate.replace(target)
        print("wrote", target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="原稿のページ数・コマ数と手描き設定を確認する")
    mode.add_argument("--static", action="store_true", help="Mermaid 本体を埋め込んだオフライン版も作る")
    parser.add_argument("--lang", choices=LANGUAGES, default="ja", help="reader language (default: ja)")
    parser.add_argument("pages", type=Path)
    parser.add_argument("title", nargs="?")
    parser.add_argument("out", type=Path, nargs="?")
    args = parser.parse_args()
    if args.check and (args.title is not None or args.out is not None):
        parser.error("--check には原稿のパスだけを指定する")
    if not args.check and (args.title is None or args.out is None):
        parser.error("生成には原稿のパス、タイトル、出力先を指定する")
    try:
        pages = args.pages.read_text(encoding="utf-8")
        page_count, diagram_count = check_pages(pages)
        if args.check:
            print(f"簡易検査OK: {page_count}ページ、{diagram_count}コマ")
        else:
            build(pages, args.title, args.out, args.static, args.lang)
    except (OSError, UnicodeError) as error:
        sys.exit(f"エラー: {error}")

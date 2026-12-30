"""Check that the site is complete, that its links work, and that no text becomes HTML."""

import json
import posixpath
import re
from html import escape
from html.parser import HTMLParser

import pytest

from test_export import exporter
from test_validate import CHILD, EXAMPLE, ROOT, SQLI, edit, root  # noqa: F401

import build_site
import export


def pages(folder):
    return dict(build_site.Site(exporter(folder)).pages())


@pytest.fixture(scope="module")
def repository():
    site = build_site.Site(exporter(ROOT))
    return site, dict(site.pages())


def copies(html):
    text = re.search(r'<script type="application/json" id="copies">(.*?)</script>', html)[1]
    return json.loads(text)


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links, self.ids, self.scripts, self.problems = [], [], [], []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.links += [attrs[key] for key in ("href", "src") if key in attrs]
        self.ids += [attrs["id"]] if "id" in attrs else []
        if tag == "script" and "src" not in attrs and attrs.get("type") != "application/json":
            self.problems.append("inline script")
        # The policy of the site blocks these.
        self.problems += [key for key in attrs if key == "style" or key.startswith("on")]


def test_every_entry_has_a_page(repository):
    site, html = repository
    for folder, entries in (
        ("findings", site.findings),
        ("examples", site.examples),
        ("concepts", site.concepts),
    ):
        for identifier in entries:
            assert f"{folder}/{identifier}.html" in html
    for identifier in site.findings:
        assert f'href="findings/{identifier}.html"' in html["index.html"]


def test_pages_are_valid_and_links_work(repository):
    html = repository[1]
    assets = {f"assets/{path.name}" for path in build_site.ASSETS.iterdir()}
    known = {*html, *assets, export.JSON_FILE}
    for name, text in html.items():
        page = Page(text)
        assert not page.problems, name
        assert len(page.ids) == len(set(page.ids)), name
        for url in page.links:
            if url.startswith("#"):
                assert url[1:] in page.ids, (name, url)
            elif not url.startswith("https://") and not url.startswith("http://"):
                assert posixpath.normpath(posixpath.join(posixpath.dirname(name), url)) in known


def test_source_links_exist(repository):
    prefix = f"{build_site.REPOSITORY}/blob/main/"
    for text in repository[1].values():
        for url in Page(text).links:
            if url.startswith(prefix):
                assert (ROOT / url.removeprefix(prefix)).is_file(), url


def test_drafts_have_a_badge(root):  # noqa: F811
    edit(root, CHILD, "status: draft", "status: published")
    html = pages(root)
    badge = '<span class="badge">Draft</span>'
    assert badge in html["findings/OAFS-0001.html"]
    assert badge not in html["findings/OAFS-0002.html"]
    assert html["index.html"].count(badge) == 1
    assert "1 of 2 findings are unreviewed drafts." in html["index.html"]
    assert '<select id="status"' in html["index.html"]


def test_one_notice_covers_a_list_of_drafts(root):  # noqa: F811
    html = pages(root)["index.html"]
    assert "All findings are unreviewed drafts." in html
    assert "badge" not in html
    assert '<select id="status"' not in html


def test_no_heading_or_list_is_empty(repository):
    for name, text in repository[1].items():
        assert "<ul>\n</ul>" not in text, name
        assert not re.search(r"</h[1-4]>\s*(?:</summary>\s*)?</(?:section|details)>", text), name


def test_labels():
    assert [build_site.words(tag) for tag in ("cors", "oauth", "files")] == ["CORS", "OAuth", "Files"]


def test_copies_match_the_exports(repository):
    site, html = repository
    for identifier, finding in site.findings.items():
        data = copies(html[f"findings/{identifier}.html"])
        copied = f"<h1>{escape(data['title'])}</h1>\n" + "".join(
            f"<h2>{escape(part['title'])}</h2>\n{part['html']}" for part in data["parts"].values()
        )
        assert copied == export.inline(site.exporter.report(finding, None, False))
        assert all(part["markdown"] for part in data["parts"].values())


def test_tester_fields_are_not_copied(root):  # noqa: F811
    edit(root, CHILD, "## Reporting Guidance\n\nText.", "## Reporting Guidance\n\nFor testers.")
    html = pages(root)["findings/OAFS-0002.html"]
    assert "For testers." in html.split("Tester notes")[1]
    assert "For testers." not in json.dumps(copies(html))


def test_text_is_escaped(root):  # noqa: F811
    payload = "</script><img src=x onerror=alert(1)>"
    edit(root, SQLI, "The input changed the query.", payload)
    edit(root, SQLI, "`<script>{{7*7}}</script>`", f"`{payload}`")
    edit(root, EXAMPLE, "rationale: Limited data.", f"rationale: {payload}")
    html = pages(root)
    for text in html.values():
        assert "<img" not in text
        assert not Page(text).problems
    assert payload in copies(html["findings/OAFS-0001.html"])["parts"]["background"]["markdown"]


def test_titles_in_notes_become_links(root):  # noqa: F811
    edit(root, CHILD, "direct input.", "direct input; use SQL Injection.")
    edit(root, SQLI, "NoSQL injection.", "NoSQL injection and SQL Injection itself.")
    html = pages(root)
    assert 'use <a href="OAFS-0001.html">SQL Injection</a>.' in html["findings/OAFS-0002.html"]
    assert "and SQL Injection itself." in html["findings/OAFS-0001.html"]


def test_search_text_leaves_out_placeholders(root):  # noqa: F811
    words = re.search(r'data-text="([^"]*)"', pages(root)["index.html"])[1].split()
    assert "parameterized" in words
    assert not any("affected_endpoint" in word for word in words)


def test_write_keeps_other_files(root, tmp_path_factory):  # noqa: F811
    output = tmp_path_factory.mktemp("site")
    site = build_site.Site(exporter(root))
    build_site.write(site, output)
    (output / "CNAME").write_text("example.com")
    (output / "findings/old.html").write_text("Old")
    build_site.write(site, output)
    assert (output / "CNAME").exists() and not (output / "findings/old.html").exists()
    assert (output / "assets/site.js").is_file() and (output / export.JSON_FILE).is_file()

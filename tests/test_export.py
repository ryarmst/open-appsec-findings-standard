"""Check what the exports contain, and that no text in the catalog becomes HTML."""

import json
import re
from html import escape
from html.parser import HTMLParser

import pytest

from test_validate import CHILD, EXAMPLE, ROOT, SQLI, edit, root  # noqa: F401

import export
from validate import Catalog

ELEMENTS = set(
    "html head meta title body header main h1 h2 h3 p a ul ol li table thead tbody tr th "
    "td code pre mark span strong em hr br".split()
)
ATTRIBUTES = {"href", "class", "style", "lang", "charset", "start"}


def exporter(folder):
    catalog = Catalog(folder, allow_placeholder_ids=True)
    assert catalog.check(), catalog.errors
    return export.Exporter(catalog)


def pages(folder, concepts=False):
    return {name: content for name, _, _, content in exporter(folder).pages(concepts)}


@pytest.fixture(scope="module")
def repository():
    return exporter(ROOT)


def page_of(name):
    return name.replace(".md", ".html")


def test_report_leaves_out_tester_fields(root):  # noqa: F811
    edit(root, CHILD, "## Reporting Guidance\n\nText.", "## Reporting Guidance\n\nFor testers.")
    html = pages(root)[page_of(CHILD)]
    assert "<h2>Recommendation</h2>" in html
    for text in ("For testers.", "stored input.", "None beyond the parent.", "affects-admin"):
        assert text not in html


def test_text_is_escaped(root):  # noqa: F811
    edit(root, EXAMPLE, "rationale: Limited data.", "rationale: <img src=x onerror=alert(1)>")
    edit(root, EXAMPLE, 'path: "/exports"', "path: \"/<script>'\"")
    html = pages(root)
    assert "&lt;script&gt;{{7*7}}&lt;/script&gt;" in html[page_of(SQLI)]
    assert "&lt;img src=x onerror=alert(1)&gt;" in html[page_of(EXAMPLE)]
    assert "<td>/&lt;script&gt;&#x27;</td>" in html[page_of(EXAMPLE)]


def test_placeholders_are_highlighted(root):  # noqa: F811
    html = pages(root)
    for name in (SQLI, CHILD):
        assert re.findall("<mark>(.*?)</mark>", html[page_of(name)]) == [
            "{{risk}}",
            "{{technical_details}}",
        ]
    assert "<th>Parameter</th><th>Result</th>" in html[page_of(SQLI)].replace("\n", "")
    assert not any("<td></td>" in content for content in html.values())
    # Braces in an example are evidence, such as a template injection payload.
    edit(root, EXAMPLE, "## Technical Details\n", "## Technical Details\n\nSent `{{config}}`.\n")
    assert "<code>{{config}}</code>" in pages(root)[page_of(EXAMPLE)]


def test_example_groups(root):  # noqa: F811
    result = exporter(root)
    assert result.data["examples"][0]["risk"] == "critical"
    html = pages(root)[page_of(EXAMPLE)]
    medium = '<td class="risk medium">Medium</td>'
    assert f"<tr>{medium}<td>" in html and "<td>Limited data.</td></tr>" in html
    assert html.index('class="risk critical"') < html.index(medium)
    step = "<td>2</td><td>GET</td><td>/exports/{id}</td><td>The control fails</td></tr>"
    assert f"<tr>{medium}{step}" in html


def test_tables_of_different_item_types_are_labeled(root):  # noqa: F811
    assert "<p><strong>HTTP Endpoint</strong></p>" not in pages(root)[page_of(EXAMPLE)]
    item = '{type: code-location, values: {repository: shop, file: export.py}}'
    edit(root, EXAMPLE, "        control_fails: true\n", f"        control_fails: true\n      - {item}\n")
    html = pages(root)[page_of(EXAMPLE)]
    assert "</table>\n<p><strong>Code Location</strong></p>\n<table>" in html


def test_concepts_are_optional(root):  # noqa: F811
    heading = "<h2>Structured Query Language</h2>"
    assert heading not in pages(root)[page_of(SQLI)]
    html = pages(root, concepts=True)[page_of(SQLI)]
    assert html.index(heading) < html.index("<h2>Background</h2>")


def test_missing_mapping_is_left_out(root):  # noqa: F811
    html = pages(root)[page_of(CHILD)]
    assert "OpenCRE" not in html
    assert "CWE-89" in html


@pytest.mark.parametrize(
    "entry,expected",
    [
        ("", ["WSTG-INPV-05"]),
        ("  wstg_4_2: [WSTG-INPV-11, WSTG-INPV-12]\n", ["WSTG-INPV-11", "WSTG-INPV-12"]),
        ("  wstg_4_2: {none: No test fits.}\n", []),
    ],
)
def test_wstg_tests_come_from_opencre_or_the_finding(root, entry, expected):  # noqa: F811
    edit(root, SQLI, "  wasms:", f"{entry}  wasms:")
    html = pages(root)[page_of(SQLI)]
    assert re.findall(r">(WSTG-[A-Z]+-\d+)</a>", html) == expected
    assert ("OWASP WSTG 4.2" in html) == bool(expected)
    assert html.count('<a href="https://wstg.owasp.org/v4.2/') == len(expected)
    finding = exporter(root).by_id["findings"]["OAFS-0001"]
    assert finding["mappings"]["wstg_4_2"] == (expected or {"none": "No test fits."})


def test_inline_styles():
    html = export.inline(
        '<table><tr><th style="text-align:right">A</th><td><code>&lt;td&gt;</code></td></tr>'
        '</table><pre><code class="language-http"><mark>{{a}}</mark></code></pre>'
    )
    assert "class=" not in html and "<mark>" not in html
    assert html.count("text-align") == 1 and "text-align:right;" in html
    assert "&lt;td&gt;" in html
    assert re.search(r'<pre style="[^"]+"><code style="[^"]+"><span style="[^"]+">\{\{a\}\}</span>', html)


def test_json_completes_references(repository):
    data = json.loads(repository.json())
    findings = {finding["id"]: finding for finding in data["findings"]}
    for identifier, finding in findings.items():
        for entry in finding["related"]:
            assert identifier in [e["id"] for e in findings[entry["id"]]["related"]]
        for child in finding["children"]:
            assert findings[child]["parent"] == identifier
        for modifier in finding["modifiers"]:
            assert {"condition", "direction", "reason"} <= modifier.keys()


def test_risk_cells_look_the_same_everywhere():
    css = (ROOT / "site/style.css").read_text(encoding="utf-8")
    for risk in export.RISKS:
        background, color = export.RISK_COLORS[risk]
        assert f"td.{risk} {{ background: {background}; color: {color}; }}" in css
        cell = export.inline(export.risk_cell(risk))
        assert f"background-color: {background}; color: {color};" in cell
        assert "class=" not in cell and f">{risk.capitalize()}</td>" in cell


def test_templates_leave_the_writing_to_the_tester(repository):
    for finding in json.loads(repository.json())["findings"]:
        for section in finding["sections"].values():
            assert not re.search(r"\{\{[a-z_]+\}\}", section["markdown"])


def test_json_needs_no_other_file(repository):
    data = json.loads(repository.json())
    for entry in data["findings"] + data["behaviors"]:
        cres = entry.get("mappings", {}).get("cre", [])
        assert not isinstance(cres, list) or all(data["cres"][cre]["name"] for cre in cres)
        tests = entry.get("mappings", {}).get("wstg_4_2", [])
        assert not isinstance(tests, list) or all(data["wstg_4_2"][test]["url"] for test in tests)
        for rule in entry.get("suggested_by", []):
            assert rule["result"] in ("candidate", "review")


def test_json_keeps_source_text(repository):
    data = json.loads(repository.json())
    for folder in ("findings", "concepts", "examples"):
        for entry in data[folder]:
            source = (ROOT / entry["page"]).with_suffix(".md").read_text(encoding="utf-8")
            for section in entry["sections"].values():
                assert section["markdown"] and section["markdown"] in source


def test_examples_show_every_value(repository):
    content = {name: html for name, _, _, html in repository.pages(False)}
    for example in repository.data["examples"]:
        html = content[example["page"]]
        for group in example["groups"]:
            assert escape(group["name"]) in html and escape(group["rationale"]) in html
            for item in group["items"]:
                for text in [*item["values"].values(), item.get("notes", "")]:
                    assert escape(text) in html


def test_repository_pages_hold_only_known_html(repository):
    class Checker(HTMLParser):
        def handle_starttag(self, tag, attrs):
            assert tag in ELEMENTS
            for name, value in attrs:
                assert name in ATTRIBUTES
                assert name != "href" or re.match(r"https?://", value)

    for _, title, note, content in repository.pages(True):
        for html in (content, export.inline(content)):
            Checker().feed(export.page(title, note, html))


def test_placeholder_ids_are_not_exported(root):  # noqa: F811
    for name in (SQLI, EXAMPLE):
        new = name.replace("0001", "XXXX")
        (root / name).rename(root / new)
        edit(root, new, "OAFS-0001", "OAFS-XXXX")
    edit(root, CHILD, "parent: OAFS-0001\n", "")
    assert not any("sql-injection" in name for name in pages(root))
    assert exporter(root).skipped == 2


def test_write_replaces_only_an_export(root, tmp_path_factory):  # noqa: F811
    output = tmp_path_factory.mktemp("output")
    result = exporter(root)
    assert export.write(result, output, False) == 4
    (output / "html/findings/old.html").write_text("Old")
    export.write(result, output, False)
    assert not (output / "html/findings/old.html").exists()
    (output / "oafs.json").unlink()
    with pytest.raises(FileExistsError):
        export.write(result, output, False)
    assert (output / "html").exists()

#!/usr/bin/env python3
"""Export the catalog as JSON, as clean HTML, and as HTML with inline styles.

The HTML pages contain what belongs in a report. The JSON file contains everything.
See docs/exports.md.
"""

import argparse
import itertools
import json
import pathlib
import re
import shutil
import sys
from collections import namedtuple
from html import escape

from markdown_it import MarkdownIt

from validate import CONCEPT_SECTIONS, PLACEHOLDER_ID, ROOT, Catalog

FORMAT = 2
JSON_FILE = "oafs.json"
RISKS = ["info", "low", "medium", "high", "critical"]
STATUS_NOTES = {
    "draft": "Draft: not yet reviewed for publication.",
    "published": "Published.",
    "deprecated": "Deprecated.",
}

# One section of a report. The key names it for tools, and the title is its heading.
Part = namedtuple("Part", "key title html markdown")

BORDER = "border: 1px solid #808080; padding: 4px 8px; vertical-align: top;"
MONOSPACE = "font-family: Consolas, 'Courier New', monospace;"
STYLES = {
    "table": "border-collapse: collapse; margin-bottom: 12px;",
    "th": f"{BORDER} background-color: #e6e6e6; color: #000000;",
    "td": BORDER,
    "code": MONOSPACE,
    "pre": f"{MONOSPACE} border: 1px solid #808080; padding: 8px; white-space: pre-wrap;",
    "mark": "background-color: #ffff00; color: #000000;",
}
RISK_COLORS = {
    "critical": ("#8f1031", "#ffffff"),
    "high": ("#c2410c", "#ffffff"),
    "medium": ("#ffc53d", "#000000"),
    "low": ("#a9d3f2", "#000000"),
    "info": ("#dddcd5", "#000000"),
}
STYLED_TAG = re.compile(
    r'<(?P<pre>pre)><code(?: class="[^"]*")?>'
    r'|<td class="risk (?P<risk>[a-z]+)">'
    r'|<(?P<tag>table|th|td|code)(?: style="(?P<style>[^"]*)")?>'
)


def fill_in(name):
    """A highlighted text that the tester replaces."""
    return f"<mark>{{{{{name}}}}}</mark>"


def inline(html):
    """Move the formatting into style attributes, and drop classes.

    Text in the HTML is already escaped, so the pattern matches only real tags.
    """

    def styled(match):
        if match["pre"]:
            return f'<pre style="{STYLES["pre"]}"><code style="{STYLES["code"]}">'
        if match["risk"]:
            background, color = RISK_COLORS[match["risk"]]
            return (
                f'<td style="{BORDER} background-color: {background}; color: {color}; '
                'font-weight: bold;">'
            )
        style = STYLES[match["tag"]]
        if match["style"]:  # The alignment of a column in a Markdown table.
            style += f" {match['style'].rstrip(';')};"
        elif match["tag"] == "th":
            style += " text-align: left;"
        return f'<{match["tag"]} style="{style}">'

    html = STYLED_TAG.sub(styled, html)
    # Some editors remove the mark element, so use a span.
    html = html.replace("<mark>", f'<span style="{STYLES["mark"]}">')
    return html.replace("</mark>", "</span>")


def table(headings, rows):
    """Build a table. The cells are HTML, and may include their own td element."""
    head = "".join(f"<th>{escape(heading)}</th>" for heading in headings)
    lines = ["<table>", "<thead>", f"<tr>{head}</tr>", "</thead>", "<tbody>"]
    for row in rows:
        cells = (cell if cell.startswith("<td") else f"<td>{cell}</td>" for cell in row)
        lines.append(f"<tr>{''.join(cells)}</tr>")
    return open_cells("\n".join([*lines, "</tbody>", "</table>"]) + "\n")


def open_cells(html):
    """Give blank cells a space, because editors collapse empty ones."""
    return html.replace("<td></td>", "<td>&nbsp;</td>")


def risk_cell(risk):
    return f'<td class="risk {risk}">{risk.capitalize()}</td>'


def markdown_table(headings, rows):
    lines = [headings, ["---"] * len(headings), *rows]
    return "\n".join(f"| {' | '.join(line)} |" for line in lines)


def link(url, text):
    return f'<a href="{escape(url)}">{escape(text)}</a>'


class Exporter:
    def __init__(self, catalog):
        self.catalog = catalog
        self.markdown = MarkdownIt("commonmark", {"html": False}).enable("table")
        self.skipped = 0
        self.data = {
            folder.replace("-", "_"): self.read(folder) for folder in catalog.entries
        }
        self.by_id = {
            folder: {entry["id"]: entry for entry in entries}
            for folder, entries in self.data.items()
            if folder != "examples"
        }
        self.add_links()
        for example in self.data["examples"]:
            example["risk"] = max(
                (group["risk"] for group in example["groups"]), key=RISKS.index
            )

    def read(self, folder):
        entries = []
        for path, data in self.catalog.entries[folder]:
            if PLACEHOLDER_ID in (data.get("id"), data.get("finding")):
                # It has no permanent ID yet, so nothing can refer to it.
                self.skipped += 1
                continue
            entry = dict(data)
            if self.catalog.bodies[path] is not None:
                entry["page"] = f"{folder}/{path.stem}.html"
                entry["sections"] = self.sections(self.catalog.bodies[path])
            if folder == "findings":
                linked = self.catalog.linked_tests(data["mappings"])
                if linked:
                    entry["mappings"] = {"wstg_4_2": linked, **data["mappings"]}
            entries.append(entry)
        return entries

    def sections(self, body):
        """Split a body into its sections, each as Markdown and both kinds of HTML."""
        tokens = self.markdown.parse(body)
        lines = body.splitlines()
        starts = [
            index
            for index, token in enumerate(tokens)
            if token.type == "heading_open" and token.level == 0
        ]
        sections = {}
        for start, end in zip(starts, [*starts[1:], len(tokens)]):
            title = tokens[start + 1].content
            last_line = tokens[end].map[0] if end < len(tokens) else len(lines)
            html = self.markdown.renderer.render(
                tokens[start + 3 : end], self.markdown.options, {}
            )
            sections[title.lower().replace(" ", "_")] = {
                "markdown": "\n".join(lines[tokens[start].map[1] : last_line]).strip(),
                "html": html,
                "html_inline": inline(html),
            }
        return sections

    def add_links(self):
        """Add what the source files store on one side only, or by reference."""
        findings = self.by_id["findings"]
        for finding in findings.values():
            finding["children"] = []
            finding["related"] = [dict(entry) for entry in finding.get("related", [])]
            finding["modifiers"] = [
                {**self.by_id["modifiers"].get(modifier["id"], {}), **modifier}
                for modifier in finding["modifiers"]
            ]
            if "suggested_by" in finding:
                finding["suggested_by"] = [
                    {"result": "candidate", **rule} for rule in finding["suggested_by"]
                ]
        stored = [(i, entry) for i, f in findings.items() for entry in f["related"]]
        for identifier, entry in stored:
            if entry["id"] in findings:
                findings[entry["id"]]["related"].append(
                    {"id": identifier, "reason": entry["reason"]}
                )
        for identifier, finding in findings.items():
            finding["related"].sort(key=lambda entry: entry["id"])
            if finding.get("parent") in findings:
                findings[finding["parent"]]["children"].append(identifier)

    def cres(self):
        """The names of the CREs that the catalog uses."""
        used = set()
        for entry in self.data["findings"] + self.data["behaviors"]:
            cres = entry.get("mappings", {}).get("cre", [])
            if isinstance(cres, list):
                used.update(cres)
        return {cre: {"name": self.catalog.opencre["cres"][cre]["name"]} for cre in sorted(used)}

    def tests(self):
        """The pages of the WSTG tests that the findings use."""
        entries = [finding["mappings"].get("wstg_4_2") for finding in self.data["findings"]]
        used = {test for entry in entries if isinstance(entry, list) for test in entry}
        return {test: {"url": self.catalog.wstg["tests"][test]} for test in sorted(used)}

    def json(self):
        document = {
            "format": FORMAT,
            "license": "CC0-1.0",
            **self.data,
            "cres": self.cres(),
            "wstg_4_2": self.tests(),
        }
        return json.dumps(document, indent=2, ensure_ascii=False) + "\n"

    # Pages

    def pages(self, concepts):
        """Yield the name, title, note, and content of each page."""
        for finding in self.data["findings"]:
            yield (
                finding["page"],
                finding["title"],
                self.note(finding),
                self.report(finding, None, concepts),
            )
        for example in self.data["examples"]:
            finding = self.by_id["findings"][example["finding"]]
            yield (
                example["page"],
                finding["title"],
                f"Fictional example. {self.note(finding)}",
                self.report(finding, example, concepts),
            )
        for concept in self.data["concepts"]:
            yield (
                concept["page"],
                concept["title"],
                self.note(concept),
                f"<h1>{escape(concept['title'])}</h1>\n"
                + self.concept(concept, "h2")
                + "".join(
                    f"<h2>{part.title}</h2>\n{part.html}" for part in self.references(concept)
                ),
            )

    def note(self, entry):
        note = f"{entry['id']}, revision {entry['revision']}. {STATUS_NOTES[entry['status']]}"
        if "replaced_by" in entry:
            note += f" Use {entry['replaced_by']} instead."
        return note

    def report(self, finding, example, concepts):
        """Build the report text of a finding, blank or completed."""
        return f"<h1>{escape(finding['title'])}</h1>\n" + "".join(
            f"<h2>{escape(part.title)}</h2>\n{part.html}"
            for part in self.parts(finding, example, concepts)
        )

    def parts(self, finding, example=None, concepts=False):
        """The sections of a report. Those of an example have no Markdown."""
        parts = []

        def prose(key):
            section = finding["sections"][key]
            title = key.replace("_", " ").title()
            parts.append(Part(key, title, section["html"], section["markdown"]))

        headings = ["Risk", "Applies to", "Rationale"]
        if example:
            rows = [
                [risk_cell(group["risk"]), escape(group["name"]), escape(group["rationale"])]
                for group in self.groups(example)
            ]
            parts.append(Part("risk", "Risk", table(headings, rows), None))
        else:
            html = table(headings, [[fill_in("risk"), "", ""]])
            markdown = markdown_table(headings, [["{{risk}}", "", ""]])
            parts.append(Part("risk", "Risk", html, markdown))
        prose("summary")
        for identifier in finding.get("concepts", []) if concepts else []:
            concept = self.by_id["concepts"][identifier]
            text = "\n\n".join(
                f"### {title}\n\n{section['markdown']}"
                for title, section in zip(CONCEPT_SECTIONS, concept["sections"].values())
            )
            parts.append(Part(identifier, concept["title"], self.concept(concept, "h3"), text))
        prose("background")
        affected = (self.items(example), None) if example else self.blank_items(finding)
        parts.append(Part("affected_functionality", "Affected Functionality", *affected))
        details = (example or finding)["sections"].get("technical_details")
        html, markdown = (details["html"], details["markdown"]) if details else ("", "")
        if not example:
            html = f"<p>{fill_in('technical_details')}</p>\n{open_cells(html)}"
            markdown = f"{{{{technical_details}}}}\n\n{markdown}".strip()
        parts.append(Part("technical_details", "Technical Details", html, markdown))
        prose("recommendation")
        parts += self.references(finding) + self.mappings(finding["mappings"])
        return parts

    def concept(self, concept, heading):
        return "".join(
            f"<{heading}>{title}</{heading}>\n{section['html']}"
            for title, section in zip(CONCEPT_SECTIONS, concept["sections"].values())
        )

    def blank_items(self, finding):
        """One table to fill in for each item type that suits the finding."""
        html = ""
        markdown = []
        for identifier in finding["item_types"]:
            item_type = self.by_id["item_types"][identifier]
            headings = ["Risk", *(column["label"] for column in item_type["columns"])]
            cells = [""] * len(headings)
            html += f"<h3>{escape(item_type['title'])}</h3>\n"
            html += table(headings, [cells])
            markdown += [f"### {item_type['title']}", markdown_table(headings, [cells])]
        return html, "\n\n".join(markdown)

    def groups(self, example):
        """The risk groups of an example, highest risk first."""
        return sorted(
            example["groups"], key=lambda group: RISKS.index(group["risk"]), reverse=True
        )

    def items(self, example):
        """One table for each item type. The steps of a workflow stay in order, in their own."""
        html = ""
        loose = []
        for group in self.groups(example):
            if group["arrangement"] == "workflow":
                html += f"<h3>{escape(group['name'])}</h3>\n" + self.steps(group)
            else:
                loose += [(group["risk"], item) for item in group["items"]]
        types = list(dict.fromkeys(item["type"] for _, item in loose))
        for identifier in types:
            headings, rows = self.cells(
                identifier, [item for _, item in loose if item["type"] == identifier]
            )
            risks = [risk_cell(risk) for risk, item in loose if item["type"] == identifier]
            if len(types) > 1:
                html += f"<h3>{escape(self.by_id['item_types'][identifier]['title'])}</h3>\n"
            html += table(
                ["Risk", *headings], [[risk, *row] for risk, row in zip(risks, rows)]
            )
        return html

    def steps(self, group):
        """Tables of the steps of a workflow. Only the step that fails has a risk."""
        html = ""
        steps = enumerate(group["items"], start=1)
        for identifier, run in itertools.groupby(steps, lambda entry: entry[1]["type"]):
            run = list(run)
            headings, rows = self.cells(identifier, [item for _, item in run])
            rows = [
                [
                    risk_cell(group["risk"]) if item.get("control_fails") else "",
                    str(step),
                    *row,
                    "The control fails" if item.get("control_fails") else "",
                ]
                for (step, item), row in zip(run, rows)
            ]
            if len({item["type"] for item in group["items"]}) > 1:
                title = self.by_id["item_types"][identifier]["title"]
                html += f"<p><strong>{escape(title)}</strong></p>\n"
            html += table(["Risk", "Step", *headings, "Result"], rows)
        return html

    def cells(self, identifier, items):
        """The headings and rows of items of one type, without columns that are empty."""
        columns = [
            column
            for column in self.by_id["item_types"][identifier]["columns"]
            if any(column["key"] in item["values"] for item in items)
        ]
        headings = [column["label"] for column in columns]
        rows = [
            [escape(item["values"].get(column["key"], "")) for column in columns]
            for item in items
        ]
        if any("notes" in item for item in items):
            headings.append("Notes")
            rows = [[*row, escape(item.get("notes", ""))] for item, row in zip(items, rows)]
        return headings, rows

    def references(self, entry):
        """A part with the references, or nothing if there are none."""
        links = [(r["url"], r["title"]) for r in entry.get("references", [])]
        if not links:
            return []
        html = "".join(f"<li>{link(url, title)}</li>\n" for url, title in links)
        markdown = "\n".join(f"- [{title}]({url})" for url, title in links)
        return [Part("references", "References", f"<ul>\n{html}</ul>\n", markdown)]

    def mappings(self, mappings):
        """A part with the mappings of a finding. A standard without an entry is left out."""
        rows = []
        if isinstance(mappings["cre"], list):
            names = self.catalog.opencre["cres"]
            links = [
                (f"https://www.opencre.org/cre/{cre}", f"{cre} {names[cre]['name']}")
                for cre in mappings["cre"]
            ]
            rows.append(("OpenCRE", links))
        if "id" in mappings["cwe"]:
            number = mappings["cwe"]["id"]
            url = f"https://cwe.mitre.org/data/definitions/{number}.html"
            rows.append(("CWE", [(url, f"CWE-{number}")]))
        for key, name in (
            ("asvs_5_0", "OWASP ASVS 5.0"),
            ("wstg_4_2", "OWASP WSTG 4.2"),
            ("owasp_top10_2025", "OWASP Top 10 2025"),
            ("owasp_api_top10_2023", "OWASP API Security Top 10 2023"),
        ):
            entry = mappings.get(key)
            if key == "wstg_4_2" and isinstance(entry, list):
                rows.append((name, [(self.catalog.wstg["tests"][test], test) for test in entry]))
            elif isinstance(entry, list):
                rows.append((name, ", ".join(entry)))
        if not rows:
            return []
        html, markdown = [], []
        for name, entry in rows:
            if isinstance(entry, str):
                html.append([name, escape(entry)])
                markdown.append([name, entry])
            else:
                html.append([name, "<br>".join(link(*pair) for pair in entry)])
                markdown.append([name, ", ".join(f"[{text}]({url})" for url, text in entry)])
        headings = ["Standard", "Entry"]
        return [
            Part("mappings", "Mappings", table(headings, html), markdown_table(headings, markdown))
        ]


def page(title, note, content):
    """Keep the note apart from the report text, so that nobody copies it by mistake."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{escape(title)}</title>
</head>
<body>
<header>
<p><strong>Not part of the report:</strong> {escape(note)}</p>
<hr>
</header>
<main>
{content}</main>
</body>
</html>
"""


def prepare(exporter, output, folders):
    """Write the JSON file, and remove these folders if an earlier run made them."""
    if output.exists() and any(output.iterdir()) and not (output / JSON_FILE).is_file():
        raise FileExistsError(f"{output} contains other files; choose another folder")
    for folder in folders:
        if (output / folder).exists():
            shutil.rmtree(output / folder)
    output.mkdir(parents=True, exist_ok=True)
    (output / JSON_FILE).write_text(exporter.json(), encoding="utf-8")


def write(exporter, output, concepts):
    prepare(exporter, output, ("html", "html-inline"))
    count = 0
    for name, title, note, content in exporter.pages(concepts):
        for folder, html in (("html", content), ("html-inline", inline(content))):
            path = output / folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(page(title, note, html), encoding="utf-8")
        count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=ROOT, help="catalog folder")
    parser.add_argument(
        "--output", type=pathlib.Path, default=ROOT / "dist", help="folder to write to"
    )
    parser.add_argument(
        "--concepts",
        action="store_true",
        help="place the text of a finding's concepts before its Background",
    )
    options = parser.parse_args()
    catalog = Catalog(options.root, allow_placeholder_ids=True)
    if not catalog.check():
        print("\n".join(catalog.errors))
        print("Nothing was exported. Fix the errors first.")
        return 1
    try:
        exporter = Exporter(catalog)
        count = write(exporter, options.output, options.concepts)
    except FileExistsError as problem:
        print(problem)
        return 1
    print(f"Wrote {JSON_FILE} and {count} pages in each HTML format to {options.output}")
    if exporter.skipped:
        print(f"Skipped {exporter.skipped} files that use {PLACEHOLDER_ID}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

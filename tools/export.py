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
from html import escape

from markdown_it import MarkdownIt

from validate import CONCEPT_SECTIONS, PLACEHOLDER, PLACEHOLDER_ID, ROOT, Catalog

FORMAT = 1
JSON_FILE = "oafs.json"
RISKS = ["info", "low", "medium", "high", "critical"]
STATUS_NOTES = {
    "draft": "Draft: not yet reviewed for publication.",
    "published": "Published.",
    "deprecated": "Deprecated.",
}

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
TAG_OR_PLACEHOLDER = re.compile(f"<[^>]*>|(?P<text>{PLACEHOLDER.pattern})")
STYLED_TAG = re.compile(
    r'<(?P<pre>pre)><code(?: class="[^"]*")?>'
    r'|<(?P<tag>table|th|td|code)(?: style="(?P<style>[^"]*)")?>'
)


def highlight(html):
    """Highlight the placeholders in text, and leave those in attributes alone."""
    return TAG_OR_PLACEHOLDER.sub(
        lambda match: f"<mark>{match['text']}</mark>" if match["text"] else match[0], html
    )


def inline(html):
    """Move the formatting into style attributes, and drop classes.

    Text in the HTML is already escaped, so the pattern matches only real tags.
    """

    def styled(match):
        if match["pre"]:
            return f'<pre style="{STYLES["pre"]}"><code style="{STYLES["code"]}">'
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
    """Build a table. The cells are HTML."""
    head = "".join(f"<th>{escape(heading)}</th>" for heading in headings)
    lines = ["<table>", "<thead>", f"<tr>{head}</tr>", "</thead>", "<tbody>"]
    for row in rows:
        lines.append(f"<tr>{''.join(f'<td>{cell}</td>' for cell in row)}</tr>")
    return "\n".join([*lines, "</tbody>", "</table>"]) + "\n"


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
                text = entry["sections"]["technical_details"]["markdown"]
                entry["placeholders"] = list(dict.fromkeys(PLACEHOLDER.findall(text)))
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

    def json(self):
        document = {
            "format": FORMAT,
            "license": "CC0-1.0",
            **self.data,
            "cres": self.cres(),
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
                + self.references(concept),
            )

    def note(self, entry):
        note = f"{entry['id']}, revision {entry['revision']}. {STATUS_NOTES[entry['status']]}"
        if "replaced_by" in entry:
            note += f" Use {entry['replaced_by']} instead."
        return note

    def report(self, finding, example, concepts):
        """Build the report text of a finding, blank or completed."""
        parts = [f"<h1>{escape(finding['title'])}</h1>\n"]

        def add(title, html):
            parts.append(f"<h2>{title}</h2>\n{html}")

        def prose(entry, key):
            return entry["sections"][key]["html"]

        if example:
            add("Risk", f"<p>{example['risk'].capitalize()}</p>\n")
        else:
            add("Risk", highlight("<p>{{risk}}: {{risk_rationale}}</p>\n"))
        add("Summary", prose(finding, "summary"))
        if concepts:
            for identifier in finding.get("concepts", []):
                concept = self.by_id["concepts"][identifier]
                add(escape(concept["title"]), self.concept(concept, "h3"))
        add("Background", prose(finding, "background"))
        add(
            "Affected Functionality",
            self.groups(example) if example else self.blank_items(finding),
        )
        # Braces in an example are evidence, so highlight them only in a template.
        details = prose(example or finding, "technical_details")
        add("Technical Details", details if example else highlight(details))
        add("Recommendation", prose(finding, "recommendation"))
        parts.append(self.references(finding))
        parts.append(self.mappings(finding["mappings"]))
        return "".join(parts)

    def concept(self, concept, heading):
        return "".join(
            f"<{heading}>{title}</{heading}>\n{section['html']}"
            for title, section in zip(CONCEPT_SECTIONS, concept["sections"].values())
        )

    def blank_items(self, finding):
        """One table to fill in for each item type that suits the finding."""
        html = ""
        for identifier in finding["item_types"]:
            item_type = self.by_id["item_types"][identifier]
            columns = item_type["columns"]
            cells = [highlight(f"{{{{{column['key']}}}}}") for column in columns]
            html += f"<h3>{escape(item_type['title'])}</h3>\n"
            html += table([column["label"] for column in columns], [cells])
        return html

    def groups(self, example):
        html = ""
        for group in example["groups"]:
            html += f"<h3>{escape(group['name'])}</h3>\n"
            html += (
                f"<p><strong>{group['risk'].capitalize()}:</strong> "
                f"{escape(group['rationale'])}</p>\n"
            )
            html += self.items(group)
        return html

    def items(self, group):
        """Tables of affected items. The steps of a workflow stay in order."""
        workflow = group["arrangement"] == "workflow"
        items = list(enumerate(group["items"], start=1))
        if not workflow:
            order = list(dict.fromkeys(item["type"] for _, item in items))
            items.sort(key=lambda entry: order.index(entry[1]["type"]))
        html = ""
        for identifier, run in itertools.groupby(items, lambda entry: entry[1]["type"]):
            run = list(run)
            columns = [
                column
                for column in self.by_id["item_types"][identifier]["columns"]
                if any(column["key"] in item["values"] for _, item in run)
            ]
            headings = [column["label"] for column in columns]
            rows = [
                [escape(item["values"].get(column["key"], "")) for column in columns]
                for _, item in run
            ]
            if any("notes" in item for _, item in run):
                headings.append("Notes")
                rows = [
                    [*row, escape(item.get("notes", ""))] for (_, item), row in zip(run, rows)
                ]
            if workflow:
                headings = ["Step", *headings, "Result"]
                rows = [
                    [str(step), *row, "The control fails" if item.get("control_fails") else ""]
                    for (step, item), row in zip(run, rows)
                ]
            if len({item["type"] for _, item in items}) > 1:
                title = self.by_id["item_types"][identifier]["title"]
                html += f"<p><strong>{escape(title)}</strong></p>\n"
            html += table(headings, rows)
        return html

    def references(self, entry):
        if not entry.get("references"):
            return ""
        lines = [f"<li>{link(r['url'], r['title'])}</li>\n" for r in entry["references"]]
        return f"<h2>References</h2>\n<ul>\n{''.join(lines)}</ul>\n"

    def mappings(self, mappings):
        """The mappings that the finding states. A missing mapping is left out."""
        rows = []
        if isinstance(mappings["cre"], list):
            names = self.catalog.opencre["cres"]
            links = [
                link(f"https://www.opencre.org/cre/{cre}", f"{cre} {names[cre]['name']}")
                for cre in mappings["cre"]
            ]
            rows.append(["OpenCRE", "<br>".join(links)])
        if "id" in mappings["cwe"]:
            number = mappings["cwe"]["id"]
            url = f"https://cwe.mitre.org/data/definitions/{number}.html"
            rows.append(["CWE", link(url, f"CWE-{number}")])
        for key, name in (
            ("asvs_5_0", "OWASP ASVS 5.0"),
            ("wstg", "OWASP WSTG"),
            ("owasp_top10_2025", "OWASP Top 10 2025"),
            ("owasp_api_top10_2023", "OWASP API Security Top 10 2023"),
        ):
            if key in mappings:
                rows.append([name, escape(", ".join(mappings[key]))])
        if not rows:
            return ""
        return f"<h2>Mappings</h2>\n{table(['Standard', 'Entry'], rows)}"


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


def write(exporter, output, concepts):
    """Replace an earlier export, and nothing else."""
    if output.exists() and any(output.iterdir()) and not (output / JSON_FILE).is_file():
        raise FileExistsError(f"{output} contains other files; choose another folder")
    for folder in ("html", "html-inline"):
        if (output / folder).exists():
            shutil.rmtree(output / folder)
    output.mkdir(parents=True, exist_ok=True)
    (output / JSON_FILE).write_text(exporter.json(), encoding="utf-8")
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

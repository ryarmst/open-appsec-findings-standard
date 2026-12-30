#!/usr/bin/env python3
"""Build the static site. See docs/design-plan.md#site."""

import argparse
import json
import pathlib
import re
import shutil
import sys
from html import escape
from urllib.parse import quote

from export import RISKS, Exporter, inline, link, prepare
from validate import CONCEPT_SECTIONS, PLACEHOLDER, PLACEHOLDER_ID, ROOT, Catalog

REPOSITORY = "https://github.com/ryarmst/open-appsec-findings-standard"
NAME = "Open AppSec Findings Standard"
ASSETS = ROOT / "site"
FOLDERS = ("assets", "findings", "examples", "concepts")
SEARCH_WORD = re.compile(r"[^\s`*|\[\](){}<>\"',;]{2,}")
# Everything the site needs is served with it, so nothing else may load or run.
POLICY = (
    "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; "
    "base-uri 'none'; form-action 'none'"
)


def words(slug):
    text = slug.replace("-", " ")
    return text[0].upper() + text[1:]


def badge(entry):
    status = entry["status"]
    return "" if status == "published" else f' <span class="badge">{words(status)}</span>'


def items(lines):
    return f"<ul>\n{''.join(f'<li>{line}</li>\n' for line in lines)}</ul>\n" if lines else ""


class Site:
    def __init__(self, exporter):
        self.exporter = exporter
        self.data = exporter.data
        self.findings = exporter.by_id["findings"]
        self.concepts = exporter.by_id["concepts"]
        self.examples = {example["finding"]: example for example in self.data["examples"]}
        self.titles = {escape(f["title"]): identifier for identifier, f in self.findings.items()}
        longest_first = sorted(self.titles, key=len, reverse=True)
        self.title = re.compile(f"<[^>]*>|\\b({'|'.join(map(re.escape, longest_first))})\\b")

    def pages(self):
        """Yield the path and HTML of each page. Paths use IDs, because titles can change."""
        yield "index.html", self.index()
        for identifier, finding in self.findings.items():
            yield f"findings/{identifier}.html", self.finding(finding)
        for identifier, example in self.examples.items():
            yield f"examples/{identifier}.html", self.example(example)
        for identifier, concept in self.concepts.items():
            yield f"concepts/{identifier}.html", self.concept(concept)

    def page(self, title, description, header, content, base="../"):
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{POLICY}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(description)}">
<title>{escape(title)}</title>
<link rel="icon" href="{base}assets/icon.svg">
<link rel="stylesheet" href="{base}assets/style.css">
<script src="{base}assets/site.js" defer></script>
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="top">
{header}</header>
<main id="content">
{content}</main>
<footer>
<p>{NAME}. Text is <a href="{REPOSITORY}/blob/main/LICENSE">CC0 1.0</a>: use it for any \
purpose, without attribution.</p>
<p><a href="{base}index.html">All findings</a> <a href="{base}oafs.json" download>\
Catalog as JSON</a> <a href="{REPOSITORY}">GitHub</a></p>
</footer>
</body>
</html>
"""

    def link_titles(self, html, finding):
        """Link the titles of other findings in the notes, which name them in full."""

        def linked(match):
            identifier = self.titles.get(match[1])
            return match[0] if identifier in (None, finding["id"]) else self.to(identifier)

        return self.title.sub(linked, html)

    # The list

    def index(self):
        total = len(self.findings)
        drafts = sum(finding["status"] == "draft" for finding in self.findings.values())
        header = f"""<h1>{NAME}</h1>
<p class="lead">{total} security findings with standard names, mappings, and text to copy into \
a report.</p>
<form id="filters" role="search" hidden>
<label for="q">Search by name, alias, keyword, or identifier such as CWE-79</label>
<input id="q" type="search" autocomplete="off" spellcheck="false">
<div class="selects">
{self.select("type", "Type", lambda f: [f["type"]])}\
{self.select("kind", "Kind", lambda f: [f["kind"]])}\
{self.select("risk", "Baseline risk", lambda f: [f["baseline_risk"]["rating"]], RISKS[::-1])}\
{self.select("tag", "Tag", lambda f: f.get("tags", []))}\
{self.select("status", "Status", lambda f: [f["status"]])}\
<button id="clear" type="button">Clear</button>
</div>
</form>
"""
        notice = ""
        if drafts:
            count = "All findings are drafts" if drafts == total else f"Drafts: {drafts} of {total}"
            notice = (
                f'<p class="notice">{count}. A person has not yet reviewed the text and mappings '
                "of drafts for publication.</p>\n"
            )
        rows = "".join(self.row(finding) for finding in self.findings.values())
        concepts = items(
            f'<a href="concepts/{identifier}.html">{escape(concept["title"])}</a>'
            for identifier, concept in self.concepts.items()
        )
        content = f"""{notice}<p id="count" role="status">{total} findings</p>
<table class="findings">
<thead>
<tr><th>Finding</th><th>Type</th><th>Kind</th><th>Baseline risk</th></tr>
</thead>
<tbody id="findings">
{rows}</tbody>
</table>
<section class="concepts">
<h2>Concepts</h2>
<p>Explanations of the technologies behind several findings.</p>
{concepts}</section>
"""
        description = "Names, mappings, and report templates for application security findings."
        return self.page(NAME, description, header, content, base="")

    def select(self, key, label, values, order=None):
        counts = {}
        for finding in self.findings.values():
            for value in values(finding):
                counts[value] = counts.get(value, 0) + 1
        options = "".join(
            f'<option value="{value}">{words(value)} ({counts[value]})</option>'
            for value in sorted(counts, key=order.index if order else None)
        )
        return (
            f'<label>{label}<select id="{key}"><option value="">Any</option>{options}'
            "</select></label>\n"
        )

    def row(self, finding):
        mappings = finding["mappings"]
        codes = [finding["id"], *finding.get("tags", [])]
        if isinstance(mappings["cre"], list):
            codes += mappings["cre"]
        if "id" in mappings["cwe"]:
            codes.append(f"CWE-{mappings['cwe']['id']}")
        for key in ("asvs_5_0", "wstg", "owasp_top10_2025", "owasp_api_top10_2023"):
            codes += mappings.get(key, [])
        aliases = finding.get("aliases", [])
        summary = " ".join(finding["sections"]["summary"]["markdown"].split())
        also = f'<p class="also">Also: {escape(", ".join(aliases))}</p>\n' if aliases else ""
        text = " ".join(
            finding["sections"][key]["markdown"].lower()
            for key in ("scope", "background", "technical_details", "recommendation")
        )
        text = " ".join(sorted(set(SEARCH_WORD.findall(PLACEHOLDER.sub("", text)))))
        risk = finding["baseline_risk"]["rating"]
        return f"""<tr data-name="{escape(" ".join([finding["title"], *aliases]))}" \
data-codes="{escape(" ".join(codes))}" data-type="{finding["type"]}" \
data-kind="{finding["kind"]}" data-risk="{risk}" data-status="{finding["status"]}" \
data-tag="{" ".join(finding.get("tags", []))}" data-text="{escape(text)}">
<td><a href="findings/{finding["id"]}.html">{escape(finding["title"])}</a> \
<span class="id">{finding["id"]}</span>{badge(finding)}
{also}<p class="summary">{escape(summary)}</p></td>
<td>{words(finding["type"])}</td><td>{words(finding["kind"])}</td>
<td><span class="risk {risk}">{words(risk)}</span></td>
</tr>
"""

    # Findings and examples

    def heading(self, finding, extra=""):
        also = finding.get("aliases")
        also = f'<p class="lead">Also: {escape(", ".join(also))}</p>\n' if also else ""
        risk = finding["baseline_risk"]["rating"]
        return f"""<p><a href="../index.html">All findings</a></p>
<h1>{escape(finding["title"])}</h1>
{also}<p class="facts"><span>{finding["id"]}{badge(finding)}{extra}</span> \
<span>{words(finding["type"])}</span> <span>{words(finding["kind"])}</span> \
<span>Baseline risk: {risk}</span></p>
"""

    def finding(self, finding):
        parts = self.exporter.parts(finding)
        title = finding["title"]
        sections = "".join(
            f"""<section id="{part.key}">
<div class="bar"><h2>{escape(part.title)}</h2><button type="button" \
data-copy="{part.key}" aria-label="Copy {escape(part.title)}" hidden>Copy</button></div>
{part.html}</section>
"""
            for part in parts
        )
        copies = {
            part.key: {"title": part.title, "html": inline(part.html), "markdown": part.markdown}
            for part in parts
        }
        # A script element ends at the first closing tag, even inside a string.
        copies = json.dumps({"title": title, "parts": copies}).replace("<", "\\u003c")
        example = ""
        if finding["id"] in self.examples:
            example = f' <a href="../examples/{finding["id"]}.html">See a completed example</a>'
        content = f"""<section class="scope">
<h2>Is this the right finding?</h2>
{self.link_titles(finding["sections"]["scope"]["html"], finding)}</section>
<div class="columns">
<article class="sheet">
<div class="tools">
<p>Report text. Replace everything highlighted.{example}</p>
<fieldset id="format" hidden><legend>Copy as</legend>
<label><input type="radio" name="format" value="formatted" checked>Formatted text</label>
<label><input type="radio" name="format" value="html">HTML</label>
<label><input type="radio" name="format" value="markdown">Markdown</label>
<button type="button" data-copy="">Copy everything</button>
</fieldset>
</div>
{sections}</article>
{self.notes(finding)}</div>
<p id="copied" role="status"></p>
<script type="application/json" id="copies">{copies}</script>
"""
        summary = " ".join(finding["sections"]["summary"]["markdown"].split())
        return self.page(
            f"{title} ({finding['id']})", summary, self.heading(finding), content
        )

    def notes(self, finding):
        """What a tester needs and a report does not."""
        parts = []

        def add(title, html):
            if html:
                parts.append(f"<section>\n<h3>{title}</h3>\n{html}</section>\n")

        baseline = finding["baseline_risk"]
        add(
            f"Baseline risk: {baseline['rating']}",
            f"<p>{escape(baseline['assumptions'])}</p>\n",
        )
        add("What changes the risk", items(map(self.modifier, finding["modifiers"])))
        guidance = finding["sections"].get("reporting_guidance")
        add("Reporting guidance", guidance and self.link_titles(guidance["html"], finding))
        links = []
        if finding.get("parent") in self.findings:
            links.append(f"{self.to(finding['parent'])}. Use it only if no finding below it fits.")
        links += [f"{self.to(child)}. A more specific case." for child in finding["children"]]
        links += [
            f"{self.to(entry['id'])}. {escape(entry['reason'])}"
            for entry in finding["related"]
            if entry["id"] in self.findings
        ]
        add("See also", items(links))
        add("Suggested by", self.rules(finding.get("suggested_by", [])))
        add(
            "Concepts",
            items(
                f'<a href="../concepts/{identifier}.html">'
                f"{escape(self.concepts[identifier]['title'])}</a>"
                for identifier in finding.get("concepts", [])
            ),
        )
        mappings = finding["mappings"]
        about = []
        for name, entry in (("OpenCRE", mappings["cre"]), ("CWE", mappings["cwe"])):
            if isinstance(entry, dict) and "none" in entry:
                about.append(f"No {name} mapping: {escape(entry['none'])}")
        if "note" in mappings["cwe"]:
            about.append(
                f"CWE-{mappings['cwe']['id']} is {mappings['cwe']['fit']} than this finding. "
                f"{escape(mappings['cwe']['note'])}"
            )
        add("About the mappings", items(about))
        source = finding["page"].replace(".html", ".md")
        issue = f"{REPOSITORY}/issues/new?title={quote(finding['id'] + ': ')}"
        add(
            f"Revision {finding['revision']}",
            items(
                [
                    link(f"{REPOSITORY}/blob/main/{source}", "Source file"),
                    link(issue, "Suggest a change"),
                ]
            ),
        )
        return (
            '<aside aria-labelledby="notes">\n<h2 id="notes">Notes for the tester</h2>\n'
            f"<p>Not part of the report.</p>\n{''.join(parts)}</aside>\n"
        )

    def to(self, identifier):
        title = escape(self.findings[identifier]["title"])
        return f'<a href="{identifier}.html">{title}</a>'

    def modifier(self, modifier):
        effect = f"{words(modifier['direction'])} {' and '.join(modifier['affects'])}"
        note = f" {escape(modifier['note'])}" if "note" in modifier else ""
        return (
            f"{escape(modifier['condition'])} <strong>{effect} ({modifier['strength']}).</strong> "
            f"{escape(modifier['reason'])}{note}"
        )

    def rules(self, rules):
        """Behaviors that suggest the finding. Rules that differ only in these are combined."""
        groups = {}
        for rule in rules:
            unless = tuple((key, tuple(values)) for key, values in rule.get("unless", {}).items())
            key = (rule["result"], unless, rule.get("confirm"))
            groups.setdefault(key, []).append(rule["all"])
        html = ""
        for (result, unless, confirm), alternatives in groups.items():
            intro = "A candidate" if result == "candidate" else "Consider it"
            several = "any of these apply" if len(alternatives) > 1 else "this applies"
            html += f"<p>{intro} if {several}:</p>\n"
            html += items(
                " <strong>And</strong> ".join(map(self.condition, conditions.items()))
                for conditions in alternatives
            )
            if unless:
                html += f"<p>Unless:</p>\n{items(map(self.condition, unless))}"
            if confirm:
                html += f"<p>To confirm: {escape(confirm)}</p>\n"
        return html

    def condition(self, condition):
        identifier, values = condition
        behavior = self.exporter.by_id["behaviors"][identifier]
        meanings = {value["id"]: value["meaning"] for value in behavior["values"]}
        source = f"{REPOSITORY}/blob/main/behaviors/{identifier}.yaml"
        return f"{link(source, behavior['title'])}: " + " <strong>Or</strong> ".join(
            escape(meanings[value]) for value in values
        )

    def example(self, example):
        finding = self.findings[example["finding"]]
        sections = "".join(
            f"<section>\n<h2>{escape(part.title)}</h2>\n{part.html}</section>\n"
            for part in self.exporter.parts(finding, example)
        )
        content = f"""<article class="sheet">
<div class="tools">
<p>Fictional example of a completed finding. \
<a href="../findings/{finding["id"]}.html">Open the template</a></p>
</div>
{sections}</article>
"""
        header = self.heading(finding, ' <span class="badge">Example</span>')
        title = f"Example: {finding['title']} ({finding['id']})"
        return self.page(title, f"Fictional example of {finding['title']}.", header, content)

    def concept(self, concept):
        sections = "".join(
            f"<section>\n<h2>{title}</h2>\n{section['html']}</section>\n"
            for title, section in zip(CONCEPT_SECTIONS, concept["sections"].values())
        )
        references = "".join(
            f"<section>\n<h2>{part.title}</h2>\n{part.html}</section>\n"
            for part in self.exporter.references(concept)
        )
        used = items(
            f'<a href="../findings/{identifier}.html">{escape(finding["title"])}</a>'
            for identifier, finding in self.findings.items()
            if concept["id"] in finding.get("concepts", [])
        )
        header = f"""<p><a href="../index.html">All findings</a></p>
<h1>{escape(concept["title"])}</h1>
<p class="facts"><span>Concept{badge(concept)}</span></p>
"""
        content = f"""<div class="columns">
<article class="sheet">
{sections}{references}</article>
<aside aria-labelledby="notes">
<h2 id="notes">Findings that use it</h2>
{used}</aside>
</div>
"""
        title = concept["title"]
        description = f"{title}: how it works and what can go wrong."
        return self.page(f"{title} (concept)", description, header, content)


def write(site, output):
    prepare(site.exporter, output, FOLDERS)
    shutil.copytree(ASSETS, output / "assets")
    count = 0
    for name, html in site.pages():
        path = output / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(html, encoding="utf-8")
        count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=ROOT, help="catalog folder")
    parser.add_argument(
        "--output", type=pathlib.Path, default=ROOT / "_site", help="folder to write to"
    )
    options = parser.parse_args()
    catalog = Catalog(options.root, allow_placeholder_ids=True)
    if not catalog.check():
        print("\n".join(catalog.errors))
        print("The site was not built. Fix the errors first.")
        return 1
    exporter = Exporter(catalog)
    try:
        count = write(Site(exporter), options.output)
    except FileExistsError as problem:
        print(problem)
        return 1
    print(f"Wrote {count} pages to {options.output}")
    if exporter.skipped:
        print(f"Skipped {exporter.skipped} files that use {PLACEHOLDER_ID}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

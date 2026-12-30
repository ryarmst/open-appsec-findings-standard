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


LABELS = {
    "cors": "CORS",
    "cross-application-attacks": "Cross-application attacks",
    "csp": "CSP",
    "jwt": "JWT",
    "multi-tenant": "Multi-tenant",
    "oauth": "OAuth",
    "xml": "XML",
}


def words(slug):
    text = LABELS.get(slug, slug.replace("-", " "))
    return text[0].upper() + text[1:]


def badge(entry):
    status = entry["status"]
    return "" if status == "published" else f' <span class="badge">{words(status)}</span>'


def items(lines):
    body = "".join(f"<li>{line}</li>\n" for line in lines)
    return f"<ul>\n{body}</ul>\n" if body else ""


class Site:
    def __init__(self, exporter):
        self.exporter = exporter
        self.data = exporter.data
        self.findings = exporter.by_id["findings"]
        self.concepts = exporter.by_id["concepts"]
        # One notice in the list is enough while every finding is a draft.
        self.all_drafts = all(f["status"] == "draft" for f in self.findings.values())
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
        header = f"""<div class="title"><h1>{NAME}</h1>
<p>{total} finding templates · CC0 1.0</p></div>
<form id="filters" role="search" hidden>
<input id="q" type="search" autocomplete="off" spellcheck="false" \
aria-label="Search findings" aria-keyshortcuts="/" \
placeholder="Search title, alias, CWE-79, ASVS, or OAFS ID">
<button id="clear" type="button">Reset</button>
{self.select("type", lambda f: [f["type"]])}\
{self.select("kind", lambda f: [f["kind"]])}\
{self.select("risk", lambda f: [f["baseline_risk"]["rating"]], RISKS[::-1])}\
{self.select("tag", lambda f: f.get("tags", []))}\
{self.select("status", lambda f: [f["status"]])}\
</form>
"""
        notice = ""
        if self.all_drafts:
            notice = "<p>All findings are unreviewed drafts.</p>\n"
        elif drafts:
            notice = f"<p>{drafts} of {total} findings are unreviewed drafts.</p>\n"
        rows = "".join(self.row(finding) for finding in self.findings.values())
        concepts = items(
            f'<a href="concepts/{identifier}.html">{escape(concept["title"])}</a>'
            for identifier, concept in self.concepts.items()
        )
        content = f"""<div class="status"><p id="count" role="status">{total} findings</p>
{notice}</div>
<table class="findings">
<thead>
<tr><th>Finding</th><th>Type</th><th>Kind</th><th>Risk</th></tr>
</thead>
<tbody id="findings">
{rows}</tbody>
</table>
<section class="concepts">
<h2>Concepts</h2>
{concepts}</section>
"""
        description = "Names, mappings, and report templates for application security findings."
        return self.page(NAME, description, header, content, base="")

    def select(self, key, values, order=None):
        """A filter, or nothing if every finding has the same value."""
        counts = {}
        for finding in self.findings.values():
            for value in values(finding):
                counts[value] = counts.get(value, 0) + 1
        if len(counts) < 2:
            return ""
        options = "".join(
            f'<option value="{value}">{words(value)} ({counts[value]})</option>'
            for value in sorted(counts, key=order.index if order else None)
        )
        return (
            f'<select id="{key}" aria-label="{words(key)}">'
            f'<option value="">Any {key}</option>{options}</select>\n'
        )

    def row(self, finding):
        mappings = finding["mappings"]
        codes = [finding["id"]]
        if isinstance(mappings["cre"], list):
            codes += [f"CRE-{cre}" for cre in mappings["cre"]]
        if "id" in mappings["cwe"]:
            codes.append(f"CWE-{mappings['cwe']['id']}")
        codes += [f"ASVS-{number}" for number in mappings.get("asvs_5_0", [])]
        for key in ("wstg_4_2", "owasp_top10_2025", "owasp_api_top10_2023"):
            entry = mappings.get(key)
            codes += entry if isinstance(entry, list) else []
        aliases = finding.get("aliases", [])
        summary = " ".join(finding["sections"]["summary"]["markdown"].split())
        also = f'<b>{escape(", ".join(aliases))}</b> · ' if aliases else ""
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
<span class="id">{finding["id"]}</span>{"" if self.all_drafts else badge(finding)}
<p class="summary">{also}{escape(summary)}</p></td>
<td>{words(finding["type"])}</td><td>{words(finding["kind"])}</td>
<td><span class="risk {risk}">{words(risk)}</span></td>
</tr>
"""

    # Findings and examples

    def heading(self, finding, extra=""):
        aliases = finding.get("aliases")
        also = f"<span>Also: {escape(', '.join(aliases))}</span>\n" if aliases else ""
        risk = finding["baseline_risk"]["rating"]
        return f"""<p><a href="../index.html">All findings</a></p>
<h1>{escape(finding["title"])}</h1>
<p class="facts"><span>{finding["id"]}{badge(finding)}{extra}</span>
<span>{words(finding["type"])}</span>
<span>{words(finding["kind"])}</span>
<span>Baseline risk: {risk}</span>
{also}</p>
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
            example = f'<a href="../examples/{finding["id"]}.html">Completed example</a>\n'
        content = f"""<div class="columns">
<article class="sheet">
<div class="tools">
<fieldset id="format" hidden><legend>Copy as</legend>
<label><input type="radio" name="format" value="formatted" checked>Formatted</label>
<label><input type="radio" name="format" value="html">HTML</label>
<label><input type="radio" name="format" value="markdown">Markdown</label>
<button type="button" data-copy="">Copy all</button>
</fieldset>
{example}</div>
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

        def add(title, html, closed=False):
            if html and closed:
                html = f"<details>\n<summary><h3>{title}</h3></summary>\n{html}</details>\n"
            elif html:
                html = f"<h3>{title}</h3>\n{html}"
            if html:
                parts.append(f"<section>\n{html}</section>\n")

        add("Scope", self.link_titles(finding["sections"]["scope"]["html"], finding))
        baseline = finding["baseline_risk"]
        add(
            f"Baseline risk: {baseline['rating']}",
            f"<p>{escape(baseline['assumptions'])}</p>\n",
        )
        add("Risk modifiers", "".join(map(self.modifier, finding["modifiers"])))
        guidance = finding["sections"].get("reporting_guidance")
        add("Reporting guidance", guidance and self.link_titles(guidance["html"], finding))
        parent = finding.get("parent")
        add("Parent", items([self.to(parent)] if parent in self.findings else []))
        add("More specific", items(map(self.to, finding["children"])))
        add(
            "Related",
            items(
                f"{self.to(entry['id'])}. {escape(entry['reason'])}"
                for entry in finding["related"]
                if entry["id"] in self.findings
            ),
        )
        add(
            "Concepts",
            items(
                f'<a href="../concepts/{identifier}.html">'
                f"{escape(self.concepts[identifier]['title'])}</a>"
                for identifier in finding.get("concepts", [])
            ),
        )
        add("Suggested by", self.rules(finding.get("suggested_by", [])), closed=True)
        mappings = finding["mappings"]
        about = []
        for name, key in (("OpenCRE", "cre"), ("CWE", "cwe"), ("WSTG 4.2", "wstg_4_2")):
            entry = mappings.get(key)
            if isinstance(entry, dict) and "none" in entry:
                about.append(f"No {name} mapping: {escape(entry['none'])}")
        if "note" in mappings["cwe"]:
            about.append(
                f"CWE-{mappings['cwe']['id']} is {mappings['cwe']['fit']} than this finding. "
                f"{escape(mappings['cwe']['note'])}"
            )
        add("About the mappings", items(about), closed=True)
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
            '<aside aria-labelledby="notes">\n<h2 id="notes">Tester notes</h2>\n'
            f"{''.join(parts)}</aside>\n"
        )

    def to(self, identifier):
        title = escape(self.findings[identifier]["title"])
        return f'<a href="{identifier}.html">{title}</a>'

    def modifier(self, modifier):
        """The effect and condition, with the reason one click away."""
        arrow = "↑" if modifier["direction"] == "raises" else "↓"
        affects = words(" and ".join(modifier["affects"]))
        note = f" {escape(modifier['note'])}" if "note" in modifier else ""
        return f"""<details>
<summary><b><span aria-hidden="true">{arrow}</span> \
<span class="unseen">{words(modifier["direction"])}</span> \
{affects} · {words(modifier["strength"])}</b> {escape(modifier["condition"])}</summary>
<p>{escape(modifier["reason"])}{note}</p>
</details>
"""

    def rules(self, rules):
        """Behaviors that suggest the finding. Rules that differ only in these are combined."""
        groups = {}
        for rule in rules:
            unless = tuple((key, tuple(values)) for key, values in rule.get("unless", {}).items())
            key = (rule["result"], unless, rule.get("confirm"))
            groups.setdefault(key, []).append(rule["all"])
        html = ""
        for (result, unless, confirm), alternatives in groups.items():
            several = " any of" if len(alternatives) > 1 else ""
            html += f"<h4>{words(result)} when{several}</h4>\n"
            html += items(
                "\n<b>and</b> ".join(map(self.condition, conditions.items()))
                for conditions in alternatives
            )
            if unless:
                html += f"<h4>Unless</h4>\n{items(map(self.condition, unless))}"
            if confirm:
                html += f"<p><b>Confirm:</b> {escape(confirm)}</p>\n"
        return html

    def condition(self, condition):
        """A behavior with its value, or with a list of which any one is enough."""
        identifier, values = condition
        behavior = self.exporter.by_id["behaviors"][identifier]
        meanings = {value["id"]: value["meaning"] for value in behavior["values"]}
        source = link(f"{REPOSITORY}/blob/main/behaviors/{identifier}.yaml", behavior["title"])
        if len(values) == 1:
            return f"{source}: {escape(meanings[values[0]])}"
        return f"{source}, any of:\n{items(escape(meanings[value]) for value in values)}"

    def example(self, example):
        finding = self.findings[example["finding"]]
        sections = "".join(
            f"<section>\n<h2>{escape(part.title)}</h2>\n{part.html}</section>\n"
            for part in self.exporter.parts(finding, example)
        )
        content = f"""<article class="sheet">
<div class="tools">
<p>Fictional example · <a href="../findings/{finding["id"]}.html">Open template</a></p>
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
<h2 id="notes">Used by</h2>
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

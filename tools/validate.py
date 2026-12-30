#!/usr/bin/env python3
"""Validate the catalog: schemas, prose rules, links between files, and mappings."""

import argparse
import json
import pathlib
import re
import sys
from collections import Counter

import yaml
from jsonschema import Draft202012Validator
from markdown_it import MarkdownIt
from referencing import Registry, Resource

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLACEHOLDER_ID = "OAFS-XXXX"
SUMMARY_LIMIT = 400

FINDING_SECTIONS = [
    "Scope",
    "Summary",
    "Background",
    "Technical Details",
    "Recommendation",
]
CONCEPT_SECTIONS = [
    "What It Is",
    "How It Works",
    "What Can Go Wrong",
    "Security Implications",
]
KINDS = {
    "findings": ("finding", ".md", FINDING_SECTIONS, "Reporting Guidance"),
    "concepts": ("concept", ".md", CONCEPT_SECTIONS, None),
    "examples": ("example", ".md", ["Technical Details"], None),
    "modifiers": ("modifier", ".yaml", None, None),
    "item-types": ("item-type", ".yaml", None, None),
    "behaviors": ("behavior", ".yaml", None, None),
}

ALLOWED_TOKENS = set(
    "paragraph bullet_list ordered_list list_item link strong em table thead tbody "
    "tr th td inline text code_inline code_block fence softbreak hardbreak".split()
)
PLACEHOLDER = re.compile(r"\{\{[a-z][a-z0-9]*(?:_[a-z0-9]+)*\}\}")
SECRETS = {
    "AWS access key": r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "GitHub token": r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})",
    "Slack token": r"\bxox[abprs]-[A-Za-z0-9-]{10,}",
    "Google API key": r"\bAIza[A-Za-z0-9_-]{35}",
}


class CatalogLoader(yaml.SafeLoader):
    """SafeLoader that refuses duplicate keys and YAML aliases."""

    def compose_node(self, parent, index):
        if self.check_event(yaml.events.AliasEvent):
            raise yaml.constructor.ConstructorError(
                None, None, "YAML aliases are not allowed", self.peek_event().start_mark
            )
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        keys = [self.construct_object(key, deep=True) for key, _ in node.value]
        for key, count in Counter(map(repr, keys)).items():
            if count > 1:
                raise yaml.constructor.ConstructorError(
                    None, None, f"duplicate key {key}", node.start_mark
                )
        return super().construct_mapping(node, deep)


def walk(tokens):
    for token in tokens:
        yield token
        yield from walk(token.children or [])


class Catalog:
    def __init__(self, root, allow_placeholder_ids=False):
        self.root = pathlib.Path(root)
        self.allow_placeholder_ids = allow_placeholder_ids
        self.errors = []
        self.warnings = []
        self.entries = {folder: [] for folder in KINDS}
        self.bodies = {}
        self.markdown = MarkdownIt("commonmark").enable(["table", "strikethrough"])

        schemas = {}
        for path in sorted((ROOT / "schema").glob("*.schema.json")):
            schemas[path.name] = json.loads(path.read_text(encoding="utf-8"))
        registry = Registry().with_resources(
            (name, Resource.from_contents(schema)) for name, schema in schemas.items()
        )
        self.validators = {
            name.removesuffix(".schema.json"): Draft202012Validator(
                schema, registry=registry
            )
            for name, schema in schemas.items()
        }
        self.placeholders = {}
        self.opencre = json.loads((ROOT / "data/opencre.json").read_text("utf-8"))
        self.asvs = json.loads((ROOT / "data/asvs-5.0.json").read_text("utf-8"))
        self.wstg = json.loads((ROOT / "data/wstg-4.2.json").read_text("utf-8"))
        self.wasms = json.loads((ROOT / "data/wasms.json").read_text("utf-8"))

    def error(self, path, message):
        self.errors.append(f"{path.relative_to(self.root)}: error: {message}")

    def warn(self, path, message):
        self.warnings.append(f"{path.relative_to(self.root)}: warning: {message}")

    # Reading

    def load(self):
        for folder, (schema, suffix, sections, optional) in KINDS.items():
            for path in sorted((self.root / folder).rglob("*")):
                if path.is_dir() or path.name == "README.md":
                    continue
                if path.suffix != suffix or path.parent.name != folder:
                    self.error(path, f"expected {folder}/<name>{suffix}")
                    continue
                self.load_file(path, folder, schema, sections, optional)

    def load_file(self, path, folder, schema, sections, optional):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return self.error(path, "file is not UTF-8")
        self.check_secrets(path, text)
        body = None
        if sections:
            match = re.match(r"---\r?\n(.*?\n)---\r?\n(.*)\Z", text, re.S)
            if not match:
                return self.error(path, "missing YAML front matter between --- lines")
            text, body = match.groups()
        try:
            data = yaml.load(text, CatalogLoader)
        except (yaml.YAMLError, ValueError) as problem:
            return self.error(path, f"invalid YAML: {' '.join(str(problem).split())}")

        problems = sorted(
            self.validators[schema].iter_errors(data), key=lambda e: list(map(str, e.path))
        )
        for problem in problems:
            where = ".".join(map(str, problem.absolute_path)) or "front matter"
            self.error(path, f"{where}: {problem.message}")
        if body is not None:
            self.check_prose(path, folder, body, sections, optional)
        if not problems:
            # Later checks rely on the schema, so invalid files stop here.
            self.entries[folder].append((path, data))
            self.bodies[path] = body

    def check_secrets(self, path, text):
        for name, pattern in SECRETS.items():
            for match in re.finditer(pattern, text):
                if "EXAMPLE" not in match.group():
                    self.error(path, f"possible {name}")

    # Prose

    def check_prose(self, path, folder, body, required, optional):
        tokens = self.markdown.parse(body)
        sections = {}
        order = []
        current = None
        index = 0
        while index < len(tokens):
            token = tokens[index]
            if token.type == "heading_open" and token.level == 0:
                title = tokens[index + 1].content
                if token.tag != "h2":
                    self.error(path, f"heading '{title}' must use ##")
                order.append(title)
                current = sections.setdefault(title, [])
                index += 3
                continue
            if current is None:
                self.error(path, "text before the first heading")
                current = []
            current.append(token)
            index += 1

        expected = required + ([optional] if optional in order else [])
        if order != expected:
            self.error(
                path,
                f"headings must be {', '.join(expected)}; found "
                f"{', '.join(order) or 'none'}",
            )
        for title, content in sections.items():
            if not content:
                self.error(path, f"{title}: section is empty")
            fill_in = folder == "findings" and title == "Technical Details"
            self.check_tokens(path, folder, title, content, fill_in)
        if folder == "findings":
            self.check_summary(path, sections.get("Summary", []))
            self.check_scope(path, sections.get("Scope", []))

    def check_tokens(self, path, folder, title, tokens, fill_in):
        found_placeholder = False
        for token in walk(tokens):
            kind = re.sub(r"_(open|close)$", "", token.type)
            if kind in ("html_inline", "html_block"):
                snippet = token.content.strip().splitlines()[0][:40]
                self.error(path, f"{title}: raw HTML {snippet!r}; put it in code")
            elif kind not in ALLOWED_TOKENS:
                if not token.type.endswith("_close"):
                    self.error(path, f"{title}: {kind} is not allowed")
            if token.type == "link_open":
                url = token.attrs.get("href", "")
                if not re.match(r"https?://", url):
                    self.error(path, f"{title}: link {url!r} must be http or https")
            if token.type in ("text", "code_inline", "code_block", "fence"):
                placeholders = PLACEHOLDER.findall(token.content)
                found_placeholder |= bool(placeholders)
                if fill_in or folder == "examples":
                    self.placeholders.setdefault(path, set()).update(placeholders)
            if token.type == "text":
                rest = PLACEHOLDER.sub("", token.content) if fill_in else token.content
                if "{{" in rest or "}}" in rest:
                    self.error(
                        path,
                        f"{title}: placeholders look like {{{{lower_case}}}} and "
                        "belong only in a finding's Technical Details",
                    )
        if fill_in and not found_placeholder:
            self.warn(path, f"{title}: no placeholders for the tester to fill in")

    def check_summary(self, path, tokens):
        children = [t for t in walk(tokens) if t.type not in ("inline",)]
        plain = {"paragraph_open", "paragraph_close", "text", "softbreak"}
        if any(t.type not in plain for t in children):
            self.error(path, "Summary: must be plain text")
        if sum(t.type == "paragraph_open" for t in children) > 1:
            self.error(path, "Summary: must be one paragraph")
        length = sum(len(t.content) for t in children)
        if length > SUMMARY_LIMIT:
            self.error(path, f"Summary: {length} characters; limit is {SUMMARY_LIMIT}")

    def check_scope(self, path, tokens):
        bold = set()
        for token in tokens:
            children = token.children or []
            for first, second in zip(children, children[1:]):
                if first.type == "strong_open":
                    bold.add(second.content)
        for label in ("Includes:", "Excludes:"):
            if label not in bold:
                self.error(path, f"Scope: needs a **{label}** entry")

    # Links between files

    def check(self):
        self.load()
        by_id = {}
        for folder in ("findings", "concepts", "modifiers", "item-types", "behaviors"):
            by_id[folder] = self.index(folder)
        self.check_titles()
        for path, item_type in self.entries["item-types"]:
            objects = [item_type["wasms_object"]] if "wasms_object" in item_type else []
            self.check_wasms(path, objects, item_type.get("protocols", []))
            self.check_unique(path, "columns", [c["key"] for c in item_type["columns"]])
        for path, concept in self.entries["concepts"]:
            self.check_unique(
                path, "references", [r["url"] for r in concept.get("references", [])]
            )
        for path, behavior in self.entries["behaviors"]:
            self.check_behavior(path, behavior, by_id)
        for path, finding in self.entries["findings"]:
            self.check_finding(path, finding, by_id)
        self.check_loops(by_id["findings"], "parent")
        self.check_loops(by_id["findings"], "replaced_by")
        self.check_loops(by_id["behaviors"], "replaced_by")
        self.check_related_pairs(by_id["findings"])
        placeholders = {
            path.stem: (path, data)
            for path, data in self.entries["findings"]
            if data["id"] == PLACEHOLDER_ID
        }
        for path, example in self.entries["examples"]:
            self.check_example(path, example, by_id, placeholders)
        return not self.errors

    def index(self, folder):
        found = {}
        for path, data in self.entries[folder]:
            identifier = data["id"]
            if folder == "findings":
                if not re.fullmatch(identifier + r"(-[a-z0-9]+)+", path.stem):
                    self.error(path, f"file name must be {identifier}-<slug>.md")
                if identifier == PLACEHOLDER_ID:
                    if not self.allow_placeholder_ids:
                        self.error(path, f"{PLACEHOLDER_ID} needs a permanent number")
                    continue
            elif path.stem != identifier:
                self.error(path, f"file name must match id {identifier!r}")
            if identifier in found:
                self.error(path, f"id {identifier} is already used")
            found[identifier] = (path, data)
        return found

    def check_titles(self):
        for folder in ("findings", "concepts", "modifiers", "item-types", "behaviors"):
            seen = {}
            for path, data in self.entries[folder]:
                for name in [data["title"], *data.get("aliases", [])]:
                    key = " ".join(name.casefold().split())
                    if key in seen:
                        self.error(path, f"{name!r} is already used in {seen[key].name}")
                    seen.setdefault(key, path)

    def check_known(self, path, field, identifiers, known):
        for identifier in identifiers:
            if identifier not in known:
                self.error(path, f"{field}: {identifier} does not exist")

    def check_wasms(self, path, objects, protocols):
        self.check_known(path, "WASMS object", objects, self.wasms["object_types"])
        self.check_known(path, "WASMS protocol", protocols, self.wasms["protocols"])

    def check_item_types(self, path, finding, item_types):
        """Each item type must describe something the finding can tag."""
        for identifier in finding["item_types"]:
            if identifier not in item_types:
                continue
            item_type = item_types[identifier][1]
            wasms_object = item_type.get("wasms_object")
            if wasms_object and wasms_object not in finding["targets"]:
                self.error(path, f"item type {identifier} needs target {wasms_object}")
            allowed = set(finding.get("protocols", []))
            used = set(item_type.get("protocols", []))
            if allowed and used and not allowed & used:
                self.error(path, f"item type {identifier} fits none of the protocols")

    def check_unique(self, path, field, values):
        for value, count in Counter(values).items():
            if count > 1:
                self.error(path, f"{field}: {value} is listed twice")

    def check_finding(self, path, finding, by_id):
        related = [link["id"] for link in finding.get("related", [])]
        self.check_unique(path, "related", related)
        links = related + [
            finding[key] for key in ("parent", "replaced_by") if key in finding
        ]
        self.check_known(path, "finding link", links, by_id["findings"])
        for identifier in links:
            if identifier == finding["id"]:
                self.error(path, "finding links to itself")
        if finding.get("parent") in related:
            self.error(path, "the parent must not also be listed as related")
        parent = by_id["findings"].get(finding.get("parent"))
        if parent and parent[1]["status"] == "deprecated" != finding["status"]:
            self.warn(path, f"parent {finding['parent']} is deprecated")
        if parent and parent[1]["type"] != finding["type"]:
            self.error(path, f"type must be {parent[1]['type']!r}, the parent's type")
        self.check_wasms(path, finding["targets"], finding.get("protocols", []))
        self.check_item_types(path, finding, by_id["item-types"])
        replacement = by_id["findings"].get(finding.get("replaced_by"))
        if replacement and replacement[1]["status"] == "deprecated":
            self.warn(path, f"replaced_by {finding['replaced_by']} is deprecated")
        self.check_known(path, "concepts", finding.get("concepts", []), by_id["concepts"])
        self.check_known(
            path, "item_types", finding["item_types"], by_id["item-types"]
        )
        self.check_unique(path, "modifiers", [m["id"] for m in finding["modifiers"]])
        self.check_unique(
            path, "references", [r["url"] for r in finding.get("references", [])]
        )
        for modifier in finding["modifiers"]:
            if "condition" not in modifier:
                self.check_known(
                    path, "modifiers", [modifier["id"]], by_id["modifiers"]
                )
            elif modifier["id"] in by_id["modifiers"]:
                self.error(path, f"modifiers: {modifier['id']} is a shared modifier")
        for suggestion in finding.get("suggested_by", []):
            for part in ("all", "unless"):
                conditions = suggestion.get(part, {})
                self.check_suggestion(path, conditions, by_id["behaviors"])
            for identifier in suggestion["all"].keys() & suggestion.get("unless", {}):
                self.error(path, f"suggested_by: {identifier} is in both all and unless")
        self.check_requirements(path, finding["mappings"])
        self.check_cwe(path, finding["mappings"])
        self.check_wstg(path, finding["mappings"])

    def check_suggestion(self, path, conditions, behaviors):
        self.check_known(path, "suggested_by", conditions, behaviors)
        for identifier in conditions.keys() & behaviors.keys():
            behavior = behaviors[identifier][1]
            values = {v["id"]: v for v in behavior["values"]}
            for value in conditions[identifier]:
                name = f"{identifier}={value}"
                if value not in values:
                    self.error(path, f"suggested_by: {name} does not exist")
                elif behavior["status"] == "deprecated" or values[value].get(
                    "deprecated"
                ):
                    self.warn(path, f"suggested_by: {name} is deprecated")

    def check_behavior(self, path, behavior, by_id):
        self.check_wasms(path, behavior["targets"], behavior.get("protocols", []))
        self.check_known(path, "concepts", behavior.get("concepts", []), by_id["concepts"])
        if "replaced_by" in behavior:
            others = by_id["behaviors"].keys() - {behavior["id"]}
            self.check_known(path, "replaced_by", [behavior["replaced_by"]], others)
        for field, key in (("values", "id"), ("details", "key")):
            self.check_unique(path, field, [e[key] for e in behavior.get(field, [])])
        self.check_requirements(path, behavior.get("mappings", {}))

    def check_requirements(self, path, mappings):
        cres = mappings.get("cre", [])
        if isinstance(cres, list):
            self.check_known(path, "CRE", cres, self.opencre["cres"])
        self.check_known(path, "ASVS 5.0", mappings.get("asvs_5_0", []), self.asvs["ids"])
        codes = [mappings["wasms"]] if "wasms" in mappings else []
        self.check_known(path, "WASMS code", codes, self.wasms["finding_codes"])

    def check_cwe(self, path, mappings):
        cres = mappings["cre"] if isinstance(mappings["cre"], list) else []
        cwe = mappings["cwe"].get("id")
        known = self.opencre["cres"]
        if cwe is None:
            return
        self.check_known(path, "CWE", [cwe], self.opencre["cwes"])
        linked = [known[c] for c in cres if c in known]
        if linked and not any(cwe in c["cwe"] for c in linked):
            automatic = any(cwe in c["cwe_automatic"] for c in linked)
            how = "only automatically links" if automatic else "does not link"
            self.warn(path, f"OpenCRE {how} CWE-{cwe} to CRE {', '.join(cres)}")

    def linked_tests(self, mappings):
        """The WSTG tests that OpenCRE links to the CREs of a finding."""
        cres = mappings["cre"] if isinstance(mappings["cre"], list) else []
        known = self.opencre["cres"]
        return sorted({test for cre in cres if cre in known for test in known[cre]["wstg"]})

    def check_wstg(self, path, mappings):
        tests = mappings.get("wstg_4_2")
        linked = self.linked_tests(mappings)
        if isinstance(tests, dict) and not linked:
            self.warn(path, "wstg_4_2 is not needed, because OpenCRE links no tests")
        if isinstance(tests, list):
            self.check_known(path, "WSTG 4.2", tests, self.wstg["tests"])
            if sorted(tests) == linked:
                self.warn(path, "wstg_4_2 is not needed, because OpenCRE links the same tests")

    def check_loops(self, entries, field):
        reported = set()
        for start in entries:
            trail = []
            current = start
            while current in entries and current not in trail:
                trail.append(current)
                current = entries[current][1].get(field)
            if current in trail:
                loop = trail[trail.index(current) :]
                if len(loop) > 1 and not reported & set(loop):
                    reported |= set(loop)
                    path = entries[min(loop)][0]
                    self.error(path, f"{field} loop: {' > '.join([*loop, current])}")

    def ancestors(self, findings, identifier):
        seen = set()
        current = findings[identifier][1].get("parent")
        while current in findings and current not in seen:
            seen.add(current)
            current = findings[current][1].get("parent")
        return seen

    def check_related_pairs(self, findings):
        related = {
            identifier: [link["id"] for link in finding.get("related", [])]
            for identifier, (_, finding) in findings.items()
        }
        ancestors = {i: self.ancestors(findings, i) for i in findings}
        for identifier, (path, finding) in findings.items():
            for other in dict.fromkeys(related[identifier]):
                if other not in findings:
                    continue
                if identifier < other and identifier in related[other]:
                    self.error(path, f"{other} already lists this related link")
                if findings[other][1].get("parent") == identifier:
                    self.error(path, f"{other} is a child, so do not list it as related")
                elif other in ancestors[identifier] and other != finding.get("parent"):
                    self.error(
                        path, f"{other} is in the same hierarchy, so do not list it as related"
                    )
                elif identifier in ancestors[other]:
                    self.error(
                        path, f"{other} is in the same hierarchy, so do not list it as related"
                    )

    def check_example(self, path, example, by_id, placeholders):
        identifier = example["finding"]
        if not re.fullmatch(identifier + r"(-[a-z0-9]+)+", path.stem):
            self.error(path, f"file name must be {identifier}-<slug>.md")
        finding = None
        if identifier == PLACEHOLDER_ID:
            if not self.allow_placeholder_ids:
                self.error(path, f"{PLACEHOLDER_ID} needs a permanent number")
                return
            finding_path, finding = placeholders.get(path.stem, (None, None))
        else:
            self.check_known(path, "finding", [identifier], by_id["findings"])
            if identifier not in by_id["findings"]:
                return
            finding_path, finding = by_id["findings"][identifier]

        if finding is not None:
            # Other text in double braces may be a template injection payload.
            left_over = self.placeholders.get(path, set()) & self.placeholders.get(
                finding_path, set()
            )
            for placeholder in sorted(left_over):
                self.error(path, f"placeholder {placeholder} was not replaced")
            if example["finding_revision"] != finding["revision"]:
                self.error(
                    path, f"finding_revision must be {finding['revision']}, the current one"
                )
            modifiers = {m["id"] for m in finding["modifiers"]} | set(by_id["modifiers"])
        else:
            modifiers = None

        self.check_unique(path, "groups", [g["name"] for g in example["groups"]])
        for group in example["groups"]:
            where = f"group {group['name']!r}"
            used = [m["id"] for m in group.get("modifiers", [])]
            self.check_unique(path, f"{where} modifiers", used)
            if modifiers is not None:
                self.check_known(path, f"{where} modifiers", used, modifiers)
            for item in group["items"]:
                self.check_item(path, where, item, finding, by_id["item-types"])

    def check_item(self, path, where, item, finding, item_types):
        if finding is not None and item["type"] not in finding["item_types"]:
            self.error(path, f"{where}: the finding does not allow {item['type']}")
        if item["type"] not in item_types:
            if finding is None:
                self.error(path, f"{where}: item type {item['type']} does not exist")
            return
        columns = item_types[item["type"]][1]["columns"]
        for key in item["values"].keys() - {c["key"] for c in columns}:
            self.error(path, f"{where}: {item['type']} has no column {key!r}")
        for column in columns:
            if column.get("required") and column["key"] not in item["values"]:
                self.error(path, f"{where}: {item['type']} needs {column['key']!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=ROOT, help="catalog folder")
    parser.add_argument(
        "--allow-placeholder-ids",
        action="store_true",
        help=f"accept {PLACEHOLDER_ID}, for contributions that have no number yet",
    )
    options = parser.parse_args()
    catalog = Catalog(options.root, options.allow_placeholder_ids)
    valid = catalog.check()
    for line in catalog.errors + catalog.warnings:
        print(line)
    counts = ", ".join(f"{len(v)} {k}" for k, v in catalog.entries.items())
    print(
        f"Checked {counts}: {len(catalog.errors)} errors, "
        f"{len(catalog.warnings)} warnings"
    )
    return 0 if valid else 1


if __name__ == "__main__":
    sys.exit(main())

"""Each case breaks one rule in a valid catalog and expects the matching message."""

import pathlib
import shutil
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from validate import Catalog  # noqa: E402

SQLI = "findings/OAFS-0001-sql-injection.md"
CHILD = "findings/OAFS-0002-second-order-injection.md"
CONCEPT = "concepts/sql.md"
MODIFIER = "modifiers/affects-admin-users.yaml"
EXAMPLE = "examples/OAFS-0001-sql-injection.md"
BEHAVIOR = "behaviors/error-detail.yaml"

LINK = "related: [{id: OAFS-%04d, reason: Text.}]"

UNLESS = "    unless: {%s: [%s]}\n    confirm: The"

FILES = {
    SQLI: """---
id: OAFS-0001
title: SQL Injection
aliases: [SQLi]
kind: vulnerability
type: injection
protocols: [document, rest]
targets: [interaction]
status: draft
revision: 1
concepts: [sql]
item_types: [http-endpoint, code-location]
baseline_risk:
  rating: high
  assumptions: An authenticated user can read data they should not see.
modifiers:
  - id: affects-admin-users
  - id: database-runs-commands
    condition: The database account can run operating system commands.
    direction: raises
    affects: [impact]
    strength: major
    reason: Injection can lead to control of the database host.
suggested_by:
  - all: {error-detail: [query, stack-trace]}
    confirm: The input changed the query.
mappings:
  cre: ["732-873"]
  cwe: {id: 89, fit: exact}
  asvs_5_0: ["1.2.4"]
  owasp_top10_2025: [A05]
  wasms: injection
references:
  - title: Query Parameterization Cheat Sheet
    url: https://cheatsheetseries.owasp.org/
---

## Scope

**Includes:** untrusted input that changes a SQL query.

**Excludes:** NoSQL injection.

## Summary

Untrusted input changes the structure of a SQL query.

## Background

The payload `<script>{{7*7}}</script>` is safe in code.

| A | B |
| --- | --- |
| *x* | [y](https://example.com) |

## Technical Details

The `{{parameter}}` parameter of {{affected_endpoint}} was not parameterized.

## Recommendation

Use parameterized queries.

```python
db.execute("SELECT 1 WHERE id = ?", [value])
```
""",
    CHILD: """---
id: OAFS-0002
title: Second-Order Injection
kind: vulnerability
type: injection
targets: [application]
status: draft
revision: 2
parent: OAFS-0001
item_types: [code-location]
baseline_risk: {rating: high, assumptions: None beyond the parent.}
modifiers: [{id: affects-admin-users}]
mappings:
  cre: {none: Placeholder reason.}
  cwe: {id: 89, fit: broader, note: Covers every SQL injection.}
---
## Scope

**Includes:** stored input.

**Excludes:** direct input.

## Summary

Stored input changes a query.

## Background

Text.

## Technical Details

Seen in `{{file}}`.

## Recommendation

Use parameterized queries.

## Reporting Guidance

Text.
""",
    CONCEPT: """---
id: sql
title: Structured Query Language
status: draft
revision: 1
---
## What It Is

Text.

## How It Works

Text.

## What Can Go Wrong

Text.

## Security Implications

Text.
""",
    MODIFIER: """id: affects-admin-users
title: Affects Administrators
condition: The issue affects administrative users.
direction: raises
affects: [impact]
strength: major
reason: Administrative access exposes more functions.
""",
    EXAMPLE: """---
finding: OAFS-0001
finding_revision: 1
fictional: true
groups:
  - name: Account search
    risk: critical
    rationale: Any user can read all accounts.
    modifiers: [{id: affects-admin-users}, {id: database-runs-commands}]
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: "/accounts"}
  - name: Export
    risk: medium
    rationale: Limited data.
    arrangement: workflow
    items:
      - type: http-endpoint
        values: {method: POST, path: "/exports"}
      - type: http-endpoint
        values: {method: GET, path: "/exports/{id}"}
        control_fails: true
---
## Technical Details

The `q` parameter was not parameterized.
""",
    BEHAVIOR: """id: error-detail
title: Error Detail
question: What do errors reveal?
type: data-handling-and-exposure
protocols: [rest]
targets: [interaction]
status: draft
revision: 1
values:
  - {id: generic, meaning: Nothing., evidence: No error had details.}
  - {id: query, meaning: A query., evidence: An error had a query.}
  - {id: stack-trace, meaning: A stack trace., evidence: An error had one.}
details:
  - {key: product, label: Product, description: Product named}
  - {key: version, label: Version, description: Version named}
concepts: [sql]
mappings: {cre: ["513-183"], asvs_5_0: ["16.5.1"], wasms: xss}
""",
}


@pytest.fixture
def root(tmp_path):
    for name, text in FILES.items():
        path = tmp_path / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8")
    shutil.copytree(ROOT / "item-types", tmp_path / "item-types")
    return tmp_path


def run(root, **options):
    catalog = Catalog(root, **options)
    catalog.check()
    return catalog


def edit(root, name, old, new):
    path = root / name
    text = path.read_text(encoding="utf-8")
    assert text.count(old) >= 1, old
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def test_valid_catalog(root):
    catalog = run(root)
    assert catalog.errors == []
    assert catalog.warnings == []


def test_repository_catalog():
    assert run(ROOT).errors == []


ERRORS = [
    # Structure
    (SQLI, "kind: vulnerability", "kind: bug", "'bug' is not one of"),
    (SQLI, "status: draft\n", "", "'status' is a required property"),
    (SQLI, "revision: 1", "revision: 1\nseverity: high", "'severity' was unexpected"),
    (SQLI, "revision: 1", "revision: 1\nrevision: 2", "duplicate key"),
    (SQLI, "aliases: [SQLi]", "aliases: &a [SQLi]\nrelated: *a", "aliases are not"),
    (SQLI, "---\nid", "id", "missing YAML front matter"),
    (SQLI, "OAFS-0001", "OAFS-1", "does not match"),
    (SQLI, "revision: 1", "revision: 1\nreplaced_by: OAFS-0002", "'deprecated' was"),
    (SQLI, "    strength: major\n", "", "'strength' is a required property"),
    # Prose
    (SQLI, "## Summary", "## Overview", "headings must be"),
    (SQLI, "## Summary", "### Summary", "must use ##"),
    (SQLI, "NoSQL injection.", "<b>NoSQL</b>", "raw HTML"),
    (SQLI, "NoSQL injection.", "![x](https://example.com/x.png)", "image is not"),
    (SQLI, "NoSQL injection.", "~~NoSQL~~", "s is not allowed"),
    (SQLI, "https://example.com", "/local", "must be http or https"),
    (SQLI, "Untrusted input changes", "**Untrusted** input changes", "plain text"),
    (SQLI, "Untrusted input changes", "x" * 500, "limit is 400"),
    (SQLI, "**Excludes:**", "Excludes:", "**Excludes:**"),
    (SQLI, "Use parameterized", "Use {{fix}} parameterized", "placeholders look"),
    (SQLI, "{{affected_endpoint}}", "{{Affected Endpoint}}", "placeholders look"),
    (EXAMPLE, "The `q`", "The {{parameter}}", "placeholders look"),
    (EXAMPLE, "The `q`", "The `{{parameter}}`", "{{parameter}} was not replaced"),
    (
        EXAMPLE,
        "The `q`",
        "```http\n{{affected_endpoint}}\n```",
        "{{affected_endpoint}} was not replaced",
    ),
    (SQLI, "NoSQL injection.", "AKIAABCDEFGHIJKLMNOP", "possible AWS access key"),
    # Links between files
    (CHILD, "title: Second-Order Injection", "title: sqli", "already used"),
    (CHILD, "id: OAFS-0002", "id: OAFS-0003", "file name must be"),
    (CHILD, "parent: OAFS-0001", "parent: OAFS-0009", "OAFS-0009 does not exist"),
    (CHILD, "parent: OAFS-0001", "parent: OAFS-0002", "links to itself"),
    (SQLI, "revision: 1", "revision: 1\nparent: OAFS-0002", "parent loop"),
    (SQLI, "revision: 1", "revision: 1\n" + LINK % 2, "is a child"),
    (SQLI, "revision: 1", "revision: 1\n" + LINK % 9, "OAFS-0009 does not exist"),
    (SQLI, "revision: 1", "revision: 1\nrelated: [{id: OAFS-0002}]", "'reason' is a"),
    (SQLI, "concepts: [sql]", "concepts: [cors]", "cors does not exist"),
    (SQLI, "code-location]", "teapot]", "teapot does not exist"),
    (SQLI, "- id: affects-admin-users", "- id: missing", "missing does not exist"),
    (SQLI, "- id: database-runs-commands", "- id: affects-admin-users", "twice"),
    (CHILD, "type: injection", "type: logging", "the parent's type"),
    (SQLI, "targets: [interaction]", "targets: [shape]", "needs target interaction"),
    (SQLI, "[http-endpoint, code", "[soap-operation, code", "none of the protocols"),
    (
        SQLI,
        "    url: https://cheatsheetseries.owasp.org/",
        "    url: https://cheatsheetseries.owasp.org/\n"
        "  - title: Other\n"
        "    url: https://cheatsheetseries.owasp.org/",
        "references: https://cheatsheetseries.owasp.org/ is listed twice",
    ),
    # Mappings
    (SQLI, "type: injection", "type: sqli", "'sqli' is not one of"),
    (SQLI, "[document, rest]", "[gopher]", "WASMS protocol: gopher does not"),
    (SQLI, "[interaction]", "[database]", "WASMS object: database does not"),
    (SQLI, "wasms: injection", "wasms: sqli", "WASMS code: sqli does not"),
    (SQLI, "732-873", "999-999", "CRE: 999-999 does not exist"),
    (SQLI, "id: 89", "id: 99999", "CWE: 99999 does not exist"),
    (SQLI, "1.2.4", "1.2.99", "ASVS 5.0: 1.2.99 does not exist"),
    (SQLI, "  wasms:", "  wstg_4_2: [WSTG-INPV-99]\n  wasms:", "WSTG 4.2: WSTG-INPV-99 does not"),
    (SQLI, "  wasms:", "  wstg_4_2: [INPV-05]\n  wasms:", "does not match"),
    (SQLI, "  wasms:", "  wstg_4_2: {}\n  wasms:", "'none' is a required property"),
    (SQLI, "[A05]", "[A11]", "'A11' is not one of"),
    (SQLI, "fit: exact", "fit: broader", "'note' is a required property"),
    # Behaviors
    (SQLI, "{error-detail:", "{error-details:", "error-details does not exist"),
    (SQLI, "[query, stack-trace]", "[sql]", "error-detail=sql does not exist"),
    (SQLI, "    confirm: The input changed the query.\n", "", "'confirm' is a required"),
    (SQLI, "{error-detail: [query, stack-trace]}", "{}", "non-empty"),
    (SQLI, "    confirm: The", "    result: maybe\n    confirm: The", "'maybe' is not one"),
    (SQLI, "    confirm: The", UNLESS % ("xss", "a"), "xss does not exist"),
    (SQLI, "    confirm: The", UNLESS % ("error-detail", "a"), "error-detail=a does"),
    (SQLI, "    confirm: The", UNLESS % ("error-detail", "generic"), "both all and unless"),
    (BEHAVIOR, "key: product,", "key: product, type: map,", "'map' is not one of"),
    (BEHAVIOR, "id: error-detail", "id: errors", "file name must match id"),
    (BEHAVIOR, "id: generic", "id: undetermined", "should not be valid"),
    (BEHAVIOR, "id: generic", "id: query", "values: query is listed twice"),
    (BEHAVIOR, "key: version", "key: product", "details: product is listed twice"),
    (BEHAVIOR, ", evidence: No error had details.", "", "'evidence' is a required"),
    (BEHAVIOR, "revision: 1", "revision: 1\nrisk: low", "'risk' was unexpected"),
    (BEHAVIOR, "[interaction]", "[database]", "WASMS object: database does not"),
    (BEHAVIOR, "[rest]", "[gopher]", "WASMS protocol: gopher does not"),
    (BEHAVIOR, "[sql]", "[cors]", "concepts: cors does not exist"),
    (BEHAVIOR, "513-183", "999-999", "CRE: 999-999 does not exist"),
    (BEHAVIOR, "16.5.1", "16.5.99", "ASVS 5.0: 16.5.99 does not exist"),
    (BEHAVIOR, "wasms: xss", "wasms: errors", "WASMS code: errors does not"),
    (BEHAVIOR, "status: draft", "status: draft\nreplaced_by: x", "'deprecated' was"),
    (
        BEHAVIOR,
        "status: draft",
        "status: deprecated\nreplaced_by: error-detail",
        "replaced_by: error-detail does not exist",
    ),
    # Examples
    (EXAMPLE, "fictional: true", "fictional: false", "True was expected"),
    (EXAMPLE, "finding_revision: 1", "finding_revision: 3", "must be 1"),
    (EXAMPLE, "arrangement: single", "arrangement: set", "too short"),
    (EXAMPLE, "        control_fails: true\n", "", "does not contain items"),
    (EXAMPLE, "type: http-endpoint", "type: component", "does not allow component"),
    (EXAMPLE, "method: GET, ", "", "needs 'method'"),
    (EXAMPLE, "method: GET, ", "method: GET, port: '1', ", "no column 'port'"),
    (EXAMPLE, "name: Export", "name: Account search", "groups: Account search is listed twice"),
    (
        EXAMPLE,
        "{id: database-runs-commands}",
        "{id: affects-admin-users, note: Again.}",
        "modifiers: affects-admin-users is listed twice",
    ),
]


@pytest.mark.parametrize("name,old,new,message", ERRORS)
def test_error(root, name, old, new, message):
    edit(root, name, old, new)
    errors = run(root).errors
    assert any(message in e and e.startswith(name) for e in errors), errors


def test_related_link_stored_twice(root):
    edit(root, CHILD, "parent: OAFS-0001", LINK % 1)
    edit(root, SQLI, "revision: 1", "revision: 1\n" + LINK % 2)
    assert any("already lists" in e for e in run(root).errors)


def test_related_link_listed_twice(root):
    links = "related:\n  - {id: OAFS-0001, reason: A.}\n  - {id: OAFS-0001, reason: B.}"
    edit(root, CHILD, "parent: OAFS-0001", links)
    assert any("related: OAFS-0001 is listed twice" in e for e in run(root).errors)


def test_related_link_to_grandparent(root):
    grandchild = (
        (root / CHILD)
        .read_text()
        .replace("OAFS-0002", "OAFS-0003")
        .replace("Second-Order Injection", "Third-Order Injection")
        .replace("parent: OAFS-0001", "parent: OAFS-0002\n" + LINK % 1)
    )
    (root / "findings/OAFS-0003-third-order.md").write_text(grandchild)
    assert any("same hierarchy" in e for e in run(root).errors)


def test_replaced_by_loop(root):
    edit(root, SQLI, "status: draft", "status: deprecated\nreplaced_by: OAFS-0002")
    edit(root, CHILD, "status: draft", "status: deprecated\nreplaced_by: OAFS-0001")
    assert any("replaced_by loop" in e for e in run(root).errors)


def test_behavior_replaced_by_loop(root):
    edit(root, SQLI, "suggested_by:\n  - all: {error-detail: [query, stack-trace]}\n", "")
    edit(root, SQLI, "    confirm: The input changed the query.\n", "")
    text = (root / BEHAVIOR).read_text()
    for name, other in (("error-detail", "error-info"), ("error-info", "error-detail")):
        copy = text.replace("id: error-detail", f"id: {name}", 1)
        copy = copy.replace("status: draft", f"status: deprecated\nreplaced_by: {other}")
        (root / f"behaviors/{name}.yaml").write_text(copy)
    errors = run(root).errors
    assert any("replaced_by loop" in e for e in errors), errors


def test_replaced_by_deprecated_warning(root):
    edit(root, SQLI, "status: draft", "status: deprecated\nreplaced_by: OAFS-0002")
    edit(root, CHILD, "status: draft", "status: deprecated")
    catalog = run(root)
    assert catalog.errors == []
    assert any("replaced_by OAFS-0002 is deprecated" in w for w in catalog.warnings)


def test_duplicate_item_type_column_key(root):
    path = root / "item-types/http-endpoint.yaml"
    text = path.read_text()
    path.write_text(text + "  - key: method\n    label: Again\n    description: Dup\n")
    assert any("columns: method is listed twice" in e for e in run(root).errors)


def test_example_json_braces_in_code_allowed(root):
    edit(root, EXAMPLE, "The `q`", '```json\n{"a": {"b": 1}}\n```\n\nThe `q`')
    assert run(root).errors == []


def test_example_template_payload_in_code_allowed(root):
    edit(root, EXAMPLE, "The `q`", "```http\nname={{config}}\n```\n\nThe `{{self}}`")
    assert run(root).errors == []


def test_duplicate_id(root):
    text = (root / SQLI).read_text().replace("SQL Injection", "Other").replace("SQLi", "X")
    (root / "findings/OAFS-0001-other.md").write_text(text)
    assert any("OAFS-0001 is already used" in e for e in run(root).errors)


def test_unmapped_behavior(root):
    path = root / BEHAVIOR
    path.write_text(path.read_text().rsplit("mappings:", 1)[0])
    assert run(root).errors == []


def test_unknown_wasms_object_in_item_type(root):
    name = "item-types/component.yaml"
    edit(root, name, "wasms_object: technology", "wasms_object: library")
    assert any("library does not exist" in e for e in run(root).errors)


def test_unexpected_file(root):
    (root / "findings/notes.txt").write_text("x")
    assert any("expected findings/<name>.md" in e for e in run(root).errors)


def test_placeholder_related_twice(root):
    link = "{id: OAFS-0001, reason: Text.}"
    text = (root / CHILD).read_text().replace("OAFS-0002", "OAFS-XXXX")
    text = text.replace("parent: OAFS-0001", f"related: [{link}, {link[:-2]} Two.}}]")
    (root / CHILD).unlink()
    (root / "findings/OAFS-XXXX-second-order-injection.md").write_text(text)
    errors = run(root, allow_placeholder_ids=True).errors
    assert any("related: OAFS-0001 is listed twice" in e for e in errors), errors


def test_placeholder_ids(root):
    (root / EXAMPLE).unlink()
    (root / SQLI).rename(root / "findings/OAFS-XXXX-sql-injection.md")
    edit(root, "findings/OAFS-XXXX-sql-injection.md", "OAFS-0001", "OAFS-XXXX")
    edit(root, CHILD, "parent: OAFS-0001\n", "")
    assert any("needs a permanent number" in e for e in run(root).errors)
    assert run(root, allow_placeholder_ids=True).errors == []


def test_placeholder_example_validated(root):
    (root / SQLI).rename(root / "findings/OAFS-XXXX-sql-injection.md")
    edit(root, "findings/OAFS-XXXX-sql-injection.md", "OAFS-0001", "OAFS-XXXX")
    (root / EXAMPLE).rename(root / "examples/OAFS-XXXX-sql-injection.md")
    edit(root, "examples/OAFS-XXXX-sql-injection.md", "OAFS-0001", "OAFS-XXXX")
    edit(root, CHILD, "parent: OAFS-0001\n", "")
    assert run(root, allow_placeholder_ids=True).errors == []

    edit(root, "examples/OAFS-XXXX-sql-injection.md", "method: GET, ", "")
    errors = run(root, allow_placeholder_ids=True).errors
    assert any("needs 'method'" in e for e in errors), errors


WARNINGS = [
    (SQLI, "id: 89", "id: 79", "does not link CWE-79"),
    (SQLI, "  wasms:", "  wstg_4_2: [WSTG-INPV-05]\n  wasms:", "OpenCRE links the same tests"),
    (
        SQLI,
        'cre: ["732-873"]',
        "cre: {none: Text.}\n  wstg_4_2: {none: Text.}",
        "OpenCRE links no tests",
    ),
    (SQLI, "id: 89", "id: 564", "only automatically links CWE-564"),
    (CHILD, "`{{file}}`", "a file", "no placeholders"),
    (SQLI, "status: draft", "status: deprecated", "parent OAFS-0001 is deprecated"),
    (BEHAVIOR, "status: draft", "status: deprecated", "error-detail=query is deprecated"),
    (BEHAVIOR, "id: query,", "id: query, deprecated: true,", "=query is deprecated"),
]


@pytest.mark.parametrize("name,old,new,message", WARNINGS)
def test_warning(root, name, old, new, message):
    edit(root, name, old, new)
    catalog = run(root)
    assert catalog.errors == []
    assert any(message in w for w in catalog.warnings), catalog.warnings


def test_tags(root):
    edit(root, SQLI, "revision: 1", "revision: 1\ntags: [jwt]")
    assert run(root).errors == []
    edit(root, SQLI, "tags: [jwt]", "tags: [headers]")
    assert any("'headers' is not one of" in e for e in run(root).errors)

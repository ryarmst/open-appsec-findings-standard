# Open AppSec Findings Standard: design plan

Status: **revision 3, with owner decisions included**. No schema, finding, or site has been built yet.

## Purpose

This project gives consultants and internal testers a shared set of application security findings for their reports. It has two parts:

- **The standard:** unique finding names, descriptions, and mappings.
- **The templates:** report-ready text and structures that a tester completes for an engagement.

The first release covers web pages, web APIs, and the server-side components behind them. The target is 100 or more findings, including findings that carry risk without being vulnerabilities.

The project does not explain how to test (the OWASP WSTG does that), track remediation, or store engagement data. Every completed example is fictional.

## Repository contents

| Folder | Contents |
| --- | --- |
| `findings/` | One Markdown file per finding |
| `concepts/` | Reusable explanations of technologies such as CORS or CSP |
| `modifiers/` | Reusable conditions that raise or lower risk |
| `item-types/` | Structures for describing affected functionality |
| `examples/` | Fictional completed findings |
| `schema/` | JSON Schemas for all of the above |
| `data/` | Pinned CRE, CWE, and ASVS identifiers |
| `tools/` | The validator and the script that refreshes the pinned data |

## Identifiers

- IDs are opaque and permanent: `OAFS-0001`. They carry no category or year because both can become wrong. An ID is never reused.
- File names add a readable slug: `findings/OAFS-0001-sql-injection.md`. Only the ID is authoritative, so a title change does not break links.
- Contributors submit files as `OAFS-XXXX`. The number is assigned at merge, which prevents collisions between open pull requests.
- Concepts, modifiers, and item types use slugs as IDs, such as `requires-admin-privileges`.

## Finding fields

Structured fields are YAML at the top of the file. Prose fields are Markdown sections with fixed headings.

| Field | Form | Required | In report | Purpose |
| --- | --- | --- | --- | --- |
| ID | YAML | Yes | Optional | Permanent identifier |
| Title | YAML | Yes | Yes | Unique standard name |
| Aliases | YAML | No | No | True synonyms only; unique across all titles and aliases |
| Kind | YAML | Yes | Optional | What sort of finding this is |
| Applies to | YAML | Yes | No | Where the finding occurs |
| Status, revision | YAML | Yes | No | Draft, published, or deprecated; whole-number revision |
| Parent, related | YAML | No | No | At most one parent; any number of related findings |
| Concepts | YAML | No | Optional | Shared explanations to include |
| Item types | YAML | Yes | Yes | Structures suited to this finding |
| Baseline risk | YAML | Yes | No | Starting rating and its assumptions |
| Modifiers | YAML | Yes | No | Conditions that change the rating |
| Mappings | YAML | Yes | Optional | CRE, CWE, and others |
| References | YAML | No | Yes | Further reading |
| Learning | YAML | No | Optional | Permanent IDs of curriculum modules with examples and exercises |
| Scope | Prose | Yes | No | What belongs here and what belongs elsewhere |
| Summary | Prose | Yes | Yes | One or two plain-text sentences |
| Background | Prose | Yes | Yes | The issue, why it matters, and its potential impact |
| Technical Details | Prose | Yes | Yes | Fill-in text for what the tester observed |
| Recommendation | Prose | Yes | Yes | Generic fix; the first sentence must stand alone |
| Reporting Guidance | Prose | No | No | Notes on rating, false positives, and wording |

Potential impact sits in Background and stays general. Impact on the tested application belongs in Technical Details and in the risk rationale.

### Scope

Scope tells a tester whether they have the right finding. For SQL Injection:

> **Includes:** untrusted input that changes the structure of a SQL query, including through an ORM or stored procedure.
>
> **Excludes:** NoSQL injection; database errors shown to users with no injection; excess database privileges (see Overprivileged Database Principal).

### Kind

Use the first description that fits.

| Kind | Meaning | Example |
| --- | --- | --- |
| Vulnerability | Can be exploited as it stands | SQL injection |
| Weakness | A flaw that could become a vulnerability if conditions change | End-of-life component with no known exploitable issue |
| Missing defense | No flaw, but an expected protective layer is absent | No CSP |
| Exposure | Works as configured, but grants more access, data, or attack surface than needed | Overprivileged database principal |
| Observation | Worth reporting, with little or no direct risk | Outdated security contact details |

Kind never sets the risk. An exposure can rate higher than a vulnerability.

### Applies to

The value describes **the affected item, not the whole application**. One application often has several.

| Value | Test |
| --- | --- |
| `web-page` | A browser is meant to render the response as a document |
| `web-api` | A program is meant to consume the response as data |
| `server` | The issue is in backend code, configuration, data stores, or components |

Mobile, desktop, and other areas can be added later. A finding may list several values.

When the fix changes with the context, write separate findings. CSP is the model case:

| Finding | Applies to | Recommendation | ASVS 5.0 |
| --- | --- | --- | --- |
| Web Page Missing Content Security Policy | `web-page` | A policy that restricts scripts and other content | 3.4.3 |
| API Response Missing Browser Rendering Protection | `web-api` | CSP `sandbox`, attachment disposition, or request context checks | 3.2.1 |

## When to split a finding

Split when at least two of these differ: **fix, test method, typical risk**.

| Case | Result |
| --- | --- |
| SQL injection in login and in search | One finding, two affected items |
| SQL injection on MySQL and on SQL Server | One finding |
| Reading and modifying unauthorized object properties | Split; fix and test differ |
| Reflected and stored XSS | Split; test and risk differ |
| Missing CSP on a page and on an API | Split; fix and risk differ |

A finding has at most one parent, which names the flaw. Delivery routes, themes, and consequences are related links. Stored XSS through an SVG upload has an XSS parent and a related link to file upload. Links are stored on one side only and the reverse links are generated.

A tester reports either the parent or its children for the same evidence, never both.

## Concepts

A concept explains a technology once: what it is, how it works, what can go wrong, and the security implications. A CORS concept can then serve every CORS finding. The finding's own Background covers only the specific issue.

Exports can place concept text before Background, link to it, or omit it.

## Risk

### Baseline

Each finding has one baseline rating (Critical, High, Medium, Low, or Informational) and the assumptions behind it. It is a starting point, not a verdict. Testers may use any risk methodology for the final rating.

### Modifier library

A shared modifier records its condition, direction, what it affects (likelihood or impact), its strength (minor or major), and the reason.

| Modifier | Direction | Affects | Strength |
| --- | --- | --- | --- |
| `affects-admin-users` | Raises | Impact | Major |
| `requires-admin-privileges` | Lowers | Likelihood | Major |
| `reachable-without-authentication` | Raises | Likelihood | Major |
| `requires-user-interaction` | Lowers | Likelihood | Minor |
| `crosses-tenant-boundary` | Raises | Impact | Major |
| `internal-network-only` | Lowers | Likelihood | Minor |

- A finding references shared modifiers by ID and may add a note where the usual effect does not hold. For example, `requires-admin-privileges` matters less when a tenant administrator can reach other tenants.
- A finding may define its own modifiers, each with an ID that completed examples can refer to. Move one to the library once three findings need it.
- Modifiers are judged, not added up. A condition already in the baseline assumptions must not be counted again.

## Affected functionality

### Item types

| Type | Columns |
| --- | --- |
| HTTP endpoint | Method, path, parameter, role |
| GraphQL operation | Operation, field, role |
| UI function | Page, action, role |
| Cookie or header | Name, where set, current value |
| Component | Name, version, location |
| Principal | Name, system, privileges held, privileges needed |
| Host or service | Host, port, protocol |
| Code location | Repository, file, line, commit |

### Arrangements

- **Single item:** one affected location.
- **Set:** many items with the same problem, such as every endpoint missing an access check. Show evidence for a representative few and list the rest in a table.
- **Workflow:** ordered steps, with the step where the control fails marked. Use this when no single request shows the problem.

### Items with different risk

Use **one finding with risk groups**. Each group holds items that share a rating, and has its own rationale and modifiers. The finding's overall risk is that of its highest group. Example for missing function-level authorization:

| Group | Risk | Items | Rationale |
| --- | --- | --- | --- |
| A | High | `POST /admin/users`, `DELETE /admin/users/{id}` | Any user can create or delete accounts |
| B | Medium | `GET /reports/{id}` | Exposes internal business data |
| C | Low | `GET /admin/theme` | Reveals display settings only |

This keeps one cause and one recommendation together, avoids repeating text, and stops low-risk items from inheriting a high rating.

Report separate findings instead when the fixes differ, or when different teams must track them separately. Exports can produce one ticket per group for trackers that allow only one rating. As groups are fixed, the overall risk falls to the highest group still open.

## Mappings

OpenCRE is the hub. A finding stores a small number of hand-chosen mappings, and the build derives the rest from a pinned copy of OpenCRE data.

| Standard | How it is mapped | Meaning |
| --- | --- | --- |
| OpenCRE | Direct, required | Requirement the finding violates |
| CWE | Direct, one primary entry | The weakness; marked exact, broader, or narrower, with a note unless exact |
| ASVS 5.0 | Direct for now; derived once available in OpenCRE | Requirement the finding violates |
| WSTG | Derived | How to test for it |
| OWASP Top 10 2025, API Top 10 2023 | Direct until available in OpenCRE | Category |
| Older editions and other standards | Derived | Shown for reference |

Direct ASVS 5.0 mappings are temporary. When OpenCRE publishes its own, compare the two, resolve any differences, and remove the direct entries that are no longer needed.

If a derived set is too broad, a finding can pin the exact item. If nothing fits a required mapping, the finding says so and gives a reason.

### Why CWE stays direct

OpenCRE links to CWE well enough to check a mapping but not to replace it. A check on 2026-12-27 looked up 56 CWE identifiers common in application security reports:

- 52 had at least one CRE. Eight of those had exactly one; the rest had between two and 20.
- CWE-693 and CWE-1395 (vulnerable third-party component) had none. CWE-16 and CWE-840 were not found.
- Automatic links add noise. CRE `042-550` (mass assignment) links to CWE-915, but also to CWE-1321 (prototype pollution).

One CWE per finding costs little and gives report readers and trackers an exact answer. The validator warns when a finding's CWE and CRE are not linked in OpenCRE. Each warning is either a mapping mistake or a gap to report to OpenCRE.

## Formatting

Markdown is the source and HTML is the output.

- **Allowed:** paragraphs, lists, links, code, simple tables, bold, and italic.
- **Not allowed:** raw HTML. Payloads always appear as text.
- **Plain text only:** title and summary.
- **Placeholders:** `{{affected_endpoint}}`. HTML output highlights them so they are not missed.
- **Exports:** JSON, clean HTML, and HTML with inline styles for editors that remove CSS classes.

## Example source file

Prose is shortened and mappings are not yet reviewed.

```markdown
---
id: OAFS-0004
title: SQL Injection
aliases: [SQLi]
kind: vulnerability
applies_to: [web-page, web-api, server]
status: draft
revision: 1
related: [OAFS-0005]
item_types: [http-endpoint, code-location]
baseline_risk:
  rating: high
  assumptions: An authenticated, non-administrative user can read data they should not see.
modifiers:
  - id: reachable-without-authentication
  - id: requires-admin-privileges
  - id: database-runs-commands
    condition: The database account can run operating system commands.
    direction: raises
    affects: [impact]
    strength: major
    reason: Injection can lead to control of the database host.
mappings:
  cre: ["732-873"]
  cwe: {id: 89, fit: exact}
  asvs_5_0: ["1.2.4"]
  owasp_top10_2025: [A05]
---

## Scope
## Summary
## Background

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` was included in a SQL query without parameterization.

## Recommendation

Use parameterized queries for all database access.

## Reporting Guidance
```

## Versions

Each finding has a whole-number revision that increases when its published meaning or text changes. The catalog has dated releases, so earlier text stays available. If a finding's scope changes enough that old reports would be misread, deprecate it and create a new ID.

## Validation

Every pull request is checked for:

- schema errors, missing headings, and disallowed formatting
- duplicate IDs, titles, and aliases
- links to findings, concepts, modifiers, or item types that do not exist
- parent loops
- unknown CRE, CWE, and ASVS 5.0 identifiers, and CRE/CWE pairs that OpenCRE does not link (warning)
- likely secrets
- broken reference links (reported separately; does not block a merge)

Client and organization names need human review. A public blocklist would reveal the names it is meant to protect.

## Contributions and license

- Content is CC0 and code is MIT-0. Neither requires attribution.
- All text must be new. Contributors confirm that it is their own and does not come from an employer or client.
- Link to standards by ID and do not copy their text. ASVS, for example, is share-alike.
- Text and mappings written by a language model stay in draft until a person reviews them.
- The project owner approves every published finding.

## Site

A static GitHub Pages site will offer search, filters, and a page for each finding, with buttons to copy each section. Drafts carry a visible badge. A custom editor is deferred. Common editors can apply the JSON Schemas to the YAML files, and the validator checks the Markdown files from the command line.

## Pilot

Eight draft findings, each with a fictional completed example:

| Finding | What it tests |
| --- | --- |
| Broken Object Property Level Authorization (parent) | Hierarchy and risk groups |
| Improper Authorization to Read Object Properties | Child finding |
| Improper Authorization to Modify Object Properties | Child finding and workflow |
| SQL Injection | Common vulnerability |
| Overprivileged Database Principal | Exposure and principal item type |
| Session Cookie Missing HttpOnly Attribute | Cookie item type and shared concept |
| Web Page Missing Content Security Policy | Missing defense and context split |
| API Response Missing Browser Rendering Protection | Context split |

## Sequence

1. Write the schemas and validator.
2. Write the pilot findings with the concepts and modifiers they need, then correct the schemas.
3. Agree the list of the first 100 findings, then write them in batches.
4. Build the exports and site.
5. Review, publish, and tag the first release.

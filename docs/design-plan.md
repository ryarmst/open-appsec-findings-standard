# Open AppSec Findings Standard: design plan

Status: **revision 7, with fewer types, clearer kinds, and a v1.0 subset**. The schemas and validator exist and the pilot findings are in draft. The exports and the site are built.

## Purpose

This project gives consultants and internal testers a shared set of application security findings for their reports. It has two parts:

- **The standard:** unique finding names, descriptions, and mappings.
- **The templates:** report-ready text and structures that a tester completes for an engagement.

The first release covers web pages, web APIs, and the server-side components behind them. Version 1.0 contains 111 findings, which are marked in the [findings list](findings-list.md). They include findings that carry risk without being vulnerabilities. The rest of the list follows in later releases.

The project does not explain how to test (the OWASP WSTG does that), track remediation, or store engagement data. Every completed example is fictional.

The [key principles](principles.md) behind these decisions are kept in one short document.

## Repository contents

| Folder | Contents |
| --- | --- |
| `findings/` | One Markdown file per finding |
| `concepts/` | Reusable explanations of technologies such as CORS or CSP |
| `modifiers/` | Reusable conditions that raise or lower risk |
| `item-types/` | Structures for describing affected functionality |
| `examples/` | Fictional completed findings |
| `behaviors/` | Neutral questions about how an application behaves, with fixed answers |
| `schema/` | JSON Schemas for all of the above |
| `data/` | Pinned CRE, CWE, ASVS, WSTG, and WASMS terms |
| `tools/` | The validator, the exporter, the site builder, the link checker, and the script that refreshes the pinned data |
| `site/` | Styles and scripts of the site |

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
| Type | YAML | Yes | Optional | What went wrong, such as authorization or injection |
| Tags | YAML | No | No | Technologies and themes, for searching across types |
| Targets | YAML | Yes | No | WASMS objects the finding can tag |
| Protocols | YAML | No | No | WASMS protocols the finding is limited to |
| Status, revision | YAML | Yes | No | Draft, published, or deprecated; whole-number revision |
| Parent | YAML | No | No | At most one parent finding |
| Related | YAML | No | No | Other findings worth checking together, each with a reason |
| Concepts | YAML | No | Optional | Shared explanations to include |
| Item types | YAML | Yes | Yes | Structures suited to this finding |
| Baseline risk | YAML | Yes | No | Starting rating and its assumptions |
| Modifiers | YAML | Yes | No | Conditions that change the rating |
| Suggested by | YAML | No | No | Behaviors that make the finding a candidate or prompt a review |
| Mappings | YAML | Yes | Optional | CRE, CWE, and others |
| References | YAML | No | Yes | Further reading |
| Learning | YAML | No | Optional | Permanent IDs of curriculum modules with examples and exercises |
| Scope | Prose | Yes | No | What belongs here and what belongs elsewhere |
| Summary | Prose | Yes | Yes | One or two plain-text sentences |
| Background | Prose | Yes | Yes | The issue, why it matters, and its potential impact |
| Technical Details | Prose | No | Yes | What the tester observed. A finding holds at most a blank table, where every report needs the same one. |
| Recommendation | Prose | Yes | Yes | Generic fix; the first sentence must stand alone |
| Reporting Guidance | Prose | No | No | Evidence to include, and notes on rating, false positives, and wording |

Potential impact sits in Background and stays general. Impact on the tested application belongs in Technical Details and in the risk rationale.

### Scope

Scope tells a tester whether they have the right finding. For SQL Injection:

> **Includes:** untrusted input that changes the structure of a SQL query, including through an ORM or stored procedure.
>
> **Excludes:** NoSQL injection; database errors shown to users with no injection; excess database privileges (see Overprivileged Database Account).

### Kind

Ask these questions in order and use the first that fits.

| Kind | Question | Examples |
| --- | --- | --- |
| Vulnerability | Can it be exploited as it stands? This includes a missing primary control. | SQL injection; no authentication on a sensitive function; no protection against request forgery |
| Exposure | Does it work as configured, but grant more access, data, or attack surface than needed? | Overprivileged database account; sensitive data in a URL |
| Missing defense | Is a layer that limits harm or supports another control absent? | No CSP; no session inactivity timeout; no HttpOnly attribute |
| Weakness | Is a function or control present, but flawed, incomplete, or outdated? | A CSP that allows inline scripts; a token with too little entropy; sign-out that does not revoke the session |
| Advisory | Is it worth reporting, with little or no direct risk? | Outdated security contact details |

To tell a missing defense from a weakness, ask whether the control exists at all. A page without a CSP has a missing defense. A CSP without `base-uri` is a weakness, because the policy exists and is incomplete. The word "Missing" in a title does not decide the kind.

Kind never sets the risk. An exposure can rate higher than a vulnerability.

### Type

Each finding has exactly one type, which says what went wrong. `configuration` is only for findings that fit no other type.

| Type | What it covers |
| --- | --- |
| `authorization` | What a user may do or reach |
| `isolation` | Separation and least privilege that limit harm when another control fails |
| `authentication` | Proving who a user or system is, including passwords, one-time codes, account recovery, and sign-in through another provider |
| `security-tokens` | What every token needs regardless of its purpose: entropy, limited lifetime and use, and verification |
| `session-management` | How a session starts, is carried, and ends |
| `injection` | Untrusted input that an interpreter runs or renders, and the layers that limit this |
| `input-validation` | Untrusted input that is accepted, or understood differently, when it should be refused. Files, paths, and destinations are included. |
| `cross-application-attacks` | What another origin can make a user's browser do or reveal |
| `data-handling-and-exposure` | How data and secrets are stored, cached, shared, and shown |
| `cryptography` | Encryption, hashing, and certificates |
| `configuration` | What a deployed system leaves enabled, reachable, or out of date, if no other type fits |
| `components` | Third-party software and code |
| `resource-limits` | Limits on how often and how much |
| `business-logic` | Rules of the business process |
| `logging` | Recording, protecting, and acting on security events |

OpenCRE cannot supply the type because it groups requirements by defense. SQL injection, cross-site scripting, request forgery, and debug mode all sit under "Input and output protection", and a finding with two CREs can fall under two branches.

### Tags

A subject such as caching or CORS can appear under several types. Optional tags connect those findings for search and filters, so that the type has to answer only one question. The schema holds the fixed list: `administration`, `caching`, `cookies`, `cors`, `csp`, `files`, `jwt`, `multi-tenant`, `oauth`, and `xml`.

A tag names a technology or theme, never a cause. Add one only if it would connect findings that a type or protocol does not. GraphQL and SOAP, for example, are protocols and need no tag.

### Targets and protocols

These fields use the vocabulary of WASMS (see [WASMS](#wasms)). They describe **the affected item, not the whole application**.

- **Targets** are the WASMS objects that the finding can tag, such as `interaction`, `shape`, or `authScheme`.
- **Protocols** limit the finding to `document`, `rest`, `graphql`, `soap`, or `websocket`. Leave them out when the finding does not depend on a protocol.

These are the targets findings use most. The [WASMS documentation](https://github.com/ryarmst/Web-Application-Surface-Area-Specification/tree/main/docs) describes them all.

| Target | Choose it when the finding is about |
| --- | --- |
| `application` | The application as a whole, or something with no closer match, such as a database account |
| `targetScope` | A host or a group of URLs |
| `interface` | A page or an API, including settings that apply to all of it |
| `interaction` | One request or operation |
| `observation` | One recorded request and response, when the result depends on who sent it |
| `shape` | The properties of a request or response body |
| `workflow` | Several steps in order |
| `authScheme` | How users sign in or how sessions are carried |
| `technology` | A product or component |

The validator checks that every item type a finding allows has a matching target and protocol.

When the fix changes with the context, write separate findings. CSP is the model case:

| Finding | Protocols | Recommendation | ASVS 5.0 |
| --- | --- | --- | --- |
| Web Page Missing Content Security Policy | `document` | A policy that restricts scripts and other content | 3.4.3 |
| API Response Missing Browser Rendering Protection | `rest`, `graphql`, `soap` | CSP `sandbox`, attachment disposition, or request context checks | 3.2.1 |

## When to split a finding

Each finding should have **one specific root cause**. If it is unclear whether two cases share one, split them when at least two of these differ: **fix, test method, typical risk**.

| Case | Result |
| --- | --- |
| SQL injection in login and in search | One finding, two affected items |
| SQL injection on MySQL and on SQL Server | One finding |
| Reading and modifying unauthorized object properties | Split; fix and test differ |
| Reflected and stored XSS | Split; test and risk differ |
| Saved input that browser code adds to the page unsafely | DOM-based XSS; the fix is in the browser code. A modifier covers the higher risk of saved input. |
| Script that only a CSP blocks | XSS; the flaw is the same, and a modifier covers the policy |
| Missing CSP on a page and on an API | Split; fix and risk differ |
| Missing HttpOnly and missing Secure on a session cookie | Split; each allows a different attack |
| `unsafe-inline` and a missing `base-uri` in one CSP | One finding; fix, test, and typical risk are the same |
| CSP nonce that is reused | Split; the fix is in the code that creates the nonce, and the test compares responses |
| CORS origins and CORS methods | Split; each limits something different, and the risk differs |
| Inactivity timeout and absolute session lifetime | Split; they are separate controls with separate fixes and tests |

Settings of one control that share fix, test, and typical risk are one finding. List each setting as an affected item, and use risk groups where the ratings differ.

A finding has at most one parent, which names the flaw. Delivery routes, themes, and consequences are related links. Stored XSS through an SVG upload is a stored XSS finding with a related link to file upload.

### Parents

A parent is itself a finding, not a category. It exists for real cases that none of its children describe, and it names at least one. It is never a way to report several children together.

| Proposed parent | Result |
| --- | --- |
| CORS Misconfiguration | Keep. Trusting a named origin that nobody needs fits no child. |
| Improper Authorization | No parent. Functions, records, properties, and circumstances each have a finding, and together they cover every case. |
| Broken Object Property Level Authorization | No parent. Reading and modifying cover every case. |
| Session Cookie Missing Security Attributes | No parent. Every attribute is known and has its own finding. |
| Missing Security Headers | No parent. It names where controls are set, and they serve unrelated purposes. |
| Injection | No parent. It covers unrelated root causes, so it is a type. |

Before adding a parent, check two more things:

- **It has at least two children.** With one child, the two are usually siblings, or the child is a variant that belongs in the finding itself.
- **It does not exclude what its children cover.** A missing check and a check that can be bypassed are siblings. The first says that there is no check, so it cannot contain the second.

Siblings without a parent use related links where a reader needs the other finding.

CORS is the model case. Each child has its own fix, its own test, and usually its own risk:

- CORS Misconfiguration
  - CORS Policy Reflects Any Origin
  - CORS Policy Allows Wildcard Origin
  - CORS Policy Trusts Any Subdomain
  - CORS Policy Trusts Null Origin
  - CORS Origin Allow-List Bypass
  - CORS Policy Trusts Unencrypted Origins
  - CORS Policy Allows Unnecessary Credentialed Access
  - CORS Policy Allows Unnecessary Methods
  - CORS Policy Allows Unnecessary Headers

When several children apply, report each one. Use the parent only for a case that no child describes. A child has the same type as its parent. For the same evidence, a tester reports one finding from a hierarchy, never a finding and its parent together.

### Relationships outside the hierarchy

Findings with different parents can still belong together. CORS Response Missing Vary Header is a caching problem, but it matters only where a CORS policy depends on the origin. Two mechanisms cover this:

| Mechanism | Question it answers | Used by |
| --- | --- | --- |
| Related link, with a reason | What else should a reader or tester look at? | People |
| Shared behaviors in `suggested_by` | What should be checked next, given what is known? | Tools and people |

If an application is known to use a CORS allow-list, and nobody has recorded how it uses `Vary`, the Vary finding is due to be checked. No separate trigger is needed. See [what to check next](behaviors.md#what-to-check-next).

A related link is stored on one side only, and the reverse link is generated. Its reason must make sense from both sides. Findings that share a parent need no link.

## Concepts

A concept explains a technology once: what it is, how it works, what can go wrong, and the security implications. A CORS concept can then serve every CORS finding. The finding's own Background covers only the specific issue.

Exports can place concept text before Background or omit it. The site links to it.

## Risk

### Baseline

Each finding has one baseline rating (Critical, High, Medium, Low, or Info) and the assumptions behind it. It is a starting point, not a verdict. Testers may use any risk methodology for the final rating.

### Modifier library

A shared modifier records its condition, direction, what it affects (likelihood or impact), its strength (minor or major), and the reason.

| Modifier | Direction | Affects | Strength |
| --- | --- | --- | --- |
| `affects-admin-users` (administrators are more exposed to attack) | Raises | Impact | Major |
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

| Type | Columns | WASMS object |
| --- | --- | --- |
| HTTP endpoint | Method, path, parameter, role | Interaction |
| GraphQL operation | Operation, field, role | Interaction |
| SOAP operation | Path, operation, element, role | Interaction |
| WebSocket message | Path, message, field, role | Interaction |
| UI function | Page, action, role | Interface |
| Cookie or header | Name, where set, current value | Interaction |
| Security token | Token, format, issued by, accepted by | Auth Scheme |
| Source and sink | Page, source, sink, script, changes on the way | Interface |
| Policy directive | Directive, current value, what it allows, where set | Interaction |
| Component | Name, version, location | Technology |
| System identity | Name, system, privileges held, privileges needed | None |
| Host or service | Host, port, protocol | Target Scope |
| Code location | Repository, file, line, commit | None |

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

A report shows the ratings in one table with colored risk cells, and each affected item carries its rating. The groups are never separate sections.

This keeps one cause and one recommendation together, avoids repeating text, and stops low-risk items from inheriting a high rating.

Report separate findings instead when the fixes differ, or when different teams must track them separately. Exports can produce one ticket per group for trackers that allow only one rating. As groups are fixed, the overall risk falls to the highest group still open.

## Mappings

OpenCRE is the hub. A finding stores a small number of hand-chosen mappings, and the build derives the rest from a pinned copy of OpenCRE data.

| Standard | How it is mapped | Meaning |
| --- | --- | --- |
| OpenCRE | Direct, required | Requirement the finding violates |
| CWE | Direct, one primary entry | The weakness; marked exact, broader, or narrower, with a note unless exact |
| ASVS 5.0 | Direct for now; derived once available in OpenCRE | Requirement the finding violates |
| WSTG 4.2 | Derived; direct where the derived tests are wrong or missing | How to test for it |
| OWASP Top 10 2025, API Top 10 2023 | Direct until available in OpenCRE | Category |
| Older editions and other standards | Derived | Shown for reference |
| WASMS | Direct, optional | Matching WASMS finding code |

Direct ASVS 5.0 mappings are temporary. When OpenCRE publishes its own, compare the two, resolve any differences, and remove the direct entries that are no longer needed.

If a derived set is too broad, a finding can pin the exact item. If nothing fits a required mapping, the finding says so and gives a reason.

### WSTG

A finding takes the tests that OpenCRE links to its CREs. A finding with its own `wstg_4_2` entry uses only that entry:

- a list of tests, when the derived ones are wrong, too broad, or missing
- `none` with a reason, when the derived ones are wrong and no test fits

The validator warns when a finding lists the same tests as OpenCRE, or has `none` where OpenCRE links no tests. That entry can then be removed.

The version is part of the field name because later versions of WSTG give some IDs to other tests. In version 4.2, `WSTG-CONF-07` is about HTTP Strict Transport Security. In the draft of the next version, it is about file permissions.

On 2026-12-31, OpenCRE gave suitable tests for 44 of 111 findings. Another 38 list their own, 14 state why none fits, and 15 have no test in either source.

### Why CWE stays direct

OpenCRE links to CWE well enough to check a mapping but not to replace it. A check on 2026-12-27 looked up 56 CWE identifiers common in application security reports:

- 52 had at least one CRE. Eight of those had exactly one; the rest had between two and 20.
- CWE-693 and CWE-1395 (vulnerable third-party component) had none. CWE-16 and CWE-840 were not found.
- Automatic links add noise. CRE `042-550` (mass assignment) links to CWE-915, but also to CWE-1321 (prototype pollution).

One CWE per finding costs little and gives report readers and trackers an exact answer. The validator warns when a finding's CWE and CRE are not linked in OpenCRE. Each warning is either a mapping mistake or a gap to report to OpenCRE.

## WASMS

The [Web Application Surface Mapping Specification](https://github.com/ryarmst/Web-Application-Surface-Area-Specification) (WASMS) records what an application exposes and how it behaves. Its objects will be tagged with findings from this catalog, so the two share a vocabulary: protocols, object types, finding codes, and the lowest rating, `info`.

- The validator checks these terms against a pinned copy in `data/wasms.json`.
- "Principal" is reserved for its WASMS meaning, a test user. Accounts used by software are system identities.
- A finding with nothing more specific to tag uses `application`.
- A WASMS Finding holds one severity, so each risk group becomes its own WASMS Finding. All of them refer to the same OAFS ID and revision.

WASMS cannot yet store an OAFS ID and revision. That change is tracked in [the-orchestrator#16](https://github.com/ryarmst/the-orchestrator/issues/16).

## Behaviors

A behavior records what an application does, whether or not that is a problem. A finding can list the behaviors that suggest it in the optional `suggested_by` field. A match only creates a candidate or, for normal settings, a review prompt. See the [behavior catalog](behaviors.md).

## Formatting

Markdown is the source and HTML is the output.

- **Allowed:** paragraphs, lists, links, code, simple tables, bold, and italic.
- **Not allowed:** raw HTML. Payloads always appear as text.
- **Plain text only:** title and summary.
- **Placeholders:** none in the source files. Exports add two, `{{risk}}` and `{{technical_details}}`, and highlight them. Cells that the tester fills in are blank.
- **Exports:** JSON, clean HTML, and HTML with inline styles for editors that remove CSS classes. See [exports](exports.md).

## Example source file

Prose is shortened and mappings are not yet reviewed.

```markdown
---
id: OAFS-0004
title: SQL Injection
aliases: [SQLi]
kind: vulnerability
type: injection
targets: [interaction]
status: draft
revision: 1
related:
  - id: OAFS-0005
    reason: Database privileges decide how much harm injection can cause.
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

## Recommendation

Every query that contains variable data must be parameterized, in the way that the platform or framework recommends.

## Reporting Guidance

**Evidence:** the request that changed the query, and the response that proves it.
```

## Versions

Each finding has a whole-number revision that increases when its published meaning or text changes. The catalog has dated releases, so earlier text stays available. If a finding's scope changes enough that old reports would be misread, deprecate it and create a new ID.

## Validation

Every pull request is checked for:

- schema errors, missing headings, and disallowed formatting
- duplicate IDs, titles, and aliases
- links to findings, concepts, modifiers, item types, behaviors, or behavior values that do not exist
- related links without a reason, or stored on both sides
- parent loops, and children whose type differs from their parent's
- unknown WASMS protocols, object types, and finding codes
- item types that do not match the finding's targets or protocols
- unknown CRE, CWE, ASVS 5.0, and WSTG 4.2 identifiers
- CRE/CWE pairs that OpenCRE does not link, and WSTG entries that are not needed (warnings)
- likely secrets

Client and organization names need human review. A public blocklist would reveal the names it is meant to protect.

### Reference links

The Links workflow checks the URLs in `references` every week and when a pull request changes them. It is separate from the validator, because another site can break a link at any time. URLs in the text are never requested, because many are fictional or part of an attack. References and redirects to a host with a private IP address are not requested either, because people also run the checker inside company networks.

| Result | Meaning | Action |
| --- | --- | --- |
| Broken | The page or host does not exist | Fix it. Only this result makes the check fail. |
| Moved | The site permanently redirects to a new URL | Use the new URL |
| Unclear | The site refused the request, failed, or did not answer | Open it in a browser |

GitHub turns off weekly runs after 60 days without activity in the repository. They can be turned on again on the Actions page.

## Contributions and license

- Content is [CC0](../LICENSE) and code is [MIT-0](../LICENSE-CODE). Neither requires attribution. The [README](../README.md#license) states which folders each one covers.
- All text must be new. Contributors confirm that it is their own and does not come from an employer or client.
- Link to standards by ID and do not copy their text. ASVS, for example, is share-alike.
- Text and mappings written by a language model stay in draft until a person reviews them.
- The project owner approves every published finding.

## Site

A static [GitHub Pages site](https://ryarmst.github.io/open-appsec-findings-standard/) shows the catalog. `python tools/build_site.py` builds it in `_site/`, and every change to `main` publishes it.

- **List:** search and filters. A search looks at names, aliases, identifiers, and summaries. If nothing matches, it looks at the full text. An identifier matches in full, so `CWE-79` does not find `CWE-798`. The URL of a search can be shared.
- **Findings:** the report text, with a button to copy each section or all of them as formatted text, HTML, or Markdown. What only the tester needs is shown apart from it.
- **Other pages:** a completed example for each finding, and the concepts.
- **Drafts** carry a visible badge. While every finding is a draft, one notice replaces the badges in the list.
- **Content comes first.** Headers stay small, and labels replace explanations. Long notes open on request.
- **URLs use IDs**, such as `findings/OAFS-0112.html`, so a new title does not break a link.
- **Nothing loads from other hosts.** A Content Security Policy enforces this, and the site collects no data. The browser stores only the chosen copy format.
- `oafs.json` is published with the site, at a fixed URL that tools can use.

A custom editor is deferred. Common editors can apply the JSON Schemas to the YAML files, and the validator checks the Markdown files from the command line.

## Pilot

Twelve draft findings, each with a fictional completed example. Five were added so that the first planned scan checks have findings to refer to ([the-orchestrator#21](https://github.com/ryarmst/the-orchestrator/issues/21)).

| Finding | What it tests |
| --- | --- |
| Contextual Access Rule Not Enforced | A rule that must be confirmed with the client |
| Broken Function Level Authorization | Large differences in risk between items |
| Broken Object Level Authorization | Comparison between two users |
| Improper Authorization to Read Object Properties | Related findings |
| Improper Authorization to Modify Object Properties | Workflow |
| SQL Injection | Common vulnerability |
| Overprivileged Database Account | Exposure and system identity item type |
| Session Cookie Missing HttpOnly Attribute | Cookie item type and shared concept |
| Web Page Missing Content Security Policy | Missing defense and context split |
| API Response Missing Browser Rendering Protection | Context split |
| Workflow Step Order Not Enforced | Workflow arrangement |
| Business Operation Not Protected Against Concurrent Requests | Issue that depends on timing |

Eleven CORS findings (OAFS-0014 to OAFS-0024) followed. They are the first group written together with the behaviors that suggest them.

The first batch from the agreed findings list (OAFS-0025 to OAFS-0035) covers request forgery, redirects, XML parsing, account enumeration, sign-out, caching, error messages, and GraphQL introspection. Every behavior now has at least one finding that uses it.

The second batch (OAFS-0036 to OAFS-0056) completes security tokens and session management. It adds the Security Tokens concept and the `security-token` item type.

The third batch (OAFS-0057 to OAFS-0067) completes the injection findings of version 1.0. It adds the Cross-Site Scripting concept, item types for a source and sink and for a policy directive, and behaviors for each part of a Content Security Policy.

The fourth batch (OAFS-0068 to OAFS-0077) completes the authentication findings of version 1.0. It adds the Multi-Factor Authentication concept and behaviors for sign-in, passwords, second factors, password reset, and OAuth redirect URIs.

The fifth batch (OAFS-0078 to OAFS-0089) completes the data handling and exposure findings of version 1.0. It adds the Browser Storage concept, item types for a storage entry, a secret, and a public file, and behaviors for what a scan can see from outside.

The sixth batch (OAFS-0090 to OAFS-0100) completes the cryptography and input validation findings of version 1.0. It adds the Transport Layer Security concept, an item type for a TLS setting, and behaviors for encrypted connections, password storage, server requests, and files.

The seventh batch (OAFS-0101 to OAFS-0111) completes the drafts for version 1.0. It adds item types for cloud storage and security events, and behaviors for framing, storage permissions, outgoing connections, administration, debugging, components, limits, and logging. HTTP Method Override Enabled (OAFS-0112) was added afterwards. The next step for version 1.0 is a person's review of each draft.

## Sequence

1. Write the schemas and validator.
2. Write the pilot findings with the concepts and modifiers they need, then correct the schemas.
3. Agree the [findings list](findings-list.md) line by line in its pull request, then write the findings in batches.
4. Build the exports and site.
5. Review and publish the findings marked v1.0, and tag the first release, with the exports attached, once all of them are published. Exports and the site do not wait for this. They can use drafts, which carry a badge.
6. Write, review, and publish the remaining findings in later releases.

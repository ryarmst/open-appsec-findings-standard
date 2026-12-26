# Open AppSec Findings Standard — design plan

Status: **proposed for owner review**. This document is the first deliverable. Schemas, definitions, the editor, and the public site follow after the design is reviewed.

## Purpose and boundaries

The catalog defines reusable application security findings for test reports. A **definition** describes an issue in general terms. An **instance** records what happened in a particular application and may contain sensitive evidence. The public catalog and site contain definitions only. Instance examples must be synthetic.

Prefer one root cause per definition. Use parent and child relationships when a broader report title and more precise failures are both useful. A root may have no parent and a leaf may have no child. Parent entries may be reportable.

The first taxonomy example is Broken Object Property Level Authorization (BOPLA). Its working children are **Improper Authorization to Read Object Properties** and **Improper Authorization to Modify Object Properties**. An assessor may report the two children separately or one parent finding that describes both behaviors. The same evidence should not be counted three times. These titles are working choices; final wording is an editorial decision.

## Decisions already made

| Decision | Initial rule |
| --- | --- |
| Catalog IDs | Opaque sequential IDs such as OAFS-0001; never encode category in the ID or reuse an ID. |
| Authoring format | One JSON file per finding, named by stable ID. JSON Schema validates each file. |
| Draft visibility | The reference site lists drafts with a prominent Draft badge. |
| Web editing | Save validates and writes a local draft JSON file. Commit and publication are separate steps. |
| Hierarchy | BOPLA has a reportable parent and separate read and write child definitions. |

The existing local schema draft is exploratory. This plan does not approve its exact fields or mappings.

## Definition contract

Proposed canonical file: findings/OAFS-0001.json. File name and ID must match. The definition contains:

1. Schema version, immutable ID, definition version, and status (draft, published, deprecated, or withdrawn).
2. Title, true synonym aliases, and a concise root-cause statement.
3. Background: what the issue is, why it matters, and potential impact. General claims belong here; application-specific claims belong in instances.
4. Recommendations: durable controls expressed independently of one product or engagement.
5. Reciprocal parents and children, referencing stable catalog IDs.
6. Mappings: standard, edition/version, identifier, relationship to this definition, rationale, and canonical URL. Supported systems initially include CWE, OpenCRE, OWASP ASVS, OWASP WSTG, OWASP Top 10, and OWASP API Security Top 10. Mappings are reviewed assertions, not keyword matches.
7. References: title, live URL, check date, archive status, and exact Wayback URL when available. Curriculum links use stable module or lesson identifiers when approved.
8. Risk escalators and deescalators: each has a stable local key, an observable condition, why it changes risk, and whether it affects likelihood, impact, or both. Definitions do not impose a universal severity.
9. Optional lifecycle links such as replacements for deprecated or withdrawn entries.

Mapping relationship labels must make direction explicit. Proposed values are exact, external_broader, external_narrower, and related: “broader” means the external standard covers more than this finding. A WSTG test or ASVS requirement may be related without being equivalent to a root cause. For example, [OWASP API3:2023](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/) covers read and write property authorization, while [CWE-915](https://cwe.mitre.org/data/definitions/915.html) describes dynamically controlled attribute modification. The precise relationship of each sample mapping will be reviewed before publication.

An alias must have substantially the same meaning as the title. A mechanism such as “mass assignment” is not automatically an alias for every property modification authorization failure.

## Instance contract

Proposed instance files are report data, not public catalog data. The instance schema requires:

- Instance ID and status, plus the exact definition ID **and definition version** used.
- Affected functionality, observed and expected behavior, technical details, reproduction steps, and evidence references.
- A contextual recommendation and a risk assessment with rating, methodology, rationale, and the IDs of applicable escalators or deescalators.
- Optional verification or remediation state and dates.

The definition schema remains independent of a particular risk methodology. Instances can use an engagement’s methodology but must explain how observed context supports the rating. Sensitive payloads, credentials, internal URLs, and screenshots stay outside the public catalog.

## Validation and release gates

Use JSON Schema Draft 2020-12 for definition and instance shape, plus catalog-wide checks that JSON Schema alone cannot express:

- Reject duplicate JSON keys, duplicate or mismatched IDs, malformed versions, invalid status transitions, and unknown relationship targets.
- Require reciprocal parent/child links; reject self-links and cycles.
- Reject duplicate titles or aliases after case folding, except explicitly documented overlap.
- Ensure modifier keys are unique within a definition and instance references point to existing keys.
- Require mapping edition/version, rationale, and a valid identifier shape for each supported standard. Verify selected identifiers against pinned source data or primary pages before calling a mapping reviewed.
- Require an archive URL when archive status is available; keep failures visible rather than inventing snapshots.
- Validate every instance fixture against its pinned definition ID and version.
- Build the public site only after validation and a scan for organization names, secrets, and engagement-specific data.

Schema changes and definition changes are versioned separately. Published IDs remain resolvable after deprecation or withdrawal. A changed root-cause boundary requires a new definition version and may require a new ID if it becomes a different concept.

## Editing workflow

The repository is the source of truth. Both people and language models edit the same JSON files and run the same validator.

The local web editor will show one finding at a time, with field-specific controls for background, recommendations, mappings, references, relationships, and risk modifiers. It will show validation errors next to the relevant field, offer a diff preview, and save atomically to the working tree. It will not commit, push, or publish when Save is clicked. Local history and Git review provide a recovery path.

A command-line validator and site builder will support model-authored changes and CI. Model-proposed mappings and reference claims remain unapproved until a person reviews them. The editor should distinguish a saved draft from a published definition.

## First sample set

Build four **draft** definitions after this plan is reviewed:

1. Reportable BOPLA parent.
2. Improper Authorization to Read Object Properties.
3. Improper Authorization to Modify Object Properties.
4. SQL Injection, to test that the schema and site work beyond one hierarchy.

The BOPLA samples exercise reciprocal relationships and a choice between parent and child reporting. SQL Injection exercises a separate root cause and mappings such as CWE-89 and [OWASP Top 10 A05:2025 Injection](https://top10.owasp.org/2025/A05_2025-Injection/). These are proposed mapping candidates, not approved equivalences. Sample report instances will be fictional and kept out of the public site.

## Public reference site

Build a static site from validated definitions for GitHub Pages. It will provide a short project description, searchable list, and a page per definition. Search covers ID, title, aliases, and mapped identifiers. Filters cover status and standard. Each page shows definition version, status, background, recommendations, relationships, mappings, references, risk modifiers, and curriculum links. Drafts show a clear Draft badge.

The generated catalog JSON is downloadable. The build escapes all definition text and verifies link schemes so a definition cannot inject site markup or script. No instance files or private source documents are copied into the site.

The proposed publication flow is: edit JSON → validate catalog → build static site → review diff → commit → deploy GitHub Pages from the repository. GitHub Pages settings require repository administration. The current repository and Pages URL were not publicly visible during planning; deployment will be verified after the site is built. [GitHub documents branch publishing and custom workflow options](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Sequence

1. **Plan:** push this document and a minimal repository description to GitHub. Review open design choices before code implementation.
2. **Contracts:** finalize both schemas, identifier registry, editorial policy, and cross-document validator.
3. **Samples:** write and validate the four draft definitions and synthetic instance fixtures.
4. **Editor:** implement local JSON editing with validation, atomic save, and diff preview.
5. **Site:** generate and test the searchable static reference; configure and verify GitHub Pages.
6. **Release:** approve initial definitions, mappings, license, and public presentation; then mark selected definitions Published.

## Open choices for owner review

1. Confirm the proposed mapping relationship direction and whether a separate overlaps relationship is needed.
2. Decide whether a definition’s version uses semantic versioning and which changes require a major increment.
3. Decide whether the instance schema should prescribe a default risk rating vocabulary or remain methodology-neutral.
4. Decide whether the four sample boundaries and working titles are suitable, and whether the parent BOPLA instance needs explicit read/write observation fields.
5. Choose the repository and site license before the first public release.

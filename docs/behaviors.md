# Behavior catalog

Status: **draft**. The schema, the validator checks, and 16 starter behaviors exist. Their text and mappings have not been reviewed.

## Purpose

A finding says why something is a problem. A **behavior** says what the application does, whether that is good, bad, or neutral. Most behaviors never appear in a report.

For example, an application might return `Access-Control-Allow-Origin: https://www.site.com` when a request has `Origin: https://www.site.com`, and refuse every other origin. This is a correct allow-list and not a finding, but it is worth recording:

- It shows that CORS was checked. Without a record, "checked and fine" looks the same as "never checked".
- It can be compared with other applications, and with the same application a year later.
- It can be combined with other behaviors to suggest a finding.

WASMS can already store behaviors, but it records the result as free text. This catalog supplies fixed terms.

## Model

Each behavior is **one question with a fixed set of values**.

- **One answer:** for one target, exactly one value applies. If two values can be true together, split the question. CORS therefore needs four behaviors.
- **Neutral:** a behavior never says whether a value is good or bad. That judgment belongs to findings.
- **Details:** specifics, such as the allowed origins, go in separate fields so that the value stays comparable.
- **Undetermined:** every behavior also accepts `undetermined`, for a check that ran without a clear result. If nothing was checked, record nothing.

## What belongs in the catalog

Add a behavior only if it meets all of these conditions:

1. Testers would ask the question about many applications.
2. The answer can be seen from outside the application.
3. A small set of values covers the possible answers.
4. At least one value could suggest a finding or change how something else is tested.

Leave out facts that WASMS already records elsewhere:

| Fact | Where WASMS records it |
| --- | --- |
| Who can use or read something | Observations, compared across States |
| Rate limits, firewalls, and bot detection | Control |
| Products and versions | Technology |
| How a session is carried and which tokens go with it | Auth Scheme |
| Anything specific to one application | A WASMS Finding with free text, as today |

## Fields

Behaviors are short, so each is one YAML file in `behaviors/`.

| Field | Required | Purpose |
| --- | --- | --- |
| `id` | Yes | Permanent readable name, such as `cors-origin-handling` |
| `title`, `question` | Yes | What is being asked |
| `type` | Yes | Same list as findings |
| `status`, `revision` | Yes | Same rules as findings |
| `targets`, `protocols` | Targets only | Same WASMS terms as findings |
| `values` | Yes | Each has an `id`, a `meaning`, and the `evidence` needed to choose it |
| `details` | No | Extra fields to record, defined like item type columns |
| `concepts`, `references` | No | Shared background and links |
| `replaced_by` | No | Behavior to use instead of a deprecated one |
| `mappings` | No | WASMS code, plus the CRE and ASVS requirements that the answer helps to verify |

Behaviors have no risk rating and no CWE, because they are not weaknesses.

`evidence` states what must have been seen before a value can be claimed. It keeps values consistent between testers and tools. It is not a test procedure.

IDs and value IDs are permanent and never change meaning. A value that proves too broad is marked `deprecated: true` and replaced by new ones.

## Worked example: CORS

`behaviors/cors-origin-handling.yaml`:

```yaml
id: cors-origin-handling
title: CORS Origin Handling
question: Which origins does the response allow to read it?
type: browser-protections
targets: [interface, interaction, observation]
protocols: [document, rest, graphql, soap]
status: draft
revision: 1
values:
  - id: no-cors-headers
    meaning: No other origin is allowed.
    evidence: >-
      No tested origin received an Access-Control-Allow-Origin header. An allow-list
      that contains only untested origins would look the same.
  - id: wildcard
    meaning: Every origin is allowed, but only for requests without credentials.
    evidence: The Access-Control-Allow-Origin header was an asterisk.
  - id: fixed-origin
    meaning: One origin is always named, whatever the request contains.
    evidence: Requests with different origins received the same named origin.
  - id: allow-list
    meaning: Only origins on a list are allowed.
    evidence: >-
      A listed origin was returned. Unrelated origins, made-up subdomains, and origins
      that resemble the listed one were not.
  - id: any-subdomain
    meaning: Every subdomain of a trusted domain is allowed.
    evidence: >-
      A made-up subdomain of the trusted domain was returned. Origins outside that domain,
      including ones that resemble it, were not.
  - id: flawed-allow-list
    meaning: Untrusted domains are allowed if they resemble a trusted one.
    evidence: >-
      An unrelated origin was refused, but one that resembles the trusted domain without
      belonging to it was returned.
  - id: reflects-any-origin
    meaning: Whatever origin the request contains is allowed.
    evidence: An unrelated origin was returned.
details:
  - key: origins
    label: Origins
    description: Origins that were allowed
concepts: [cors]
mappings:
  cre: ["316-272"]
  asvs_5_0: ["3.4.2"]
  wasms: cors
references:
  - title: Cross-Origin Resource Sharing (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS
```

Three related questions are separate behaviors because their answers vary independently:

| Behavior | Question | Values |
| --- | --- | --- |
| `cors-credentials` | Does the response allow credentials? | `allowed`, `not-allowed` |
| `cors-null-origin` | Is the origin `null` allowed? | `allowed`, `not-allowed` |
| `cors-unencrypted-origin` | Is an origin that uses plain HTTP allowed? | `allowed`, `not-allowed` |

The application in the first section would be recorded as:

| Behavior | Value | Details |
| --- | --- | --- |
| `cors-origin-handling` | `allow-list` | `https://www.site.com` |
| `cors-credentials` | `allowed` | |
| `cors-null-origin` | `not-allowed` | |
| `cors-unencrypted-origin` | `not-allowed` | |

## Links to findings

A finding lists the behaviors that suggest it. The link is stored on the finding because the judgment is made there, and because one finding often needs several behaviors together. So far, 10 findings use it.

For example, CORS Policy Reflects Any Origin (OAFS-0015) has two entries:

```yaml
suggested_by:
  - all:
      cors-origin-handling: [reflects-any-origin]
      cors-credentials: [allowed]
    confirm: The response contains data that is specific to the signed-in user.
  - all:
      cors-origin-handling: [reflects-any-origin]
      cors-credentials: [not-allowed]
    confirm: >-
      The response contains data that is not public, although it can be requested
      without signing in.
```

- Every behavior under `all` must match. Any one entry in the list is enough.
- `confirm` states what a person or a further check must still establish.
- A match creates a **candidate**, never a reported finding.
- If only some behaviors are known, the missing ones show what to check next.

Conditions decide only whether a finding is worth considering. Anything that changes how serious it is belongs in a modifier. The `SameSite` value of the session cookie is an example. It can stop an unrelated website from using a reflected origin, but not a subdomain of the same site, so it lowers the risk of OAFS-0015 and does not remove the finding.

Conditions cover the common cases. A tester can still report a finding when none of them match.

## Recording behaviors in WASMS

### Where to attach a behavior

- Use the broadest object that the evidence supports, such as an Interface.
- Record exceptions on the specific Interaction. The most specific record wins.
- If the answer depends on who is signed in, use the Observation.
- Keep one current record for each behavior and target. Mark an old one `outdated` when the answer changes.

### Format

A WASMS Finding can hold a behavior today, without a schema change. `state` is the readable summary, and an extension carries the structured data:

```json
{
  "$schema": "https://wasms.dev/schemas/0.6/core/finding.json",
  "id": "fnd_01M8QEDC1P000000000000001P",
  "applicationRef": "app_01M8QEDC1N000000000000001N",
  "name": "CORS allows www.site.com only",
  "kind": "behavior",
  "code": "cors",
  "targetRefs": ["ifc_01M8QEDC0R000000000000000R"],
  "state": "Only https://www.site.com is allowed.",
  "status": "confirmed",
  "provenance": { "origin": "observed", "verified": true, "confidence": 0.95 },
  "extensions": {
    "x-oafs-behavior": {
      "id": "cors-origin-handling",
      "revision": 1,
      "value": "allow-list",
      "details": { "origins": ["https://www.site.com"] }
    }
  }
}
```

### Later WASMS change

Once the format has proved itself, WASMS could make this a standard field so that its tools can filter and compare behaviors. That fits with the OAFS reference proposed in [the-orchestrator#16](https://github.com/ryarmst/the-orchestrator/issues/16).

## Use by scan checks

A scan check names the behaviors it can determine and records a value for each. It does not need to name a finding, because `suggested_by` supplies the link. This suits passive checks, which mostly describe what they see. See [the-orchestrator#20](https://github.com/ryarmst/the-orchestrator/issues/20).

## Starter list

| Behavior | Values | Finding it can suggest |
| --- | --- | --- |
| [`cors-origin-handling`](../behaviors/cors-origin-handling.yaml) | `no-cors-headers`, `wildcard`, `fixed-origin`, `allow-list`, `any-subdomain`, `flawed-allow-list`, `reflects-any-origin` | OAFS-0014 to OAFS-0020 |
| [`cors-credentials`](../behaviors/cors-credentials.yaml) | `allowed`, `not-allowed` | OAFS-0014, OAFS-0015, OAFS-0017, OAFS-0018, OAFS-0019, OAFS-0020 |
| [`cors-null-origin`](../behaviors/cors-null-origin.yaml) | `allowed`, `not-allowed` | OAFS-0018 |
| [`cors-unencrypted-origin`](../behaviors/cors-unencrypted-origin.yaml) | `allowed`, `not-allowed` | OAFS-0020 |
| [`csrf-token-check`](../behaviors/csrf-token-check.yaml) | `no-token`, `not-checked`, `checked-if-present`, `any-value-accepted`, `accepts-any-valid-token`, `bound-to-session` | None yet |
| [`session-cookie-samesite`](../behaviors/session-cookie-samesite.yaml) | `absent`, `none`, `lax`, `strict` | Changes the risk of CORS findings |
| [`session-cookie-httponly`](../behaviors/session-cookie-httponly.yaml) | `present`, `absent` | OAFS-0006 |
| [`content-security-policy`](../behaviors/content-security-policy.yaml) | `absent`, `report-only`, `enforced` | OAFS-0007 |
| [`sensitive-response-caching`](../behaviors/sensitive-response-caching.yaml) | `no-directive`, `shared-cache-allowed`, `browser-cache-allowed`, `not-stored` | None yet |
| [`logout-session-handling`](../behaviors/logout-session-handling.yaml) | `ended-on-server`, `cleared-in-browser-only`, `unchanged` | None yet |
| [`login-failure-response`](../behaviors/login-failure-response.yaml) | `same-for-all`, `reveals-valid-accounts` | None yet |
| [`other-users-object-response`](../behaviors/other-users-object-response.yaml) | `same-as-missing`, `refused-but-reveals-existence`, `record-returned` | OAFS-0011 |
| [`graphql-introspection`](../behaviors/graphql-introspection.yaml) | `disabled`, `signed-in-only`, `public` | None yet |
| [`xml-doctype-handling`](../behaviors/xml-doctype-handling.yaml) | `rejected`, `ignored`, `internal-entities-only`, `external-entities-resolved` | None yet |
| [`redirect-target-handling`](../behaviors/redirect-target-handling.yaml) | `fixed`, `same-origin-only`, `allow-list`, `flawed-check`, `any-target` | None yet |
| [`error-detail`](../behaviors/error-detail.yaml) | `generic`, `names-technology`, `internal-details` | None yet |

Together these cover 12 of the 20 WASMS finding codes. TLS needs several questions of its own and can follow later.

OpenCRE has no entry for account enumeration or GraphQL introspection, so `login-failure-response` and `graphql-introspection` map only to ASVS.

## Decisions

- Behaviors live in this repository so that the validator can check their links to findings.
- Each value states the evidence it needs. Without that, testers would use the same value to mean different things.
- The finding kind `observation` is now `advisory`, because WASMS uses Observation for a recorded request and response.

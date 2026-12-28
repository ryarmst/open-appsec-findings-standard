# Behavior catalog: design

Status: **draft for review**. Nothing described here has been built.

## Purpose

A finding says why something is a problem. A **behavior** says what the application does, whether that is good, bad, or neutral. Most behaviors never appear in a report.

For example, an application might return `Access-Control-Allow-Origin: https://www.site.com` when a request has `Origin: https://www.site.com`, and refuse every other origin. This is a correct allow-list and not a finding, but it is worth recording:

- It shows that CORS was checked. Without a record, "checked and fine" looks the same as "never checked".
- It can be compared with other applications, and with the same application a year later.
- It can be combined with other behaviors to suggest a finding.

WASMS can already store behaviors, but it records the result as free text. This catalog supplies fixed terms.

## Model

Each behavior is **one question with a fixed set of values**.

- **One answer:** for one target, exactly one value applies. If two values can be true together, split the question. CORS therefore needs three behaviors.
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
| `mappings` | No | WASMS code, plus the CRE and ASVS requirements that the answer helps to verify |

Behaviors have no risk rating and no CWE, because they are not weaknesses.

`evidence` states what must have been seen before a value can be claimed. It keeps values consistent between testers and tools. It is not a test procedure.

IDs and value IDs are permanent and never change meaning. A value that proves too broad is deprecated and replaced by new ones.

## Worked example: CORS

`behaviors/cors-origin-handling.yaml`:

```yaml
id: cors-origin-handling
title: CORS Origin Handling
question: Which origins does the response allow to read it?
type: browser-protections
status: draft
revision: 1
targets: [interface, interaction, observation]
protocols: [rest, graphql, soap, document]
values:
  - id: no-cors-headers
    meaning: No origin is allowed.
    evidence: >-
      No tested origin received an Access-Control-Allow-Origin header. An allow-list that
      contains only untested origins would look the same.
  - id: wildcard
    meaning: Every origin is allowed, but only without credentials.
    evidence: The header value is an asterisk.
  - id: fixed-origin
    meaning: One origin is always named, whatever the request contains.
    evidence: Requests with different origins received the same named origin.
  - id: allow-list
    meaning: Only origins on a list are allowed.
    evidence: >-
      A listed origin was returned. Unrelated origins, and origins that resemble the
      listed one, were not.
  - id: flawed-allow-list
    meaning: Untrusted origins are allowed if they resemble a trusted one.
    evidence: >-
      An unrelated origin was refused, but one that resembles a trusted origin was
      returned.
  - id: reflects-any-origin
    meaning: Whatever origin the request contains is allowed.
    evidence: An unrelated origin was returned.
details:
  - key: origins
    label: Origins
    description: Origins that were allowed
concepts: [cors]
mappings:
  wasms: cors
  cre: ["316-272"]
  asvs_5_0: ["3.4.2"]
```

Two related questions are separate behaviors because their answers vary independently:

| Behavior | Question | Values |
| --- | --- | --- |
| `cors-credentials` | Does the response allow credentials? | `allowed`, `not-allowed` |
| `cors-null-origin` | Is the origin `null` allowed? | `allowed`, `not-allowed` |

The application in the first section would be recorded as:

| Behavior | Value | Details |
| --- | --- | --- |
| `cors-origin-handling` | `allow-list` | `https://www.site.com` |
| `cors-credentials` | `allowed` | |
| `cors-null-origin` | `not-allowed` | |

## Links to findings

A finding lists the behaviors that suggest it. The link is stored on the finding because the judgment is made there, and because one finding often needs several behaviors together. Reverse links are generated.

This is how a future CORS finding could use the optional `suggested_by` field:

```yaml
suggested_by:
  - all:
      cors-origin-handling: [flawed-allow-list, reflects-any-origin]
      cors-credentials: [allowed]
      session-cookie-samesite: [none, absent]
    confirm: The response contains data that is specific to the signed-in user.
  - all:
      cors-null-origin: [allowed]
      cors-credentials: [allowed]
      session-cookie-samesite: [none, absent]
    confirm: The response contains data that is specific to the signed-in user.
```

- Every behavior under `all` must match. Any one entry in the list is enough.
- `confirm` states what a person or a further check must still establish.
- A match creates a **candidate**, never a reported finding.
- If only some behaviors are known, the missing ones show what to check next.

Reflecting any origin does not match on its own. A browser also has to send the session with the cross-site request, which is why the cookie's `SameSite` value is part of the condition. `absent` is included because browsers treat a missing attribute differently. An application that takes its session from an `Authorization` header set by its own script would not match either.

These conditions cover the common case, not every case. A tester can still report the finding when none of them match, such as when the attacker controls another subdomain of the same site.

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

| Behavior | Values | Finding it could suggest |
| --- | --- | --- |
| `cors-origin-handling` | See above | Not written |
| `cors-credentials` | See above | Not written |
| `cors-null-origin` | See above | Not written |
| `csrf-token-check` | `no-token`, `not-checked`, `checked-if-present`, `accepts-any-valid-token`, `bound-to-session` | Not written |
| `session-cookie-samesite` | `absent`, `none`, `lax`, `strict` | Used with others |
| `session-cookie-httponly` | `present`, `absent` | OAFS-0006 |
| `content-security-policy` | `absent`, `report-only`, `enforced` | OAFS-0007 |
| `sensitive-response-caching` | `no-directive`, `shared-cache-allowed`, `browser-cache-allowed`, `not-stored` | Not written |
| `logout-session-handling` | `ended-on-server`, `cleared-in-browser-only` | Not written |
| `login-failure-response` | `same-for-all`, `reveals-valid-accounts` | Not written |
| `other-users-object-response` | `same-as-missing`, `refused-but-reveals-existence`, `record-returned` | OAFS-0011 |
| `graphql-introspection` | `disabled`, `signed-in-only`, `public` | Not written |
| `xml-doctype-handling` | `rejected`, `ignored`, `internal-entities-only`, `external-entities-resolved` | Not written |
| `redirect-target-handling` | `fixed`, `allow-list`, `same-site-only`, `flawed-allow-list`, `any-target` | Not written |
| `error-detail` | `generic`, `names-technology`, `internal-details` | Not written |

Together these cover 12 of the 20 WASMS finding codes. TLS needs several questions of its own and can follow later.

## Changes to this repository

- `behaviors/` and its schema
- an optional `suggested_by` field on findings
- validator checks that behaviors, values, and detail fields exist, and that no value is listed twice
- a `cors` concept

## Decisions needed

1. **Location:** keep behaviors in this repository, so that the validator can check links to findings. *Recommended.*
2. **Evidence line:** include what must be seen for each value. The project does not explain how to test, and this comes close to that line. *Recommended, because values would otherwise be used inconsistently.*
3. **Name clash:** rename the finding kind `observation` to `advisory`. WASMS uses Observation for a recorded request and response, and this catalog covers the neutral facts that people might file under that kind. *Recommended.*

# Behavior catalog

Status: **draft**. The schema, the validator checks, and 20 starter behaviors exist. Their text and mappings have not been reviewed.

## Purpose

A finding says why something is a problem. A **behavior** says what the application does, whether that is good, bad, or neutral. Most behaviors never appear in a report.

For example, an application might return `Access-Control-Allow-Origin: https://www.site.com` when a request has `Origin: https://www.site.com`, and refuse every other origin. This is a correct allow-list and not a finding, but it is worth recording:

- It shows that CORS was checked. Without a record, "checked and fine" looks the same as "never checked".
- It can be compared with other applications, and with the same application a year later.
- It can be combined with other behaviors to suggest a finding.

WASMS can already store behaviors, but it records the result as free text. This catalog supplies fixed terms.

## Model

Each behavior is **one question with a fixed set of values**.

- **One answer:** for one target, exactly one value applies. If two values can be true together, split the question. CORS therefore needs eight behaviors.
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
| `details` | No | Extra fields to record, defined like item type columns; `type: list` allows several entries |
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
type: cross-application-attacks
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
      made to pass a partial check were not.
  - id: any-subdomain
    meaning: Every subdomain of a trusted domain is allowed.
    evidence: >-
      A made-up subdomain of the trusted domain was returned. Origins outside that domain,
      including ones made to pass a partial check, were not.
  - id: bypassable-allow-list
    meaning: >-
      Most origins are refused, but an attacker could register a domain that passes the
      check.
    evidence: >-
      An unrelated origin was refused, but one outside the trusted domain was returned
      because it contained the trusted name, such as at its start or end.
  - id: reflects-any-origin
    meaning: Whatever origin the request contains is allowed.
    evidence: An unrelated origin was returned.
details:
  - key: origins
    label: Origins
    description: Origins that were allowed
    type: list
  - key: bypass_method
    label: Bypass Method
    description: How the check was bypassed, if it was
concepts: [cors]
mappings:
  cre: ["316-272"]
  asvs_5_0: ["3.4.2"]
  wasms: cors
references:
  - title: Cross-Origin Resource Sharing (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS
```

Seven related questions are separate behaviors because their answers vary independently:

| Behavior | Question | Values |
| --- | --- | --- |
| `cors-credentials` | Does the response allow cross-origin requests with credentials? | `allowed`, `sent-without-effect`, `not-allowed` |
| `cors-null-origin` | Does the response allow the origin null? | `allowed`, `not-allowed` |
| `cors-unencrypted-origin` | Does an HTTPS response allow an origin that uses plain HTTP? | `allowed`, `not-allowed` |
| `cors-allowed-methods` | Which methods does a preflight response allow other origins to use? | `none-added`, `fixed-list`, `wildcard`, `reflects-request` |
| `cors-allowed-headers` | Which request headers does a preflight response allow other origins to send? | `none-added`, `fixed-list`, `wildcard`, `reflects-request` |
| `cors-exposed-headers` | Which response headers can other origins read? | `none-added`, `fixed-list`, `wildcard` |
| `cors-vary-origin` | Do responses that depend on the origin tell caches so? | `always`, `only-for-allowed-origins`, `never` |

The application in the first section would be recorded as:

| Behavior | Value | Details |
| --- | --- | --- |
| `cors-origin-handling` | `allow-list` | `https://www.site.com` |
| `cors-credentials` | `allowed` | |
| `cors-null-origin` | `not-allowed` | |
| `cors-unencrypted-origin` | `not-allowed` | |
| `cors-allowed-methods` | `none-added` | |
| `cors-allowed-headers` | `fixed-list` | `Content-Type` |
| `cors-exposed-headers` | `none-added` | |
| `cors-vary-origin` | `always` | |

## Links to findings

A finding lists the behaviors that suggest it. The link is stored on the finding because the judgment is made there, and because one finding often needs several behaviors together. So far, 74 findings use it.

For example, CORS Response Missing Vary Header (OAFS-0023) needs two behaviors:

```yaml
suggested_by:
  - all:
      cors-origin-handling: [allow-list, any-subdomain, bypassable-allow-list, reflects-any-origin]
      cors-vary-origin: [never, only-for-allowed-origins]
    confirm: Whether caches may store the response, which decides the risk.
```

- Every behavior under `all` must match. If a finding lists several entries, any one is enough.
- `unless` is optional. The entry does not apply if any behavior under it is known to have a listed value. An unknown behavior does not block the entry.
- `confirm` states what a person or a further check must still establish.
- A match creates a **candidate**, never a reported finding.
- `result: review` is optional. A match then creates a **review prompt** instead of a candidate.

### Candidates and review prompts

Some values suggest a problem, and others are normal but may still allow too much:

| Result | Use it when | Example |
| --- | --- | --- |
| Candidate (default) | The value itself suggests a problem | Any request header is accepted |
| Review prompt | The value is normal, and only a person can judge whether it is needed | Request headers come from a fixed list |

```yaml
suggested_by:
  - all:
      cors-allowed-headers: [wildcard, reflects-request]
    confirm: Trusted origins do not need every request header that the application uses.
  - result: review
    all:
      cors-allowed-headers: [fixed-list]
    confirm: At least one listed request header is not needed by any trusted origin.
```

A correctly configured application should produce no candidates. Tools should show review prompts separately, for example as one checklist for each application, and never count them as findings. If a finding matches both ways, it is a candidate.

Conditions decide only whether a finding is worth considering. Anything that changes how serious it is belongs in a modifier. Allowing credentials is an example. It raises the harm from a reflected origin, but reflection is worth reporting without it.

Conditions cover the common cases. A tester can still report a finding when none of them match.

### What to check next

The same conditions show what is still to be checked. Compare each entry with the behaviors recorded for a target:

| Recorded behaviors | Result |
| --- | --- |
| All of them match | Candidate finding or review prompt |
| Some match, or a behavior under `unless` is recorded without an excluded value, and the rest are unknown | Check the unknown behaviors next |
| Any of them is known not to match, or an excluded value is recorded | Not suggested by this entry |
| None are recorded | Not checked yet |

Suppose an application is recorded with `cors-origin-handling: allow-list` and nothing else. OAFS-0023 then calls for `cors-vary-origin`, OAFS-0018 calls for `cors-null-origin`, and OAFS-0014 prompts a review of the listed origins.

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
| [`cors-origin-handling`](../behaviors/cors-origin-handling.yaml) | `no-cors-headers`, `wildcard`, `fixed-origin`, `allow-list`, `any-subdomain`, `bypassable-allow-list`, `reflects-any-origin` | OAFS-0014, OAFS-0015, OAFS-0016, OAFS-0017, OAFS-0019, OAFS-0023 |
| [`cors-credentials`](../behaviors/cors-credentials.yaml) | `allowed`, `sent-without-effect`, `not-allowed` | OAFS-0021 |
| [`cors-null-origin`](../behaviors/cors-null-origin.yaml) | `allowed`, `not-allowed` | OAFS-0018 |
| [`cors-unencrypted-origin`](../behaviors/cors-unencrypted-origin.yaml) | `allowed`, `not-allowed` | OAFS-0020 |
| [`cors-allowed-methods`](../behaviors/cors-allowed-methods.yaml) | `none-added`, `fixed-list`, `wildcard`, `reflects-request` | OAFS-0022 |
| [`cors-allowed-headers`](../behaviors/cors-allowed-headers.yaml) | `none-added`, `fixed-list`, `wildcard`, `reflects-request` | OAFS-0024 |
| [`cors-exposed-headers`](../behaviors/cors-exposed-headers.yaml) | `none-added`, `fixed-list`, `wildcard` | OAFS-0024 |
| [`cors-vary-origin`](../behaviors/cors-vary-origin.yaml) | `always`, `only-for-allowed-origins`, `never` | OAFS-0023 |
| [`csrf-token-check`](../behaviors/csrf-token-check.yaml) | `no-token`, `not-checked`, `checked-if-present`, `any-value-accepted`, `matches-cookie-only`, `accepts-any-valid-token`, `bound-to-session` | OAFS-0025, OAFS-0026, OAFS-0027 |
| [`session-cookie-samesite`](../behaviors/session-cookie-samesite.yaml) | `absent`, `none`, `lax`, `strict` | OAFS-0025, OAFS-0049, OAFS-0050 |
| [`session-cookie-httponly`](../behaviors/session-cookie-httponly.yaml) | `present`, `absent` | OAFS-0006 |
| [`content-security-policy`](../behaviors/content-security-policy.yaml) | `absent`, `report-only`, `enforced` | OAFS-0007 |
| [`csp-script-sources`](../behaviors/csp-script-sources.yaml) | `no-scripts`, `nonce-or-hash-only`, `own-origin`, `named-hosts`, `broad-sources`, `not-restricted` | OAFS-0066 |
| [`csp-inline-scripts`](../behaviors/csp-inline-scripts.yaml) | `blocked`, `approved-only`, `allowed` | OAFS-0066 |
| [`csp-dynamic-code`](../behaviors/csp-dynamic-code.yaml) | `blocked`, `allowed` | OAFS-0066 |
| [`csp-host-bypass`](../behaviors/csp-host-bypass.yaml) | `none-known`, `known` | OAFS-0066 |
| [`csp-base-uri`](../behaviors/csp-base-uri.yaml) | `restricted`, `not-restricted` | OAFS-0066 |
| [`csp-object-sources`](../behaviors/csp-object-sources.yaml) | `restricted`, `not-restricted` | OAFS-0066 |
| [`csp-form-targets`](../behaviors/csp-form-targets.yaml) | `restricted`, `not-restricted` | OAFS-0066 |
| [`content-type-options`](../behaviors/content-type-options.yaml) | `nosniff`, `absent` | OAFS-0067 |
| [`sensitive-response-caching`](../behaviors/sensitive-response-caching.yaml) | `no-directive`, `shared-cache-allowed`, `browser-cache-allowed`, `not-stored` | OAFS-0033 |
| [`logout-session-handling`](../behaviors/logout-session-handling.yaml) | `ended-on-server`, `cleared-in-browser-only`, `unchanged` | OAFS-0032 |
| [`request-without-sign-in`](../behaviors/request-without-sign-in.yaml) | `refused`, `works-in-part`, `works` | OAFS-0068 |
| [`repeated-password-failures`](../behaviors/repeated-password-failures.yaml) | `no-change`, `limit-can-be-reset`, `slowed-or-challenged`, `blocked-for-a-time`, `blocked-until-unlocked` | OAFS-0069 |
| [`password-minimum-length`](../behaviors/password-minimum-length.yaml) | `under-8`, `from-8-to-14`, `15-or-more` | OAFS-0070 |
| [`common-password-check`](../behaviors/common-password-check.yaml) | `refused`, `common-refused-breached-accepted`, `accepted` | OAFS-0070 |
| [`default-credentials`](../behaviors/default-credentials.yaml) | `refused`, `accepted` | OAFS-0071 |
| [`second-factor-requirement`](../behaviors/second-factor-requirement.yaml) | `always`, `for-some-users`, `optional`, `not-offered` | OAFS-0072 |
| [`access-before-second-factor`](../behaviors/access-before-second-factor.yaml) | `nothing`, `some-functions`, `everything` | OAFS-0073 |
| [`one-time-code-failures`](../behaviors/one-time-code-failures.yaml) | `code-revoked`, `attempts-limited`, `limit-can-be-reset`, `no-limit` | OAFS-0074 |
| [`password-reset-host`](../behaviors/password-reset-host.yaml) | `fixed`, `refused`, `follows-request` | OAFS-0075 |
| [`account-change-check`](../behaviors/account-change-check.yaml) | `reauthentication-for-all`, `missing-for-some`, `missing-for-all` | OAFS-0076 |
| [`oauth-redirect-uri-check`](../behaviors/oauth-redirect-uri-check.yaml) | `exact-match`, `partial-match`, `any-uri` | OAFS-0077 |
| [`login-failure-response`](../behaviors/login-failure-response.yaml) | `same-for-all`, `reveals-valid-accounts` | OAFS-0031 |
| [`other-users-object-response`](../behaviors/other-users-object-response.yaml) | `same-as-missing`, `refused-but-reveals-existence`, `access-allowed` | OAFS-0011 |
| [`graphql-introspection`](../behaviors/graphql-introspection.yaml) | `disabled`, `signed-in-only`, `public` | OAFS-0035 |
| [`xml-doctype-handling`](../behaviors/xml-doctype-handling.yaml) | `rejected`, `ignored`, `internal-entities-only`, `external-entities-resolved` | OAFS-0030 |
| [`redirect-target-handling`](../behaviors/redirect-target-handling.yaml) | `fixed`, `same-origin-only`, `allow-list`, `flawed-check`, `any-target` | OAFS-0028, OAFS-0029 |
| [`version-disclosure`](../behaviors/version-disclosure.yaml) | `not-shown`, `product-only`, `version-shown` | OAFS-0078, OAFS-0106, OAFS-0107 |
| [`url-sensitive-data`](../behaviors/url-sensitive-data.yaml) | `none-seen`, `single-use-token-only`, `sensitive-data` | OAFS-0079 |
| [`local-storage-content`](../behaviors/local-storage-content.yaml) | `nothing-sensitive`, `tokens-only`, `sensitive-data` | OAFS-0081 |
| [`session-storage-content`](../behaviors/session-storage-content.yaml) | `nothing-sensitive`, `tokens-only`, `sensitive-data` | OAFS-0082 |
| [`other-browser-storage-content`](../behaviors/other-browser-storage-content.yaml) | `nothing-sensitive`, `tokens-only`, `sensitive-data` | OAFS-0080 |
| [`client-side-secrets`](../behaviors/client-side-secrets.yaml) | `none-found`, `public-identifiers-only`, `possible-secret`, `secret-found` | OAFS-0083 |
| [`source-map-access`](../behaviors/source-map-access.yaml) | `not-available`, `without-source`, `with-source` | OAFS-0086 |
| [`source-control-metadata-access`](../behaviors/source-control-metadata-access.yaml) | `none-found`, `readable` | OAFS-0084, OAFS-0087 |
| [`backup-file-access`](../behaviors/backup-file-access.yaml) | `none-found`, `readable` | OAFS-0088 |
| [`configuration-file-access`](../behaviors/configuration-file-access.yaml) | `none-found`, `readable` | OAFS-0089 |
| [`internal-file-access`](../behaviors/internal-file-access.yaml) | `none-found`, `readable` | OAFS-0085 |
| [`unencrypted-http-response`](../behaviors/unencrypted-http-response.yaml) | `refused`, `redirects-pages`, `redirects-api-requests`, `serves-content` | OAFS-0090 |
| [`hsts-policy`](../behaviors/hsts-policy.yaml) | `absent`, `disabled`, `limited`, `full` | OAFS-0091 |
| [`tls-versions`](../behaviors/tls-versions.yaml) | `current-only`, `tls-1-0-or-1-1`, `ssl` | OAFS-0092 |
| [`tls-cipher-suites`](../behaviors/tls-cipher-suites.yaml) | `recommended-only`, `older-suites`, `insecure-suites` | OAFS-0093 |
| [`tls-certificate-status`](../behaviors/tls-certificate-status.yaml) | `trusted`, `incomplete-chain`, `expired`, `wrong-host`, `untrusted-issuer`, `revoked` | OAFS-0094 |
| [`password-storage-method`](../behaviors/password-storage-method.yaml) | `recommended`, `weak-settings`, `fast-hash`, `recoverable` | OAFS-0095 |
| [`server-request-destination`](../behaviors/server-request-destination.yaml) | `fixed`, `allow-list`, `any-public-host`, `flawed-check`, `any-destination` | OAFS-0097, OAFS-0098, OAFS-0102 |
| [`uploaded-file-types`](../behaviors/uploaded-file-types.yaml) | `extension-and-content`, `name-or-declared-type-only`, `any-type` | OAFS-0099 |
| [`file-path-input`](../behaviors/file-path-input.yaml) | `not-possible`, `intended-files-only`, `other-files` | OAFS-0100 |
| [`server-side-validation`](../behaviors/server-side-validation.yaml) | `repeated`, `missing-for-some`, `missing-for-all` | OAFS-0096 |
| [`framing-policy`](../behaviors/framing-policy.yaml) | `no-origin`, `trusted-origins-only`, `any-origin` | OAFS-0103 |
| [`cloud-storage-access`](../behaviors/cloud-storage-access.yaml) | `nothing`, `public-files-only`, `more-than-intended`, `change` | OAFS-0101 |
| [`outgoing-connections`](../behaviors/outgoing-connections.yaml) | `needed-systems-only`, `some-limits`, `any-system` | OAFS-0102 |
| [`administrative-interface-access`](../behaviors/administrative-interface-access.yaml) | `not-reachable`, `additional-access-control`, `sign-in-only`, `no-protection` | OAFS-0068, OAFS-0104 |
| [`debug-features`](../behaviors/debug-features.yaml) | `none-found`, `shows-internal-state`, `allows-actions` | OAFS-0105 |
| [`component-vulnerabilities`](../behaviors/component-vulnerabilities.yaml) | `none-known`, `version-affected`, `confirmed` | OAFS-0106 |
| [`component-support`](../behaviors/component-support.yaml) | `supported`, `extended-support`, `unsupported` | OAFS-0107 |
| [`repeated-requests`](../behaviors/repeated-requests.yaml) | `limited`, `limit-can-be-avoided`, `no-limit-seen` | OAFS-0108 |
| [`business-limit-check`](../behaviors/business-limit-check.yaml) | `enforced`, `enforced-in-part`, `not-enforced` | OAFS-0109 |
| [`calculated-value-handling`](../behaviors/calculated-value-handling.yaml) | `not-accepted`, `used-in-part`, `used` | OAFS-0110 |
| [`security-event-logging`](../behaviors/security-event-logging.yaml) | `recorded`, `incomplete`, `not-recorded` | OAFS-0111 |
| [`method-override`](../behaviors/method-override.yaml) | `not-accepted`, `post-only`, `get-requests` | OAFS-0112 |
| [`error-detail`](../behaviors/error-detail.yaml) | `generic`, `names-technology`, `internal-details` | OAFS-0034, OAFS-0078 |

Together these cover 16 of the 20 WASMS finding codes. The others are `bfla`, `bopla`, `injection`, and `xss`.

OpenCRE has no entry for account enumeration or GraphQL introspection, so `login-failure-response` and `graphql-introspection` map only to ASVS. The behaviors for CORS methods, headers, and `Vary` have no ASVS mapping, because requirement 3.4.2 covers only the allowed origin.

## Decisions

- Behaviors live in this repository so that the validator can check their links to findings.
- Each value states the evidence it needs. Without that, testers would use the same value to mean different things.
- If several values can apply at once, the question says which one to choose. The details record the rest.
- The finding kind `observation` is now `advisory`, because WASMS uses Observation for a recorded request and response.

---
id: OAFS-0024
title: CORS Policy Allows Unnecessary Headers
kind: exposure
type: cross-application-attacks
tags: [cors]
protocols: [document, rest, graphql, soap]
targets: [targetScope, interface, interaction]
status: draft
revision: 1
parent: OAFS-0014
concepts: [cors]
item_types: [http-endpoint, graphql-operation, soap-operation, host-or-service]
baseline_risk:
  rating: low
  assumptions: >-
    The origin check appears sound, so no untrusted origin is known to benefit. At least
    one unneeded header has an effect: a request header that the application treats
    specially, or a response header with information that is not public.
modifiers:
  - id: cors-origin-bypass-confirmed
  - id: header-is-a-defense
    condition: >-
      The application relies on the presence of an allowed header to refuse forged
      requests.
    direction: raises
    affects: [impact]
    strength: major
    reason: Allowing the header lets other origins pass that defense.
  - id: exposes-sensitive-data
  - id: cors-credentials-not-allowed
suggested_by:
  - all:
      cors-allowed-headers: [wildcard, reflects-request]
    confirm: Trusted origins do not need every request header that the application uses.
  - all:
      cors-exposed-headers: [wildcard]
    confirm: Trusted origins do not need every response header.
  - result: review
    all:
      cors-allowed-headers: [fixed-list]
    confirm: At least one listed request header is not needed by any trusted origin.
  - result: review
    all:
      cors-exposed-headers: [fixed-list]
    confirm: At least one listed response header is not needed by any trusted origin.
mappings:
  cre: ["316-272"]
  cwe:
    none: >-
      The closest entry, CWE-942, covers only policies that trust the wrong domains.
  owasp_top10_2025: [A02]
  owasp_api_top10_2023: [API8]
  wasms: cors
references:
  - title: OWASP CORS Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/CORS_Security_Cheat_Sheet.html
  - title: Cross-Origin Resource Sharing (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS
---

## Scope

**Includes:** a policy that gives other origins more headers than they need, including through a wildcard or by repeating what the browser asks for:

- request headers that scripts may send (`Access-Control-Allow-Headers`)
- response headers that scripts may read (`Access-Control-Expose-Headers`)

**Excludes:**

- headers that browsers let scripts send or read without permission, such as `Accept`, or `Content-Type` with a value that HTML forms can also send
- unnecessary methods; use CORS Policy Allows Unnecessary Methods
- an application that trusts a header it should verify, which is a separate finding
- sensitive data in headers that should not be sent to any client

## Summary

The application's cross-origin policy allowed headers that no other origin needed.

## Background

Browsers let a script send only a few simple headers to another origin and read only a few of the headers in the response. Cross-Origin Resource Sharing (CORS) has one setting to extend each list.

Request headers can carry an access token, change the request method, or show that a request came from the application's own pages. Response headers can contain tokens, internal identifiers, or details about the systems behind the application. If the origin check can be bypassed or a trusted origin is compromised, an attacker may be able to use every header that the policy allows.

## Technical Details

The policy of `{{affected_endpoint}}` allowed more headers than trusted origins needed:

| Setting | Allowed | Needed |
| --- | --- | --- |
| Request headers | `{{allowed_request_headers}}` | `{{needed_request_headers}}` |
| Exposed response headers | `{{exposed_response_headers}}` | `{{needed_response_headers}}` |

```http
{{request}}
```

```http
{{response}}
```

The `{{excess_header}}` header had an effect because `{{reason}}`.

## Recommendation

List only the headers that trusted origins send to and read from each endpoint. Do not use a wildcard, and do not copy the requested headers into the response.

Do not treat the presence of a custom header as the only defense against forged requests if the policy allows other origins to send it. Do not send tokens or internal details in response headers unless a client needs them.

## Reporting Guidance

Delete the table row that does not apply.

Look for headers that change how the application works, such as `X-HTTP-Method-Override`. These raise the risk more than the number of headers does. If the server acts on such a header, also check for HTTP Method Override Enabled.

Browsers treat a wildcard as a literal name when a request carries credentials, so it has less effect there. The Fetch standard also says that a wildcard does not cover the `Authorization` request header, which must be listed by name. Not every browser enforces this, so do not rely on it.

If a response header should not be sent to any client, report that separately. Hiding it from other origins does not correct it.

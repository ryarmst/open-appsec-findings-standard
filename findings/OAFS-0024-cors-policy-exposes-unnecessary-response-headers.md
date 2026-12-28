---
id: OAFS-0024
title: CORS Policy Exposes Unnecessary Response Headers
kind: exposure
type: browser-protections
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
    The origin check appears sound, so no untrusted website is known to benefit. At
    least one exposed header contains information that is not public.
modifiers:
  - id: cors-origin-bypass-confirmed
  - id: exposes-sensitive-data
  - id: public-data-only
suggested_by:
  - all:
      cors-exposed-headers: [fixed-list, wildcard]
    confirm: At least one exposed header is not needed by any trusted origin.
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

**Includes:** an `Access-Control-Expose-Headers` value that lets other origins read response headers they do not need, including a wildcard.

**Excludes:**

- headers that browsers always let trusted origins read, such as `Content-Type`
- sensitive information in headers that should not be sent to any client
- request headers; use CORS Policy Allows Unnecessary Request Headers

## Summary

The application let other websites read response headers that they did not need.

## Background

When a script reads a response from another origin, the browser hides most of the headers. An application can reveal more of them with the Cross-Origin Resource Sharing (CORS) header `Access-Control-Expose-Headers`.

Response headers can carry access tokens, internal identifiers, or details about the systems behind the application. Hiding them limits what a trusted website can learn. If the origin check can be bypassed or a trusted website is compromised, an attacker may be able to read every exposed header.

## Technical Details

The `{{affected_endpoint}}` endpoint exposed the headers `{{exposed_headers}}`:

```http
{{response}}
```

Trusted origins needed only `{{needed_headers}}`. The `{{sensitive_header}}` header contained `{{information}}`.

## Recommendation

List only the response headers that trusted origins read. Do not use a wildcard.

Do not send tokens or internal details in response headers unless a client needs them.

## Reporting Guidance

Browsers treat a wildcard as a literal name when a request carries credentials, so it reveals headers only for other requests.

If a header should not be sent to any client, report that separately. Hiding it from other origins does not correct it.

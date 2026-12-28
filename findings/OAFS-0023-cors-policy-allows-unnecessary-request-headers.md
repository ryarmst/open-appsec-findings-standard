---
id: OAFS-0023
title: CORS Policy Allows Unnecessary Request Headers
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
    The origin check appears sound, so no untrusted website is known to benefit. The
    application gives special meaning to at least one of the allowed headers.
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
  - id: cors-credentials-not-allowed
suggested_by:
  - all:
      cors-allowed-headers: [fixed-list, wildcard, reflects-request]
    confirm: At least one allowed header is not needed by any trusted origin.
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

**Includes:** a policy that lets other origins send request headers they do not need. This includes a wildcard and a policy that repeats whatever headers the browser asks for.

**Excludes:**

- headers that browsers let scripts send to other origins without permission, such as `Accept`
- response headers; use CORS Policy Exposes Unnecessary Response Headers
- an application that trusts a header it should verify, which is a separate finding

## Summary

The application's cross-origin policy allowed request headers that no other website needed.

## Background

Browsers let a script send only a few simple headers to another origin. For any other header, the browser first asks the application for permission with a Cross-Origin Resource Sharing (CORS) preflight request.

Many applications give certain headers a special meaning. One may carry an access token, change the request method, or show that a request came from the application's own pages. A policy that allows every header lets other origins use all of these. If the origin check can be bypassed or a trusted website is compromised, an attacker may be able to use functions and pass defenses that depend on them.

## Technical Details

The preflight response of `{{affected_endpoint}}` allowed the headers `{{allowed_headers}}`:

```http
{{preflight_request}}
```

```http
{{preflight_response}}
```

Trusted origins needed only `{{needed_headers}}`. The application gave special meaning to `{{significant_header}}`.

## Recommendation

List only the headers that trusted origins send to each endpoint. Do not use a wildcard, and do not copy the requested headers into the response.

Do not treat the presence of a custom header as the only defense against forged requests if the policy allows other origins to send it.

## Reporting Guidance

Browsers treat a wildcard as a literal name when a request carries credentials. The Fetch standard also says that a wildcard does not cover the `Authorization` header, which must be listed by name. Not every browser enforces this, so do not rely on it.

Look for headers that change how the application works, such as `X-HTTP-Method-Override`. They matter more than a long list of ordinary ones.

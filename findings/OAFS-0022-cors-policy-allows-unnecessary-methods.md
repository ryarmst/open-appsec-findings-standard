---
id: OAFS-0022
title: CORS Policy Allows Unnecessary Methods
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
    The origin check appears sound, so no untrusted origin is known to benefit. The
    allowed methods can change or delete data.
modifiers:
  - id: cors-origin-bypass-confirmed
  - id: affects-admin-users
  - id: cors-credentials-not-allowed
suggested_by:
  - all:
      cors-allowed-methods: [wildcard, reflects-request]
    confirm: Trusted origins do not need every method that the application supports.
  - result: review
    all:
      cors-allowed-methods: [fixed-list]
    confirm: >-
      At least one listed method, other than GET, HEAD, and POST, is not needed by any
      trusted origin.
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

**Includes:** a policy that lets other origins use methods they do not need, such as `PUT`, `PATCH`, or `DELETE`. This includes a wildcard and a policy that repeats whatever method the browser asks for.

**Excludes:**

- `GET`, `HEAD`, and `POST`, which browsers send to other origins whether or not the policy lists them
- methods that the server accepts but should not, whatever the origin
- missing authorization for the action itself

## Summary

The application's cross-origin policy allowed request methods that no other origin needed.

## Background

Before a script sends a request such as `DELETE` to another origin, the browser asks the application for permission. This is a Cross-Origin Resource Sharing (CORS) preflight request. The browser sends the real request only if the answer allows the method.

The check therefore stops other origins from sending certain requests at all, which also helps against forged requests. Allowing methods without need weakens this defense. If the origin check can be bypassed or a trusted origin is compromised, an attacker may be able to change or delete data and not only read it.

## Technical Details

The preflight response of `{{affected_endpoint}}` allowed the methods `{{allowed_methods}}`:

```http
{{preflight_request}}
```

```http
{{preflight_response}}
```

Trusted origins used only `{{needed_methods}}`.

## Recommendation

List only the methods that trusted origins use on each endpoint. Do not use a wildcard, and do not copy the requested method into the response.

Remove the CORS headers from endpoints that no other origin uses. Continue to check authorization for every method, because CORS applies only to browsers.

## Reporting Guidance

Browsers treat a wildcard as a literal name when a request carries credentials, so it has less effect there. It is still too broad for other requests.

If untrusted origins can pass the origin check, describe the combined effect in that finding and refer to it here.

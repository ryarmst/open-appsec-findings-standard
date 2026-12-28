---
id: OAFS-0016
title: CORS Policy Allows Wildcard Origin
kind: exposure
type: cross-application-attacks
tags: [cors]
protocols: [document, rest, graphql, soap]
targets: [targetScope, interface, interaction]
status: draft
revision: 1
parent: OAFS-0014
concepts: [cors, cookies]
item_types: [http-endpoint, graphql-operation, soap-operation, host-or-service]
baseline_risk:
  rating: low
  assumptions: >-
    The response contains information that is not meant to be public, but anyone who can
    reach the application can request it without signing in.
modifiers:
  - id: access-limited-only-by-network
    condition: >-
      The network is the only limit on who can reach the response, as with an internal service or an IP address allow-list, and no sign-in is needed.
    direction: raises
    affects: [impact]
    strength: major
    reason: A page on a malicious origin can use a visitor's browser to read data that the attacker cannot reach directly.
  - id: exposes-sensitive-data
suggested_by:
  - all:
      cors-origin-handling: [wildcard]
    confirm: The response contains data that is not meant to be public.
mappings:
  cre: ["316-272"]
  cwe:
    id: 942
    fit: broader
    note: Covers every cross-domain policy that trusts the wrong domains.
  asvs_5_0: ["3.4.2"]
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

**Includes:** an `Access-Control-Allow-Origin` value of `*` on responses that are not meant to be public.

**Excludes:**

- public content, such as fonts, scripts, and open data, for which a wildcard is correct
- responses that name the requesting origin; use CORS Policy Reflects Any Origin
- missing authentication on the endpoint itself, which is a separate finding

## Summary

The application allowed every origin to read responses that were not meant to be public.

## Background

Cross-Origin Resource Sharing (CORS) lets an application choose which origins may read its responses in a browser. The value `*` allows all of them. It is a normal choice for public content.

Browsers refuse a wildcard when a request carries cookies or other credentials, so a wildcard does not expose responses that depend on those credentials. The risk lies in responses that need no credentials but are still not public. Examples are an internal service and a service that accepts requests only from certain IP addresses. A malicious origin may be able to read these through the browser of someone whose network location is permitted.

## Technical Details

The `{{affected_endpoint}}` endpoint returned `Access-Control-Allow-Origin: *` with information that was not meant to be public: `{{information}}`.

```http
{{request}}
```

```http
{{response}}
```

Access to the endpoint was limited by `{{access_restriction}}`.

## Recommendation

Remove the wildcard from every response that is not meant to be public. If another origin needs the data, name that exact origin.

Require authentication for internal services and do not rely on the network alone. Apply a wildcard only to the specific paths that serve public content, not to the whole application.

## Reporting Guidance

Do not report a wildcard on public content. Do not claim that it exposes signed-in sessions, even if the response also has `Access-Control-Allow-Credentials: true`, because browsers refuse that combination.

Some browsers ask for permission before a page from a public origin can reach an internal IP address. This varies by browser and version, so do not treat it as a fix.

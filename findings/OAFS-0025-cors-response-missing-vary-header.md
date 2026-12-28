---
id: OAFS-0025
title: CORS Response Missing Vary Header
kind: weakness
type: configuration
protocols: [document, rest, graphql, soap]
targets: [targetScope, interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0014
    reason: >-
      A policy that supports several origins needs a Vary header, so check both
      together.
concepts: [cors]
item_types: [http-endpoint, graphql-operation, soap-operation, host-or-service]
baseline_risk:
  rating: low
  assumptions: >-
    Caches may store the response, but only in the browser of a single user.
modifiers:
  - id: response-in-shared-cache
    condition: >-
      A cache that serves several users stores the response.
    direction: raises
    affects: [impact]
    strength: major
    reason: One request can affect every user of the cache.
  - id: response-not-cached
    condition: >-
      The response is marked no-store or is otherwise never stored.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: No stored copy exists to be reused. The setting could still change later.
suggested_by:
  - all:
      cors-origin-handling: [allow-list, any-subdomain, bypassable-allow-list, reflects-any-origin]
      cors-vary-origin: [never, only-for-allowed-origins]
    confirm: Whether caches may store the response, which decides the risk.
mappings:
  cre:
    none: >-
      OpenCRE has no requirement about what a cached response depends on.
  cwe:
    none: >-
      No entry describes a response that is stored without everything it depends on.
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

**Includes:** responses whose Cross-Origin Resource Sharing (CORS) headers depend on the `Origin` request header, but which do not always tell caches so with `Vary: Origin`.

**Excludes:**

- responses that always name the same origin or a wildcard, which do not need the header
- the choice of trusted origins; use CORS Misconfiguration or a finding below it
- sensitive responses that should not be cached at all

## Summary

The application did not tell caches that its cross-origin headers differed between websites.

## Background

An application that trusts several websites names the one that made the request in its response. Caches normally store a response by its address alone. The header `Vary: Origin` tells them to keep a separate copy for each requesting origin.

Without it, a cache can give one website a response prepared for another, or one with no CORS headers at all. The browser then refuses to let the trusted website read it. An attacker who can cause such a response to be stored in a shared cache may be able to block a feature for other users. The cache may also deliver permissions that were meant for a different origin.

## Technical Details

The CORS headers of `{{affected_endpoint}}` depended on the `Origin` request header. `Vary: Origin` was missing from `{{which_responses}}`:

```http
{{request}}
```

```http
{{response}}
```

The response could be stored by `{{cache}}` for `{{duration}}`.

## Recommendation

Send `Vary: Origin` on every response from an endpoint whose CORS headers depend on the request. Include responses to requests that have no `Origin` header or an origin that is not trusted.

If only one origin is trusted, name it in every response. `Vary` is then not needed. Send `Cache-Control: no-store` for sensitive responses.

## Reporting Guidance

Check a request without an `Origin` header. Applications often add `Vary` only when the origin is trusted, which leaves the problem in place.

Test shared caches with care, because a stored response can affect real users.

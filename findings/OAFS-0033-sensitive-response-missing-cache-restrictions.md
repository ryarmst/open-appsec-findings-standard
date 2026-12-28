---
id: OAFS-0033
title: Sensitive Response Missing Cache Restrictions
kind: weakness
type: data-handling-and-exposure
protocols: [document, rest, graphql, soap]
targets: [interface, interaction]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation]
baseline_risk:
  rating: low
  assumptions: >-
    The response can be stored only in the browser of the user, and an attacker needs access to that device.
modifiers:
  - id: stored-by-shared-cache
    condition: A cache that serves several users has been shown to store the response.
    direction: raises
    affects: [impact, likelihood]
    strength: major
    reason: Another user can receive the response without access to the device.
  - id: shared-devices-are-common
    condition: Users often sign in on shared or public computers.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: Other people are more likely to have access to the stored copy.
  - id: exposes-sensitive-data
suggested_by:
  - all:
      sensitive-response-caching: [no-directive, shared-cache-allowed]
    confirm: The response contains sensitive data.
  - result: review
    all:
      sensitive-response-caching: [browser-cache-allowed]
    confirm: The data is sensitive enough that it should not remain on the device of the user.
mappings:
  cre: ["473-758"]
  cwe:
    id: 525
    fit: narrower
    note: Covers only the browser cache. This finding also covers shared caches.
  asvs_5_0: ["14.3.2"]
  owasp_top10_2025: [A06]
  wasms: cache-control
references:
  - title: Cache-Control (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control
  - title: HTTP Caching (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching
---

## Scope

**Includes:** responses with sensitive data that do not tell caches to leave them out of storage.

**Excludes:**

- public files, such as images and scripts, that are meant to be cached
- a cache that stores private responses despite correct instructions
- sensitive data that the application itself saves in browser storage

## Summary

The application did not tell caches that responses with sensitive data must not be stored.

## Background

Caches keep copies of responses so that they can be reused. Every browser has one, and shared caches, such as those in content delivery networks, serve many users. The `Cache-Control` response header tells them what they may store. If it is missing, a cache may apply its own rules.

A copy in the browser can be read later by someone else who uses the same device. A copy in a shared cache is more serious, because the cache may give one user's response to another user. The value `no-store` tells all caches not to keep the response. The value `no-cache` does not do this, despite its name. It allows a cache to store the response, but requires a check before each reuse.

## Technical Details

The response from `{{affected_endpoint}}` contained `{{sensitive_data}}`. It had the following caching headers:

```http
{{caching_headers}}
```

This allowed the response to be stored by `{{caches}}`.

## Recommendation

Send `Cache-Control: no-store` with every response that contains sensitive data. Set it as the default for signed-in users and for APIs, and allow caching only for responses that are known to be public.

Check that proxies and content delivery networks follow the header and are not configured to override it.

## Reporting Guidance

Limit the finding to responses with sensitive data. Not every page for signed-in users needs `no-store`.

Check whether a shared cache is in use. Headers such as `Age` and `Via` can show this. If one user received another user's response, report that as well, because it is no longer only a missing restriction.

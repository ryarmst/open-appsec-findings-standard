---
id: OAFS-0019
title: CORS Origin Allow-List Bypass
aliases: [Flawed CORS Origin Validation]
kind: vulnerability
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
  rating: high
  assumptions: >-
    The response allows credentials and contains a signed-in user's non-public data. An
    attacker can control an origin that passes the check, for example by registering a
    domain. The user's browser must load a page from it while the user is signed in, and
    the browser must send the session.
modifiers:
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: session-not-sent-cross-site
  - id: cors-credentials-not-allowed
  - id: public-data-only
suggested_by:
  - all:
      cors-origin-handling: [bypassable-allow-list]
    confirm: What an untrusted origin could read from the response, which decides the risk.
mappings:
  cre: ["316-272"]
  cwe:
    id: 346
    fit: broader
    note: Covers any failure to check where a request or message comes from, not only in CORS.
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

**Includes:** an origin check that an attacker can pass with an origin that they could control, usually because the check looks at only part of the origin.

**Excludes:**

- subdomains of the trusted domain; use CORS Policy Trusts Any Subdomain
- a policy with no check at all; use CORS Policy Reflects Any Origin

## Summary

The application's check for trusted origins could be bypassed by an origin that an attacker could control.

## Background

An application that supports several trusted origins compares the `Origin` request header with the ones it trusts. The check can be bypassed when it matches only part of the value. An attacker then uses an origin that contains the expected part in the expected place, for example on a newly registered domain or under a shared hosting service.

These mistakes are common when the trusted origin is `https://shop.example`:

| Check | Origin that passes |
| --- | --- |
| Ends with `shop.example` | `https://attackershop.example` |
| Starts with `https://shop.example` | `https://shop.example.attacker.example` |
| Contains `shop.example` | Either of the above |
| Regular expression with no end marker | `https://shop.example.attacker.example` |
| Regular expression `www.shop.example` with unescaped dots | `https://wwwxshop.example` |

If the response also allows credentials, the attacker's origin may be able to read the data of any signed-in user whose browser loads a page from it. Data that the server protects only by network location, such as an internal network or an IP address allow-list, can be read even without credentials. The policy appears restrictive, so the flaw can remain unnoticed.

## Technical Details

The `{{affected_endpoint}}` endpoint was meant to trust `{{intended_origin}}`. The check could be bypassed by `{{bypass_method}}`. For example, it accepted `{{bypass_origin}}`, which an attacker could control:

```http
{{request}}
```

```http
{{response}}
```

Unrelated origins were refused. The response `{{did_or_did_not}}` allow credentials. The session cookie had the `SameSite` value `{{samesite_value}}`.

## Recommendation

Compare the complete origin with each entry in a fixed list, and accept only an exact match. Do not check only the start or end of the value, or whether it contains a trusted name.

Avoid regular expressions for this check. If one is unavoidable, escape every dot and match the value from start to end. Prefer the tested CORS support of the web framework over custom code.

## Reporting Guidance

Name the way the check was bypassed, because it points to the cause. Show an origin that an attacker could obtain, but do not register a domain only to prove the point.

A check for the end of the value without a leading dot accepts both an attacker's origin and any subdomain. Report this finding for both, because the same change corrects them.

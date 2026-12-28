---
id: OAFS-0019
title: CORS Policy Trusts Lookalike Origins
kind: vulnerability
type: browser-protections
protocols: [document, rest, graphql, soap]
targets: [interface, interaction]
status: draft
revision: 1
parent: OAFS-0014
concepts: [cors, cookies]
item_types: [http-endpoint, graphql-operation, soap-operation, host-or-service]
baseline_risk:
  rating: high
  assumptions: >-
    The response allows credentials and contains a signed-in user's non-public data. An
    attacker can register a domain that passes the check. The user must visit it while
    signed in, and the browser must send the session.
modifiers:
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: session-not-sent-cross-site
  - id: cors-credentials-not-allowed
suggested_by:
  - all:
      cors-origin-handling: [flawed-allow-list]
      cors-credentials: [allowed]
    confirm: The response contains data that is specific to the signed-in user.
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

**Includes:** a check that is meant to allow specific origins but also accepts domains that an attacker could register, such as `https://notexample.com` or `https://example.com.attacker.example`.

**Excludes:**

- subdomains of the trusted domain; use CORS Policy Trusts Any Subdomain
- a policy with no check at all; use CORS Policy Reflects Any Origin

## Summary

The application's check for trusted websites also accepted untrusted domains with similar names.

## Background

An application that supports several trusted websites compares the `Origin` request header with a list. The comparison often fails when it looks at only part of the value. Checking that an origin ends with `example.com` also accepts `notexample.com`. In a regular expression, an unescaped dot matches any character.

An attacker can register a domain that passes the check. If the response also allows credentials, that website may be able to read the data of any signed-in user who visits it. The policy appears restrictive, so the flaw can remain unnoticed.

## Technical Details

The `{{affected_endpoint}}` endpoint was meant to trust `{{intended_origin}}`. It also accepted `{{lookalike_origin}}`, which an attacker could register:

```http
{{request}}
```

```http
{{response}}
```

Unrelated origins were refused. The likely cause was `{{suspected_cause}}`. The response `{{did_or_did_not}}` allow credentials. The session cookie had the `SameSite` value `{{samesite_value}}`.

## Recommendation

Compare the complete origin with each entry in a fixed list, and accept only an exact match. Do not check only the start or end of the value, or whether it contains a trusted name.

Avoid regular expressions for this check. If one is unavoidable, escape every dot and match the value from start to end. Prefer the tested CORS support of the web framework over custom code.

## Reporting Guidance

Show an origin that an attacker could obtain. Do not register a domain only to prove the point.

A check on the end of the value often accepts both lookalike domains and any subdomain. Report this finding for both, because the same change corrects them.

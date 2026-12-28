---
id: OAFS-0015
title: CORS Policy Reflects Any Origin
aliases: [Arbitrary Origin Reflection]
kind: vulnerability
type: cross-application-attack-protection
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
    The response allows credentials and contains a signed-in user's non-public data. The
    user must visit a page on a malicious origin while signed in, and the browser must send the
    session.
modifiers:
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: session-not-sent-cross-site
  - id: cors-credentials-not-allowed
  - id: public-data-only
suggested_by:
  - all:
      cors-origin-handling: [reflects-any-origin]
    confirm: The application does not need every origin to read the response.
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

**Includes:** responses that name whatever origin the request contained as trusted.

**Excludes:**

- a fixed `*` value; use CORS Policy Allows Wildcard Origin
- trust in every subdomain of a domain, but not in unrelated origins; use CORS Policy Trusts Any Subdomain
- a check that refuses most origins but can be bypassed; use CORS Origin Allow-List Bypass

## Summary

The application told browsers to trust any origin that asked to read its responses.

## Background

Browsers name the requesting origin in the `Origin` header. Cross-Origin Resource Sharing (CORS) lets the application answer with the origin it trusts. An application that copies the request value into its answer trusts every origin.

This is more serious than a wildcard. Browsers refuse a wildcard when a request carries credentials, but they accept a reflected origin if the response also allows credentials. A page on a malicious origin may then be able to read a visitor's data from the application, including values that allow it to act in the visitor's name.

## Technical Details

The `{{affected_endpoint}}` endpoint returned the value of the `Origin` request header in `Access-Control-Allow-Origin`. An origin with no relationship to the application was accepted:

```http
{{request}}
```

```http
{{response}}
```

The response `{{did_or_did_not}}` allow credentials. The session cookie had the `SameSite` value `{{samesite_value}}`.

## Recommendation

Compare the `Origin` header with a fixed list of trusted origins, and name an origin in the response only if it matches exactly. Send no CORS headers for any other origin.

Allow credentials only where a trusted origin needs them. If no other origin needs to read the response, remove the CORS headers.

Add `Vary: Origin` to responses that name an origin, so that a cache does not give one origin a response prepared for another.

## Reporting Guidance

State whether the browser would send the session. Reflection with credentials is still worth reporting when a `SameSite` cookie prevents this, because the cookie setting does not stop an attacker who controls a subdomain of the same site.

An application that reflects any origin usually accepts `null` and unencrypted origins too. Do not report those separately.

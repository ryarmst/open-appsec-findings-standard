---
id: OAFS-0018
title: CORS Policy Trusts Null Origin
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
    The response allows credentials and contains a signed-in user's non-public data. The
    user's browser must load a page from a malicious origin while the user is signed in,
    and the browser must send the session.
modifiers:
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: session-not-sent-cross-site
  - id: cors-credentials-not-allowed
  - id: public-data-only
suggested_by:
  - all:
      cors-null-origin: [allowed]
    unless:
      cors-origin-handling: [reflects-any-origin]
    confirm: >-
      What an untrusted origin could read from the response, which decides the risk.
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

**Includes:** a policy that names `null` as a trusted origin.

**Excludes:**

- a policy that accepts every origin, of which `null` is only one; use CORS Policy Reflects Any Origin
- a wildcard value; use CORS Policy Allows Wildcard Origin

## Summary

The application trusted a null origin, which a page from any origin can use.

## Background

Browsers normally state the origin that a request comes from. Some pages have none that can be named, such as a page in a sandboxed frame or a file opened from disk. The browser then sends the value `null`.

Developers sometimes trust `null` to support local testing or a mobile application. It does not identify anyone, because a page from any origin can place its script in a sandboxed frame and send the same value. If the response also allows credentials, a page on a malicious origin may be able to read a visitor's data from the application. Data that the server protects only by network location, such as an internal network or an IP address allow-list, can be read even without credentials.

## Technical Details

The `{{affected_endpoint}}` endpoint accepted `null` as a trusted origin:

```http
{{request}}
```

```http
{{response}}
```

Unrelated origins were refused. The response `{{did_or_did_not}}` allow credentials. The session cookie had the `SameSite` value `{{samesite_value}}`.

## Recommendation

Remove `null` from the trusted origins. List each origin that needs access exactly.

Serve development copies from a named local address, and trust that address only in development environments. Native mobile applications do not need CORS, because only browsers enforce it.

## Reporting Guidance

Report this finding only if `null` is trusted by name. A policy that reflects every origin also returns `null`, and one finding is enough for both.

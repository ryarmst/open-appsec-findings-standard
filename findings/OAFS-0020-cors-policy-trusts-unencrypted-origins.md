---
id: OAFS-0020
title: CORS Policy Trusts Unencrypted Origins
kind: weakness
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
    The response allows credentials and contains a signed-in user's non-public data. The
    attacker must be able to change the user's network traffic, for example on a shared
    wireless network, and the browser must send the session.
modifiers:
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: session-not-sent-cross-site
  - id: cors-credentials-not-allowed
  - id: public-data-only
  - id: browser-requires-encryption
    condition: >-
      HTTP Strict Transport Security (HSTS) already makes browsers refuse unencrypted
      connections to every trusted host.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: The attacker cannot supply a page for the trusted origin.
suggested_by:
  - all:
      cors-unencrypted-origin: [allowed]
    unless:
      cors-origin-handling: [reflects-any-origin]
    confirm: >-
      The application uses HTTPS, and what the response contains, which decides the
      risk.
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

**Includes:** an application served over HTTPS whose policy trusts origins that start with `http://`.

**Excludes:**

- applications that are themselves available without encryption; use Application Available over Unencrypted HTTP
- a policy that accepts every origin; use CORS Policy Reflects Any Origin
- unencrypted origins used only in development environments

## Summary

The application was served over HTTPS but trusted origins served over unencrypted HTTP.

## Background

HTTPS prevents others on the network from reading or changing a page. A page loaded over plain HTTP has no such protection, so an attacker with access to the network path can insert script into it. The script then runs with the origin of that page.

If the application trusts that origin through Cross-Origin Resource Sharing (CORS), the script may be able to read responses that HTTPS was meant to protect. The trusted host does not need to exist. The attacker can answer in its place when the user's browser requests it.

## Technical Details

The `{{affected_endpoint}}` endpoint was available over HTTPS and accepted the unencrypted origin `{{unencrypted_origin}}`:

```http
{{request}}
```

```http
{{response}}
```

The response `{{did_or_did_not}}` allow credentials. HTTP Strict Transport Security (HSTS) `{{did_or_did_not_cover}}` the trusted host.

## Recommendation

Trust only origins that start with `https://`. Compare the scheme as part of the complete origin.

Move any trusted origin that still uses plain HTTP to HTTPS before it is given access. Enable HTTP Strict Transport Security (HSTS) for the whole domain so that browsers do not make unencrypted requests to it.

## Reporting Guidance

Browsers differ in whether they treat the HTTP and HTTPS versions of a site as the same site. This affects whether a `SameSite` cookie is sent, so state which browser was used.

A check that ignores the scheme often accompanies trust in any subdomain. Report CORS Misconfiguration if both are present and one change to the policy corrects them.

Report this finding even if HSTS covers the trusted host today. HSTS settings expire and can be removed.

HSTS covers a host only after the browser has visited it over HTTPS, unless the domain is on the browser's preload list. It covers subdomains only when `includeSubDomains` is set.

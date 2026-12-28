---
id: OAFS-0017
title: CORS Policy Trusts Any Subdomain
aliases: [Arbitrary Subdomain Reflection]
kind: weakness
type: cross-application-attack-protection
protocols: [document, rest, graphql, soap]
targets: [targetScope, interface, interaction]
status: draft
revision: 1
parent: OAFS-0014
concepts: [cors, cookies]
item_types: [http-endpoint, graphql-operation, soap-operation, host-or-service]
baseline_risk:
  rating: medium
  assumptions: >-
    The response allows credentials and contains a signed-in user's non-public data. The
    attacker must first gain control of a page on some subdomain, and no way to do so is
    known.
modifiers:
  - id: subdomain-can-be-controlled
    condition: >-
      An attacker can already run script on a trusted subdomain, for example through
      script injection, an abandoned DNS record, or a service that hosts customer
      content.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: The remaining condition for an attack is met.
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: cors-credentials-not-allowed
  - id: public-data-only
suggested_by:
  - all:
      cors-origin-handling: [any-subdomain]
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

**Includes:** a policy that accepts every subdomain of a trusted domain, including names that do not exist.

**Excludes:**

- a list that names specific subdomains
- domains outside the trusted domain, such as `https://notexample.com`; use CORS Origin Allow-List Bypass
- the flaw that gives an attacker control of a subdomain, which is a separate finding

## Summary

The application trusted every subdomain of its domain to read its responses, including subdomains that did not exist.

## Background

Organizations often host many systems under one domain, such as marketing sites, support portals, and test environments. Cross-Origin Resource Sharing (CORS) lets an application choose which of them may read its responses. A policy that accepts any subdomain makes the application only as secure as the weakest one.

An attacker who can run script on any subdomain may be able to read a signed-in user's data. Script injection in a minor site can be enough, as can an abandoned DNS record that lets the attacker claim the name. Cookie settings do not prevent this. Browsers treat subdomains as part of the same site, so they send cookies marked `SameSite=Lax` or `SameSite=Strict`.

## Technical Details

The `{{affected_endpoint}}` endpoint accepted any subdomain of `{{trusted_domain}}`. The following request used the made-up name `{{made_up_subdomain}}`:

```http
{{request}}
```

```http
{{response}}
```

Origins outside that domain were refused. The response `{{did_or_did_not}}` allow credentials.

`{{known_subdomain_issue_or_none}}`

## Recommendation

Replace the pattern with a list of the exact subdomains that need access. Compare the complete origin, including scheme, host, and port.

If subdomains are created automatically, check each origin against the record of active ones. Host customer content and other untrusted content on a separate domain.

## Reporting Guidance

Look for other findings on trusted subdomains. If script injection or a subdomain that can be claimed was found, refer to that finding and raise the risk.

If the trusted domain is the application's own, do not lower the risk because the session cookie uses `SameSite`. That attribute does not restrict requests between subdomains of the same site.

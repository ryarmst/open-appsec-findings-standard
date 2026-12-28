---
id: OAFS-0014
title: CORS Misconfiguration
aliases: [Overly Permissive CORS Policy]
kind: vulnerability
type: browser-protections
protocols: [document, rest, graphql, soap]
targets: [interface, interaction]
status: draft
revision: 1
concepts: [cors, cookies]
item_types: [http-endpoint, graphql-operation, soap-operation, host-or-service]
baseline_risk:
  rating: high
  assumptions: >-
    A website that should not be trusted can read a signed-in user's non-public data.
    The user must visit that website while signed in, and the browser must send the
    session.
modifiers:
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: session-not-sent-cross-site
  - id: cors-credentials-not-allowed
suggested_by:
  - all:
      cors-origin-handling: [fixed-origin, allow-list]
      cors-credentials: [allowed]
    confirm: >-
      An allowed origin is not one that the application needs to trust, such as a former
      supplier, a development host, or a domain that is no longer registered.
mappings:
  cre: ["316-272"]
  cwe:
    id: 942
    fit: exact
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

**Includes:** a Cross-Origin Resource Sharing (CORS) policy that trusts origins it should not. Use this finding when the policy fails in several ways, or for a case that no specific finding covers, such as an allow-list that still names a former supplier or a development host.

**Excludes:**

- a policy with one specific fault; use CORS Policy Reflects Any Origin, CORS Policy Allows Wildcard Origin, CORS Policy Trusts Any Subdomain, CORS Policy Trusts Null Origin, CORS Policy Trusts Lookalike Origins, or CORS Policy Trusts Unencrypted Origins
- missing authorization on the server, which CORS cannot correct
- WebSocket connections that accept any origin, because CORS does not apply to them

## Summary

The application's cross-origin policy allowed websites that should not be trusted to read its responses.

## Background

Browsers normally prevent one website from reading another website's responses. Cross-Origin Resource Sharing (CORS) lets an application make exceptions for origins it trusts. A misconfigured policy makes exceptions that are too broad.

Every trusted origin can read what the application returns to a visitor's browser. If the policy also allows credentials, this can include the signed-in user's data. An attacker who controls a trusted origin may be able to read that data when the user visits a malicious page, and may obtain values, such as anti-forgery tokens, that allow actions in the user's name.

## Technical Details

The CORS policy of `{{affected_component}}` trusted the following origins without a clear need:

| Origin | Why it should not be trusted |
| --- | --- |
| `{{origin}}` | {{reason}} |

The following request and response show one case:

```http
{{request_and_response}}
```

The response `{{did_or_did_not}}` allow credentials.

## Recommendation

Allow only the exact origins that need to read the application's responses, and only on the endpoints they use. Compare the complete origin, including scheme, host, and port, with a fixed list, and send no CORS headers when there is no match.

Allow credentials only where a trusted origin needs them. Define the policy in one place, and remove origins when they are no longer used.

Add `Vary: Origin` to responses that name an origin, so that a cache does not give one website a response prepared for another.

## Reporting Guidance

Prefer a specific finding when one fault explains the evidence. For the same evidence, report either this finding or a finding below it, never both.

Check what a trusted origin could read before rating the risk. A permissive policy on public content may not be worth reporting.

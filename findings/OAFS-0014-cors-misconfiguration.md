---
id: OAFS-0014
title: CORS Misconfiguration
aliases: [Overly Permissive CORS Policy]
kind: vulnerability
type: cross-application-attacks
tags: [cors]
protocols: [document, rest, graphql, soap]
targets: [targetScope, interface, interaction]
status: draft
revision: 1
concepts: [cors, cookies]
item_types: [http-endpoint, graphql-operation, soap-operation, host-or-service]
baseline_risk:
  rating: high
  assumptions: >-
    An origin that should not be trusted can read a signed-in user's non-public data. The
    user's browser must load a page from that origin while the user is signed in, and the
    browser must send the session.
modifiers:
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: session-not-sent-cross-site
  - id: cors-credentials-not-allowed
  - id: public-data-only
suggested_by:
  - result: review
    all:
      cors-origin-handling: [fixed-origin, allow-list]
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

**Includes:** a Cross-Origin Resource Sharing (CORS) policy that allows more than other origins need. Use this finding only for a case that no specific finding covers, such as an allow-list that still names a former supplier or a development host.

**Excludes:**

- a policy with one specific fault; use the finding below this one that describes it
- a missing `Vary` header; use CORS Response Missing Vary Header
- missing authorization on the server, which CORS cannot correct
- WebSocket connections that accept any origin, because CORS does not apply to them

## Summary

The application's cross-origin policy gave other origins more access than they needed.

## Background

Browsers normally prevent a page from one origin from reading the responses of another origin. Cross-Origin Resource Sharing (CORS) lets an application make exceptions for origins it trusts. It also decides which methods and headers those origins may use, and whether credentials are allowed. A misconfigured policy makes exceptions that are too broad.

Every trusted origin can read the responses to requests that it makes through a user's browser. If the policy also allows credentials, this can include the signed-in user's data. An attacker who controls a trusted origin may be able to read that data when the user's browser loads a page from it, and may obtain values, such as request forgery tokens, that allow actions in the user's name. Broad methods, headers, and credentials increase the harm if any trusted origin is compromised or the origin check can be bypassed.

## Technical Details

The CORS policy of `{{affected_component}}` was broader than needed in the following ways:

| Setting | Value | Why it is too broad |
| --- | --- | --- |
| {{setting}} | `{{value}}` | {{reason}} |

The following request and response show one case:

```http
{{request_and_response}}
```

The response `{{did_or_did_not}}` allow credentials.

## Recommendation

Allow only the exact origins that need to read the application's responses, and only on the endpoints they use. Compare the complete origin, including scheme, host, and port, with a fixed list, and send no CORS headers when there is no match.

Allow only the methods and headers those origins use, and allow credentials only where they are needed. Define the policy in one place, and remove origins when they are no longer used.

Add `Vary: Origin` to responses that name an origin, so that a cache does not give one origin a response prepared for another.

## Reporting Guidance

Prefer a specific finding when one fault explains the evidence. For the same evidence, report either this finding or a finding below it, never both.

Check what a trusted origin could read before rating the risk. Report a broad policy at a lower risk when the response holds only public data, because sensitive data may be added later.

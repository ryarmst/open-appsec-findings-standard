---
id: OAFS-0090
title: Application Available over Unencrypted HTTP
aliases: [Missing Transport Encryption]
kind: vulnerability
type: cryptography
targets: [targetScope, interaction]
status: draft
revision: 1
concepts: [transport-layer-security]
item_types: [http-endpoint, host-or-service]
baseline_risk:
  rating: medium
  assumptions: >-
    An attacker needs access to the network path. Users can reach pages without
    encryption, but do not send credentials there in normal use.
modifiers:
  - id: credentials-are-sent-unencrypted
    condition: In normal use, clients send passwords, session tokens, or keys without encryption.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker on the network path can take over accounts.
  - id: internal-network-only
  - id: affects-admin-users
suggested_by:
  - all:
      unencrypted-http-response: [serves-content]
    confirm: The application is meant for users and not only for a health check.
  - result: review
    all:
      unencrypted-http-response: [redirects-api-requests]
    confirm: Clients could send a token or sensitive data in the request that is redirected.
mappings:
  cre: ["636-854", "745-045"]
  cwe: {id: 319, fit: exact}
  asvs_5_0: ["12.2.1", "4.1.2"]
  wstg_4_2: [WSTG-CRYP-01, WSTG-CRYP-03]
  owasp_top10_2025: [A04]
  owasp_api_top10_2023: [API8]
  wasms: tls
references:
  - title: OWASP Transport Layer Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html
---

## Scope

**Includes:** an application that can be used over HTTP without Transport Layer Security (TLS). This covers a complete application, single pages or functions, and an API that accepts requests over HTTP and only then redirects them to HTTPS.

**Excludes:**

- pages that only redirect to HTTPS; use Missing HTTP Strict Transport Security if no policy is set
- connections between internal services
- a cookie that the browser may send without encryption although the application uses HTTPS; use Session Cookie Missing Secure Attribute

## Summary

The application could be used over an unencrypted connection.

## Background

HTTP sends requests and responses as readable text. Anyone on the network path can read and change them. Examples are the operator of a wireless network, another user of the same network, and someone who controls a router.

An attacker in this position can obtain passwords and session tokens and then use the accounts. They can also change pages, for example to add script or to replace a download. Neither the user nor the server can notice this. Even a page without sensitive data can be changed in this way.

An API that redirects from HTTP to HTTPS hides the problem. The client has already sent its token or data without encryption when it receives the redirect, and the developer may not notice, because the request succeeds in the end.

## Technical Details

The application answered requests over unencrypted HTTP at `{{url}}`:

```http
{{request_and_response}}
```

The following data was sent without encryption: `{{data_sent}}`. The application `{{was_or_was_not}}` also available over HTTPS.

## Recommendation

Serve the complete application only over HTTPS. For pages, answer requests over HTTP with a permanent redirect to HTTPS, and set HTTP Strict Transport Security (HSTS).

For APIs, refuse requests over HTTP and do not redirect them, so that a wrong configuration of a client is noticed. Revoke tokens and keys that were sent without encryption.

Change all links and settings that still use `http://`.

## Reporting Guidance

State what a user sends over the unencrypted connection in normal use. A page that is available over HTTP but that nothing links to is less likely to be used.

If the application redirects to HTTPS but accepts the data first, report that as well.

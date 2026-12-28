---
id: OAFS-0027
title: Request Forgery Token Not Bound to Session
kind: weakness
type: cross-application-attacks
protocols: [document, rest, graphql, soap]
targets: [interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0026
    reason: Both concern how the server checks a request forgery token, and a server can have both faults.
concepts: [cookies]
item_types: [http-endpoint, graphql-operation, soap-operation, ui-function]
baseline_risk:
  rating: low
  assumptions: >-
    The attacker must be able to set a cookie for the application before the forged
    request is sent.
modifiers:
  - id: token-from-any-account-accepted
    condition: A token issued to any other account is accepted, without control over the cookies of the victim.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker only needs an account of their own.
  - id: session-not-sent-cross-site
  - id: affects-admin-users
  - id: forged-action-has-little-effect
    condition: The forged request has no security effect and little or no business effect, such as a changed display setting.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The attacker gains little from the action.
suggested_by:
  - all:
      csrf-token-check: [matches-cookie-only, accepts-any-valid-token]
    confirm: No other check, such as validation of the Origin header, refuses the request.
mappings:
  cre: ["060-472"]
  cwe:
    id: 352
    fit: broader
    note: Covers every way in which a forged request can be accepted, including the absence of a token.
  asvs_5_0: ["3.5.1"]
  owasp_top10_2025: [A01]
  wasms: csrf-protection
references:
  - title: OWASP Cross-Site Request Forgery Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** a request forgery token that the server accepts although it was not issued to the current session. This covers a token taken from another session, and a token that only has to match a cookie.

**Excludes:**

- a token that can be missing or made up without changing anything else; use Request Forgery Token Not Validated
- requests that carry no token at all; use Missing Browser-Based Request Forgery Protection

## Summary

The application accepted request forgery tokens that did not belong to the user's session.

## Background

A request forgery token shows that a request came from the application's own pages. It can do this only if an attacker cannot obtain a token that works for the victim. If any genuine token is accepted, an attacker can sign in with their own account and use the token they receive.

Some applications compare the token with a cookie instead of the session. An attacker who can set cookies for the application, for example from a compromised subdomain or over an unencrypted connection, can then choose both values. In either case, a forged request passes the validation.

## Technical Details

Requests to `{{affected_endpoint}}` contained a request forgery token in `{{token_location}}`. The server accepted a token that did not belong to the session: `{{how_token_was_chosen}}`.

```http
{{request}}
```

The application `{{observed_result}}`.

## Recommendation

Bind each token to the user's session, and refuse a token that was issued to any other session. Store the expected value with the session, or create the token with a keyed hash that includes the session identifier.

If the token is compared with a cookie, do not rely on the match alone. Sign the value together with the session identifier, and give the cookie the `__Host-` prefix so that other subdomains cannot set it.

## Reporting Guidance

State what an attacker needs. A token from any account is easier to obtain than control over the victim's cookies, so the two cases often have different risks.

If the token travels with a matching cookie, both must be exchanged to show that a token from another session is accepted.

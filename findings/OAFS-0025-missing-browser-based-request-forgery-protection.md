---
id: OAFS-0025
title: Missing Browser-Based Request Forgery Protection
aliases: [Cross-Site Request Forgery, CSRF, Browser-Based Request Forgery]
kind: vulnerability
type: cross-application-attack-protection
protocols: [document, rest, graphql, soap]
targets: [interface, interaction]
status: draft
revision: 1
concepts: [cookies]
item_types: [http-endpoint, graphql-operation, soap-operation, ui-function]
baseline_risk:
  rating: medium
  assumptions: >-
    The forged request changes data that matters to the user, but does not give the attacker control of the account. The browser sends the session with cross-site requests.
modifiers:
  - id: session-not-sent-cross-site
  - id: affects-admin-users
  - id: grants-account-control
    condition: The forged request can lead to control of an account, for example by changing its email address or adding a user.
    direction: raises
    affects: [impact]
    strength: major
    reason: The attacker gains lasting access and not only one action.
  - id: forged-action-has-little-effect
    condition: The forged request changes nothing important, such as a display setting.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The user can easily notice and reverse the change.
suggested_by:
  - all:
      csrf-token-check: [no-token]
      session-cookie-samesite: [absent, none]
    confirm: No other check, such as a required custom header, refuses the request.
  - result: review
    all:
      csrf-token-check: [no-token]
    unless:
      session-cookie-samesite: [absent, none]
    confirm: >-
      The session is a cookie or another credential that the browser adds itself, and no
      other check, such as a required custom header, refuses the request.
mappings:
  cre: ["060-472"]
  cwe: {id: 352, fit: exact}
  asvs_5_0: ["3.5.1"]
  owasp_top10_2025: [A01]
  wasms: csrf-protection
references:
  - title: OWASP Cross-Site Request Forgery Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** requests that change data or perform an action, are authenticated by credentials that the browser adds itself, and are accepted without any check that the application's own pages sent them.

**Excludes:**

- a token that is sent but not checked properly; use Request Forgery Token Not Validated
- a token that is accepted from another session; use Request Forgery Token Not Bound to Session
- requests authenticated only by a token that the application's own script adds, because another origin cannot add it
- reading data from another origin; see the findings on Cross-Origin Resource Sharing (CORS)

## Summary

The application did not check that requests to change data came from its own pages.

## Background

Browsers add cookies and some other credentials to requests automatically, even when a page from another origin causes the request. The application therefore cannot tell from the credentials alone whether the user meant to act.

An attacker can use this by placing a request in a page that a signed-in user visits. The application treats it as the user's own request. This is browser-based request forgery, commonly known as cross-site request forgery (CSRF). The attacker cannot see the response, but can change whatever the user may change, such as contact details, permissions, or orders.

Browsers limit some of these requests through the `SameSite` cookie attribute. The limit does not cover requests from other subdomains of the same site, and browsers differ when the attribute is not set.

## Technical Details

The request to `{{affected_endpoint}}` performed the following action: `{{action}}`. It contained no value that a page from another origin could not know or send, and the application did not check where it came from.

The following request was sent by a page on `{{test_origin}}` while a user was signed in:

```http
{{request}}
```

The application `{{observed_result}}`.

The `SameSite` attribute of the session cookie was `{{samesite_value}}`.

## Recommendation

Verify on the server that every request that changes data comes from the application itself. Use the protection built into the framework where there is one.

A common method is a random token that is tied to the user's session and required in each such request. For requests sent by script, the server can instead require a custom header, provided that the CORS policy does not let untrusted origins send it. The server can also check the `Origin` or `Sec-Fetch-Site` request header.

Set `SameSite` to `Lax` or `Strict` on session cookies as a second layer. Do not change data in response to `GET` requests.

## Reporting Guidance

Confirm the result with a request from another origin in a current browser. A missing token alone does not prove the issue, because another check may apply.

If only `SameSite` prevents the request, report the finding at a lower risk. The application then depends on a single browser feature that does not separate subdomains.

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
    The forged request changes data, but does not give the attacker control of the
    account. The server relies on a cookie that the browser sends with cross-site
    requests.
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
    condition: The forged request has no security effect and little or no business effect, such as a changed display setting.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The attacker gains little from the action.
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
      The server accepts the request because of something a victim's browser provides
      automatically, such as a cookie or its IP address, or without authentication. No
      other check, such as a required custom header, refuses it.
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

**Includes:** requests that change data or perform an action, and that the server accepts without verifying that they originated from a trusted or intended workflow. This applies to every request method and to every basis on which the server accepts the request, for example:

- credentials that the browser attaches automatically, such as cookies, HTTP authentication, or client certificates
- the network location of the browser, such as an IP address allow-list
- no authentication, as with a sign-in form that can sign the victim in to the attacker's account

**Excludes:**

- a token that is sent but not validated; use Request Forgery Token Not Validated
- a token that is accepted from another session; use Request Forgery Token Not Bound to Session
- requests that need a secret which the browser does not attach automatically, such as a bearer token added by script
- requests that an attacker can send directly with the same effect, without the browser of a victim
- reading data from another origin; see the findings on Cross-Origin Resource Sharing (CORS)

## Summary

The application did not verify that requests originated from a trusted or intended workflow.

## Background

Browsers send requests that other origins cause, for example through links, forms, images, redirects, and scripts. They attach cookies and some other credentials automatically, and the requests come from the network location of the user. A valid session or a permitted IP address therefore does not show that the user intended the request.

An attacker can use this to make a victim's browser send a request that the application accepts. If the request needs only a URL, a link in an email or an image in another application can be enough. Other requests need a page that submits a form or runs a script. This is browser-based request forgery, commonly known as cross-site request forgery (CSRF).

The attacker can usually not read the response, but the action still takes effect. Depending on the function, an attacker may be able to change account details or permissions, start transactions, or sign the victim in to an account that the attacker controls.

The `SameSite` cookie attribute prevents some of these requests from carrying a cookie. It does not cover requests from other origins on the same site, such as other subdomains. The value `Lax` still allows the cookie when a link opens a page with `GET`. The attribute has no effect if the server does not rely on a cookie.

## Technical Details

The request to `{{affected_endpoint}}` performed the following action: `{{action}}`. The server accepted it based on `{{basis_for_accepting}}` and did not verify where it originated.

A browser sent the following request, which was caused by `{{request_source}}` and not by the application's own workflow:

```http
{{request}}
```

The application `{{observed_result}}`.

The relevant cookie had the `SameSite` value `{{samesite_value}}`.

## Recommendation

Verify on the server that every request that changes data or performs an action originated from the intended workflow. Use the protection built into the framework where there is one.

A common method is a random token that is bound to the user's session and required in each such request. For requests sent by script, the server can instead require a custom header, provided that the CORS policy does not let untrusted origins send it. The server can also check the `Origin` or `Sec-Fetch-Site` request header.

Apply the protection to sign-in requests and to functions that rely on network location as well. Do not change data in response to `GET` requests. Set `SameSite` to `Lax` or `Strict` on session cookies as a second layer.

## Reporting Guidance

Confirm the result in a current browser, with a request that another origin or a link outside the application caused. A missing token alone does not prove the issue, because another check may apply.

If only `SameSite` prevents the request, report the finding at a lower risk. The application then depends on a single browser feature that does not separate subdomains. Remove the sentence about `SameSite` if the server does not rely on a cookie.

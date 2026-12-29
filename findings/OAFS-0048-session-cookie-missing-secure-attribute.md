---
id: OAFS-0048
title: Session Cookie Missing Secure Attribute
kind: missing-defense
type: session-management
tags: [cookies]
targets: [authScheme, interaction]
status: draft
revision: 1
concepts: [cookies]
item_types: [cookie-or-header]
baseline_risk:
  rating: medium
  assumptions: >-
    The cookie identifies a signed-in session of an ordinary user. The attacker must have
    access to the user's network path, and HSTS does not cover the host.
modifiers:
  - id: affects-admin-users
  - id: browser-requires-encryption
    condition: HTTP Strict Transport Security (HSTS) already makes browsers refuse unencrypted connections to every host that receives the cookie.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: Browsers do not send the unencrypted request that would expose the cookie.
  - id: session-bound-to-device
    condition: The session cannot be used from another device, for example because it is bound to a key that the browser does not reveal.
    direction: lowers
    affects: [impact]
    strength: major
    reason: A disclosed token has little use.
mappings:
  cre: ["688-081"]
  cwe: {id: 614, fit: exact}
  asvs_5_0: ["3.3.1"]
  owasp_top10_2025: [A02]
  wasms: cookie-attributes
references:
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
  - title: Set-Cookie header (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie
---

## Scope

**Includes:** cookies that identify or authenticate a session and are set without `Secure`.

**Excludes:**

- an application that can be used over unencrypted HTTP; use Application Available over Unencrypted HTTP
- cookies that hold no sensitive value
- other missing cookie attributes, such as `HttpOnly` and `SameSite`

## Summary

The application set a session cookie without the Secure attribute, so browsers could send it over an unencrypted connection.

## Background

The `Secure` attribute tells the browser to send a cookie only over HTTPS. Without it, the browser also attaches the cookie to unencrypted HTTP requests to the same host. This can happen even if the application redirects HTTP to HTTPS, because the first request is sent before the redirect.

An attacker with access to the network path can read the session token from such a request and use the session. The attacker does not have to wait for the user to make one, because a page or resource that the attacker controls can cause it. The attribute also prevents pages loaded over HTTP from overwriting the cookie in current browsers.

## Technical Details

The application set the `{{cookie_name}}` cookie without the `Secure` attribute in the response from `{{affected_endpoint}}`:

```http
{{set_cookie_header}}
```

The cookie identified the user's session. This was confirmed by `{{confirmation_method}}`.

HTTP Strict Transport Security (HSTS) `{{did_or_did_not_cover}}` the host.

## Recommendation

Set the `Secure` attribute on every cookie that identifies or authenticates a session. Most frameworks provide a setting that applies it to all session cookies.

Give the cookie the `__Host-` prefix where possible. Browsers then reject it unless `Secure` is set and the cookie is limited to the host that set it. Use the `__Secure-` prefix if other hosts must receive the cookie.

## Reporting Guidance

Confirm that the cookie controls the session, for example by removing it and checking that the user is signed out.

Report the finding even if the server does not answer on port 80. An attacker on the network path can still answer in its place. HSTS lowers the risk, but its settings expire and can be removed.

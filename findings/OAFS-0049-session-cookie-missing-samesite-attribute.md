---
id: OAFS-0049
title: Session Cookie Missing SameSite Attribute
kind: missing-defense
type: session-management
tags: [cookies]
targets: [authScheme, interaction]
status: draft
revision: 1
concepts: [cookies]
item_types: [cookie-or-header]
baseline_risk:
  rating: low
  assumptions: >-
    The cookie identifies a signed-in session of an ordinary user, and no attack that
    depends on the cookie being sent across sites has been confirmed.
modifiers:
  - id: affects-admin-users
  - id: cross-site-attack-confirmed
    condition: An attack that depends on the cookie being sent with cross-site requests has been confirmed, such as request forgery.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: The missing layer would have prevented or limited the attack.
suggested_by:
  - all:
      session-cookie-samesite: [absent]
    confirm: The cookie identifies or authenticates a session.
mappings:
  cre: ["342-055"]
  cwe:
    id: 1275
    fit: broader
    note: Also covers a SameSite value that is set but too permissive.
  asvs_5_0: ["3.3.2"]
  owasp_top10_2025: [A01]
  wasms: cookie-attributes
references:
  - title: Set-Cookie header (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## Scope

**Includes:** cookies that identify or authenticate a session and are set without `SameSite`, or with a value that browsers do not recognize.

**Excludes:**

- a cookie that sets the value `None`; use Session Cookie SameSite Attribute Set to None
- requests that can be forged; use Missing Browser-Based Request Forgery Protection
- other missing cookie attributes, such as `Secure` and `HttpOnly`

## Summary

The application set a session cookie without the SameSite attribute, so each browser decided when to send it with cross-site requests.

## Background

The `SameSite` attribute states whether the browser may attach a cookie to requests that another site causes. The value `Strict` prevents this. The value `Lax` allows it only when the user navigates to the application with a method such as `GET`.

If the attribute is missing, the result depends on the browser. Some browsers treat the cookie as `Lax`, although with an exception for recently set cookies. Others attach it to every cross-site request. The application then has no reliable second layer against attacks that depend on the user's session being sent, such as request forgery, framing, and cross-site leaks.

## Technical Details

The application set the `{{cookie_name}}` cookie without a valid `SameSite` attribute in the response from `{{affected_endpoint}}`:

```http
{{set_cookie_header}}
```

The cookie identified the user's session. This was confirmed by `{{confirmation_method}}`.

## Recommendation

Set `SameSite` explicitly on every cookie that identifies or authenticates a session. Use `Strict` if users do not need to arrive with an active session from links on other sites, and `Lax` otherwise.

Keep the protection against request forgery on the server. `SameSite` does not cover requests from other origins on the same site, such as other subdomains.

## Reporting Guidance

Confirm that the cookie controls the session, for example by removing it and checking that the user is signed out.

If a request can also be forged, report that separately, and rate the consequence there. This finding covers only the missing layer.

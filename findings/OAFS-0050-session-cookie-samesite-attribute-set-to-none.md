---
id: OAFS-0050
title: Session Cookie SameSite Attribute Set to None
kind: weakness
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
      session-cookie-samesite: [none]
    confirm: The application does not need the cookie in cross-site requests.
mappings:
  cre: ["342-055"]
  cwe:
    id: 1275
    fit: broader
    note: Also covers a SameSite attribute that is missing.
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

**Includes:** cookies that identify or authenticate a session and set `SameSite=None`, where the application does not need the cookie in cross-site requests, or where fewer cookies could serve that need.

**Excludes:**

- a cookie without the attribute; use Session Cookie Missing SameSite Attribute
- an application that needs the cookie across sites, for example because it is embedded in the pages of customers, and that uses a separate cookie for this
- requests that can be forged; use Missing Browser-Based Request Forgery Protection

## Summary

The application told browsers to send its session cookie with all cross-site requests, although it did not need this.

## Background

The `SameSite` attribute states whether the browser may attach a cookie to requests that another site causes. The value `None` allows this for every request. It is meant for functions that work inside the pages of another site, such as an embedded payment form.

For other applications, the value removes a layer of protection that many browsers now apply by default. Any site can then cause requests that carry the user's session. This supports attacks such as request forgery, framing, and cross-site leaks, and makes a fault in the application's cross-origin policy more serious.

## Technical Details

The application set the `{{cookie_name}}` cookie with `SameSite=None` in the response from `{{affected_endpoint}}`:

```http
{{set_cookie_header}}
```

The cookie identified the user's session. The application did not need it in cross-site requests because `{{reason}}`.

## Recommendation

Set `SameSite` to `Strict` or `Lax` on the session cookie. If one function needs a cookie in cross-site requests, issue a separate cookie for it that grants access only to that function.

Keep the protection against request forgery on the server. It is the main defense wherever `SameSite=None` is required.

## Reporting Guidance

Ask the client whether the application is embedded in other sites or takes part in a sign-in process that posts data across sites. These are common reasons for the value.

Some browsers block cookies in embedded cross-site content whatever their attributes. The cookie can still be sent when the user navigates from another site, so do not treat this as a fix.

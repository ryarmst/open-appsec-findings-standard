---
id: OAFS-0006
title: Session Cookie Missing HttpOnly Attribute
kind: missing-defense
type: session-management
tags: [cookies]
targets: [authScheme, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0007
    reason: Each limits what injected script can do, so check for both.
concepts: [cookies]
item_types: [cookie-or-header]
baseline_risk:
  rating: low
  assumptions: >-
    The cookie identifies a signed-in session of an ordinary user, and no script injection
    issue has been confirmed.
modifiers:
  - id: script-injection-confirmed
  - id: affects-admin-users
  - id: session-bound-to-device
    condition: The session cannot be used from another device, for example because it is bound to a key that the browser does not reveal.
    direction: lowers
    affects: [impact]
    strength: major
    reason: A stolen cookie value has little use.
suggested_by:
  - all: {session-cookie-httponly: [absent]}
    confirm: Scripts have no need to read the cookie.
mappings:
  cre: ["804-220"]
  cwe: {id: 1004, fit: exact}
  asvs_5_0: ["3.3.4"]
  owasp_top10_2025: [A02]
  wasms: cookie-attributes
references:
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## Scope

**Includes:** cookies that identify or authenticate a session and are set without `HttpOnly`.

**Excludes:**

- cookies that scripts must read by design, such as some request forgery tokens and display preferences
- session tokens kept in browser storage; use Sensitive Data in Browser Storage or a finding below it
- other missing cookie attributes, such as `Secure` and `SameSite`

## Summary

The application set a session cookie without the HttpOnly attribute, so scripts in the page could read its value.

## Background

The `HttpOnly` attribute tells the browser not to reveal a cookie to scripts. Session cookies rarely need to be read by scripts, because the browser sends them automatically.

Without the attribute, a script injection flaw anywhere in the cookie's scope can be used to copy the session token. The attacker can then use the session from another device, even after the victim closes the page. The attribute does not prevent script injection, and injected script can still send requests from the victim's browser. It prevents script from reading the session token directly.

## Technical Details

The application set the `{{cookie_name}}` cookie without the `HttpOnly` attribute in the response from `{{affected_endpoint}}`:

```http
{{set_cookie_header}}
```

The cookie identified the user's session. This was confirmed by `{{confirmation_method}}`.

## Recommendation

Set the `HttpOnly` attribute on every cookie that identifies or authenticates a session. Most frameworks provide a setting that applies it to all session cookies.

If a script currently reads the cookie, change the design so that the script does not need the token.

## Reporting Guidance

Confirm that the cookie controls the session, for example by removing it and checking that the user is signed out. Do not report cookies that hold no sensitive value.

If script injection is confirmed, describe the combined effect in the injection finding.

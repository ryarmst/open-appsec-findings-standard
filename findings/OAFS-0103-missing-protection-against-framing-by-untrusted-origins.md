---
id: OAFS-0103
title: Missing Protection Against Framing by Untrusted Origins
aliases: [Clickjacking, UI Redressing]
kind: missing-defense
type: cross-application-attacks
tags: [csp]
protocols: [document]
targets: [interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0025
    reason: Both let another origin cause an action of a signed-in user. Request forgery protection does not stop clicks in the real page.
concepts: [content-security-policy]
item_types: [ui-function, http-endpoint]
baseline_risk:
  rating: low
  assumptions: >-
    Signed-in users can perform actions in the pages, and browsers send the session to a
    frame on another site. No action with a serious effect needs only a few clicks.
modifiers:
  - id: few-clicks-have-serious-effect
    condition: A few clicks are enough for an action with a serious effect, such as granting access or deleting data.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can cause serious harm with a single visit.
  - id: session-not-sent-cross-site
  - id: affects-admin-users
  - id: page-offers-no-actions
    condition: The pages contain no actions and no input, with or without a session.
    direction: lowers
    affects: [impact]
    strength: major
    reason: Clicks in the page have no useful effect for an attacker.
suggested_by:
  - all:
      framing-policy: [any-origin]
    confirm: The page is not meant to be displayed in any origin.
mappings:
  cre: ["480-071"]
  cwe: {id: 1021, fit: exact}
  asvs_5_0: ["3.4.6"]
  owasp_top10_2025: [A06]
  wasms: security-headers
references:
  - title: OWASP Clickjacking Defense Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html
  - title: CSP frame-ancestors directive (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors
---

## Scope

**Includes:** a page that any origin can display in a frame. This covers a missing policy and a policy without effect. Examples are a `frame-ancestors` directive that allows every origin or is set only in a `meta` element, a report-only policy, and an `X-Frame-Options` header with the outdated value `ALLOW-FROM`.

**Excludes:**

- pages that are meant to be displayed in any origin, such as a public map
- pages protected only by a valid `X-Frame-Options` header, which current browsers still follow
- responses that contain only data for a program; use API Response Missing Browser Rendering Protection
- which content a page itself may load; use Web Page Missing Content Security Policy or Content Security Policy Too Permissive

## Summary

The application allowed any origin to display its pages in a frame.

## Background

A page can display another page inside a frame. The user interacts with the framed page directly, and the browser may send the user's session with it.

A page on a malicious origin can make the frame transparent and place it over something harmless, such as a button in a game. The user believes that they click the button, but actually clicks in the framed page. In this way, an attacker can make a signed-in user carry out an action. A request forgery token does not help, because the request comes from the real page. This is commonly called clickjacking.

The `frame-ancestors` directive of a Content Security Policy (CSP) tells the browser which origins may display the page. The older `X-Frame-Options` header does something similar. If a policy with `frame-ancestors` is present, browsers ignore the older header.

Browsers do not send cookies with the attribute `SameSite=Lax` or `SameSite=Strict` to a frame on another site. The page then appears as it does without a session. This limits the attack but does not cover origins on the same site.

## Technical Details

The following pages could be displayed in a frame on an unrelated origin:

| Page | Header |
| --- | --- |
| `{{affected_page}}` | `{{header_or_missing}}` |

The session `{{was_or_was_not}}` sent to the frame. A user can perform the following actions there with clicks alone: `{{actions}}`.

## Recommendation

Send the following header with every page, including error pages:

```http
Content-Security-Policy: frame-ancestors 'none'
```

If the page already has a policy, add the directive to it. Use `'self'` if the application displays its own pages in frames, or name each origin that needs to do so.

Set the directive in the header. Browsers ignore it in a `meta` element, and `default-src` does not cover it. Do not rely on script that detects a frame, because the outer page can prevent script from running in the frame.

Set the `SameSite` attribute on session cookies as a further layer.

## Reporting Guidance

Report one finding for the application, and list the pages with the most important actions. State what a user could be tricked into doing, or that no such action is known.

Confirm the result in a current browser. A header can be present and still have no effect.

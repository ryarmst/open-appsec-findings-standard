---
id: OAFS-0051
title: Session Cookie Scope Too Broad
kind: exposure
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
    The cookie identifies a signed-in session of an ordinary user. The same organization
    operates every host that receives it, and no flaw in those hosts is known.
modifiers:
  - id: affects-admin-users
  - id: receiving-host-is-less-trusted
    condition: Another organization, or users themselves, control content or software on a host that receives the cookie.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: Someone outside the team can already read the token.
  - id: subdomain-can-be-controlled
    condition: An attacker can already control a host that receives the cookie, for example through script injection or an abandoned DNS record.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: The remaining condition for an attack is met.
  - id: session-bound-to-device
    condition: The session cannot be used from another device, for example because it is bound to a key that the browser does not reveal.
    direction: lowers
    affects: [impact]
    strength: major
    reason: A disclosed token has little use.
mappings:
  cre: ["705-182", "232-034"]
  cwe:
    none: >-
      No entry describes a cookie that is sent to more hosts than need it.
  asvs_5_0: ["3.3.3"]
  owasp_top10_2025: [A02]
  wasms: cookie-attributes
references:
  - title: Set-Cookie header (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## Scope

**Includes:** cookies that identify or authenticate a session and are sent to hosts that do not need them, usually because the `Domain` attribute names a parent domain.

**Excludes:**

- a cookie sent over unencrypted connections; use Session Cookie Missing Secure Attribute
- a cookie that several hosts need for a shared sign-in, if it is limited to the smallest domain that contains them
- a flaw in another host that receives the cookie, which is a separate finding

## Summary

The application's session cookie was sent to hosts that did not need it.

## Background

A cookie set without a `Domain` attribute is sent only to the host that set it. If the attribute names a domain, the browser also sends the cookie to every subdomain of it. This includes hosts run by other teams or suppliers, and hosts that are created later.

Each host that receives the session token can use the session. The application is then only as secure as the weakest of these hosts. An attacker who controls one of them can read the token from incoming requests, and the `HttpOnly` attribute does not prevent this.

## Technical Details

The application at `{{application_host}}` set the `{{cookie_name}}` cookie with a scope that included other hosts:

```http
{{set_cookie_header}}
```

Browsers therefore sent the session token to other hosts, such as `{{other_hosts}}`. These did not need it because `{{reason}}`.

## Recommendation

Remove the `Domain` attribute so that the browser sends the cookie only to the host that set it. Give the cookie the `__Host-` prefix, which makes browsers reject it if the attribute is present.

If several applications share a sign-in, let each one have its own session, and use a sign-in service to establish them.

Do not rely on the `Path` attribute to separate applications on one host. Pages under one path can often reach content under another, because both have the same origin.

## Reporting Guidance

Name the hosts that receive the cookie and who operates them, where this is known. The risk depends mainly on the least trusted one.

Look for other findings on those hosts. Script injection, an abandoned DNS record, or a hosted third-party service raises the risk.

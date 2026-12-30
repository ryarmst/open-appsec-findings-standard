---
id: OAFS-0007
title: Web Page Missing Content Security Policy
kind: missing-defense
type: injection
tags: [csp]
protocols: [document]
targets: [interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0008
    reason: Both use CSP, but pages and API responses need different policies.
concepts: [content-security-policy]
item_types: [http-endpoint, cookie-or-header]
baseline_risk:
  rating: low
  assumptions: >-
    The pages belong to an application with signed-in users, and no script injection issue
    has been confirmed.
modifiers:
  - id: script-injection-confirmed
  - id: affects-admin-users
  - id: page-is-static
    condition: The origin serves only static public content and has no signed-in users.
    direction: lowers
    affects: [likelihood, impact]
    strength: major
    reason: There is little opportunity for injection and little to gain from it.
suggested_by:
  - all: {content-security-policy: [absent, report-only]}
    confirm: The response is meant to be displayed as a web page.
mappings:
  cre: ["257-668"]
  cwe:
    none: >-
      The usual choice, CWE-693, is a pillar that MITRE discourages for mapping, and
      CWE-1021 covers only framing.
  asvs_5_0: ["3.4.3"]
  wstg_4_2: {none: No test covers a content security policy.}
  owasp_top10_2025: [A02]
  wasms: security-headers
references:
  - title: Content Security Policy guide (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP
---

## Scope

**Includes:** responses that a browser is meant to display as a page and that have no enforced Content Security Policy (CSP). A report-only policy does not count as enforced.

**Excludes:**

- a policy that is enforced but too permissive; use Content Security Policy Too Permissive
- script injection itself; use the cross-site scripting finding that fits
- responses meant to be read as data; use API Response Missing Browser Rendering Protection

## Summary

The application served web pages without an enforced Content Security Policy, which removed a layer of protection against script injection and other browser-based attacks.

## Background

A CSP restricts the scripts and other content that a page may load and run. Applications should prevent script injection by handling untrusted input safely. A CSP limits the damage when that handling fails. It can also restrict which origins may frame a page and where its forms may send data.

Without a policy, the browser runs any script that reaches the page. An attacker who finds an injection flaw can then act as the affected user, read the page's content, and send data to other origins. The missing policy does not create such a flaw.

## Technical Details

The application did not send an enforced `Content-Security-Policy` header with the pages reviewed. For example, `{{affected_page}}` returned these headers:

```http
{{response_headers}}
```

The pages `{{did_or_did_not}}` define a policy in a `<meta>` element. `{{number_reviewed}}` pages were reviewed.

## Recommendation

Send an enforced Content Security Policy with every web page. Base it on nonces or hashes so that only approved scripts run. For example:

```http
Content-Security-Policy: script-src 'nonce-{RANDOM}'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'
```

Generate a new, unpredictable nonce for each response. Change `frame-ancestors` if other origins must display the page in a frame.

Deploy the policy with the `Content-Security-Policy-Report-Only` header first, correct the scripts that it reports, and then enforce it.

## Reporting Guidance

Check several page types, including error and sign-in pages, because different components may set headers.

Report one finding for the application and list representative pages. Do not report each page separately.

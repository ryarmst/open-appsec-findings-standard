---
id: OAFS-0008
title: API Response Missing Browser Rendering Protection
kind: missing-defense
type: injection
tags: [csp]
protocols: [rest, graphql, soap]
targets: [interface, interaction]
status: draft
revision: 1
concepts: [content-security-policy]
item_types: [http-endpoint, graphql-operation, soap-operation, cookie-or-header]
baseline_risk:
  rating: low
  assumptions: >-
    Responses include some content from users, share an origin with an application that
    has signed-in users, and declare a data type such as JSON. A victim's browser must
    open the response directly, for example through a link.
modifiers:
  - id: affects-admin-users
  - id: response-renders-as-page
    condition: A browser displays a response that contains untrusted content as HTML or another active type.
    direction: raises
    affects: [likelihood, impact]
    strength: major
    reason: Script injection is likely and should be reported as its own finding.
  - id: origin-has-no-users
    condition: The API has its own origin that holds no session or other browser state.
    direction: lowers
    affects: [impact]
    strength: major
    reason: Content that runs in that origin has little to reach.
mappings:
  cre: ["736-237"]
  cwe:
    id: 436
    fit: broader
    note: Covers any case where two components interpret the same data differently.
  asvs_5_0: ["3.2.1"]
  owasp_top10_2025: [A02]
  owasp_api_top10_2023: [API8]
  wasms: security-headers
references:
  - title: OWASP REST Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html
  - title: X-Content-Type-Options header (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options
---

## Scope

**Includes:** responses meant to be read as data that do nothing to stop a browser from displaying them as a document when they are opened directly.

**Excludes:**

- confirmed script injection through an API response; use the cross-site scripting finding that fits
- responses meant to be displayed as pages; use Web Page Missing Content Security Policy
- APIs that browsers cannot reach

## Summary

API responses did not include controls that prevent a browser from displaying them as a document when opened directly.

## Background

An Application Programming Interface (API) returns data for a program to process. A browser can still open the same URL directly, for example through a link, a redirect, or a frame. It then decides how to display the response from its headers and, in some cases, its content.

If the response contains untrusted content and the browser treats it as a document, that content may run as script in the API's origin. A correct content type is the main protection. Additional headers prevent script from running if the content type is missing or wrong. Policies written for web pages are a poor fit, because an API response has no scripts or styles to permit.

## Technical Details

Responses from the API did not include a control that prevents display as a document. For example, `{{affected_endpoint}}` returned these headers when opened directly in a browser:

```http
{{response_headers}}
```

The response declared the `{{content_type}}` content type. It `{{did_or_did_not}}` contain content supplied by users.

## Recommendation

Prevent browsers from displaying API responses as active documents. Send these headers with every API response:

```http
Content-Type: application/json
X-Content-Type-Options: nosniff
Content-Security-Policy: sandbox; default-src 'none'; frame-ancestors 'none'
```

Set `Content-Type` to match the data actually returned. Where responses are never meant to be opened directly, `Content-Disposition: attachment` makes the browser download them instead.

These headers do not affect programs that read the response as data, including scripts that use `fetch`.

## Reporting Guidance

Confirm that a browser can reach the endpoint directly. An endpoint that needs a custom header, such as a bearer token, cannot be opened directly by a browser, so the finding usually does not apply.

If untrusted content does run, report script injection and reference this finding.

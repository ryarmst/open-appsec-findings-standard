---
id: OAFS-0067
title: Missing Content Type Sniffing Protection
kind: missing-defense
type: injection
targets: [interface, interaction, observation]
status: draft
revision: 1
related:
  - id: OAFS-0008
    reason: Both keep a browser from treating a response as something that it is not.
item_types: [http-endpoint, cookie-or-header]
baseline_risk:
  rating: low
  assumptions: >-
    The affected responses declare the correct content type and contain no content from
    users.
modifiers:
  - id: serves-user-content
    condition: The affected responses contain files or data that users supply.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker can choose content that a browser treats as something else.
  - id: content-type-missing-or-wrong
    condition: Some affected responses have a missing or incorrect content type.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: Browsers are then more likely to guess.
  - id: origin-has-little-to-protect
suggested_by:
  - all:
      content-type-options: [absent]
    confirm: The header is missing in the response that reaches the browser, after all proxies.
mappings:
  cre: ["065-388"]
  cwe:
    none: >-
      The usual choice, CWE-693, is a pillar that MITRE discourages for mapping, and no
      entry describes content type sniffing.
  asvs_5_0: ["3.4.4"]
  wstg_4_2: {none: No test covers this header.}
  owasp_top10_2025: [A02]
  wasms: security-headers
references:
  - title: X-Content-Type-Options header (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options
---

## Scope

**Includes:** responses without an `X-Content-Type-Options` header with the value `nosniff`. It applies to pages, scripts, styles, data, and files, because a browser can treat each of them as something else.

**Excludes:**

- a missing or wrong `Content-Type` header, which is a separate flaw
- script that does run because of a wrong type; use the cross-site scripting finding that fits
- the wider protection of API responses against display as a page; use API Response Missing Browser Rendering Protection

## Summary

The application did not tell browsers to follow the declared content type of its responses.

## Background

The `Content-Type` header states what a response contains. If the header is missing or does not match the use of the response, browsers may guess the type from the content or ignore a mismatch. This is called content type sniffing.

An attacker who can place content in a response can use this. For example, a file that the application stores as plain text can load as a script on a page, even if the page trusts only scripts from its own origin. A response without a declared type can be displayed as a page and run script.

With the value `nosniff`, browsers refuse scripts and styles with the wrong type, and do not guess the type of a document. The header adds a layer. It does not replace a correct content type.

## Technical Details

Responses from `{{affected_components}}` did not contain the header. For example, `{{affected_endpoint}}` returned these headers:

```http
{{response_headers}}
```

`{{number_reviewed}}` responses were reviewed, and `{{number_affected}}` lacked the header. The application `{{did_or_did_not}}` serve content supplied by users from the same origin.

## Recommendation

Send this header with every response:

```http
X-Content-Type-Options: nosniff
```

Set it in one shared place, such as the web server or gateway, so that it also covers error pages and static files. Declare the correct `Content-Type` for every response, including the character encoding for text. Check before release that all scripts and styles have the right type, because browsers will refuse the others.

## Reporting Guidance

Check different kinds of response, such as pages, static files, downloads, and errors. Different components often serve them.

Report one finding for the application and list representative responses.

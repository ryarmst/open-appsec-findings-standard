---
id: OAFS-0062
title: Reflected Cross-Site Scripting
aliases: [Reflected XSS]
kind: vulnerability
type: injection
targets: [interface, interaction, observation]
status: draft
revision: 1
concepts: [cross-site-scripting]
item_types: [http-endpoint, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    A user must open a link or visit a page of the attacker. The script can then act as an
    ordinary signed-in user.
modifiers:
  - id: affects-admin-users
  - id: policy-blocks-injected-script
  - id: origin-has-little-to-protect
  - id: request-needs-unusual-conditions
    condition: The request cannot be caused from another origin, or needs a value that the attacker cannot know, such as a request forgery token.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: An attacker has no practical way to make the user send it.
mappings:
  cre: ["366-835"]
  cwe:
    id: 79
    fit: broader
    note: Covers every form of cross-site scripting.
  asvs_5_0: ["1.2.1", "1.2.2", "1.2.3"]
  owasp_top10_2025: [A05]
  wasms: xss
references:
  - title: OWASP Cross Site Scripting Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** input from a request that the server places in the response to the same request, in a way that lets it run as script. The input can come from any part of the request. The response can be a page, an error message, or data that a browser displays as a page.

**Excludes:**

- input that was saved and appears in a later response; use Stored Cross-Site Scripting
- input that code in the browser adds to the page; use DOM-Based Cross-Site Scripting
- markup that cannot run script; use HTML Injection

## Summary

The application included input from a request in its response without suitable encoding, which allowed the input to run as script in the user's browser.

## Background

In reflected cross-site scripting (XSS), the script is part of the request, and the server returns it in the response. The browser runs it as part of the page.

An attacker must cause the user's browser to send the request. This can be done with a link, or with a page on another origin that submits a form or redirects the browser. The script can then use the application as the affected user. It can read and change what that user can access, or display false content under the genuine URL.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` was included in the response within `{{context}}`. The application `{{encoding_applied}}`. The following request contained script:

```http
{{request}}
```

The response contained the script unchanged:

```http
{{response}}
```

The script ran in `{{browser}}` in the origin `{{origin}}`.

## Recommendation

Encode untrusted input for the exact place where it appears, at the moment it is written to the page. Use a template system that does this by default, and review every place where the default is turned off.

Some places cannot be made safe by encoding for HTML alone. Do not place input directly in script or event handler attributes. Pass it to script as data instead. For links, permit only expected schemes, such as `https`.

Send data responses with the correct content type, so that browsers do not display them as pages. Validate input where its format is known. Add an effective Content Security Policy as a further layer, but not as the only protection.

## Reporting Guidance

Show that the script runs in a current browser. Input that appears unencoded in a response does not prove it, because the content type or the context can prevent it.

State the context, such as an element, attribute, or script string, because it decides the fix. If one shared component causes several affected pages, list them as items of one finding.

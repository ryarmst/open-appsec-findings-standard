---
id: OAFS-0063
title: Stored Cross-Site Scripting
aliases: [Stored XSS, Persistent Cross-Site Scripting]
kind: vulnerability
type: injection
targets: [interface, interaction, observation]
status: draft
revision: 1
related:
  - id: OAFS-0062
    reason: Both run untrusted input as script. The difference is whether the server saves the input first.
concepts: [cross-site-scripting]
item_types: [http-endpoint, graphql-operation, ui-function, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    An ordinary user can save script that runs for other ordinary users in normal use.
modifiers:
  - id: affects-admin-users
  - id: policy-blocks-injected-script
  - id: origin-has-little-to-protect
  - id: crosses-tenant-boundary
  - id: requires-admin-privileges
  - id: only-author-sees-input
    condition: Only the user who saved the input can view it.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: An attacker would first need access to the account of the affected user.
mappings:
  cre: ["366-835", "542-445"]
  cwe:
    id: 79
    fit: broader
    note: Covers every form of cross-site scripting.
  asvs_5_0: ["1.2.1", "1.2.2", "1.2.3", "1.3.1", "1.3.4"]
  wstg_4_2: [WSTG-INPV-02]
  owasp_top10_2025: [A05]
  wasms: xss
references:
  - title: OWASP Cross Site Scripting Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** saved input that the server places in a page in a way that lets it run as script. The input can be text, rich text, or a file name. It can also be a file, such as an HTML or SVG document, that the application displays in its own origin, or data from another system.

**Excludes:**

- input that appears only in the response to the same request; use Reflected Cross-Site Scripting
- saved input that the server sends safely, but that code in the browser adds to the page unsafely; use DOM-Based Cross-Site Scripting
- markup that cannot run script; use HTML Injection

## Summary

The application displayed saved input without suitable encoding or sanitization, which allowed the input to run as script in the browsers of users who viewed it.

## Background

In stored cross-site scripting (XSS), the application saves the script and later includes it in a page. The script runs for everyone who views that page.

Users do not have to follow a link from the attacker, because normal use of the application is enough. The script can act as each user who views it, and may add itself to further pages. Input can also reach users with more privileges, for example if support staff read a message from a customer. The page that saves the input and the page that displays it can belong to different applications.

## Technical Details

Input that was saved through `{{parameter}}` of `{{saving_endpoint}}` was later displayed on `{{displaying_page}}`, within `{{context}}`. The application `{{encoding_or_sanitization_applied}}`. The following request saved the input:

```http
{{request}}
```

The page contained the script unchanged:

```html
{{page_excerpt}}
```

The script ran when `{{affected_users}}` opened the page.

## Recommendation

Encode untrusted input for the exact place where it appears, at the moment it is written to the page. Use a template system that does this by default, and review every place where the default is turned off.

Treat saved data as untrusted, whatever its source. Encoding or filtering it only when it is saved is not enough, because the right treatment depends on where it is displayed, and data can arrive in other ways.

If users may format text, sanitize the markup with a maintained library that permits only a fixed list of elements and attributes. Serve files from users from a separate origin or as downloads. Add an effective Content Security Policy as a further layer.

## Reporting Guidance

Name both the place where the input is saved and every place where it runs. Testers often miss the second, such as an administration page, an export, or a different application.

Use harmless script that only shows that it ran, and remove it after the test. Other users can see saved input while it remains.

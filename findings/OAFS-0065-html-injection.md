---
id: OAFS-0065
title: HTML Injection
kind: vulnerability
type: injection
targets: [interface, interaction, observation]
status: draft
revision: 1
related:
  - id: OAFS-0062
    reason: Both place input from a request in a page without encoding. The difference is whether script can run.
  - id: OAFS-0064
    reason: Both can add markup through code in the browser. The difference is whether script can run.
  - id: OAFS-0063
    reason: Both place saved input in a page without encoding. The difference is whether script can run.
item_types: [http-endpoint, graphql-operation, ui-function, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    A user must open a link or a certain page, and is then shown false content in the
    application.
modifiers:
  - id: markup-captures-secrets
    condition: The markup can send secrets or personal data from the page to an attacker, for example through a form or an unclosed attribute.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker obtains data and not only the attention of the user.
  - id: reaches-people-directly
    condition: The markup reaches others without a link from the attacker, for example in an email or on a shared page.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: Recipients have good reason to trust the source.
  - id: affects-admin-users
  - id: origin-has-little-to-protect
mappings:
  cre: ["620-101", "542-445"]
  cwe:
    id: 116
    fit: broader
    note: Covers missing output encoding in any format, and not only HTML.
  asvs_5_0: ["1.2.1", "1.3.1"]
  owasp_top10_2025: [A05]
  wasms: injection
references:
  - title: OWASP Cross Site Scripting Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** untrusted input that adds markup to a page or an HTML email when script cannot be made to run, for example because a filter removes it or because email programs do not run it. The input can come from a request or from saved data, and either the server or code in the browser can add it to the page.

**Excludes:**

- input that can run script; use the cross-site scripting finding that fits
- script that only a Content Security Policy blocks, because the flaw is the same; use the cross-site scripting finding that fits
- formatting that users are meant to add

## Summary

The application included untrusted input in a page or email without suitable encoding, which allowed the input to add its own markup.

## Background

Input that is not encoded can become part of the structure of a page. Even if script is removed, other markup can cause harm.

An attacker may be able to add text, links, and images that appear to come from the application. A form can ask for a password and send it to another origin. Markup that is not closed properly can cause the browser to treat a part of the page as a URL and send it elsewhere. In an email, the content appears in a message that the application genuinely sent.

The filter that stops script today may miss a case that is found later. The flaw would then become cross-site scripting.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` was included in `{{page_or_email}}`, within `{{context}}`. The following request added markup:

```http
{{request}}
```

The output contained the markup unchanged:

```html
{{output}}
```

Script did not run, because `{{reason}}`. The markup allowed `{{effect}}`.

## Recommendation

Encode untrusted input for the place where it appears, at the moment it is written to the page or email. Use a template system that does this by default. Email templates often need this to be turned on separately.

If users may format text, sanitize the markup with a maintained library that permits only the elements and attributes that the feature needs. Leave out forms, frames, and styles.

As a further layer, limit where forms can send data through the `form-action` directive of a Content Security Policy.

## Reporting Guidance

Describe what the markup made possible, such as a working form or a link in a genuine email. Changed text in the browser of the same user has little effect by itself.

Try to run script before choosing this finding, and state what prevented it.

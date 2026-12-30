---
id: OAFS-0064
title: DOM-Based Cross-Site Scripting
aliases: [DOM XSS, DOM-Based XSS, Client-Side Cross-Site Scripting]
kind: vulnerability
type: injection
protocols: [document]
targets: [interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0062
    reason: Both can run input from a link as script. The difference is whether the server or code in the browser adds it to the page.
  - id: OAFS-0063
    reason: Both can run saved input as script. The difference is whether the server or code in the browser adds it to the page.
concepts: [cross-site-scripting]
item_types: [source-and-sink, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    A user must open a link or visit a page of the attacker. The script can then act as an
    ordinary signed-in user.
modifiers:
  - id: affects-admin-users
  - id: policy-blocks-injected-script
  - id: origin-has-little-to-protect
  - id: crosses-tenant-boundary
  - id: input-reaches-others-when-saved
    condition: The input is saved and reaches the browsers of other users in normal use.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: Users do not have to follow a link from the attacker.
  - id: source-is-hard-to-control
    condition: An attacker cannot set the source from another origin, for example because it is browser storage that only the user can fill.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: An attacker needs another flaw to place the input.
mappings:
  cre: ["366-835"]
  cwe:
    id: 79
    fit: broader
    note: Covers every form of cross-site scripting.
  asvs_5_0: ["1.2.2", "3.2.2"]
  wstg_4_2: [WSTG-CLNT-01]
  owasp_top10_2025: [A05]
  wasms: xss
references:
  - title: OWASP DOM Based XSS Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html
  - title: Trusted Types API (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API
---

## Scope

**Includes:** code in the browser that passes untrusted input to a function or property that can run it. The input can come from the URL, a message from another window, browser storage, or a response of the server, including data that was saved earlier.

**Excludes:**

- input that the server places in a page; use Reflected Cross-Site Scripting or Stored Cross-Site Scripting
- a script that sends the user to an untrusted URL without running code; use Redirect Accepts Untrusted Target
- markup that cannot run script; use HTML Injection

## Summary

Code in the browser added untrusted input to the page in an unsafe way, which allowed the input to run as script.

## Background

Pages use script to change their own content through the Document Object Model (DOM). DOM-based cross-site scripting (XSS) occurs when this script takes untrusted input from a source and passes it to a sink, which is a function or property that can turn text into code.

Some sinks insert text as HTML, such as `innerHTML`. Others run text as script, such as `eval`, or open a URL, which may use the `javascript` scheme. Frameworks encode output by default but also offer functions that avoid this.

The flaw is in the browser code, so the response of the server can be free of problems. Some sources never reach the server at all, such as the fragment at the end of a URL, and server logs and filters then do not show the attack. The script can act as the affected user in the same way as with other forms of XSS.

## Technical Details

The script on `{{affected_page}}` read untrusted input from `{{source}}` and passed it to `{{sink}}`:

```javascript
{{code_excerpt}}
```

The following URL or input caused script to run:

```text
{{input}}
```

The script ran in `{{browser}}` in the origin `{{origin}}`. The user had to `{{required_action}}`.

## Recommendation

Use functions that treat input as text, such as `textContent` or `createTextNode`. In a framework, use its normal output functions, and review every use of the ones that insert raw HTML.

If markup is needed, sanitize it with a maintained library immediately before inserting it. Before using input as a URL, check that its scheme is expected, such as `https`. Do not pass input to functions that run text as code.

Enforce Trusted Types through a Content Security Policy where browsers support it. The browser then refuses plain text in many dangerous functions. Check the origin of each message from another window.

## Reporting Guidance

List each source and sink as an affected item, because each path needs its own fix. If one shared function causes several of them, name that function.

If the input is saved and reaches other users, use the matching modifier. The risk is then similar to that of stored cross-site scripting.

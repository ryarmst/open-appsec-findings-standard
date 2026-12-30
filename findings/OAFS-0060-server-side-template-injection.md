---
id: OAFS-0060
title: Server-Side Template Injection
aliases: [SSTI]
kind: vulnerability
type: injection
targets: [interaction]
status: draft
revision: 1
related:
  - id: OAFS-0059
    reason: Both evaluate untrusted input on the server. The difference is whether a template engine or another function evaluates it.
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated, non-administrative user can evaluate expressions that reach data or
    functions of the application beyond their own access.
modifiers:
  - id: reachable-without-authentication
  - id: code-runs-with-broad-access
  - id: code-runs-in-isolation
  - id: crosses-tenant-boundary
  - id: requires-admin-privileges
  - id: expressions-reach-little
    condition: The expressions can reach only values that the user may already see.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The engine gives the user nothing beyond a way to format their own data.
mappings:
  cre: ["422-005", "646-462"]
  cwe: {id: 1336, fit: exact}
  asvs_5_0: ["1.3.7"]
  wstg_4_2: [WSTG-INPV-18]
  owasp_top10_2025: [A05]
  wasms: injection
references:
  - title: OWASP Injection Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html
  - title: "CWE-1336: Improper Neutralization of Special Elements Used in a Template Engine"
    url: https://cwe.mitre.org/data/definitions/1336.html
---

## Scope

**Includes:** untrusted input that becomes part of a template that the server evaluates. This includes features that let users write templates, if the template language gives them more access than the feature needs.

**Excludes:**

- input that is passed to a fixed template as data
- templates that run in the browser; use the cross-site scripting finding that fits
- other functions that evaluate text as code; use Untrusted Input Evaluated as Application Code

## Summary

The application included untrusted input in a server-side template, and the template engine evaluated it.

## Background

A template engine creates pages, emails, and documents from a template and a set of values. The template contains expressions that the engine evaluates. Values are inserted as plain data.

The two are mixed if the application adds untrusted input to the template itself before the engine reads it. The input can then contain expressions of its own. This often happens in features that let users change the text of a message.

The effect depends on the engine and its configuration. An expression may only reach the values that were passed to the template. Many engines also give access to objects of the application or the programming language, through which an attacker may be able to read files or run code on the server.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` was evaluated by the `{{template_engine}}` template engine. The following request contained an expression:

```http
{{request}}
```

The output contained the result of the expression and not its text:

```http
{{response}}
```

The expressions could reach `{{accessible_objects}}`.

## Recommendation

Use fixed templates and pass untrusted input to them only as values. Never build a template by joining text with input.

If users must write templates, choose a language without access to the application's code, or one that supports only simple replacement of named values. Pass only the values that the template needs.

If the engine has a restricted mode, enable it as a further layer. Run it in a separate environment without secrets, because such modes have been avoided in the past.

## Reporting Guidance

Confirm that the server evaluated the expression and not a script in the browser. The raw response shows the difference.

State what the expressions could reach. A result of a calculation proves the injection but not its impact.

If the input also reaches the page without encoding, check for cross-site scripting. It has a different fix and is a separate finding.

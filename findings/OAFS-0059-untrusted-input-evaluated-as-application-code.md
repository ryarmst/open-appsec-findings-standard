---
id: OAFS-0059
title: Untrusted Input Evaluated as Application Code
aliases: [Server-Side Code Injection, Eval Injection]
kind: vulnerability
type: injection
targets: [interaction]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated, non-administrative user can run code with the limited privileges of
    the application account.
modifiers:
  - id: reachable-without-authentication
  - id: code-runs-with-broad-access
  - id: code-runs-in-isolation
  - id: crosses-tenant-boundary
  - id: requires-admin-privileges
mappings:
  cre: ["317-743"]
  cwe:
    id: 95
    fit: narrower
    note: Expression languages have their own entry, CWE-917, which this finding also covers.
  asvs_5_0: ["1.3.2"]
  wstg_4_2: [WSTG-INPV-11]
  owasp_top10_2025: [A05]
  wasms: injection
references:
  - title: OWASP Injection Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html
  - title: "CWE-95: Improper Neutralization of Directives in Dynamically Evaluated Code ('Eval Injection')"
    url: https://cwe.mitre.org/data/definitions/95.html
---

## Scope

**Includes:** untrusted input that reaches a function on the server that runs text as code. Examples are `eval` and similar functions of a programming language, functions that load code from a chosen location, and expression languages that can call the application's code.

**Excludes:**

- templates; use Server-Side Template Injection
- operating system commands; use Operating System Command Injection
- code that runs in the browser; use DOM-Based Cross-Site Scripting
- a feature that runs code of users in a separate environment by design, if it stays within its limits

## Summary

The application ran untrusted input as code on the server.

## Background

Most programming languages and many frameworks can run text as code while the application is running. Developers use this for features such as formulas, filters, or rules that users define.

If untrusted input reaches such a function, it runs with the same access as the application. An attacker may be able to read memory, files, and secrets, change data, and start other programs. A filter that looks for dangerous words is seldom enough, because most languages offer many ways to express the same action. Limits inside the same process, such as a reduced set of functions, have often been avoided for the same reason.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` was evaluated as `{{language}}` code. The following request ran a harmless expression:

```http
{{request}}
```

The response contained the result, which only the server could calculate:

```http
{{response}}
```

The code ran as the `{{system_account}}` account. Restrictions on the evaluated code: `{{restrictions}}`.

## Recommendation

Do not run untrusted input as code. For formulas, filters, and rules, use a parser that supports only the operations that the feature needs and has no access to the application's objects.

Replace dynamic function or class names with a fixed list of permitted values. To read structured data, use a parser for that format and not a function that evaluates it.

If users must be able to run code, do so in a separate environment without secrets, network access to internal systems, or data of other users. Set limits on time and memory.

## Reporting Guidance

Name the language or expression language, because the fix and the impact depend on it.

Prove the issue with an expression that has no side effects. A calculation alone does not show how much the code can reach, so also read a harmless value from the runtime, such as its version.

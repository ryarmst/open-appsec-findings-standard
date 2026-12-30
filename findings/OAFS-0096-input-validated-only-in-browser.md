---
id: OAFS-0096
title: Input Validated Only in Browser
aliases: [Client-Side Validation Only]
kind: weakness
type: input-validation
targets: [interface, interaction]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, ui-function]
baseline_risk:
  rating: low
  assumptions: >-
    The invalid values affect only the data of the user who sends them.
modifiers:
  - id: others-are-affected
    condition: An invalid value disrupts the application or changes what other users see.
    direction: raises
    affects: [impact]
    strength: major
    reason: One user can harm others.
  - id: reachable-without-authentication
  - id: value-has-no-effect
    condition: The server stores the value, but nothing uses it.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The missing check has no consequence at present.
suggested_by:
  - all:
      server-side-validation: [missing-for-some, missing-for-all]
    confirm: The rule matters to the application and does not serve only the layout of the page.
mappings:
  cre: ["848-711"]
  cwe:
    id: 602
    fit: broader
    note: Covers every protection that relies on the client, and not only input validation.
  asvs_5_0: ["2.2.2"]
  wstg_4_2: [WSTG-BUSL-01]
  owasp_top10_2025: [A06]
references:
  - title: OWASP Input Validation Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html
---

## Scope

**Includes:** rules for input that the page checks but the server does not. Examples are a maximum length, a permitted range, a list of choices, a required field, and a field that the page makes read-only.

**Excludes:**

- rules that neither the page nor the server checks
- permission to use a function, when only the page checks it; use Broken Function Level Authorization
- a property that the user must not change, such as the role of an account; use Improper Authorization to Modify Object Properties
- a value that the server should not take from the user at all, such as a price; use Client-Supplied Value Trusted for Business Decision
- a limit that the business defines, such as the number of tickets for each customer; use Business Limits Not Enforced
- input that is run as code or markup; use the injection finding that fits

## Summary

The server did not repeat checks that the page made on user input.

## Background

Checks in the page help users to correct mistakes before they send a form. They do not protect the application, because the user controls the browser. Anyone can change the page or send a request without it.

If the server accepts a value because the page would have refused it, invalid data enters the application. Other parts of the application may rely on the rule. This can lead to wrong records, errors, or results that the design did not intend. It also removes a layer that would limit flaws such as injection.

## Technical Details

The page refused certain values for the following fields. The server accepted them when they were sent directly:

| Endpoint | Field | Rule in the page | Accepted value |
| --- | --- | --- | --- |
| `{{affected_endpoint}}` | `{{field}}` | `{{rule}}` | `{{accepted_value}}` |

For example:

```http
{{request_and_response}}
```

The value had the following effect: `{{effect}}`.

## Recommendation

Validate all input on the server, before it is used. Check the type, the length, the range, and the permitted values of each field, and check whether related fields fit together. Refuse invalid requests with a clear error.

Define the rules in one place, for example in a schema, and use them in both the page and the server. Keep the checks in the page for the convenience of users.

## Reporting Guidance

List a few fields that show the pattern, and state whether other functions behave in the same way.

If an invalid value leads to another flaw, report that flaw separately, and let it carry the risk.

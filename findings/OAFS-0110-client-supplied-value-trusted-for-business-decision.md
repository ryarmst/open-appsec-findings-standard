---
id: OAFS-0110
title: Client-Supplied Value Trusted for Business Decision
aliases: [Price Manipulation, Parameter Tampering]
kind: vulnerability
type: business-logic
targets: [interface, interaction, workflow]
status: draft
revision: 1
related:
  - id: OAFS-0096
    reason: Both trust the client. The difference is whether it only checks a value or decides it.
  - id: OAFS-0003
    reason: Both let a user set something they should not. The difference is whether the value should be sent by any user at all.
item_types: [http-endpoint, graphql-operation, soap-operation, ui-function]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated user can gain a financial or similar advantage, and nobody reliably
    notices the changed value.
modifiers:
  - id: corrected-by-later-check
  - id: reachable-without-authentication
  - id: value-has-little-worth
    condition: The value decides something of little worth, such as points without a use outside the application.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The user gains little, and nobody is harmed.
suggested_by:
  - all:
      calculated-value-handling: [used]
    confirm: The server can determine or verify the value.
  - result: review
    all:
      calculated-value-handling: [used-in-part]
    confirm: The changed value affects a decision, such as a later refund.
mappings:
  cre: ["848-711"]
  cwe:
    id: 472
    fit: broader
    note: Covers every value that the application wrongly assumes to be fixed, and not only those for business decisions.
  asvs_5_0: ["2.2.2"]
  wstg_4_2: [WSTG-BUSL-03]
  owasp_top10_2025: [A06]
  wasms: business-logic
references:
  - title: OWASP Business Logic Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html
---

## Scope

**Includes:** a value from the client that decides the result of a business operation, although the server could determine or verify it. Examples are a price, a discount, a total, an exchange rate, the result of a payment, and the score of a test.

**Excludes:**

- a value that the user may choose, but only within a limit; use Business Limits Not Enforced
- a property of a stored record that some users may change and others may not; use Improper Authorization to Modify Object Properties
- an identifier of someone else's record; use Broken Object Level Authorization
- a check of input that only the page performs; use Input Validated Only in Browser

## Summary

The server used a value from the client for a business decision without verifying it.

## Background

An application often shows a value to the user and needs it again in a later step. A shop shows a price, for example, and needs it when the order is placed. If the page sends the value back and the server uses it, the user decides what the price is.

Every part of a request can be changed, including hidden fields, read-only fields, cookies, and values that a script calculates. The same applies to messages that the browser passes on from another system, such as the result of a payment.

An attacker can buy at a lower price, receive something without payment, or obtain a result that the rules do not allow. The records may look normal, because the changed value is stored as if it were correct.

## Technical Details

The server used the value `{{parameter}}` in the request to `{{affected_endpoint}}` to decide `{{decision}}`. The application normally sent `{{original_value}}`. The following request contained `{{changed_value}}`:

```http
{{request_and_response}}
```

As a result, `{{effect}}`.

## Recommendation

Determine the value on the server. Accept only what the user really chooses, such as a product and a quantity, and look up or calculate everything else from stored data.

If a value must pass through the browser, protect it with a signature that the server verifies. Include everything it depends on, such as the user, the order, and the time, so that it cannot be used elsewhere.

Obtain the result of a payment or similar step directly from the system that provides it. Compare the amount, the currency, and the order before the operation is completed.

## Reporting Guidance

Follow the operation to its end. A changed price that appears on one page may be corrected before payment, and then shows less risk.

Agree on test purchases with the client, and cancel them after the test. State which other operations use the value, because the same mistake is often repeated.

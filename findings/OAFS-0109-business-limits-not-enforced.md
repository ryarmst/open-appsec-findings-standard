---
id: OAFS-0109
title: Business Limits Not Enforced
aliases: [Business Logic Limit Bypass]
kind: vulnerability
type: business-logic
targets: [interface, interaction, workflow]
status: draft
revision: 1
related:
  - id: OAFS-0013
    reason: Both can exceed a limit. The difference is whether requests must arrive at the same time.
  - id: OAFS-0108
    reason: Both concern a missing limit. The difference is whether a business rule or the use of resources defines it.
item_types: [http-endpoint, graphql-operation, soap-operation, ui-function]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated user can exceed the limit and gains a small advantage. Nobody
    reliably notices it.
modifiers:
  - id: direct-financial-loss
    condition: Exceeding the limit causes a direct financial loss or gives away something of high value.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can repeat the operation and increase the loss.
  - id: limit-protects-people-or-is-required-by-law
    condition: The limit protects the safety of people or is required by law.
    direction: raises
    affects: [impact]
    strength: major
    reason: Exceeding it can harm people or have legal consequences.
  - id: corrected-by-later-check
  - id: reachable-without-authentication
suggested_by:
  - all:
      business-limit-check: [not-enforced, enforced-in-part]
    confirm: The business has defined the limit.
mappings:
  cre: ["660-867", "746-705"]
  cwe:
    id: 1284
    fit: narrower
    note: Covers a quantity in the input, but not a total or a number of uses.
  asvs_5_0: ["2.3.2"]
  wstg_4_2: [WSTG-BUSL-01, WSTG-BUSL-05]
  owasp_top10_2025: [A06]
  owasp_api_top10_2023: [API6]
  wasms: business-logic
references:
  - title: OWASP Business Logic Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html
---

## Scope

**Includes:** a limit that the business defines and that the server does not check, or that can be avoided. The limit can concern an amount, a quantity, or a number of uses. Examples are a daily limit for transfers, a maximum number of tickets for each customer, one use of a voucher, and a quantity that must be above zero.

**Excludes:**

- a limit that can be exceeded only by sending requests at the same time; use Business Operation Not Protected Against Concurrent Requests
- a technical limit on the number of requests; use Missing Rate Limiting
- a step that is skipped; use Workflow Step Order Not Enforced
- a price or other value that the server should determine itself; use Client-Supplied Value Trusted for Business Decision

## Summary

The application did not enforce a limit that the business had defined.

## Background

Businesses set limits to control loss, to share something fairly, or to follow the law. The limits exist in contracts, terms, or descriptions of a process. The application must enforce them, because users can send any request that the server accepts.

Such limits are often checked in only one place. The page may refuse a high amount, while the server accepts it. The server may check each single request but not the total, so that several small transfers exceed the daily limit. A negative quantity can turn a payment into a credit.

Each request may look normal, and general security tools do not know the rule. A loss can therefore stay unnoticed for a long time.

## Technical Details

The application did not enforce the following limit: `{{limit}}`. The limit is defined in `{{source_of_limit}}`.

The limit was exceeded through `{{affected_endpoint}}` in the following way:

```http
{{request_and_response}}
```

As a result, `{{effect}}`.

## Recommendation

Check the limit on the server each time an operation could exceed it. Use the stored total of all relevant operations, and not only the current request. Refuse negative values and zero where they have no meaning.

Apply the same check in every function that leads to the same result, including APIs, mobile applications, and imports. Perform the check and the change in one transaction, so that requests at the same time cannot both pass.

Write down all business limits, and create automated tests for each one. Create an alert when a user reaches a limit unusually often.

## Reporting Guidance

Name the source of the limit. If none is documented, confirm the expected behavior with the client before reporting.

Use small amounts and test accounts, and reverse the operation after the test. If only the page enforces the limit, report it here and not as Input Validated Only in Browser.

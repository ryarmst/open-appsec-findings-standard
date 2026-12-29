---
id: OAFS-0013
title: Business Operation Not Protected Against Concurrent Requests
aliases: [Race Condition in Business Operation]
kind: vulnerability
type: business-logic
related:
  - id: OAFS-0012
    reason: Both break a business process. The difference is whether timing is the cause.
targets: [interaction, workflow]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated user can exceed a limit by sending requests at the same time, with a
    modest gain for each attempt.
modifiers:
  - id: reachable-without-authentication
  - id: gain-is-repeatable
    condition: The user can repeat the attack to gain money, credit, or limited goods without a practical limit.
    direction: raises
    affects: [impact]
    strength: major
    reason: Small gains add up to a serious loss.
  - id: difference-is-reconciled
    condition: A later process detects and reverses the result before the user benefits.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The user does not keep the gain.
mappings:
  cre: ["380-540"]
  cwe: {id: 367, fit: exact}
  asvs_5_0: ["2.3.4", "15.4.2"]
  owasp_top10_2025: [A06]
  wasms: business-logic
references:
  - title: "CWE-367: Time-of-check Time-of-use (TOCTOU) Race Condition"
    url: https://cwe.mitre.org/data/definitions/367.html
---

## Scope

**Includes:** a business rule that is broken when requests are processed at the same time, because the application checks a condition and acts on it in separate steps.

**Excludes:**

- skipping or reordering steps without precise timing; use Workflow Step Order Not Enforced
- memory corruption caused by threads that share data
- a limit that can be exceeded by sending requests one after another; use Business Limits Not Enforced

## Summary

The application did not handle simultaneous requests safely, which allowed users to break a rule that it enforced for single requests.

## Background

Many operations check a condition and then act on the result. For example, an application confirms that a voucher is unused, applies the discount, and marks the voucher as used. A short interval separates the check from the change.

If two requests arrive within that interval, both can pass the check before either records its change. Attackers can send requests at almost the same moment to make this likely. They may be able to use a single-use item several times, withdraw more than a balance, or book more places than exist. The requests can come from one account or from several.

## Technical Details

The application did not protect `{{operation}}` against simultaneous requests. The operation is meant to enforce this rule: `{{business_rule}}`.

`{{number_of_requests}}` copies of the following request were sent at the same time by `{{accounts_used}}`:

```http
{{request}}
```

`{{number_successful}}` requests succeeded, although only `{{number_expected}}` should have. The final state was `{{observed_final_state}}`. The result was reproduced in `{{successful_attempts}}` of `{{total_attempts}}` attempts.

## Recommendation

Make the check and the change a single operation that cannot be interrupted. Suitable methods include a database update that succeeds only while the condition still holds, a uniqueness constraint, or a lock on the affected record within a transaction.

Enforce the rule where the data is stored. A lock held in the memory of one application server does not protect an application that runs on several servers.

## Reporting Guidance

Compare the result with the same requests sent one after another, to show that timing is the cause.

Record how many attempts were needed. A race that succeeds rarely is still exploitable if the number of attempts is not limited. Agree on limits with the client before testing operations that move money or stock.

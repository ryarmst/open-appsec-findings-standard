---
id: OAFS-0012
title: Workflow Step Order Not Enforced
aliases: [Workflow Step Bypass]
kind: vulnerability
type: business-logic
targets: [workflow, interface, interaction]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, ui-function]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated user can complete a process without a required step, which breaks a
    business rule but does not cause direct financial loss or give new privileges.
modifiers:
  - id: reachable-without-authentication
  - id: skipped-step-protects-money-or-access
    condition: The skipped step is a payment, an approval, or a check that protects access.
    direction: raises
    affects: [impact]
    strength: major
    reason: The user can gain access or cause direct financial loss.
  - id: later-step-catches-the-gap
    condition: A later step reliably detects the missing one before the process has any effect.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The process does not finish in an invalid state.
mappings:
  cre: ["534-605"]
  cwe: {id: 841, fit: exact}
  asvs_5_0: ["2.3.1"]
  wstg_4_2: [WSTG-BUSL-06]
  owasp_top10_2025: [A06]
  wasms: business-logic
references:
  - title: "OWASP Top 10 A06:2025 Insecure Design"
    url: https://top10.owasp.org/2025/A06_2025-Insecure_Design/
---

## Scope

**Includes:** completing a process while skipping, repeating, or reordering steps that must happen once and in sequence.

**Excludes:**

- actions that the user's role does not permit; use Broken Function Level Authorization
- setting a status or approval property directly; use Improper Authorization to Modify Object Properties
- results that depend on sending requests at the same time; use Business Operation Not Protected Against Concurrent Requests

## Summary

The application allowed users to complete a process without performing all of its required steps in order.

## Background

Many processes consist of steps that must happen in sequence, such as choosing goods, paying, and confirming an order. The interface leads the user through them, but each step is usually a separate request that can be sent on its own.

If the server does not track which steps are complete, a user can send requests out of order, repeat them, or leave some out. Payments, approvals, identity checks, and the acceptance of terms can then be avoided. The effect depends on what the skipped step was meant to protect.

## Technical Details

The `{{process_name}}` process requires these steps in order: `{{expected_steps}}`. The application allowed a user with the `{{role}}` role to `{{skip_repeat_or_reorder}}` the `{{affected_step}}` step.

After completing `{{preceding_step}}`, the user sent the following request directly:

```http
{{request}}
```

The application accepted it, and the process reached the `{{final_state}}` state:

```http
{{response}}
```

## Recommendation

Record the progress of each process on the server. Before performing a step, confirm that every required earlier step is complete for the same instance of the process, and that a permitted user completed it. Refuse the request if not.

Do not rely on the order of pages, hidden fields, or status values sent by the client. Define the permitted transitions between states in one place, so that every route into the process follows them.

## Reporting Guidance

List every step as an affected item and mark the one where the control fails. Readers need the full sequence to understand the problem.

Confirm the intended sequence with the client. Some steps are optional by design.

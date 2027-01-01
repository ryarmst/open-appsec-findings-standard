---
id: OAFS-0010
title: Broken Function Level Authorization
aliases: [BFLA]
kind: vulnerability
type: authorization
targets: [interface, interaction, observation]
status: draft
revision: 1
related:
  - id: OAFS-0009
    reason: Both limit the use of a function. The difference is whether the limit depends on the role or on circumstances.
concepts: [access-control-levels]
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, ui-function]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated, non-administrative user can use a function that is intended for a
    more privileged role and that reads non-public data.
modifiers:
  - id: exposes-sensitive-data
  - id: allows-modification
  - id: crosses-tenant-boundary
  - id: function-has-little-value
mappings:
  cre: ["650-560", "368-633"]
  cwe:
    id: 862
    fit: broader
    note: Covers missing checks at every level. If a check exists but is wrong, CWE-863 describes that case better.
  asvs_5_0: ["8.2.1"]
  wstg_4_2: [WSTG-ATHZ-02]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API5]
  wasms: bfla
references:
  - title: OWASP Authorization Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
  - title: "OWASP API5:2023 Broken Function Level Authorization"
    url: https://api-security.owasp.org/editions/2023/en/0xa5-broken-function-level-authorization/
---

## Scope

**Includes:** use of an action or feature that the user's role does not permit, whether the check is missing, incorrect, or made only in the client.

**Excludes:**

- permitted actions performed on someone else's record; use Broken Object Level Authorization
- skipping a required step in a process that the user may take part in; use Workflow Step Order Not Enforced
- a function that works for a caller who has not signed in, because nothing checks who the caller is; use Missing Authentication for Sensitive Function
- functions that are intentionally public

## Summary

The application allowed users to perform actions that were not permitted for their role.

## Background

Applications usually offer different functions to different roles, such as customers, staff, and administrators. Broken function level authorization occurs when the server performs an action without confirming that the user's role permits it.

Interfaces often hide functions that a user may not use. This does not protect them, because a user can find and send the underlying request. Users may then be able to view restricted information, change settings or accounts, or gain administrative control.

## Recommendation

Before performing a function, the server must validate that the role of the requesting user permits it. Access must be denied by default, so that a function without a defined rule cannot be used.

Apply the checks in one central mechanism and not separately in each function. Use the authorization features of the framework where they exist. Cover every method and route that leads to the same function, including older API versions.

Log refused requests, and create an alert when one user causes many.

## Reporting Guidance

**Evidence:** the role used, the role intended for the function, and proof that the action took effect. State whether the interface offers the function to the role used.

Group affected functions by the harm each one allows, because the difference between functions is often large.

Confirm that the action took effect. A successful status code alone may hide a refusal in the response body. Avoid destructive functions unless the client has agreed to the test.

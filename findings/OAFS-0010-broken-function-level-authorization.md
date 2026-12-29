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
    more privileged role and that reads or changes non-public data.
modifiers:
  - id: reachable-without-authentication
  - id: exposes-sensitive-data
  - id: allows-modification
  - id: crosses-tenant-boundary
  - id: function-has-little-value
    condition: The function reveals no non-public data and changes only settings without security or business effect.
    direction: lowers
    affects: [impact]
    strength: major
    reason: Using the function gives the user no additional capability.
mappings:
  cre: ["746-705"]
  cwe:
    id: 862
    fit: broader
    note: Covers missing checks at every level. If a check exists but is wrong, CWE-863 describes that case better.
  asvs_5_0: ["8.2.1"]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API5]
  wasms: bfla
references:
  - title: OWASP Authorization Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
  - title: "OWASP API5:2023 Broken Function Level Authorization"
    url: https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/
---

## Scope

**Includes:** use of an action or feature that the user's role does not permit, whether the check is missing, incorrect, or made only in the client.

**Excludes:**

- permitted actions performed on someone else's record; use Broken Object Level Authorization
- skipping a required step in a process that the user may take part in; use Workflow Step Order Not Enforced
- functions that are intentionally public

## Summary

The application allowed users to perform actions that were not permitted for their role.

## Background

Applications usually offer different functions to different roles, such as customers, staff, and administrators. Broken function level authorization occurs when the server performs an action without confirming that the user's role permits it.

Interfaces often hide functions that a user may not use. This does not protect them, because a user can find and send the underlying request. Users may then be able to view restricted information, change settings or accounts, or gain administrative control.

## Technical Details

A user with the `{{role}}` role was able to use `{{affected_function}}`, which is intended for the `{{required_role}}` role. The interface `{{did_or_did_not}}` offer this function to the user.

The following request was sent with the session of the `{{role}}` user:

```http
{{request}}
```

The response showed that the action succeeded:

```http
{{response}}
```

## Recommendation

Check on the server that the user's role permits each function before performing it. Deny access by default, so that a function without a defined rule cannot be used.

Apply the checks in one shared mechanism and not separately in each function. Cover every method and route that leads to the same function, including older API versions.

## Reporting Guidance

Group affected functions by the harm each one allows, because the difference between functions is often large.

Confirm that the action took effect. A successful status code alone may hide a refusal in the response body. Avoid destructive functions unless the client has agreed to the test.

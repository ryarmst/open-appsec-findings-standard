---
id: OAFS-0068
title: Missing Authentication for Sensitive Function
kind: vulnerability
type: authentication
targets: [interface, interaction, observation]
status: draft
revision: 1
related:
  - id: OAFS-0010
    reason: Both let someone use a function that is not meant for them. The difference is whether nobody checks who the caller is, or the caller has the wrong role.
concepts: [access-control-levels]
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, ui-function]
baseline_risk:
  rating: high
  assumptions: >-
    Anyone who can reach the application can use a function that reads
    non-public data.
modifiers:
  - id: exposes-sensitive-data
  - id: allows-modification
  - id: crosses-tenant-boundary
  - id: internal-network-only
  - id: function-has-little-value
suggested_by:
  - all:
      request-without-sign-in: [works, works-in-part]
    confirm: The function is not public on purpose.
  - all:
      administrative-interface-access: [no-protection]
    confirm: The functions that were used need a signed-in user.
mappings:
  cre: ["576-042"]
  cwe: {id: 306, fit: exact}
  asvs_5_0: ["8.2.1"]
  wstg_4_2: [WSTG-ATHN-04]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
---

## Scope

**Includes:** a function that needs a signed-in user or a known system, but works without any proof of identity. The check may be absent, or may exist only in the interface or for some methods and paths.

**Excludes:**

- a signed-in user whose role does not permit the function; use Broken Function Level Authorization
- proof of identity that is checked incorrectly, such as a token whose signature is not verified; use the finding that names the fault
- functions that are meant to be public

## Summary

The application allowed a function that needs authentication to be used without it.

## Background

Authentication establishes who sends a request. Each function that reads or changes protected data must confirm this on the server before it does anything else.

A check is easily missed when functions are added one by one, or when a request can reach the same function by another path. Hiding a page from users who have not signed in does not help, because anyone can send the request directly.

Without the check, everyone who can reach the application can use the function. They may be able to read or change protected data or control parts of the application. Actions also cannot be traced to a person.

## Technical Details

The `{{affected_function}}` function is intended for `{{intended_users}}`. It worked for a request without credentials:

```http
{{request}}
```

The response showed that the function succeeded:

```http
{{response}}
```

The function allowed `{{effect}}`. It could be reached from `{{network_location}}`.

## Recommendation

Require authentication for every function by default, in one shared mechanism that runs before the function. List the few functions that are public, and treat all others as protected.

Cover every method, path, and older version that leads to the same function. Add automated tests that send each request without credentials and expect it to be refused.

Check the role of the user as well. Authentication alone does not show that the user may use the function.

## Reporting Guidance

Send the request without any cookies, tokens, or client certificates, to rule out a session that remained in the browser.

Confirm that the function is not public on purpose. If it also works for signed-in users with the wrong role, report that separately only if it would remain after sign-in is required.

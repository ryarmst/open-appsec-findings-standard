---
id: OAFS-0034
title: Internal Details in Error Messages
aliases: [Verbose Error Messages, Detailed Error Messages]
kind: exposure
type: data-handling-and-exposure
targets: [application, interface, interaction]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message]
baseline_risk:
  rating: low
  assumptions: >-
    The errors reveal how the application is built, but contain no secrets or user data.
modifiers:
  - id: exposes-sensitive-data
  - id: reachable-without-authentication
suggested_by:
  - all:
      error-detail: [internal-details]
    confirm: The errors are visible to people outside the development team.
mappings:
  cre: ["743-110"]
  cwe: {id: 209, fit: exact}
  asvs_5_0: ["16.5.1"]
  wstg_4_2: [WSTG-ERRH-01]
  owasp_top10_2025: [A10]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP Error Handling Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html
---

## Scope

**Includes:** errors shown to users or returned by an API that contain details of how the application works inside, such as stack traces, queries, file paths, or configuration values.

**Excludes:**

- the flaw that causes the error, such as injection; report it separately
- product names and version numbers alone, which reveal much less; use Software Version Disclosed for exact versions
- errors that show whether an account exists; use Response Reveals Whether Account Exists
- functions for debugging that do more than add detail to errors; use Debug Features Enabled in Production
- details that are written only to logs

## Summary

The application returned internal technical details in its error messages.

## Background

When something goes wrong, developers need to know what happened. Many frameworks can show this information directly in the response, which helps during development. In a live application, everyone who can cause an error can read it.

Details such as file paths, queries, and library names help an attacker understand the application and prepare a more precise attack. In some cases, errors contain secrets or the data of other users. The errors rarely cause harm alone, but they make other flaws easier to find and use.

## Technical Details

Errors from `{{affected_endpoint}}` contained `{{revealed_details}}`. The following request caused such an error:

```http
{{request}}
```

```http
{{response}}
```

## Recommendation

Return a general message when an unexpected error occurs, and write the details to a log that only authorized staff can read. Include a random reference in both, so that support staff can find the entry.

Handle errors in one shared place, including errors raised by the framework, web server, and gateway. Turn off detailed error pages in the live environment.

## Reporting Guidance

Include only the part of the error that supports the finding, and remove secrets. If the error contains a working credential, tell the client at once instead of waiting for the report.

An error often points to another flaw. Investigate its cause, and report that flaw as a separate finding.

---
id: OAFS-0026
title: Request Forgery Token Not Validated
kind: vulnerability
type: cross-application-attack-protection
protocols: [document, rest, graphql, soap]
targets: [interface, interaction]
status: draft
revision: 1
concepts: [cookies]
item_types: [http-endpoint, graphql-operation, soap-operation, ui-function]
baseline_risk:
  rating: medium
  assumptions: >-
    The forged request changes data, but does not give the attacker control of the
    account. The server relies on a cookie that the browser sends with cross-site
    requests.
modifiers:
  - id: session-not-sent-cross-site
  - id: affects-admin-users
  - id: forged-action-has-little-effect
    condition: The forged request has no security effect and little or no business effect, such as a changed display setting.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The attacker gains little from the action.
suggested_by:
  - all:
      csrf-token-check: [not-checked, checked-if-present, any-value-accepted]
    confirm: No other check, such as validation of the Origin header, refuses the request.
mappings:
  cre: ["060-472"]
  cwe:
    id: 352
    fit: broader
    note: Covers every way in which a forged request can be accepted, including the absence of a token.
  asvs_5_0: ["3.5.1"]
  owasp_top10_2025: [A01]
  wasms: csrf-protection
references:
  - title: OWASP Cross-Site Request Forgery Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** requests that carry an anti-forgery token, when the server also accepts them with the token missing, empty, or replaced by a made-up value.

**Excludes:**

- requests that carry no token at all; use Missing Browser-Based Request Forgery Protection
- a genuine token that is accepted from another session; use Request Forgery Token Not Bound to Session

## Summary

The application sent a token to protect requests against forgery, but did not validate it correctly.

## Background

An anti-forgery token is a random value that the application places in its own pages and expects in each request that changes data. A page from another origin cannot read the token, so it cannot build a valid request.

The protection exists only if the server refuses requests without the correct value. If it does not, an attacker can forge requests as if there were no token. This is browser-based request forgery, commonly known as cross-site request forgery (CSRF). Genuine requests still contain a token, so the missing validation is not visible in normal use.

## Technical Details

Requests to `{{affected_endpoint}}` contained an anti-forgery token in `{{token_location}}`. The server handled changed tokens as follows:

| Token in the request | Result |
| --- | --- |
| Missing | `{{result_missing}}` |
| Made-up value | `{{result_invalid}}` |

The following request succeeded without a valid token:

```http
{{request}}
```

## Recommendation

Refuse every request that changes data if the token is missing or does not match the value issued to the session. Apply the check in one shared place, so that new endpoints are covered by default.

Use the protection built into the framework where there is one, and check that it is enabled for every method that changes data. Add automated tests that send each request without a token and with a wrong one.

## Reporting Guidance

State which cases were accepted, because they point to different faults. A token that may be missing often means that the check runs only when the field is present.

Confirm that the changed request had its effect. Some applications show an error page after they have already applied the change.

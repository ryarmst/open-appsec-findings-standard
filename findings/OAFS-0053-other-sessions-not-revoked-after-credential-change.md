---
id: OAFS-0053
title: Other Sessions Not Revoked After Credential Change
kind: weakness
type: session-management
targets: [authScheme, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0056
    reason: Both decide whether a user can end access that someone else has gained.
concepts: [security-tokens]
item_types: [http-endpoint, graphql-operation, soap-operation, security-token]
baseline_risk:
  rating: low
  assumptions: >-
    An attacker must already have a session, and no way to obtain one has been confirmed.
    Sessions expire within a day.
modifiers:
  - id: affects-admin-users
  - id: remaining-lifetime-is-long
    condition: Sessions or tokens stay valid for more than a few days after the change.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker keeps access long after the user has responded.
mappings:
  cre: ["238-346"]
  cwe:
    id: 613
    fit: broader
    note: Covers every session that stays valid too long, including missing timeouts.
  asvs_5_0: ["7.4.3"]
  wstg_4_2: {none: No test covers sessions after a change of credentials.}
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: session-management
references:
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## Scope

**Includes:** sessions and other tokens of an account that remain valid after a credential changes, when the application neither revokes them nor offers to do so. The change can be a new password, a password reset, or a changed or removed second factor.

**Excludes:**

- the current session, which may continue after the user has authenticated again
- a session that remains valid after sign-out; use Session Not Revoked on Sign-Out
- sessions of an account that was disabled or deleted
- a change that needs no more than a session; use Sensitive Account Change Without Reauthentication
- a missing overview of sessions; use Users Cannot View or Revoke Active Sessions

## Summary

The application did not revoke a user's other sessions after a change of password or second factor.

## Background

Users often change a password because they suspect that someone else has access to the account. The new password prevents new sign-ins with the old one. It does not affect sessions that already exist, unless the application revokes them.

An attacker who is already signed in then keeps access, even though the user has done what they were told to do. The same applies to long-lived tokens, such as those of mobile applications and connected services.

## Technical Details

Two sessions were established for the same account. The `{{credential}}` was then changed in the first session through `{{affected_endpoint}}`.

The second session remained valid. It was still accepted `{{time_after_change}}` after the change:

```http
{{request_and_response}}
```

The application `{{did_or_did_not}}` offer to revoke other sessions.

## Recommendation

Revoke all other sessions of the account when a password or second factor is changed, removed, or reset. At the least, offer this to the user as part of the change.

Include refresh tokens, remembered sign-ins, and tokens of mobile applications. For self-contained tokens, store the time of the change for each user and refuse tokens that were issued earlier.

## Reporting Guidance

Check a password reset as well as an ordinary change, because they often use different code. A reset is the case in which an attacker is most likely to have access already.

An application that offers the choice clearly, and revokes the sessions when the user accepts, does not have this finding.

---
id: OAFS-0076
title: Sensitive Account Change Without Reauthentication
kind: missing-defense
type: authentication
targets: [interface, interaction, workflow]
status: draft
revision: 1
related:
  - id: OAFS-0053
    reason: Both concern what happens around a change of credentials. The difference is whether the check before it or the revocation after it is missing.
item_types: [http-endpoint, graphql-operation, ui-function]
baseline_risk:
  rating: low
  assumptions: >-
    An attacker must first gain access to an active session of an ordinary user, and no
    such way is known.
modifiers:
  - id: script-injection-confirmed
  - id: shared-devices-are-common
  - id: affects-admin-users
  - id: change-is-reported-and-reversible
    condition: The user is notified at once and can reverse the change without the changed detail.
    direction: lowers
    affects: [impact]
    strength: minor
    reason: The user can regain the account, although an attacker had access to it.
suggested_by:
  - all:
      account-change-check: [missing-for-all, missing-for-some]
    confirm: The changes affect sign-in or recovery.
mappings:
  cre: ["582-541", "327-505"]
  cwe:
    id: 620
    fit: narrower
    note: Covers only a change of the password, and not of other sign-in details.
  asvs_5_0: ["6.2.3", "7.5.1"]
  wstg_4_2: [WSTG-ATHN-09]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
---

## Scope

**Includes:** changes to how a user signs in or recovers an account that need nothing more than an active session. Examples are changes to the password, email address, phone number, or second factor, and the creation of long-lived credentials such as API keys.

**Excludes:**

- payments and other business actions that need a further confirmation
- changes to someone else's account; use Broken Object Level Authorization
- other sessions that remain valid after the change; use Other Sessions Not Revoked After Credential Change

## Summary

The application allowed users to change sensitive account details without authenticating again.

## Background

A session shows that a user signed in at some earlier time. It does not show that the same person is using it now. Someone else may have obtained the session token, may be using an unlocked device, or may have run script in the page.

Access through a session normally ends when the session ends. If the session is enough to change the password or the email address, the attacker can turn this short access into lasting control. The real user may then be unable to sign in or recover the account. A request for the current password or another factor prevents this step.

## Technical Details

The following changes succeeded with an active session alone:

| Change | Endpoint |
| --- | --- |
| `{{change}}` | `{{affected_endpoint}}` |

For example:

```http
{{request_and_response}}
```

After the change, `{{effect}}`.

## Recommendation

Require users to authenticate again immediately before each change that affects sign-in or recovery. Ask for the current password, a second factor, or a passkey, and check it on the server in the same operation as the change.

Apply the requirement to every such change, because one unprotected change is enough. A new email address, for example, allows a password reset. If the application uses a central sign-in service, ask that service for a new sign-in.

Notify the user through an existing contact address when such a detail changes. Offer to revoke other sessions at the same time.

## Reporting Guidance

Check every change that can lead to control of the account, including those in APIs and mobile applications.

Some applications ask again only if the last sign-in was some time ago. State the period that was observed. A period of a few minutes is often acceptable.

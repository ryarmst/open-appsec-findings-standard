---
id: OAFS-0056
title: Users Cannot View or Revoke Active Sessions
kind: missing-defense
type: session-management
targets: [interface, authScheme]
status: draft
revision: 1
item_types: [ui-function]
baseline_risk:
  rating: low
  assumptions: >-
    Sessions last long enough for unauthorized access to continue, and users have no other
    way to end it.
modifiers:
  - id: affects-admin-users
  - id: exposes-sensitive-data
  - id: password-change-revokes-sessions
    condition: Changing the password revokes all other sessions.
    direction: lowers
    affects: [impact]
    strength: minor
    reason: Users have another way to end unauthorized access, although they cannot see it.
mappings:
  cre: ["673-736"]
  cwe:
    none: >-
      No entry describes an application that does not let users manage their sessions.
  asvs_5_0: ["7.5.2"]
  wstg_4_2: {none: No test covers a list of active sessions.}
  owasp_top10_2025: [A07]
  wasms: session-management
references:
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## Scope

**Includes:** an application that does not let users see their active sessions, or does not let them revoke sessions other than the current one.

**Excludes:**

- a function that exists but does not revoke the session on the server; use Session Not Revoked on Sign-Out
- sessions that continue after a credential change; use Other Sessions Not Revoked After Credential Change
- administrators who cannot revoke the sessions of users

## Summary

The application did not let users view and revoke their active sessions.

## Background

A user can be signed in on several devices at once. A list of active sessions, with details such as the device and the last use, lets the user notice one that they do not recognize. A function to revoke sessions lets them respond.

Without these, unauthorized access can remain unnoticed. A user who loses a device or suspects misuse cannot end the sessions concerned and depends on support staff or on the sessions expiring.

## Technical Details

Two sessions were established for the same account from different browsers. The account pages were reviewed for a way to manage them:

| Function | Available |
| --- | --- |
| View active sessions | `{{view_available}}` |
| Revoke one other session | `{{revoke_one_available}}` |
| Revoke all other sessions | `{{revoke_all_available}}` |

## Recommendation

Show users their active sessions with enough detail to recognize each one, such as the device, approximate location, and time of last use. Let them revoke any session or all of them, after they authenticate again.

Include sessions of mobile applications and access granted to connected services.

## Reporting Guidance

Check whether changing the password revokes other sessions. If it does, users have an indirect way to respond, which lowers the risk.

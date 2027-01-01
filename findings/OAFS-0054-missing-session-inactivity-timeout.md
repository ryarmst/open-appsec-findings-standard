---
id: OAFS-0054
title: Missing Session Inactivity Timeout
kind: missing-defense
type: session-management
targets: [authScheme, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0055
    reason: One limits unused sessions and the other limits sessions in use, and an application needs both.
concepts: [security-tokens]
item_types: [security-token, http-endpoint]
baseline_risk:
  rating: low
  assumptions: >-
    The application holds no sensitive data, and an attacker needs access to a device or a
    session token.
modifiers:
  - id: shared-devices-are-common
  - id: exposes-sensitive-data
  - id: affects-admin-users
mappings:
  cre: ["065-782"]
  cwe:
    id: 613
    fit: broader
    note: Covers every session that stays valid too long, whatever the reason.
  asvs_5_0: ["7.3.1"]
  owasp_top10_2025: [A07]
  wasms: session-management
references:
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## Scope

**Includes:** sessions that remain valid without use for longer than the risk of the application justifies, or without any limit. This includes a timeout that only the browser enforces.

**Excludes:**

- a session that can continue without limit while it is used; use Missing Absolute Session Lifetime
- a session that remains valid after sign-out; use Session Not Revoked on Sign-Out
- tokens that are not sessions; use Excessive Token Expiration Time

## Summary

The application did not revoke sessions after an appropriate period of inactivity.

## Background

Users often leave an application without signing out. An inactivity timeout ends a session that has not been used for some time and requires the user to authenticate again.

Without one, an abandoned session remains available. Someone with access to the device can continue it, and a session token that was disclosed earlier stays useful. The right period depends on what the application protects. Minutes can be suitable for a banking application and weeks for a news service.

## Recommendation

The server must revoke sessions after a period of inactivity that matches the risk of the application. Document the period and the reasons for it.

Do not count requests that the page sends by itself, such as checks for new messages, as activity. A warning shortly before the timeout helps users to avoid losing work.

## Reporting Guidance

**Evidence:** the time without activity, the request that was still accepted, and the documented period if there is one.

Compare the result with the client's documented decision, and state why the period is too long for this application. There is no single correct value.

Close the page during the test. Background requests can keep a session active and hide the timeout, which is worth noting in the report.

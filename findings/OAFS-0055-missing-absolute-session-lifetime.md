---
id: OAFS-0055
title: Missing Absolute Session Lifetime
kind: missing-defense
type: session-management
targets: [authScheme, interaction]
status: draft
revision: 1
concepts: [security-tokens]
item_types: [security-token, http-endpoint]
baseline_risk:
  rating: low
  assumptions: >-
    The application holds no sensitive data, and no way to obtain a session token has been
    confirmed.
modifiers:
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: sensitive-actions-need-reauthentication
    condition: The application requires the user to authenticate again before sensitive actions.
    direction: lowers
    affects: [impact]
    strength: minor
    reason: A long session does not give access to the most sensitive functions.
mappings:
  cre: ["065-782"]
  cwe:
    id: 613
    fit: broader
    note: Covers every session that stays valid too long, whatever the reason.
  asvs_5_0: ["7.3.2"]
  owasp_top10_2025: [A07]
  wasms: session-management
references:
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## Scope

**Includes:** sessions that can continue without limit, or for longer than the risk of the application justifies, as long as they are used. This includes tokens that can be renewed again and again without the user authenticating.

**Excludes:**

- a session that remains valid without use; use Missing Session Inactivity Timeout
- tokens that are not sessions; use Excessive Token Expiration Time
- an account that was disabled or deleted but whose sessions continue

## Summary

The application allowed sessions to continue without a maximum lifetime.

## Background

An inactivity timeout ends a session that is not used. It does not end one that an attacker keeps in use. An absolute lifetime sets the longest time that a session can last before the user must authenticate again.

Without it, an attacker who obtains a session token can keep access indefinitely by using it regularly. Sessions based on refresh tokens can have the same problem, if each renewal also extends the time in which the next one is possible.

## Technical Details

A session was kept in use for `{{test_period}}`. The server accepted it throughout and did not require the user to authenticate again.

The session was extended by `{{how_session_was_extended}}`. The application's documented maximum lifetime was `{{documented_lifetime_or_none}}`.

## Recommendation

Set a maximum lifetime for every session, count it from the moment the user authenticated, and enforce it on the server. Choose the period by risk, and document it together with the reasons.

For refresh tokens, store when the user authenticated, and refuse renewal once the maximum is reached.

## Reporting Guidance

Use configuration or source code as evidence where possible, because a test may not run long enough. State which evidence was used.

Compare the result with the client's documented decision. Long sessions can be a deliberate choice for an application with low risk. In that case, check that sensitive actions require the user to authenticate again.

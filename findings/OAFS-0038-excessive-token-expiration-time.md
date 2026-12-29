---
id: OAFS-0038
title: Excessive Token Expiration Time
kind: weakness
type: security-tokens
targets: [authScheme, interaction]
status: draft
revision: 1
concepts: [security-tokens]
item_types: [security-token, http-endpoint, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    An attacker must first obtain the token. It gives limited access to the account of an
    ordinary user.
modifiers:
  - id: token-gives-full-account-access
    condition: The token gives control of an account, as a password reset link does.
    direction: raises
    affects: [impact]
    strength: major
    reason: Disclosure of the token leads to a takeover of the account.
  - id: token-is-easily-disclosed
    condition: The token is stored or sent where others can read it, such as in URLs, logs, or a shared mailbox.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker has a realistic way to obtain the token.
  - id: affects-admin-users
  - id: token-can-be-revoked
    condition: The token is revoked reliably when it is used, replaced, or reported as lost.
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: The time in which a disclosed token can be used is often shorter than its lifetime.
mappings:
  cre: ["816-631", "681-823"]
  cwe:
    id: 613
    fit: narrower
    note: Covers sessions and session tokens. This finding also covers other tokens, such as password reset links.
  asvs_5_0: ["6.4.1", "6.5.5", "10.4.3"]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Forgot Password Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html
  - title: OWASP OAuth 2.0 Protocol Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html
---

## Scope

**Includes:** a security token that remains valid for longer than its purpose needs, or that never expires. Examples are password reset links, one-time codes, invitation links, OAuth authorization codes, and access tokens.

**Excludes:**

- sessions that do not end; use Missing Session Inactivity Timeout or Missing Absolute Session Lifetime
- a token that is accepted after its stated expiration time; use Token Expiration Not Enforced
- a token that can be used more than once; use Single-Use Token Not Revoked After Use

## Summary

The application issued a security token that remained valid for longer than its purpose required.

## Background

An expiration time limits how long a token can be misused after it is disclosed. Tokens can be disclosed in many ways, for example through email accounts, browser history, logs, or a lost device. The application often cannot detect this.

A token needs to be valid only for as long as its purpose takes. A password reset takes minutes, and a one-time code even less. If the token stays valid for days, an attacker who later gains access to an old email or log entry can still use it. Long lifetimes carry the most risk for self-contained tokens, because these are harder to revoke.

## Technical Details

The `{{token_purpose}}` token issued by `{{issuing_component}}` was valid for `{{lifetime}}`. This was established by `{{evidence}}`.

Its purpose required only `{{needed_lifetime}}`, because `{{reason}}`.

## Recommendation

Give each type of token the shortest lifetime that its purpose allows, and enforce it on the server. Common values are 10 minutes or less for one-time codes, an hour or less for password reset links, and minutes for access tokens that can be renewed.

Revoke tokens as soon as they are used, replaced, or no longer needed. Requesting a new password reset link, for example, must revoke the earlier one.

## Reporting Guidance

Explain why the lifetime is too long for this purpose. The same period can be right for one type of token and wrong for another.

Report several types of token together, and place them in separate risk groups if what they grant differs.

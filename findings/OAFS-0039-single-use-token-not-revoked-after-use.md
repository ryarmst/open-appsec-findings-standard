---
id: OAFS-0039
title: Single-Use Token Not Revoked After Use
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
    An attacker must first obtain the token, which expires within a short time. It gives
    limited access to the account of an ordinary user.
modifiers:
  - id: token-gives-full-account-access
    condition: The token gives control of an account, as a password reset link does.
    direction: raises
    affects: [impact]
    strength: major
    reason: Disclosure of the token leads to a takeover of the account.
  - id: remaining-lifetime-is-long
    condition: The token stays valid for days or longer after its first use.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: An attacker has more time to obtain and use the token.
  - id: affects-admin-users
mappings:
  cre: ["168-186"]
  cwe:
    none: >-
      No entry describes a token that stays valid after its single use. CWE-613 covers
      sessions, and CWE-294 covers the replay of intercepted messages.
  asvs_5_0: ["6.4.1", "10.4.2", "10.4.5"]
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

**Includes:** a security token that is meant for one use but is accepted again. Examples are password reset links, activation and sign-in links, OAuth authorization codes, and refresh tokens that are replaced at each use.

**Excludes:**

- second-factor codes; use One-Time Code Not Revoked After Use
- tokens that are meant to be used many times, such as access tokens
- a token that remains valid for too long without being used; use Excessive Token Expiration Time

## Summary

The application did not revoke a single-use token after it was used.

## Background

Some tokens stand for one action, such as setting a new password. Once the action is complete, the token has no further purpose, and the server must revoke it.

If it does not, everyone who can obtain a copy can repeat the action until the token expires. Copies remain in places such as mailboxes, browser history, and logs. For a password reset link, this means that an attacker can set another password after the user has finished. For tokens such as OAuth authorization codes, a second use is also a sign that the token was stolen. An application that accepts it misses this signal.

## Technical Details

The `{{token_purpose}}` token was used successfully at `{{affected_endpoint}}`. The same token was then sent again after `{{time_between_uses}}`, and the server accepted it:

```http
{{second_request_and_response}}
```

The token remained valid for `{{remaining_lifetime}}` after its first use.

## Recommendation

Revoke the token on the server in the same operation that performs the action. Two requests that arrive at the same time must not both succeed.

If the token is self-contained, store its identifier when it is used and refuse it from then on. Revoke all other unused tokens for the same purpose and account as well. For OAuth authorization codes and refresh tokens, treat a second use as theft and also revoke the tokens that were issued from the first.

## Reporting Guidance

Confirm that the second use had an effect, such as a second change of the password. A page that merely opens again does not prove it.

Link scanners in email systems open links before the user does. An application may allow more than one visit for this reason, but the action itself must still happen only once.

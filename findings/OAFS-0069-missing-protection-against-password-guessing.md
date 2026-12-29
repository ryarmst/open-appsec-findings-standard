---
id: OAFS-0069
title: Missing Protection Against Password Guessing
aliases: [Missing Brute Force Protection]
kind: missing-defense
type: authentication
targets: [interaction, authScheme]
status: draft
revision: 1
related:
  - id: OAFS-0031
    reason: A list of valid accounts makes guessing passwords faster.
item_types: [http-endpoint, graphql-operation, soap-operation]
baseline_risk:
  rating: medium
  assumptions: >-
    Anyone can try passwords for accounts of ordinary users, some of whom use weak or
    disclosed passwords. No second factor is required.
modifiers:
  - id: affects-admin-users
  - id: exposes-sensitive-data
  - id: second-factor-required
  - id: internal-network-only
  - id: limit-exists-for-some-methods
    condition: A limit stops some methods of guessing, such as many attempts on one account, but not others.
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: An attacker has fewer ways to guess, and needs more time or accounts.
suggested_by:
  - all:
      repeated-password-failures: [no-change]
    confirm: No other limit applies, such as one for the source address or for a larger number of attempts.
  - all:
      repeated-password-failures: [limit-can-be-reset]
    confirm: The number of attempts that remain possible gives a realistic chance to guess a password.
mappings:
  cre: ["802-056"]
  cwe: {id: 307, fit: exact}
  asvs_5_0: ["6.3.1"]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: rate-limiting
references:
  - title: OWASP Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
  - title: OWASP Credential Stuffing Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** functions that check a password and do not limit how many attempts can be made. This covers many passwords for one account, a few common passwords for many accounts, and names with passwords that were disclosed elsewhere. It also covers a limit that is easy to avoid, for example by changing a header.

**Excludes:**

- one-time codes; use One-Time Code Attempts Not Limited
- limits on functions that do not check a password; use Missing Rate Limiting
- weak passwords themselves; use Weak Passwords Accepted

## Summary

The application did not limit repeated attempts to guess passwords.

## Background

Attackers try passwords automatically. They may try many passwords for one account, or a few common ones for a large number of accounts. They also use lists of names and passwords from breaches of other services, because many people use the same password more than once.

If the application does not slow or stop this, the only remaining protection is the strength of each password. The method that is tried decides which limit helps. A limit for each account does not stop an attacker who tries one password on every account, and a limit for each source address does not stop one who uses many addresses.

## Technical Details

The `{{affected_endpoint}}` function accepted `{{number_of_attempts}}` failed attempts within `{{period}}` from `{{number_of_sources}}` source addresses. The attempts were made against `{{number_of_accounts}}` accounts.

After these attempts, the correct password was accepted without a delay or a further step:

```http
{{request_and_response}}
```

The following limits were found: `{{limits_found}}`.

## Recommendation

Limit failed attempts for each account and for each source, and watch for a high number of failures across all accounts. Increase the delay with each failure, or require a further step. Apply the limits to every function that checks a password, including APIs and the change of a password.

Avoid locking accounts until someone unlocks them, because an attacker can then lock out users on purpose. Take the source address only from a component that the application trusts.

Require multi-factor authentication, and refuse passwords that are known from breaches. Both reduce what a guessed password is worth.

## Reporting Guidance

State how many attempts were made and in what time. A limit may exist above that number.

Agree on test accounts and numbers with the client, because the test can lock accounts of real users. Use accounts created for the test.

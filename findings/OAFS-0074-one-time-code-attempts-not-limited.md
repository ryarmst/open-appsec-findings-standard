---
id: OAFS-0074
title: One-Time Code Attempts Not Limited
kind: vulnerability
type: authentication
targets: [interaction, authScheme]
status: draft
revision: 1
related:
  - id: OAFS-0037
    reason: The number of possible codes and the number of attempts together decide whether a code can be guessed.
concepts: [multi-factor-authentication]
item_types: [http-endpoint, graphql-operation, soap-operation]
baseline_risk:
  rating: medium
  assumptions: >-
    The code is a second factor, so an attacker must know the password of an ordinary
    user. A code can be guessed with realistic effort.
modifiers:
  - id: code-is-only-factor
  - id: affects-admin-users
  - id: exposes-sensitive-data
  - id: guessing-takes-too-long
    condition: A partial limit or a slow response makes the chance of success very small, even over a long period.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: An attacker is unlikely to succeed before being noticed.
suggested_by:
  - all:
      one-time-code-failures: [no-limit, limit-can-be-reset]
    confirm: The number of attempts that remain possible gives a realistic chance to guess the code.
mappings:
  cre: ["802-056"]
  cwe:
    id: 307
    fit: broader
    note: Covers every kind of authentication, including passwords.
  asvs_5_0: ["6.6.3"]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: rate-limiting
references:
  - title: OWASP Multifactor Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html
---

## Scope

**Includes:** functions that check a one-time code and do not limit wrong attempts enough to prevent guessing. The code can be a second factor, or can alone confirm a sign-in, a password reset, or a change. This includes a limit that starts again with a new code, session, or source address.

**Excludes:**

- guessing of passwords; use Missing Protection Against Password Guessing
- a code that has too few possible values; use One-Time Code Has Insufficient Entropy
- a code that is accepted again after its use; use One-Time Code Not Revoked After Use

## Summary

The application did not sufficiently limit attempts to guess a one-time code.

## Background

One-time codes are short so that people can type them. A code of six digits has only one million possible values. It is safe only if an attacker can try very few of them.

If attempts are not limited, an attacker can send many requests until one is correct. A short lifetime helps, but is often not enough. The attacker can request a new code and continue, and each round adds to the chance of success. Limits that count attempts for each code, session, or source address have the same weakness if any of these can be replaced freely.

If the code is a second factor, the attacker also needs the password. If the code alone resets a password, no other knowledge is needed.

## Technical Details

The `{{affected_endpoint}}` function checked a code of `{{code_format}}`, which was valid for `{{lifetime}}`. It accepted `{{number_of_attempts}}` wrong attempts within `{{period}}`. The correct code was then still accepted:

```http
{{request_and_response}}
```

A new code could be requested `{{limit_on_new_codes}}`. At the measured rate, the chance to guess a code was about `{{chance_per_code}}` for each code.

## Recommendation

Revoke the code after a small number of wrong attempts, such as five. Also limit the attempts and the number of new codes for each account over a longer period, so that a new code does not start the count again.

Count attempts on the server and for the account, not only for the session or source address. Make sure that requests sent at the same time are all counted. Notify the user when many attempts fail.

Consider longer codes, or a method that cannot be guessed, such as a passkey.

## Reporting Guidance

Calculate the chance of success from the number of possible values, the measured rate, and the lifetime. Include what a new code adds. This shows whether the attack is practical.

Use only test accounts, and keep the rate at a level that the client has agreed to.

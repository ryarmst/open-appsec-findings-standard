---
id: OAFS-0031
title: Response Reveals Whether Account Exists
aliases: [Account Enumeration, User Enumeration, Username Enumeration]
kind: weakness
type: authentication
targets: [interface, interaction, observation]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation]
baseline_risk:
  rating: low
  assumptions: >-
    Anyone can test names, but the existence of an account is not private, and sign-in
    attempts are limited.
modifiers:
  - id: account-existence-is-private
    condition: Having an account reveals something private, such as a health condition or membership.
    direction: raises
    affects: [impact]
    strength: major
    reason: The response itself discloses personal information.
  - id: password-guessing-not-limited
    condition: Nothing slows or stops repeated sign-in attempts.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: Valid names can be used directly for password guessing.
  - id: names-are-already-public
    condition: Account names are public or follow from public information, such as staff email addresses.
    direction: lowers
    affects: [impact]
    strength: minor
    reason: The attacker learns little that is new.
suggested_by:
  - all:
      login-failure-response: [reveals-valid-accounts]
    confirm: The application does not reveal account names on purpose.
mappings:
  cre:
    none: >-
      OpenCRE has no requirement about responses that reveal valid accounts.
  cwe:
    id: 203
    fit: broader
    note: Covers any difference in behavior that reveals information, and not only the existence of accounts.
  asvs_5_0: ["6.3.8"]
  wstg_4_2: [WSTG-IDNT-04]
  owasp_top10_2025: [A07]
  wasms: authentication
references:
  - title: OWASP Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
---

## Scope

**Includes:** any difference between responses for accounts that exist and accounts that do not, in sign-in, registration, password reset, or similar functions. The difference can be, for example, in the text, the status code, the headers, or the response time.

**Excludes:**

- lists or profiles of users that the application shows on purpose
- missing limits on repeated sign-in attempts; use Missing Protection Against Password Guessing
- identifiers of records other than accounts

## Summary

The application's responses showed whether an account existed for a given account identifier.

## Background

Functions that accept an account identifier, such as a username, email address, or phone number, often behave differently when the account is unknown. A sign-in page may say that the user does not exist, or may answer faster because it did not check a password. An attacker can use the difference to test a list of identifiers. This is commonly called account enumeration.

A list of valid accounts makes password guessing and targeted phishing more effective. In some applications, the existence of an account is itself private, for example in a health service.

## Technical Details

The response from `{{affected_endpoint}}` differed between accounts that existed and accounts that did not:

| Account | Response |
| --- | --- |
| Exists | `{{response_existing}}` |
| Does not exist | `{{response_unknown}}` |

The difference was confirmed with `{{number_of_attempts}}` attempts for each case.

## Recommendation

Return the same response whether or not the account exists. Use the same message, status code, and amount of work in sign-in, registration, and password reset.

For sign-in, verify a password hash even if the account is unknown, so that the response time does not differ. For registration and password reset, confirm the request on the page in neutral terms, and send the details through a channel that only the account owner can read, such as email.

Limit the number of attempts from one source, so that any remaining difference is slow to use.

## Reporting Guidance

Check every function that accepts an account name, because one is often missed. List each in the same finding.

Repeat timing measurements often enough to rule out chance, and state the numbers. Some applications accept the disclosure in registration so that users can see that a name is taken. Record this as the client's decision.

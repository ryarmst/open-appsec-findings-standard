---
id: OAFS-0070
title: Weak Passwords Accepted
aliases: [Weak Password Policy, Weak Password Requirements]
kind: weakness
type: authentication
targets: [interface, interaction, authScheme]
status: draft
revision: 1
related:
  - id: OAFS-0069
    reason: Weak passwords and unlimited attempts each make guessing easier.
item_types: [http-endpoint, ui-function]
baseline_risk:
  rating: low
  assumptions: >-
    Attempts to guess passwords are limited, and it is not known whether users have weak
    passwords.
modifiers:
  - id: affects-admin-users
  - id: second-factor-required
  - id: common-passwords-are-in-use
    condition: Accounts are known to use common or breached passwords.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: Accounts can be taken over with a few attempts each.
  - id: password-guessing-not-limited
    condition: Nothing slows or stops repeated sign-in attempts.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker can try enough passwords to find the weak ones.
suggested_by:
  - all:
      password-minimum-length: [under-8]
    confirm: The function sets the password of a user and not a different value, such as a PIN for a device.
  - all:
      common-password-check: [accepted, common-refused-breached-accepted]
    confirm: The function sets the password of a user and not a different value, such as a PIN for a device.
  - result: review
    all:
      password-minimum-length: [from-8-to-14]
    unless:
      second-factor-requirement: [always]
    confirm: The password is the only factor for the affected accounts, and they need stronger protection than the usual minimum gives.
mappings:
  cre: ["027-555", "576-651"]
  cwe: {id: 521, fit: exact}
  asvs_5_0: ["6.2.1", "6.2.4", "6.2.11", "6.2.12"]
  wstg_4_2: [WSTG-ATHN-07]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
  - title: NIST SP 800-63B-4, Authentication and Authenticator Management
    url: https://pages.nist.gov/800-63-4/sp800-63b.html
---

## Scope

**Includes:** an application that lets users set passwords that are easy to guess. Such passwords are short, common, known from breaches, or based on the name of the user, organization, or product.

**Excludes:**

- rules that make strong passwords harder to use, such as a low maximum length
- passwords that a product was shipped with; use Default Credentials Not Removed
- how the application stores passwords

## Summary

The application allowed users to set passwords that are easy to guess.

## Background

The strength of a password depends mostly on its length and on how likely someone is to try it. Attackers begin with short and common passwords and with those from known breaches. Such a password offers little protection, even if it contains different kinds of characters.

Users often choose passwords that are easy to remember. The application is the only place where this can be checked, and it must do so when the password is set. A weak password can be guessed at sign-in. If the stored hashes are disclosed, it is also among the first to be found.

## Technical Details

The `{{affected_function}}` function accepted the following passwords for a test account:

| Password | Why it is weak |
| --- | --- |
| `{{example_password}}` | `{{reason}}` |

The shortest password that was accepted had `{{minimum_length}}` characters. The application `{{did_or_did_not}}` compare passwords with a list of common or breached passwords.

## Recommendation

Require at least 8 characters, and preferably 15. Compare each new password with a list of common passwords and of passwords from known breaches, and refuse those that match. Also refuse passwords based on the name of the organization or product.

Do not require certain kinds of characters. Such rules lead to predictable patterns. Allow long passwords, all characters, and pasting, so that password managers work.

Apply the check on the server wherever a password can be set, including registration, change, and reset.

## Reporting Guidance

Use invented passwords and those on public lists. Never include the password of a real user.

A minimum of 8 to 14 characters is common. NIST SP 800-63B-4 requires at least 15 if the password is the only factor, and 8 if a second factor is also required. Agree with the client which of these applies before reporting the length alone.

If the application has no sign-in of its own, such as when it uses a central service, report the finding for the service that sets the rules.

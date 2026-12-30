---
id: OAFS-0095
title: Weak Password Hashing
aliases: [Insecure Password Storage]
kind: weakness
type: cryptography
targets: [technology, state]
status: draft
revision: 1
related:
  - id: OAFS-0070
    reason: Weak passwords are found first when stored hashes are disclosed.
item_types: [code-location, component]
baseline_risk:
  rating: medium
  assumptions: >-
    The passwords belong to ordinary users and are hashed with a salt and a fast function.
    No way to obtain the hashes is known.
modifiers:
  - id: hashes-can-be-obtained
    condition: The stored values were disclosed, or another finding lets an attacker read them.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker can begin to recover passwords now.
  - id: password-without-salt
    condition: No salt is used, or the same salt is used for all passwords.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: An attacker can test one guess against all accounts at once.
  - id: passwords-can-be-read-directly
    condition: Passwords are stored in plain text, or with encryption whose key is available to the application.
    direction: raises
    affects: [impact]
    strength: major
    reason: Even strong passwords are disclosed.
  - id: only-settings-are-low
    condition: A password hashing function with a salt for each password is used, and only its cost settings are below current guidance.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: Recovering passwords still takes much work.
  - id: second-factor-required
suggested_by:
  - all:
      password-storage-method: [fast-hash, recoverable, weak-settings]
    confirm: The stored values are passwords of users and not random tokens.
mappings:
  cre: ["622-203", "078-427"]
  cwe:
    id: 916
    fit: narrower
    note: Covers hashes that are too fast, but not passwords in plain text or with reversible encryption.
  asvs_5_0: ["11.4.2"]
  wstg_4_2: [WSTG-CRYP-04]
  owasp_top10_2025: [A04]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Password Storage Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
---

## Scope

**Includes:** passwords of users that are stored in a way that makes them easy to recover. This covers a fast hash function such as MD5 or SHA-256, a missing salt, a password hashing function with settings that are too low, reversible encryption, and plain text.

**Excludes:**

- passwords and keys that the application itself needs to sign in to other systems
- rules for which passwords users can choose; use Weak Passwords Accepted
- hash functions used for other purposes, such as file checks

## Summary

The application stored passwords in a way that made them easy to recover.

## Background

An application does not need to know the passwords of its users. It needs only a value to compare with. A password hashing function creates such a value. It is slow on purpose and often needs much memory, so that trying many passwords takes a long time. A salt, which is a random value for each password, forces an attacker to work on every password separately.

General hash functions are built to be fast. If the stored values are disclosed, an attacker can test billions of passwords each second on a graphics card. Most passwords that people choose are found quickly. If passwords are encrypted, the attacker needs only the key. Plain text needs no work at all.

The passwords can then be used to sign in to the application, and also to other services where users have the same password.

## Technical Details

Passwords were stored with `{{method_and_settings}}`. This was determined from `{{source_of_evidence}}`:

```text
{{example_of_stored_value_or_code}}
```

A salt `{{was_or_was_not}}` used. The storage contained about `{{number_of_accounts}}` accounts.

## Recommendation

Use a password hashing function with current settings. The OWASP Password Storage Cheat Sheet recommends Argon2id with at least 19 MiB of memory, 2 iterations, and 1 degree of parallelism. If certified algorithms are required, use PBKDF2 with HMAC-SHA-256 and at least 600,000 iterations. Use a maintained library, which also creates the salt.

Protect existing passwords at once, and do not wait until each user signs in. Apply the new function to the stored hashes, and replace the result with a direct hash at the next sign-in. Delete the old values, also in backups where possible.

Review the settings regularly, because hardware becomes faster.

## Reporting Guidance

Never include hashes of real users in the report. Use the value of a test account.

Do not try to recover real passwords unless the client has agreed. The method is sufficient evidence.

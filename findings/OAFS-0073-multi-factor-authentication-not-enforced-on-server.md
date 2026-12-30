---
id: OAFS-0073
title: Multi-Factor Authentication Not Enforced on Server
aliases: [Multi-Factor Authentication Bypass]
kind: vulnerability
type: authentication
targets: [interface, interaction, authScheme, workflow]
status: draft
revision: 1
related:
  - id: OAFS-0047
    reason: Both can let a user skip the second factor. The difference is whether a token of the wrong type is the cause.
concepts: [multi-factor-authentication]
item_types: [http-endpoint, graphql-operation, ui-function, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    An attacker must know the password of an ordinary user, and then has full access to
    that account.
modifiers:
  - id: affects-admin-users
  - id: exposes-sensitive-data
  - id: only-some-functions-reachable
    condition: Only functions with little value can be used before the second factor.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The protected parts of the account still need the second factor.
suggested_by:
  - all:
      access-before-second-factor: [everything, some-functions]
    confirm: The functions are protected and need a second factor. The cause is not a token of the wrong type.
mappings:
  cre: ["576-042", "524-446"]
  cwe:
    id: 304
    fit: broader
    note: Covers any step of authentication that is left out.
  asvs_5_0: ["6.3.3", "6.3.4"]
  wstg_4_2: [WSTG-ATHN-04]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Multifactor Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html
---

## Scope

**Includes:** an application that requires a second factor but gives access without it. For example, the server may create a full session after the password and rely on the page to ask for the code. It may trust a value from the client that says the step is complete, or accept a code that belongs to another account. Another way of signing in may also leave the step out.

**Excludes:**

- accounts that do not need a second factor; use Multi-Factor Authentication Not Required
- a token from an unfinished sign-in that is accepted because its type is not checked; use Token Type Not Validated
- codes that can be guessed; use One-Time Code Attempts Not Limited
- account recovery that leaves out the second factor

## Summary

The application gave access to accounts without confirming that the required second factor had been provided.

## Background

Sign-in with several factors takes more than one request. Between them, the server must remember which steps are complete and allow nothing except the next one.

If the server does not check this, the second factor exists only in the interface. An attacker who knows the password can skip the page that asks for the code and use the application directly. The user and the owner of the application believe that the account is protected, so a disclosed password may not be treated as urgent.

## Technical Details

Accounts with the `{{role}}` role are required to provide `{{second_factor}}`. After the password was accepted, the second step was avoided by `{{method}}`.

The following request succeeded although no second factor had been provided:

```http
{{request}}
```

```http
{{response}}
```

The access was the same as after a complete sign-in, `{{with_or_without_exceptions}}`.

## Recommendation

Record the state of each sign-in on the server, and create the session only after every required factor has been verified. Until then, permit only the requests that complete the sign-in.

Check the state in one shared mechanism that every protected function uses. Bind each code to the account and the sign-in attempt for which it was issued. Do not accept information from the client about which steps are complete.

Apply the same requirement to every way of signing in, such as mobile applications, APIs, and older versions.

## Reporting Guidance

Use an account that has a second factor set up, and confirm that the normal sign-in asks for it.

State how the step was avoided, because the fix depends on it. If several ways exist, list each one.

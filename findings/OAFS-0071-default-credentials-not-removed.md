---
id: OAFS-0071
title: Default Credentials Not Removed
aliases: [Default Password]
kind: vulnerability
type: authentication
targets: [technology, targetScope, interaction, authScheme]
status: draft
revision: 1
item_types: [component, host-or-service, http-endpoint, system-identity]
baseline_risk:
  rating: high
  assumptions: >-
    Anyone who can reach the component can sign in to an account with access to non-public
    data or functions.
modifiers:
  - id: account-is-administrative
    condition: The account can administer the component or run code or queries on it.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can take control of the component.
  - id: exposes-sensitive-data
  - id: internal-network-only
  - id: account-has-few-privileges
    condition: The account can view or change only data without security or business effect.
    direction: lowers
    affects: [impact]
    strength: major
    reason: Signing in gives an attacker little.
suggested_by:
  - all:
      default-credentials: [accepted]
    confirm: The account gives access to more than a public demonstration.
mappings:
  cre: ["065-183"]
  cwe: {id: 1392, fit: exact}
  asvs_5_0: ["6.3.2", "13.2.3"]
  wstg_4_2: [WSTG-ATHN-02]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
  - title: "CWE-1392: Use of Default Credentials"
    url: https://cwe.mitre.org/data/definitions/1392.html
---

## Scope

**Includes:** an account, key, or other credential that still has the value it was shipped or installed with. This covers applications, administration consoles, databases, devices, and accounts that one system uses to sign in to another.

**Excludes:**

- a weak password that a person chose; use Weak Passwords Accepted
- a key that signs tokens and is publicly known; use Token Signing Key Has Insufficient Entropy
- a secret that is unique to the application but was disclosed; use the finding that names the place, such as Secret Stored in Source Code

## Summary

A component accepted the default credentials that it was shipped with.

## Background

Many products contain an account for the first setup. Its name and password are often the same in every installation and appear in public documentation. The account is meant to be removed or changed before the product is used.

If this does not happen, anyone who can reach the sign-in function can use it. No guessing is needed, and a limit on failed attempts does not help. Such accounts often have full administrative access. An attacker may be able to read or change data, change the configuration, or use the component to reach other systems.

## Technical Details

The `{{component}}` component on `{{host_or_url}}` accepted the default credentials of the `{{account_name}}` account. The password is published in `{{source_of_default}}`.

The account allowed `{{privileges}}`. The component could be reached from `{{network_location}}`.

## Recommendation

Disable the default account and create individual accounts for the people and systems that need access. If the account cannot be disabled, set a unique password from a cryptographically secure random generator, and store it in a secrets management system.

Review the logs of the component for use of the account, because others may have found it earlier. Check other installations of the same product.

Make the change of default credentials part of the installation, and test for them automatically before a system goes into use. Limit access to administration functions to the networks that need it.

## Reporting Guidance

Tell the client at once if the component can be reached from the internet.

Do not include the password if it still works when the report is delivered. A reference to the documentation of the product is enough. Limit the test to signing in and viewing what the account may do.

---
id: OAFS-0083
title: Secret Included in Client-Side Code
kind: vulnerability
type: data-handling-and-exposure
targets: [interface, technology, observation]
status: draft
revision: 1
related:
  - id: OAFS-0084
    reason: A secret that is sent to users is often also in the source code. The difference is who can read it.
item_types: [secret, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    The secret works, and gives access to non-public data or functions of a service that
    can be reached from the internet.
modifiers:
  - id: secret-grants-administrative-access
  - id: secret-has-few-privileges
  - id: secret-is-no-longer-valid
  - id: internal-network-only
    note: Applies if the service that accepts the secret can be reached only from that network.
suggested_by:
  - all:
      client-side-secrets: [secret-found]
    confirm: The provider does not intend the value to be public.
  - result: review
    all:
      client-side-secrets: [possible-secret]
    confirm: The value gives access to something that users are not meant to have.
mappings:
  cre: ["774-888", "232-325"]
  cwe:
    id: 798
    fit: broader
    note: Covers credentials in any code, and not only in code that is sent to users.
  asvs_5_0: ["13.3.1"]
  wstg_4_2: [WSTG-INFO-05]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP Secrets Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
---

## Scope

**Includes:** a password, key, or token that is sent to every user as part of the application. It can be in a script, a page, a configuration file that the page loads, or the package of a mobile or desktop application.

**Excludes:**

- values that are public by design, such as a publishable key that its provider allows only for limited actions
- the token of the current user; use the finding on browser storage or session cookies that fits
- a secret in code that is not sent to users; use Secret Stored in Source Code

## Summary

The application included a secret in code that is sent to users.

## Background

Applications use secrets such as API keys to identify themselves to other services. A secret works only if nobody else knows it. Code that runs on the user's device cannot keep one, because the user can read everything that the device receives. Minified or obfuscated code does not change this.

Anyone who can open the application can copy the secret and use the service directly. They then have all rights that the secret grants, without the checks that the application makes. They may be able to read or change data, cause costs, or act in the name of the organization.

## Technical Details

The file `{{file_or_package}}` contained `{{kind_of_secret}}`. The file could be read by `{{who_can_read}}`.

The secret was confirmed to give access to `{{service}}`. It allowed `{{permitted_actions}}`.

## Recommendation

Revoke the secret and create a new one. Assume that the old one is known to others, and check the logs of the service for its use.

Move calls that need a secret to the server. The server holds the secret, checks what the user may do, and calls the service. If the device must call the service directly, issue a token for each user that expires soon and allows only what that user needs.

For keys that are public by design, set the limits that the provider offers, such as allowed origins and functions. Scan each build for secrets before it is released.

## Reporting Guidance

Tell the client at once if the secret still works, and do not wait for the report.

Never include the secret in the report. Name its kind and place, and show at most the first few characters. Use only harmless requests to confirm what it permits, and only if the client has agreed to this.

Check the documentation of the provider before reporting a key. Many keys in pages are meant to be public.

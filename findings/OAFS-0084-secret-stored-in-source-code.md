---
id: OAFS-0084
title: Secret Stored in Source Code
aliases: [Hard-Coded Secret]
kind: weakness
type: data-handling-and-exposure
targets: [technology, application]
status: draft
revision: 1
related:
  - id: OAFS-0087
    reason: Disclosed source control metadata also discloses every secret in the code and its history.
item_types: [secret, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    The secret works and gives access to non-public data or functions. Only people who
    develop the application can read the code.
modifiers:
  - id: secret-grants-administrative-access
  - id: secret-has-few-privileges
  - id: secret-is-no-longer-valid
  - id: code-is-widely-shared
    condition: The code can be read by people outside the team that develops the application, such as suppliers or the public.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: More people can find and use the secret.
suggested_by:
  - result: review
    all:
      source-control-metadata-access: [readable]
    confirm: The code or its history contains a secret.
mappings:
  cre: ["774-888", "340-375"]
  cwe: {id: 798, fit: exact}
  asvs_5_0: ["13.3.1"]
  wstg_4_2: [WSTG-CRYP-03]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP Secrets Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
---

## Scope

**Includes:** a password, key, or token in source code, or in a file that is kept with it, such as a configuration file, a script, or a container definition. This also covers a secret that was removed but remains in the history of the repository.

**Excludes:**

- a secret in code that is sent to users; use Secret Included in Client-Side Code
- invented values for local tests that give no access to a shared system
- secrets that are encrypted, if the key is kept elsewhere

## Summary

The source code of the application contained a secret.

## Background

Source code is made to be shared and copied. Developers, build systems, and code analysis services all receive it, and copies remain on many devices. A secret in the code is available to all of them, although few of them need it.

The secret also becomes hard to change, because this needs a new release. Deleting it from the current version is not enough, because the repository keeps earlier versions. If the code is ever disclosed, all secrets in it are disclosed as well.

## Technical Details

The file `{{file}}` in the repository `{{repository}}` contained `{{kind_of_secret}}`. It was added in commit `{{commit}}` and `{{is_or_is_not}}` present in the current version.

The repository could be read by `{{who_can_read}}`. The secret `{{was_or_was_not_confirmed}}` to work, and is used for `{{purpose}}`.

## Recommendation

Revoke the secret and create a new one. Do this even if the secret was already removed from the code.

Store secrets in a secrets management system, and give them to the application when it starts or when it needs them. Allow each application to read only its own secrets, and use different ones for each environment.

Scan new changes for secrets before they are accepted, and scan the existing history once. Where the platform offers it, use an identity that needs no stored secret.

## Reporting Guidance

Never include the secret in the report. Give the file, line, and commit, so that the client can find it.

Report all secrets in one finding, with an item for each. Rate them by what they give access to and by who can read the code.

If another finding describes how the code became public, such as Source Control Metadata Publicly Accessible, that finding carries the risk of the disclosure. Rate this one by who has access to the repository.

---
id: OAFS-0089
title: Configuration Files Publicly Accessible
kind: vulnerability
type: data-handling-and-exposure
targets: [interface, targetScope, observation]
status: draft
revision: 1
parent: OAFS-0085
item_types: [public-file]
baseline_risk:
  rating: medium
  assumptions: >-
    Anyone can download the files. They contain credentials, but only for systems that an
    attacker cannot reach.
modifiers:
  - id: credentials-can-be-used
    condition: The files contain a credential or key that an attacker can use, for example for a service on the internet.
    direction: raises
    affects: [impact]
    strength: major
    reason: The attacker gains the access that the credential gives.
  - id: files-contain-no-credentials
    condition: The files contain only settings that describe the application.
    direction: lowers
    affects: [impact]
    strength: major
    reason: An attacker learns about the application, but gains no access.
  - id: content-is-already-public
  - id: internal-network-only
suggested_by:
  - all:
      configuration-file-access: [readable]
    confirm: The file contains settings that are not meant for users.
mappings:
  cre: ["314-701"]
  cwe:
    id: 552
    fit: broader
    note: Covers every kind of file, and not only configuration.
  asvs_5_0: ["13.4.7"]
  wstg_4_2: [WSTG-CONF-03, WSTG-CONF-04]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP Web Security Testing Guide 4.2, Old Backup and Unreferenced Files
    url: https://wstg.owasp.org/v4.2/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/04-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information/
---

## Scope

**Includes:** files with settings of the server or application that can be downloaded, such as `.env` files, deployment descriptions, and server settings.

**Excludes:**

- configuration that the page itself needs and that contains no secrets
- a copy of a configuration file with another ending; use Backup Files Publicly Accessible
- secrets in code or configuration that the page loads; use Secret Included in Client-Side Code

## Summary

Configuration files could be downloaded from the application.

## Background

Applications read settings such as database names, internal hosts, and credentials from files. These files are often in the main folder of a project. If the web server publishes that folder, it may send them like any other file, because it does not know that they are special.

The names are usually the same for every application that uses a certain framework, so attackers search for them automatically. The settings show how the application is connected to other systems. If they contain credentials or keys, an attacker may be able to access these systems or create valid session tokens.

## Technical Details

The following files could be downloaded without `{{required_access}}`:

| URL | Content |
| --- | --- |
| `{{url}}` | `{{content}}` |

For example:

```http
{{request_and_response}}
```

The files contained `{{kinds_of_settings}}`. The credentials `{{could_or_could_not}}` be used from `{{network_location}}`.

## Recommendation

Remove the files from the published folder. Revoke all credentials and keys that they contained, and check the logs of the affected systems for their use.

Deploy only the files that the application needs, from a build that creates a clean folder. Keep all other files outside the folder that the web server publishes. Refuse requests for hidden files in the web server.

Keep secrets in a secrets management system and not in configuration files. A file that becomes public then reveals less.

## Reporting Guidance

Never include credentials in the report. Name their kind, and tell the client at once if they work.

Do not use credentials for other systems unless the client has agreed to this. Without a test, state that their use was not confirmed.

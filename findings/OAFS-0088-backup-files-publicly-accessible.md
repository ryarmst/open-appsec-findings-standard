---
id: OAFS-0088
title: Backup Files Publicly Accessible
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
    Anyone can download source code or older data. The files contain no credentials or
    regulated data.
modifiers:
  - id: exposes-sensitive-data
  - id: content-is-already-public
  - id: internal-network-only
suggested_by:
  - all:
      backup-file-access: [readable]
    confirm: The file is not offered to users on purpose.
mappings:
  cre: ["314-701", "614-353"]
  cwe: {id: 530, fit: exact}
  asvs_5_0: ["13.4.7"]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP Web Security Testing Guide 4.2, Old Backup and Unreferenced Files
    url: https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/04-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information
---

## Scope

**Includes:** copies of code or data that can be downloaded, such as archives, database exports, and files that an editor saved under another name.

**Excludes:**

- metadata of a source control tool; use Source Control Metadata Publicly Accessible
- backups in cloud storage that anyone can read
- backups that users create of their own data

## Summary

Backup files could be downloaded from the application.

## Background

Copies are often made before a change, or by an editor or tool without notice. If they are saved in the folder that the web server publishes, anyone who knows or guesses the name can download them. Common names combine the name of the original file or the host with an ending such as `.bak`, `.old`, or `.zip`.

A copy can disclose more than the original. A web server runs a script and sends only its result, but it may send the copy as text because it does not recognize the ending. The source code then becomes visible. An archive or database export can contain all code, credentials, or user data at once.

## Technical Details

The following files could be downloaded without `{{required_access}}`:

| URL | Content |
| --- | --- |
| `{{url}}` | `{{content}}` |

For example:

```http
{{request_and_response}}
```

## Recommendation

Remove the files from the server. If they contained credentials, revoke these. If they contained personal data, check the server logs to learn whether others downloaded them.

Deploy only the files that the application needs, from a build that creates a clean folder. Keep all other files outside the folder that the web server publishes.

Store backups in a separate place with their own access control. Do not edit files on the live server. Configure the web server to refuse files with endings that the application does not use.

## Reporting Guidance

Request only the first part of a large file, or its headers, if this is enough to show what it contains.

If a file contains personal data or credentials, do not download it completely. Tell the client at once.

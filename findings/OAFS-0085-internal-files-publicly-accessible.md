---
id: OAFS-0085
title: Internal Files Publicly Accessible
kind: vulnerability
type: data-handling-and-exposure
targets: [interface, targetScope, observation]
status: draft
revision: 1
item_types: [public-file]
baseline_risk:
  rating: medium
  assumptions: >-
    Anyone can download the files. They contain non-public information about the
    application or organization, but no credentials or regulated data.
modifiers:
  - id: exposes-sensitive-data
  - id: content-is-already-public
  - id: internal-network-only
suggested_by:
  - all:
      internal-file-access: [readable]
    confirm: The file is not meant for users.
mappings:
  cre: ["314-701", "154-031"]
  cwe: {id: 552, fit: exact}
  asvs_5_0: ["13.4.7", "15.2.3"]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP Web Security Testing Guide 4.2, Old Backup and Unreferenced Files
    url: https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/04-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information
---

## Scope

**Includes:** files that are not meant for users but can be downloaded, if no finding below this one describes them. Examples are logs, internal documents, database files, and scripts for installation.

**Excludes:**

- source maps; use Source Maps Publicly Accessible
- folders such as `.git`; use Source Control Metadata Publicly Accessible
- old copies of code or data; use Backup Files Publicly Accessible
- settings of the server or application; use Configuration Files Publicly Accessible
- files that belong to other users of the application; use Broken Object Level Authorization
- files in cloud storage with permissions that are too broad; use Cloud Storage Permissions Allow Public Access
- a list of files that the server shows for a folder

## Summary

Files that were not meant for users could be downloaded from the application.

## Background

A web server usually publishes every file in a certain folder. Files can end up there by mistake, for example when a complete project folder is copied to the server, or when a tool writes its logs there.

Such files are often not linked from any page. This does not protect them, because many have common names that can be guessed. Search engines and archives may also record them. An attacker may learn how the application works, or find personal data and credentials.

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

Deploy only the files that the application needs, from a build that creates a clean folder. Keep all other files outside the folder that the web server publishes.

Remove the files that were found. If they contained credentials, revoke these, because others may have downloaded the files earlier. Check the server logs for such requests.

Configure the web server to publish only the types of files that the application uses, and to refuse all others. Test each release for files that should not be there.

## Reporting Guidance

Confirm that the content is really internal. Some applications return a general page with a success status for every URL.

Download only what is needed to show the issue. If a file contains personal data or credentials, stop, and tell the client at once.

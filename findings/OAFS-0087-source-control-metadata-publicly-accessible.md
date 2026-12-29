---
id: OAFS-0087
title: Source Control Metadata Publicly Accessible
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
    Anyone can download the source code of the server and its history. No working secret
    is known to be in it.
modifiers:
  - id: exposes-sensitive-data
  - id: content-is-already-public
  - id: internal-network-only
suggested_by:
  - all:
      source-control-metadata-access: [readable]
    confirm: The repository is not public on purpose.
mappings:
  cre: ["314-701"]
  cwe: {id: 527, fit: exact}
  asvs_5_0: ["13.4.1"]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP Web Security Testing Guide 4.2, Old Backup and Unreferenced Files
    url: https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/04-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information
---

## Scope

**Includes:** folders and files that a source control tool creates and that can be downloaded, such as `.git`, `.svn`, or `.hg`.

**Excludes:**

- a repository that is public on purpose
- a repository service with weak access control
- other files in the published folder; use Internal Files Publicly Accessible or another finding below it

## Summary

Source control metadata could be downloaded from the application, which disclosed its source code.

## Background

Source control tools keep the history of a project in a hidden folder. If a project is copied to a server together with this folder, the web server may publish it.

The files in the folder have known or predictable names. An attacker can therefore download them one by one, even if the server does not list the folder. From these files, the source code can often be rebuilt completely, together with earlier versions and the names of the developers. The code can reveal flaws. It can also contain secrets, including some that were deleted later.

## Technical Details

The folder `{{url}}` could be read without `{{required_access}}`. The following response shows valid metadata:

```http
{{request_and_response}}
```

It was possible to obtain `{{extent}}`. The files `{{did_or_did_not}}` contain secrets.

## Recommendation

Remove the folder from the server. Until then, configure the web server to refuse requests for it.

Deploy only the files that the application needs, from a build that creates a clean folder. Keep all other files outside the folder that the web server publishes. Refuse requests for all hidden files and folders in the web server, except those that are needed, such as `/.well-known/`.

Treat the source code and its history as disclosed. Revoke every secret that they contain, even if it was deleted in a later version. Check the server logs for earlier downloads.

## Reporting Guidance

Agree with the client before rebuilding the complete code. A few files are usually enough to show the issue.

Report secrets in the code separately as Secret Stored in Source Code, because they remain there after the folder is removed. The risk of the disclosure itself belongs here.

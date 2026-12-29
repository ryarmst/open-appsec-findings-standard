---
id: OAFS-0086
title: Source Maps Publicly Accessible
kind: exposure
type: data-handling-and-exposure
targets: [interface, targetScope, observation]
status: draft
revision: 1
parent: OAFS-0085
item_types: [public-file]
baseline_risk:
  rating: low
  assumptions: >-
    The source maps reveal original code and comments, but no secrets and no flaw that can
    be exploited.
modifiers:
  - id: content-is-already-public
  - id: internal-network-only
  - id: code-reveals-internal-details
    condition: The code or its comments describe internal systems, unreleased functions, or known flaws.
    direction: raises
    affects: [impact]
    strength: minor
    reason: An attacker learns more than the published script shows.
suggested_by:
  - all:
      source-map-access: [with-source]
    confirm: The original code is not published elsewhere.
mappings:
  cre: ["314-701"]
  cwe:
    id: 540
    fit: broader
    note: Covers sensitive information in any source code, and not only in source maps.
  asvs_5_0: ["13.4.7", "15.2.3"]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP Web Security Testing Guide 4.2, Old Backup and Unreferenced Files
    url: https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/04-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information
---

## Scope

**Includes:** source maps that can be downloaded and contain the original source code of scripts or styles.

**Excludes:**

- source maps of software whose source code is public
- secrets in the code; use Secret Included in Client-Side Code
- code that runs on the server

## Summary

Source maps that contained the original source code of the application could be downloaded.

## Background

Code for the browser is usually shortened and combined before it is published. A source map connects the result with the original code, so that developers can find errors. It often contains the complete original files, with comments, names, and the structure of the project.

Users receive the shortened code in any case, and it can be analyzed without a source map. The original code makes this much easier. It can reveal functions that are not yet released, internal comments, and the names of internal systems.

## Technical Details

The following source maps could be downloaded and contained original source code:

| URL | Content |
| --- | --- |
| `{{url}}` | `{{number_and_kind_of_files}}` |

The files revealed `{{notable_content}}`.

## Recommendation

Do not publish source maps in the live environment. If a monitoring service needs them, upload them directly to that service. If developers need them in the browser, limit access to the internal network.

Configure the build so that the published scripts do not refer to source maps. This alone is not enough if the files are still on the server, because their names are easy to guess.

Do not rely on hidden code for security. The server must check every request, whether or not the interface shows the function.

## Reporting Guidance

State what the code revealed beyond the published script. If it revealed nothing of interest, the rating can be informational.

Report flaws and secrets that were found in the code as separate findings.

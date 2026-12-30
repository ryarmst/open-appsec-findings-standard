---
id: OAFS-0078
title: Software Version Disclosed
aliases: [Version Disclosure]
kind: advisory
type: data-handling-and-exposure
targets: [technology, interface, interaction, observation]
status: draft
revision: 1
related:
  - id: OAFS-0034
    reason: Both reveal how the application is built. Error messages often reveal more than a version.
item_types: [component]
baseline_risk:
  rating: info
  assumptions: >-
    The version is current, and no vulnerability is known for it.
modifiers:
  - id: component-is-otherwise-hidden
    condition: The version reveals a component that cannot be seen in another way, such as an internal service.
    direction: raises
    affects: [impact]
    strength: minor
    reason: An attacker learns about a system that they could not otherwise identify.
suggested_by:
  - all:
      version-disclosure: [version-shown]
    confirm: The software runs on the server and not in the browser.
  - result: review
    all:
      error-detail: [names-technology]
    confirm: An error shows an exact version, and not only a product name.
mappings:
  cre: ["743-110"]
  cwe:
    id: 497
    fit: broader
    note: Covers every kind of system information, and not only versions.
  asvs_5_0: ["13.4.6"]
  wstg_4_2: [WSTG-INFO-02, WSTG-INFO-08]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP Web Security Testing Guide 4.2, Fingerprint Web Server
    url: https://wstg.owasp.org/v4.2/4-Web_Application_Security_Testing/01-Information_Gathering/02-Fingerprint_Web_Server/
---

## Scope

**Includes:** responses that name the exact version of software that runs on the server, such as a web server, framework, or language. The version can appear in a header, a page, or a file.

**Excludes:**

- a component with a known vulnerability; use Component with Known Vulnerability
- a component without support; use End-of-Life Component
- versions of libraries that run in the browser, because their code is sent to users in any case
- versions inside an error that also shows other internal details; use Internal Details in Error Messages

## Summary

The application disclosed the exact versions of software that it uses.

## Background

Many products add their name and version to responses by default. Users do not need this. An attacker can compare the version with public lists of known vulnerabilities, and can search for all applications that use an affected version.

Hiding the version does not remove a vulnerability, and there are other ways to identify software. It does make automated searches less effective, and it gives the owner a little more time when a new vulnerability becomes known.

## Technical Details

The following responses disclosed the version of a component:

| Location | Disclosed value |
| --- | --- |
| `{{location}}` | `{{disclosed_value}}` |

No vulnerability is reported here for these versions.

## Recommendation

Configure each product to leave its version out of headers, pages, and error messages. If a product has no such setting, remove the header at the proxy or gateway.

Keep the software up to date. This matters more than hiding the version.

## Reporting Guidance

Report all versions in one finding. If one of them has a known vulnerability, report that as Component with Known Vulnerability, which carries the risk.

Some vendors add security fixes to an older version without changing its number. Do not conclude from the version alone that a vulnerability is present.

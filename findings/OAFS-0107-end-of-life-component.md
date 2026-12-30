---
id: OAFS-0107
title: End-of-Life Component
aliases: [Unsupported Software, Unmaintained Component]
kind: weakness
type: components
targets: [technology, targetScope]
status: draft
revision: 1
related:
  - id: OAFS-0106
    reason: Both concern components without fixes. The difference is whether a vulnerability has been published.
item_types: [component, host-or-service]
baseline_risk:
  rating: low
  assumptions: >-
    No vulnerability in the component is known. Support ended recently, and the component
    does not process untrusted input directly.
modifiers:
  - id: processes-untrusted-input
    condition: The component processes untrusted input directly, as a web server, runtime, or parser does.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: An attacker can reach a new flaw more easily.
  - id: support-ended-long-ago
    condition: Support ended more than a year ago.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: Flaws that were found since then may remain in the component.
  - id: internal-network-only
suggested_by:
  - all:
      component-support: [unsupported]
    unless:
      component-vulnerabilities: [version-affected, confirmed]
    confirm: No vulnerability has been published for the component.
  - result: review
    all:
      version-disclosure: [version-shown]
    unless:
      component-vulnerabilities: [version-affected, confirmed]
    confirm: Support for the version that is shown has ended.
mappings:
  cre: ["053-751"]
  cwe: {id: 1104, fit: exact}
  asvs_5_0: ["15.2.1"]
  wstg_4_2: [WSTG-CONF-01]
  owasp_top10_2025: [A03]
  owasp_api_top10_2023: [API8]
references:
  - title: OWASP Vulnerable Dependency Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html
---

## Scope

**Includes:** a component that no longer receives security fixes, because its publisher has ended support for the version or because the project was abandoned. This covers libraries, frameworks, runtimes, server software, and operating systems.

**Excludes:**

- a component for which a vulnerability has already been published; use Component with Known Vulnerability
- an old version that its publisher still supports
- a version for which the organization receives security fixes under a separate agreement

## Summary

The application used a component that no longer receives security fixes.

## Background

Publishers support each version of their software for a limited time. After that, they normally release no more fixes for it. Some projects also end without notice, because nobody maintains them.

A flaw that is found later stays in the component. The publisher may not even state that the old version is affected, so a scan that relies on advisories shows no problem. Attackers can compare a fix for a newer version with the old code to find the same flaw there.

The change to a supported version often takes long, because other parts depend on the old one. If it begins only when a serious flaw becomes known, the application stays open to attack for that time.

## Technical Details

The following components no longer received security fixes:

| Component and version | End of support | Supported version |
| --- | --- | --- |
| `{{component_and_version}}` | `{{end_date_or_last_release}}` | `{{supported_version_or_replacement}}` |

The version was determined from `{{source_of_version}}`. The end of support was confirmed with `{{source_of_support_status}}`.

## Recommendation

Change to a version that the publisher supports. If the project was abandoned, replace the component with a maintained one, or remove it if it is no longer needed.

If the change takes long, obtain security fixes from a provider that offers them for old versions. Limit access to the affected system until the change is complete.

Record the end of support for each component, and plan the change before that date. For libraries, also check whether the project still publishes releases.

## Reporting Guidance

State the date and the source for the end of support. For a project without a stated end, give the date of the last release and other signs, such as a note from its maintainers. A long time without a release alone does not prove that a small library is abandoned.

If a vulnerability is known for the component, report only Component with Known Vulnerability for it. State there that no fix will be released for this version.

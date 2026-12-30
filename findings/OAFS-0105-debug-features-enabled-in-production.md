---
id: OAFS-0105
title: Debug Features Enabled in Production
aliases: [Debug Mode Enabled]
kind: exposure
type: configuration
targets: [targetScope, interface, interaction, technology]
status: draft
revision: 1
related:
  - id: OAFS-0034
    reason: Both reveal how the application works inside. The difference is whether an error or a separate feature shows it.
item_types: [http-endpoint, graphql-operation, host-or-service, component]
baseline_risk:
  rating: medium
  assumptions: >-
    Anyone can use the feature. It shows internal details without credentials or personal
    data and cannot run code.
modifiers:
  - id: exposes-sensitive-data
  - id: feature-runs-code
    condition: The feature can run code or queries, or gives administrative control.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can take control of the application or its data.
  - id: account-is-required
    condition: Only signed-in users can reach the feature.
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: An attacker first needs an account.
  - id: internal-network-only
suggested_by:
  - all:
      debug-features: [shows-internal-state, allows-actions]
    confirm: The system is live, and people who do not administer it can reach the feature.
mappings:
  cre: ["208-805"]
  cwe: {id: 489, fit: exact}
  asvs_5_0: ["13.4.2", "15.2.3"]
  wstg_4_2: [WSTG-CONF-02]
  owasp_top10_2025: [A02]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: CWE-489, Active Debug Code
    url: https://cwe.mitre.org/data/definitions/489.html
---

## Scope

**Includes:** features for development, testing, or diagnosis that can be used in the live environment. Examples are a debug console, a page that shows variables or settings, an endpoint that returns the content of memory, a test function, and a parameter that skips a check.

**Excludes:**

- a debug mode whose only effect is more detail in errors; use Internal Details in Error Messages
- files that explain the code to a browser; use Source Maps Publicly Accessible
- documentation of an API
- diagnosis functions that only authorized administrators can use

## Summary

Features for development or diagnosis were available in the live environment.

## Background

Frameworks and developers add features that make it easier to find errors. They show what happens inside the application, or allow a developer to change it. During development, only the team can reach them, so they often have no access control.

If such a feature stays active in the live environment, an attacker can use it too. Some features show settings, credentials, or the requests of other users. A debug console can often run code on the server. A test function may create accounts or skip a payment.

The paths and parameters of a framework are usually the same in every application that uses it, so attackers can search for them automatically.

## Technical Details

The following features were available in the live environment:

| Location | Feature | Effect |
| --- | --- | --- |
| `{{affected_endpoint}}` | `{{feature}}` | `{{effect}}` |

For example:

```http
{{request_and_response}}
```

An account `{{was_or_was_not}}` needed.

## Recommendation

Turn off debug features in the live environment. Use the production setting of the framework, and leave development packages, test functions, and sample applications out of the release.

If operators need a feature for diagnosis, make it available only on an internal interface, and require a sign-in. Permit only the parts that are needed.

Make the secure setting the default, so that a missing configuration value does not turn on debugging. Check the released application automatically for known debug paths. Replace every secret that a feature has shown.

## Reporting Guidance

Use a harmless action to show that a feature can run code, such as a simple calculation. Do not download a complete copy of memory, because it can contain data of other users.

Remove secrets and personal data from the evidence. State what the feature showed or allowed, because the risk depends on it.

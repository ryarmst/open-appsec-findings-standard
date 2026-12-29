---
id: OAFS-0104
title: Administrative Interface Exposed to Untrusted Networks
aliases: [Publicly Accessible Admin Panel]
kind: exposure
type: configuration
tags: [administration]
targets: [targetScope, interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0068
    reason: Both leave a powerful function open to more people than needed. The difference is whether a sign-in protects it.
item_types: [host-or-service, http-endpoint]
baseline_risk:
  rating: low
  assumptions: >-
    The interface requires a sign-in and controls a system of limited importance. No flaw
    in it is known.
modifiers:
  - id: interface-controls-critical-system
    condition: The interface controls infrastructure, the data of many users, or another critical system.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker who gains access controls a system that the organization depends on.
  - id: only-some-networks-can-connect
    condition: Only certain untrusted networks can reach the interface, such as the network of a partner or guests.
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: Fewer attackers can reach the interface.
suggested_by:
  - all:
      administrative-interface-access: [sign-in-only]
    confirm: Customers do not need the interface as part of the product.
mappings:
  cre: ["152-725"]
  cwe:
    id: 419
    fit: broader
    note: Covers every administration channel that is not protected properly, including one without a sign-in.
  asvs_5_0: ["8.4.2"]
  owasp_top10_2025: [A06]
references:
  - title: OWASP Web Security Testing Guide 4.2, Enumerate Infrastructure and Application Admin Interfaces
    url: https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/05-Enumerate_Infrastructure_and_Application_Admin_Interfaces
---

## Scope

**Includes:** an interface for operating or administering a system that can be reached from the internet or another untrusted network, where only its own sign-in protects it. Examples are consoles of servers, databases, content management systems, and devices.

**Excludes:**

- an interface that can be used without signing in; use Missing Authentication for Sensitive Function
- a password that was shipped with the product; use Default Credentials Not Removed
- administration functions that customers need to reach from any network as part of the product
- an administration function that ordinary users can use; use Broken Function Level Authorization

## Summary

An administrative interface could be reached from an untrusted network.

## Background

An administrative interface controls a complete system. Usually, only a few people need it, and they are known. If anyone on the internet can reach it, the sign-in is the only protection.

An attacker can then try passwords that were stolen elsewhere, and can use any flaw in the interface that needs no account. Such flaws are found regularly in administration products, and attackers search for exposed interfaces as soon as a flaw becomes known. If the interface cannot be reached, the organization has more time to install the fix.

A limit by network is a layer and not a replacement for the sign-in. An attacker can also be inside a trusted network.

## Technical Details

The following administrative interfaces could be reached from `{{source_network}}`:

| Interface | Purpose | Sign-in |
| --- | --- | --- |
| `{{url_or_host_and_port}}` | `{{purpose}}` | `{{sign_in_method}}` |

No other control had to be passed before the sign-in page appeared.

## Recommendation

Make the interface available only through a separate access control, such as a private network connection or a proxy that checks the user and the device first. Block all other sources before their requests reach the interface.

Keep the sign-in of the interface, and require a second factor. Give each administrator an individual account.

Also check whether the interface is needed at all, and turn it off if it is not. If a product serves its administration and its public pages on the same host, restrict the path at the web server or proxy.

## Reporting Guidance

Do not try passwords unless this was agreed. The sign-in page is sufficient evidence.

Report weaknesses of the sign-in separately, such as Multi-Factor Authentication Not Required or Missing Protection Against Password Guessing. Those findings carry their own risk. A known flaw in the product is reported as Component with Known Vulnerability.

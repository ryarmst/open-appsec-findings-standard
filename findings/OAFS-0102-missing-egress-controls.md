---
id: OAFS-0102
title: Missing Egress Controls
aliases: [Unrestricted Outbound Traffic]
kind: missing-defense
type: isolation
targets: [targetScope, technology]
status: draft
revision: 1
related:
  - id: OAFS-0097
    reason: Egress controls limit which systems an attacker can reach through a server that sends requests.
item_types: [host-or-service, system-identity]
baseline_risk:
  rating: low
  assumptions: >-
    No flaw is known that lets an attacker open connections from the server.
modifiers:
  - id: server-side-flaw-confirmed
    condition: A confirmed flaw lets an attacker run code on the server or choose where it connects.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker can use the open connections now.
  - id: server-holds-sensitive-data
    condition: The server can read credentials, regulated data, or other data that would cause serious harm if disclosed.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker who controls the server can send this data out.
  - id: only-few-extra-systems
    condition: Connections are limited, and only a few systems that are not needed can be reached.
    direction: lowers
    affects: [impact]
    strength: minor
    reason: An attacker has fewer ways to continue.
suggested_by:
  - all:
      outgoing-connections: [some-limits, any-system]
    confirm: The application does not need these connections.
  - result: review
    all:
      server-request-destination: [any-public-host, any-destination]
    confirm: The network does not limit the server to the destinations and ports that the application needs.
mappings:
  cre: ["515-021", "814-322"]
  cwe:
    none: >-
      No entry describes missing limits on outgoing connections. CWE-923 is close, but
      concerns a channel that does not verify that its other end is the intended one.
  asvs_5_0: ["13.2.4", "13.2.5"]
  wstg_4_2: {none: No test covers limits on outgoing connections.}
  owasp_top10_2025: [A02]
references:
  - title: OWASP Secure Cloud Architecture Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.html
  - title: OWASP Network Segmentation Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Network_Segmentation_Cheat_Sheet.html
---

## Scope

**Includes:** a server or service that can open connections to systems that the application does not need. This covers rules that allow all outgoing traffic, and rules that block only some ports or networks.

**Excludes:**

- a request whose destination a user can choose; use Server Request Destination Not Restricted
- incoming connections that are not needed
- connections that a browser opens

## Summary

The network did not limit outgoing connections to the systems that the application needs.

## Background

Most servers need to open connections to only a few systems, such as a database, a payment service, and a source of updates. Networks often restrict incoming traffic carefully but allow all outgoing traffic.

An attacker who can run code on a server often uses outgoing connections to load further tools, receive commands, and send out data. A flaw that makes the server send requests is also more harmful if the server can reach every internal system.

Egress controls permit only the connections that are needed. They do not prevent the first flaw, but they limit what an attacker can do with it. If blocked connections are recorded, they can also show that something is wrong.

## Technical Details

The following systems could open connections that the application does not need:

| Source | Destination and port | Result |
| --- | --- | --- |
| `{{source_system}}` | `{{destination_and_port}}` | `{{result}}` |

This was determined by `{{method}}`. According to `{{source_of_information}}`, the application needs connections only to `{{needed_systems}}`.

## Recommendation

Block outgoing connections by default, and permit only the systems and ports that the application needs. Apply this to internal and external destinations, and to both IPv4 and IPv6.

If a destination has changing addresses, send the traffic through a proxy that decides by host name. Use an internal name server, and limit which names it resolves for servers that need no public names.

Begin by logging the connections that would be blocked, so that needed ones are found first. Then block them, and create an alert for unexpected attempts.

## Reporting Guidance

Report this finding even if no flaw is known that would let an attacker use the connections. It describes a layer that limits flaws that have not been found.

Test connections only to systems that you control or that the client has named. Check name resolution as well. If a server can resolve any public name, data can leave through these requests even when other connections are blocked.

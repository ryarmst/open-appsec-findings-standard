---
id: OAFS-0093
title: Weak TLS Cipher Suite Supported
kind: weakness
type: cryptography
targets: [targetScope, technology]
status: draft
revision: 1
concepts: [transport-layer-security]
item_types: [tls-setting, host-or-service]
baseline_risk:
  rating: low
  assumptions: >-
    The suites are weak, but known clients receive a strong suite.
modifiers:
  - id: clients-receive-weak-suite
    condition: Clients are known to receive an insecure suite in normal use.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: Real connections are protected poorly.
  - id: suite-has-no-effective-protection
    condition: The suite does not encrypt, does not authenticate the server, or uses export-grade keys.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker on the network path can read or change the traffic of a client that receives the suite.
  - id: internal-network-only
suggested_by:
  - all:
      tls-cipher-suites: [insecure-suites]
    confirm: The service is in use.
  - result: review
    all:
      tls-cipher-suites: [older-suites]
    confirm: No known client needs the older suites.
mappings:
  cre: ["742-431", "767-701"]
  cwe:
    id: 327
    fit: broader
    note: Covers weak algorithms for every purpose, and not only for TLS.
  asvs_5_0: ["12.1.2"]
  wstg_4_2: [WSTG-CRYP-01]
  owasp_top10_2025: [A04]
  owasp_api_top10_2023: [API8]
  wasms: tls
references:
  - title: OWASP Transport Layer Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html
  - title: Recommendations for Secure Use of TLS and DTLS (RFC 9325)
    url: https://www.rfc-editor.org/info/rfc9325/
---

## Scope

**Includes:** a server that accepts cipher suites for Transport Layer Security (TLS) that are insecure or no longer recommended. This covers suites without encryption or authentication, suites with broken ciphers such as RC4 and 3DES, and suites without forward secrecy or authenticated encryption.

**Excludes:**

- outdated protocol versions; use Outdated TLS Version Supported
- problems of the certificate; use Untrusted TLS Certificate
- encryption that the application performs itself

## Summary

The server accepted weak cipher suites for encrypted connections.

## Background

A cipher suite is the set of algorithms that protects a TLS connection. The client offers a list, and the server chooses one entry. If the server accepts a weak suite, a client that offers it may receive it.

Weak suites differ widely. Some do not encrypt or do not authenticate the server, so an attacker on the network path can read or change the traffic. RC4 and 3DES have flaws that can reveal data after a large amount of traffic. Suites without forward secrecy protect the connection now. If the private key of the server becomes known later, however, an attacker can decrypt traffic that was recorded earlier. Suites with cipher block chaining (CBC) are hard to implement safely and have led to several attacks.

Current clients usually receive a strong suite, so the risk mainly concerns old or badly configured clients.

## Technical Details

The following services accepted weak cipher suites:

| Host and port | Cipher suite | Weakness |
| --- | --- | --- |
| `{{host}}:{{port}}` | `{{cipher_suite}}` | `{{weakness}}` |

A current client received the suite `{{suite_for_current_client}}`.

## Recommendation

Accept only suites with forward secrecy and authenticated encryption. For TLS 1.2, these are suites that begin with `ECDHE` and use AES-GCM or ChaCha20-Poly1305. The standard suites of TLS 1.3 meet both conditions.

Use a maintained configuration from the vendor or from a recognized guide, and do not write a list by hand. Check the result after each update of the server.

If the private key may have been disclosed, create a new one and a new certificate.

## Reporting Guidance

Separate insecure suites from those that are only no longer recommended, for example in two groups. They differ in risk.

Name the weakness of each suite. A list of names alone does not tell the reader what to change or why.

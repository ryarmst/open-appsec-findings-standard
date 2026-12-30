---
id: transport-layer-security
title: Transport Layer Security
status: draft
revision: 1
references:
  - title: OWASP Transport Layer Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html
  - title: Recommendations for Secure Use of TLS and DTLS (RFC 9325)
    url: https://www.rfc-editor.org/info/rfc9325/
---

## What It Is

Transport Layer Security (TLS) protects a connection between two systems. HTTPS is HTTP over TLS. Its predecessor was called Secure Sockets Layer (SSL), and people still use that name.

TLS provides three properties:

| Property | Meaning |
| --- | --- |
| Confidentiality | Others on the network path cannot read the data |
| Integrity | Others cannot change the data without being noticed |
| Authentication | The client can verify which server it is connected to |

## How It Works

At the start, the client and the server agree on a protocol version and a cipher suite, which is a set of algorithms. The client lists what it supports, and the server chooses. They also agree on keys for this connection. With forward secrecy, these keys cannot be recovered later, even if the private key of the server becomes known.

The server presents a certificate that contains its host names and its public key. The client checks that the certificate is valid now, that it covers the host name, and that it was issued by an authority that the client trusts.

A browser may first try a connection without encryption, for example when a user types only a host name. HTTP Strict Transport Security (HSTS) is a response header that tells the browser to use only HTTPS for the host from then on.

## What Can Go Wrong

A server may offer unencrypted HTTP as well, or may accept old versions and weak cipher suites for old clients. A certificate may expire or may not cover the host name. A client may be configured to ignore such problems.

## Security Implications

An attacker needs access to the network path, for example on a shared wireless network or through a compromised router. Without effective TLS, they can read and change everything that is sent, including passwords and session tokens.

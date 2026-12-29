---
finding: OAFS-0093
finding_revision: 1
fictional: true
groups:
  - name: Partner interface
    risk: medium
    rationale: >-
      A partner system used 3DES for long connections that carried a large amount of data.
    modifiers:
      - id: clients-receive-weak-suite
    arrangement: single
    items:
      - type: tls-setting
        values: {host: exchange.freight.example.com, port: "8443", setting: ECDHE-RSA-DES-CBC3-SHA}
  - name: Main site
    risk: low
    rationale: The suite lacks forward secrecy, but current clients received a strong suite.
    arrangement: single
    items:
      - type: tls-setting
        values: {host: www.freight.example.com, port: "443", setting: AES256-GCM-SHA384}
---

## Technical Details

The following services accepted weak cipher suites:

| Host and port | Cipher suite | Weakness |
| --- | --- | --- |
| `exchange.freight.example.com:8443` | `ECDHE-RSA-DES-CBC3-SHA` | 3DES can reveal data after a large amount of traffic |
| `www.freight.example.com:443` | `AES256-GCM-SHA384` | No forward secrecy |

A current client received the suite `TLS_AES_256_GCM_SHA384` from the main site. The logs of the partner interface showed that one partner system used 3DES.

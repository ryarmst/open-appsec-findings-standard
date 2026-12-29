---
finding: OAFS-0092
finding_revision: 1
fictional: true
groups:
  - name: Public services
    risk: low
    rationale: Current clients used TLS 1.3, and no client that needs an old version was known.
    arrangement: set
    items:
      - type: tls-setting
        values: {host: www.harbor.example.com, port: "443", setting: TLS 1.0 and TLS 1.1}
      - type: tls-setting
        values: {host: api.harbor.example.com, port: "443", setting: TLS 1.1}
---

## Technical Details

The following services accepted outdated versions:

| Host and port | Versions |
| --- | --- |
| `www.harbor.example.com:443` | TLS 1.0, TLS 1.1 |
| `api.harbor.example.com:443` | TLS 1.1 |

The services did also support TLS 1.2 and 1.3.

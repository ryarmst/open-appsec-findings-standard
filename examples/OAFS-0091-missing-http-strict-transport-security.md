---
finding: OAFS-0091
finding_revision: 1
fictional: true
groups:
  - name: Main site
    risk: low
    rationale: The first request often used HTTP, but an attacker needs access to the network path.
    arrangement: single
    items:
      - type: tls-setting
        values: {host: museum.example.org, port: "443", setting: No Strict-Transport-Security header}
---

## Technical Details

The responses of `museum.example.org` did not contain an effective `Strict-Transport-Security` header:

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
X-Content-Type-Options: nosniff
```

A request over HTTP was answered with a redirect to HTTPS.

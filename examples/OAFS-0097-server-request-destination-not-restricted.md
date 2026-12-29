---
finding: OAFS-0097
finding_revision: 1
fictional: true
groups:
  - name: Logo import
    risk: high
    rationale: >-
      Any customer could read the responses of internal services, including a monitoring
      page with host names.
    modifiers:
      - id: response-is-returned
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/branding/logo, parameter: source_url, role: Customer}
---

## Technical Details

The `source_url` parameter of `POST /api/branding/logo` controlled where the server connected. The following request made the server contact an internal monitoring service:

```http
POST /api/branding/logo HTTP/1.1
Host: invoices.example.com
Content-Type: application/json
Authorization: Bearer [test token]

{"source_url": "http://10.20.0.15:9100/metrics"}
```

This was confirmed by the error message, which contained the first 500 characters of the response. The response was returned to the user in this way.

The server was able to reach the internal network `10.20.0.0/16`. The client had agreed to a request to this service. The metadata service of the cloud platform did not answer.

---
finding: OAFS-0105
finding_revision: 1
fictional: true
groups:
  - name: Diagnosis endpoints
    risk: high
    rationale: >-
      Anyone could read the settings of the application, including the key of the mail
      service.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /internal/diagnostics/env, role: Unauthenticated}
---

## Technical Details

The following features were available in the live environment:

| Location | Feature | Effect |
| --- | --- | --- |
| `/internal/diagnostics/env` | Diagnosis endpoint of the framework | Showed all settings of the application |

For example:

```http
GET /internal/diagnostics/env HTTP/1.1
Host: courses.example.org

HTTP/1.1 200 OK
Content-Type: application/json

{"profile": "development", "mail.host": "mail.internal.example", "mail.key": "[removed]"}
```

An account was not needed. The key was not used, and the client was told at once.

---
finding: OAFS-0079
finding_revision: 1
fictional: true
groups:
  - name: Report download
    risk: medium
    rationale: >-
      The access token stayed valid for 24 hours, and a third-party monitoring script
      received the complete URL.
    modifiers:
      - id: url-reaches-other-parties
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /reports/download, parameter: access_token, role: Customer}
  - name: Customer search
    risk: low
    rationale: Names and email addresses were recorded in the browser and in server logs.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /customers/search, parameter: email, role: Support}
---

## Technical Details

The following URLs contained sensitive data:

| Endpoint | Parameter or path | Data |
| --- | --- | --- |
| `GET /reports/download` | `access_token` | Access token of the user, valid for 24 hours |
| `GET /customers/search` | `email` | Email address of a customer |

For example:

```http
GET /reports/download?id=5521&access_token=[removed] HTTP/1.1
Host: insurance.example.com
```

The URL was also recorded in the browser history and sent to a third-party monitoring service, which received the URL of each page.

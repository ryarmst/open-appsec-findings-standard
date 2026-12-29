---
finding: OAFS-0026
finding_revision: 1
fictional: true
groups:
  - name: Contact details
    risk: medium
    rationale: >-
      A malicious page could replace the delivery address of a signed-in member. Members
      received a message about each change.
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: POST, path: /profile/address, parameter: csrf_token, role: Member}
      - type: http-endpoint
        values: {method: POST, path: /profile/phone, parameter: csrf_token, role: Member}
---

## Technical Details

Requests to `POST /profile/address` contained a request forgery token in the `csrf_token` form field. The server handled changed tokens as follows:

| Token in the request | Result |
| --- | --- |
| Missing | Accepted |
| Made-up value | Refused with status 403 |

The following request succeeded without a valid token:

```http
POST /profile/address HTTP/1.1
Host: members.example.com
Content-Type: application/x-www-form-urlencoded
Cookie: session=[redacted]

street=1+Sample+Street&city=Exampleton
```

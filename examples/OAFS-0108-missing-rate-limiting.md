---
finding: OAFS-0108
finding_revision: 1
fictional: true
groups:
  - name: Text message
    risk: high
    rationale: >-
      Anyone could make the application send any number of paid text messages to any
      number.
    modifiers:
      - id: each-request-has-a-cost
      - id: reachable-without-authentication
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/app-link, parameter: phone, role: Unauthenticated}
  - name: Directory search
    risk: low
    rationale: A member could search quickly but found only names that all members can see.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/members, parameter: q, role: Member}
---

## Technical Details

The function `POST /api/app-link` accepted 100 requests in 40 seconds from one client. All of them were processed, and no response showed a limit:

```http
POST /api/app-link HTTP/1.1
Host: gym.example.com
Content-Type: application/json

{"phone": "[number of the tester]"}

HTTP/1.1 202 Accepted
```

Repeated use had the following effect: the phone of the tester received 100 text messages, which the organization pays for. The test was stopped after this number, so a higher limit may exist.

The function `GET /api/members` accepted 1,000 requests in two minutes. The time for each response did not change.

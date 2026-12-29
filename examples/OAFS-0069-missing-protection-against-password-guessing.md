---
finding: OAFS-0069
finding_revision: 1
fictional: true
groups:
  - name: Mobile sign-in
    risk: high
    rationale: >-
      Nothing limited attempts against customer accounts, which held payment details and
      had no second factor.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /mobile/v3/login, parameter: password, role: Unauthenticated}
---

## Technical Details

The `POST /mobile/v3/login` function accepted 1,000 failed attempts within 6 minutes from 1 source address. The attempts were made against 2 accounts created for the test.

After these attempts, the correct password was accepted without a delay or a further step:

```http
POST /mobile/v3/login HTTP/1.1
Host: tickets.example.com
Content-Type: application/json

{"email": "tester@example.com", "password": "[correct password]"}

HTTP/1.1 200 OK
Content-Type: application/json

{"token": "[removed]"}
```

The following limits were found: the sign-in page at `/login` asked for a further step after 5 failures, but the mobile function did not.

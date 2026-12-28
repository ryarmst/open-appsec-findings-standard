---
finding: OAFS-0015
finding_revision: 1
fictional: true
groups:
  - name: Member profile
    risk: high
    rationale: >-
      Any website could read the contact and payment details of a signed-in member who
      visited it.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/profile}
      - type: http-endpoint
        values: {method: GET, path: /api/payment-methods}
  - name: Class availability
    risk: low
    rationale: The response did not allow credentials and showed only which classes were full.
    modifiers:
      - id: cors-credentials-not-allowed
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/classes/availability}
---

## Technical Details

The `GET /api/profile` endpoint returned the value of the `Origin` request header in `Access-Control-Allow-Origin`. An origin with no relationship to the application was accepted:

```http
GET /api/profile HTTP/1.1
Host: gym.example.com
Origin: https://unrelated.example
Cookie: session=[removed]
```

```http
HTTP/1.1 200 OK
Access-Control-Allow-Origin: https://unrelated.example
Access-Control-Allow-Credentials: true
Content-Type: application/json

{"name": "Test Member", "phone": "555-0100"}
```

The response did allow credentials. The session cookie had the `SameSite` value `None`.

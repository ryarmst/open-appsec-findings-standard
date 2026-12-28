---
finding: OAFS-0027
finding_revision: 1
fictional: true
groups:
  - name: Booking changes
    risk: medium
    rationale: >-
      Anyone could register an account and obtain a token that was accepted in the session
      of another guest. The request cancelled a booking.
    modifiers:
      - id: token-from-any-account-accepted
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: "/bookings/{id}/cancel", parameter: X-CSRF-Token, role: Guest}
---

## Technical Details

Requests to `POST /bookings/{id}/cancel` contained a request forgery token in the `X-CSRF-Token` header. The server accepted a token that did not belong to the session: a token issued to a second test account.

```http
POST /bookings/1182/cancel HTTP/1.1
Host: stay.example.com
Cookie: session=[session of account A]
X-CSRF-Token: [token of account B]
```

The application cancelled the booking of account A.

---
finding: OAFS-0020
finding_revision: 1
fictional: true
groups:
  - name: Booking history
    risk: low
    rationale: >-
      An attacker on the same network as a signed-in guest could read past bookings. The
      trusted host was not covered by HSTS.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/bookings}
---

## Technical Details

The `GET /api/bookings` endpoint was available over HTTPS and accepted the unencrypted origin `http://www.hotel.example`:

```http
GET /api/bookings HTTP/1.1
Host: api.hotel.example
Origin: http://www.hotel.example
Cookie: session=[removed]
```

```http
HTTP/1.1 200 OK
Access-Control-Allow-Origin: http://www.hotel.example
Access-Control-Allow-Credentials: true
Content-Type: application/json

[{"id": 310, "arrival": "2026-02-14"}]
```

The response did allow credentials. HTTP Strict Transport Security (HSTS) did not cover the trusted host. The session cookie had the `SameSite` value `None`.

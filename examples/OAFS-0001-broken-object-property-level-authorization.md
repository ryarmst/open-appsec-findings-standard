---
finding: OAFS-0001
finding_revision: 1
fictional: true
groups:
  - name: Payout account
    risk: high
    rationale: >-
      A host could redirect the payout for a listing they co-managed to their own bank
      account. The owner received no notice of the change.
    modifiers:
      - id: changes-privileges-or-ownership
        note: The property decides who receives the money for the listing.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: PATCH, path: "/api/listings/{id}", parameter: payoutAccountId, role: Co-host}
  - name: Owner contact details
    risk: medium
    rationale: >-
      Co-hosts could read the owner's personal telephone number and home address, which
      the application's help pages describe as private.
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: "/api/listings/{id}", parameter: "owner.phone, owner.homeAddress", role: Co-host}
      - type: http-endpoint
        values: {method: GET, path: "/api/listings", parameter: "owner.phone, owner.homeAddress", role: Co-host}
  - name: Display settings
    risk: low
    rationale: Co-hosts could read internal layout settings that had no practical value.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: "/api/listings/{id}", parameter: layoutVariant, role: Co-host}
---

## Technical Details

The application did not enforce authorization for individual properties of the `Listing` object. A user with the `Co-host` role was able to:

- read the `owner.phone`, `owner.homeAddress`, and `layoutVariant` properties through `GET /api/listings/{id}`
- change the `payoutAccountId` property through `PATCH /api/listings/{id}`

The following request and response show the change to the payout account:

```http
PATCH /api/listings/7301 HTTP/1.1
Host: stays.example.com
Content-Type: application/json

{"title": "Lake cabin", "payoutAccountId": "acct-cohost-22"}

HTTP/1.1 200 OK
Content-Type: application/json

{"id": 7301, "title": "Lake cabin", "payoutAccountId": "acct-cohost-22"}
```

A second request returned the new value, and the owner's payout page displayed the co-host's account. The original value was restored after testing.

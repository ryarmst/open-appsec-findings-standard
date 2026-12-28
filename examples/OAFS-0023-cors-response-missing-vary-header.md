---
finding: OAFS-0023
finding_revision: 1
fictional: true
groups:
  - name: Exchange rates
    risk: medium
    rationale: >-
      A shared cache stored the response for ten minutes. One direct request was enough to
      stop two partner websites from showing rates.
    modifiers:
      - id: response-in-shared-cache
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/rates}
  - name: Branch opening hours
    risk: low
    rationale: Only the browser of each user stored the response.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/branches}
---

## Technical Details

The CORS headers of `GET /api/rates` depended on the `Origin` request header. `Vary: Origin` was missing from responses to requests without an `Origin` header:

```http
GET /api/rates HTTP/1.1
Host: bank.example.com
```

```http
HTTP/1.1 200 OK
Cache-Control: public, max-age=600
Content-Type: application/json

{"EUR": 1.08}
```

The response could be stored by the shared cache for ten minutes. During that time, requests from `https://partner.example` received the stored copy without CORS headers, and the browser refused to show it.

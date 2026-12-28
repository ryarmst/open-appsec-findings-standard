---
finding: OAFS-0024
finding_revision: 1
fictional: true
groups:
  - name: Search API
    risk: low
    rationale: >-
      A partner website could read an internal server name and a user identifier. It
      needed only the total number of results.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/search}
---

## Technical Details

The `GET /api/search` endpoint exposed the headers `X-Total-Count`, `X-Served-By`, and `X-User-Id`:

```http
HTTP/1.1 200 OK
Access-Control-Allow-Origin: https://partner.example
Access-Control-Expose-Headers: X-Total-Count, X-Served-By, X-User-Id
X-Total-Count: 48
X-Served-By: search-03.internal.example
X-User-Id: 1007
```

Trusted origins needed only `X-Total-Count`. The `X-Served-By` header contained an internal host name.

---
finding: OAFS-0023
finding_revision: 1
fictional: true
groups:
  - name: Orders API
    risk: low
    rationale: >-
      No untrusted origin passed the check. The policy accepted any header, including one
      that changes the request method.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: OPTIONS, path: /api/orders, parameter: X-HTTP-Method-Override}
---

## Technical Details

The preflight response of `/api/orders` allowed the headers named in the request, including made-up ones:

```http
OPTIONS /api/orders HTTP/1.1
Host: orders.example.com
Origin: https://partner.example
Access-Control-Request-Method: POST
Access-Control-Request-Headers: x-made-up,x-http-method-override
```

```http
HTTP/1.1 204 No Content
Access-Control-Allow-Origin: https://partner.example
Access-Control-Allow-Headers: x-made-up,x-http-method-override
```

Trusted origins needed only `Content-Type`. The application gave special meaning to `X-HTTP-Method-Override`, which turned a `POST` request into a `DELETE` request.

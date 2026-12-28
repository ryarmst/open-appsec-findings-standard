---
finding: OAFS-0022
finding_revision: 1
fictional: true
groups:
  - name: Partner APIs
    risk: low
    rationale: >-
      No untrusted origin passed the check. A compromised partner website could delete
      documents and orders and read an internal server name, although it needed none of
      this.
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: OPTIONS, path: "/api/documents/{id}", parameter: Access-Control-Allow-Methods}
      - type: http-endpoint
        values: {method: OPTIONS, path: /api/orders, parameter: Access-Control-Allow-Headers}
      - type: http-endpoint
        values: {method: GET, path: /api/search, parameter: Access-Control-Expose-Headers}
---

## Technical Details

The policies of three endpoints allowed more than trusted origins needed:

| Endpoint | Setting | Allowed | Needed |
| --- | --- | --- | --- |
| `/api/documents/{id}` | Methods | `GET, POST, PUT, PATCH, DELETE` | `GET` |
| `/api/orders` | Request headers | Any header named in the request | `Content-Type` |
| `/api/search` | Exposed response headers | `X-Total-Count`, `X-Served-By` | `X-Total-Count` |

The documents endpoint allowed the `DELETE` method:

```http
OPTIONS /api/documents/12 HTTP/1.1
Host: files.example.com
Origin: https://partner.example
Access-Control-Request-Method: DELETE
```

```http
HTTP/1.1 204 No Content
Access-Control-Allow-Origin: https://partner.example
Access-Control-Allow-Methods: GET, POST, PUT, PATCH, DELETE
```

The orders endpoint accepted a made-up header as well as `X-HTTP-Method-Override`:

```http
OPTIONS /api/orders HTTP/1.1
Host: files.example.com
Origin: https://partner.example
Access-Control-Request-Method: POST
Access-Control-Request-Headers: x-made-up,x-http-method-override
```

```http
HTTP/1.1 204 No Content
Access-Control-Allow-Origin: https://partner.example
Access-Control-Allow-Headers: x-made-up,x-http-method-override
```

`X-HTTP-Method-Override` mattered because it turned a `POST` request into a `DELETE` request. The `X-Served-By` response header contained the internal host name `search-03.internal.example`.

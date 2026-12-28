---
finding: OAFS-0004
finding_revision: 1
fictional: true
groups:
  - name: Public product search
    risk: critical
    rationale: >-
      Anyone on the internet could read the customer table, which held names, addresses,
      and password hashes.
    modifiers:
      - id: reachable-without-authentication
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /products, parameter: category, role: Unauthenticated}
  - name: Staff report filter
    risk: medium
    rationale: >-
      Only administrators could reach the report, and they could already view most of the
      same data.
    modifiers:
      - id: requires-admin-privileges
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /admin/reports, parameter: sort, role: Administrator}
        notes: The query is built in reports/query.py, line 88, of the shop-backend repository.
---

## Technical Details

The `category` parameter of `GET /products` was included in a SQL query without parameterization. The following request changed the structure of the query:

```http
GET /products?category=lamps'%20UNION%20SELECT%20version(),NULL--%20 HTTP/1.1
Host: shop.example.com
```

The response showed that the database processed the injected syntax:

```http
HTTP/1.1 200 OK
Content-Type: text/html

<li>PostgreSQL 16.2 on x86_64-pc-linux-gnu</li>
```

The query ran as the `shop_app` database account. Testing was limited to reading the database version and the column names of the customer table.

The `sort` parameter of `GET /admin/reports` had the same problem. The source code added its value directly to the `ORDER BY` clause.

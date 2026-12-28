---
finding: OAFS-0034
finding_revision: 1
fictional: true
groups:
  - name: Search API
    risk: low
    rationale: The error revealed the query and file paths, but no secrets or user data.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/search, parameter: page}
---

## Technical Details

Errors from `GET /api/search` contained the text of the database query and a file path on the server. The following request caused such an error:

```http
GET /api/search?q=chair&page=0 HTTP/1.1
Host: furniture.example.com
```

```http
HTTP/1.1 500 Internal Server Error
Content-Type: text/plain

  File "/srv/furniture/search/views.py", line 88, in results
sqlalchemy.exc.DataError: (psycopg2.errors.InvalidRowCountInResultOffsetClause)
OFFSET must not be negative
[SQL: SELECT id, name FROM products WHERE name ILIKE %(q)s LIMIT 20 OFFSET %(o)s]
```

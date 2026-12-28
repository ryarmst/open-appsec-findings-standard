---
finding: OAFS-0029
finding_revision: 1
fictional: true
groups:
  - name: Sign-out page
    risk: low
    rationale: The redirect passed on no secret and happened only after the user signed out.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /logout, parameter: return}
---

## Technical Details

The `return` parameter of `/logout` controlled the destination of a redirect. The application refused `https://attacker.example/`, but accepted `/\attacker.example/`.

```http
GET /logout?return=/%5Cattacker.example/ HTTP/1.1
Host: library.example.com
```

```http
HTTP/1.1 302 Found
Location: /\attacker.example/
```

The browser opened `https://attacker.example/`. The check failed because it only required a leading slash without a second one, and browsers treat a backslash in this position as a slash.

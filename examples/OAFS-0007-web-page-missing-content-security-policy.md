---
finding: OAFS-0007
finding_revision: 1
fictional: true
groups:
  - name: Administration pages
    risk: medium
    rationale: >-
      Administrators work in these pages without this protection. Injected script could use
      their session to manage user accounts. No script injection issue was found.
    modifiers:
      - id: affects-admin-users
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: /admin/users, role: Administrator}
      - type: http-endpoint
        values: {method: GET, path: /admin/settings, role: Administrator}
  - name: Member pages
    risk: low
    rationale: No script injection issue was found, and the pages offered limited functions.
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: /, role: Member}
      - type: http-endpoint
        values: {method: GET, path: /profile, role: Member}
---

## Technical Details

The application did not send an enforced `Content-Security-Policy` header with the pages reviewed. For example, `GET /admin/users` returned these headers:

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
X-Content-Type-Options: nosniff
Content-Security-Policy-Report-Only: script-src 'self'
```

The report-only policy recorded violations but did not block them. The pages did not define a policy in a `<meta>` element. 14 pages were reviewed.

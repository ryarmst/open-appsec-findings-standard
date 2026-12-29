---
finding: OAFS-0086
finding_revision: 1
fictional: true
groups:
  - name: Customer portal
    risk: low
    rationale: The code contained comments and an unreleased function, but no secrets.
    arrangement: single
    items:
      - type: public-file
        values: {url: https://portal.example.com/static/main.8d2f.js.map, content: 412 original source files with comments}
---

## Technical Details

The following source maps could be downloaded and contained original source code:

| URL | Content |
| --- | --- |
| `https://portal.example.com/static/main.8d2f.js.map` | 412 original source files with comments |

The files revealed the code of an administration page that was not yet released, and the names of two internal services.

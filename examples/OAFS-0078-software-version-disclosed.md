---
finding: OAFS-0078
finding_revision: 1
fictional: true
groups:
  - name: Response headers
    risk: info
    rationale: The versions were current, and no vulnerability was known for them.
    arrangement: set
    items:
      - type: component
        values: {name: Web server, version: "3.8.1", location: Server header of every response}
      - type: component
        values: {name: Application framework, version: "7.2.0", location: X-Powered-By header of /api responses}
---

## Technical Details

The following responses disclosed the version of a component:

| Location | Disclosed value |
| --- | --- |
| `Server` header of every response | `ExampleServer/3.8.1` |
| `X-Powered-By` header of `/api` responses | `ExampleFramework 7.2.0` |

No vulnerability is reported here for these versions.

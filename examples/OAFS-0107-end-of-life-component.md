---
finding: OAFS-0107
finding_revision: 1
fictional: true
groups:
  - name: Runtime and template library
    risk: medium
    rationale: >-
      The runtime processed all requests from the internet, and its support had ended more
      than two years earlier.
    modifiers:
      - id: processes-untrusted-input
      - id: support-ended-long-ago
    arrangement: set
    items:
      - type: component
        values: {name: Example Runtime, version: "7", location: Application server, problem: Support ended 2023-11-30}
      - type: component
        values: {name: example-templates, version: 2.4.0, location: Application server, problem: Project archived 2023-06-12}
---

## Technical Details

The following components no longer received security fixes:

| Component and version | End of support | Supported version |
| --- | --- | --- |
| Example Runtime 7 | 2023-11-30 | Example Runtime 10 |
| `example-templates` 2.4.0 | Archived by its maintainers on 2023-06-12 | None, another library is needed |

The version was determined from the build files. The end of support was confirmed with the release page of the publisher and the note in the repository of the library.

---
finding: OAFS-0064
finding_revision: 1
fictional: true
groups:
  - name: Help page
    risk: medium
    rationale: >-
      An attacker could act as any customer who opened a link to the help page.
    arrangement: single
    items:
      - type: source-and-sink
        values: {page: /help, source: location.hash, sink: innerHTML, script: "/static/help.js, line 27", changes: URL decoding}
  - name: Team comments
    risk: high
    rationale: Any team member could run script for the other members who opened a task.
    modifiers:
      - id: input-reaches-others-when-saved
    arrangement: single
    items:
      - type: source-and-sink
        values: {page: "/tasks/{id}", source: Response of GET /api/comments, sink: innerHTML, script: "/static/comments.js, line 112", changes: None}
---

## Technical Details

The script on `/help` read untrusted input from `location.hash` and passed it to `innerHTML`:

```javascript
const topic = decodeURIComponent(location.hash.slice(1));
document.getElementById("topic").innerHTML = topic;
```

The following URL or input caused script to run:

```text
https://tasks.example.com/help#%3Cimg%20src=x%20onerror=alert(document.domain)%3E
```

The script ran in Chromium 131 in the origin `https://tasks.example.com`. The user had to open the link.

The script on the task page added the text of comments to the page in the same way. The server returned the comments as correctly formed JSON.

---
finding: OAFS-0066
finding_revision: 1
fictional: true
groups:
  - name: Script restrictions
    risk: low
    rationale: >-
      The policy would not have stopped injected script. No script injection issue was
      found.
    arrangement: set
    items:
      - type: policy-directive
        values: {directive: script-src, current_value: "'self' 'unsafe-inline' https://libraries.example.net", allows: Injected inline scripts and event handlers, where_set: All pages}
      - type: policy-directive
        values: {directive: script-src, current_value: "'self' 'unsafe-inline' https://libraries.example.net", allows: Any file on a public library host to which anyone can publish, where_set: All pages}
      - type: policy-directive
        values: {directive: base-uri, current_value: not set, allows: A base element with any URL, where_set: All pages}
  - name: Other limits
    risk: low
    rationale: An injected form could have sent data to any origin.
    arrangement: single
    items:
      - type: policy-directive
        values: {directive: form-action, current_value: not set, allows: Forms that send data to any origin, where_set: All pages}
---

## Technical Details

The application sent the following policy with all 22 pages reviewed:

```http
Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://libraries.example.net; object-src 'none'
```

The affected directives are listed with this finding. Together they allowed injected script to run and injected forms to send data to any origin.

A test page with an injected inline script was created in the staging environment. The script ran although the policy was enforced.

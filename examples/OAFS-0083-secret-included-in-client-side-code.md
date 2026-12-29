---
finding: OAFS-0083
finding_revision: 1
fictional: true
groups:
  - name: Email service key
    risk: high
    rationale: >-
      Anyone could send email in the name of the organization and read the list of
      recipients.
    arrangement: single
    items:
      - type: secret
        values: {name: Email service API key, location: /assets/app.4f1c.js, grants: Send email and read contact lists}
---

## Technical Details

The file `/assets/app.4f1c.js` contained an API key of an email service. The file could be read by anyone, without sign-in.

The secret was confirmed to give access to the email service through a request that lists the rights of the key. It allowed sending email from the domain of the organization and reading contact lists. No email was sent, and no list was opened. The client was told on the same day.

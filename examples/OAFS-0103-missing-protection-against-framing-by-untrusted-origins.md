---
finding: OAFS-0103
finding_revision: 1
fictional: true
groups:
  - name: Account pages
    risk: medium
    rationale: >-
      One click on a page was enough to share a private album with the public, and the
      session was sent to the frame.
    modifiers:
      - id: few-clicks-have-serious-effect
    arrangement: single
    items:
      - type: ui-function
        values: {page: /albums/settings, action: Make album public, role: Member}
---

## Technical Details

The following pages could be displayed in a frame on an unrelated origin:

| Page | Header |
| --- | --- |
| `/albums/settings` | `X-Frame-Options: ALLOW-FROM https://photos.example.com` |

The session was sent to the frame, because the session cookie had the attribute `SameSite=None`. A user can perform the following actions there with clicks alone: make an album public, and delete an album after one confirmation.

The value `ALLOW-FROM` had no effect in the tested browser.

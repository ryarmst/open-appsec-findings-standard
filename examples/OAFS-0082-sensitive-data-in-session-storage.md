---
finding: OAFS-0082
finding_revision: 1
fictional: true
groups:
  - name: Access token
    risk: low
    rationale: No script injection issue was found, and the token was valid for one hour.
    arrangement: single
    items:
      - type: storage-entry
        values: {storage: Session Storage, key: auth.access_token, data: Access token of the current user, origin: https://logistics.example.com}
---

## Technical Details

The application stored the following data in `Session Storage` of the origin `https://logistics.example.com`:

| Key | Data |
| --- | --- |
| `auth.access_token` | Access token of the current user, valid for one hour |

The data was still present after sign-out, until the tab was closed. The token was not revoked on sign-out. This is reported separately as Session Not Revoked on Sign-Out.

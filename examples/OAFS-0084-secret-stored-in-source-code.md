---
finding: OAFS-0084
finding_revision: 1
fictional: true
groups:
  - name: Payment provider key
    risk: high
    rationale: >-
      The key allowed refunds in the live system. About 60 people from three companies
      could read the repository.
    modifiers:
      - id: code-is-widely-shared
    arrangement: single
    items:
      - type: secret
        values: {name: Payment provider API key, location: "shop-backend, config/live.yaml, line 14", grants: Refunds and payment details in the live system}
  - name: Test database
    risk: low
    rationale: The password gave access only to generated test data.
    modifiers:
      - id: secret-has-few-privileges
    arrangement: single
    items:
      - type: secret
        values: {name: Test database password, location: "shop-backend, docker/test.env, line 3", grants: Test database with generated data}
---

## Technical Details

The file `config/live.yaml` in the repository `shop-backend` contained an API key of the payment provider. It was added in commit `9c1e7a2` and was present in the current version.

The repository could be read by about 60 people, including the staff of two suppliers. The client confirmed that the key worked. It is used for refunds and to read payment details.

The file `docker/test.env` contained the password of the shared test database.

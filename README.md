# Open AppSec Findings Standard

A shared, open set of application security findings for consultants and internal testers. It provides:

- **A standard:** unique finding names, descriptions, and mappings.
- **Templates:** report-ready text and structures to complete for each engagement.
- **Behaviors:** fixed terms for recording how an application behaves, including behavior that is not a problem. See the [behavior catalog](docs/behaviors.md).

The project is at an **early stage**: 111 findings and 72 behaviors are in draft. These are all the findings planned for version 1.0, but their text and mappings have not been reviewed. The [key principles](docs/principles.md) guide what belongs here, the [findings list](docs/findings-list.md) shows what is planned, the [terminology](docs/terminology.md) defines the words we use, and the [design plan](docs/design-plan.md) explains how it fits together.

Content must stay generic. Never submit client data, engagement evidence, or text that belongs to an employer or client.

## Validate the catalog

Tested with Python 3.13.

```bash
pip install -r requirements.txt
```

```bash
python tools/validate.py
```

A new finding uses `OAFS-XXXX` until a maintainer assigns its number. Add `--allow-placeholder-ids` to accept that while you work.

Errors must be fixed. Warnings need a decision: for example, a CWE that OpenCRE does not link to the chosen CRE is either a mapping mistake or a gap to report to OpenCRE.

`python tools/refresh_data.py` updates the pinned OpenCRE, ASVS, and WASMS terms. Review the changes before committing them.

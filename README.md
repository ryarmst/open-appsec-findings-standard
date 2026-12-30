# Open AppSec Findings Standard

A shared, open set of application security findings for consultants and internal testers. It provides:

- **A standard:** unique finding names, descriptions, and mappings.
- **Templates:** report-ready text and structures to complete for each engagement.
- **Behaviors:** fixed terms for recording how an application behaves, including behavior that is not a problem. See the [behavior catalog](docs/behaviors.md).

The project is at an **early stage**: 111 findings and 72 behaviors are in draft. These are all the findings planned for version 1.0, but their text and mappings have not been reviewed. The [key principles](docs/principles.md) guide what belongs here, the [findings list](docs/findings-list.md) shows what is planned, the [terminology](docs/terminology.md) defines the words we use, and the [design plan](docs/design-plan.md) explains how it fits together.

Content must stay generic. Never submit client data, engagement evidence, or text that belongs to an employer or client.

## Use the templates

The [site](https://ryarmst.github.io/open-appsec-findings-standard/) has search, filters, and buttons to copy the text of each finding as formatted text, HTML, or Markdown.

Each finding can also be exported as an HTML page that contains only report text, with every place to fill in highlighted. A JSON file holds the whole catalog for tools.

Every change to `main` produces an `oafs-exports` download. To get it, open the newest successful run on the [Validate page](https://github.com/ryarmst/open-appsec-findings-standard/actions/workflows/validate.yml?query=branch%3Amain) while signed in to GitHub. You can also create the exports and the site yourself, after installing the requirements below:

```bash
python tools/export.py
```

```bash
python tools/build_site.py
```

See [exports](docs/exports.md) for the formats.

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

`python tools/check_links.py` checks the URLs of the references. See [reference links](docs/design-plan.md#reference-links) for the results.

`python tools/refresh_data.py` updates the pinned OpenCRE, ASVS, WSTG, and WASMS terms. Review the changes before committing them.

## License

You may use, change, and share everything here for any purpose, including in commercial reports. Attribution is not required.

| Part | License |
| --- | --- |
| Findings, examples, behaviors, concepts, modifiers, item types, and documentation | [CC0 1.0](LICENSE) |
| Code in `tools/`, `tests/`, `schema/`, `site/`, and `.github/`, and configuration files such as `requirements.txt` | [MIT-0](LICENSE-CODE) |

The names and identifiers in `data/` refer to other projects, such as OpenCRE, ASVS, WSTG, and CWE. This project claims no rights in them.

By contributing, you agree that your contribution is published under these licenses. Contributions must be your own work, and you must have the right to publish them. Do not contribute material that belongs to an employer or client.

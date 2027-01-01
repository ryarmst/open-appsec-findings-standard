# Exports

`python tools/export.py` turns the catalog into formats that reports and tools can use. It writes to `dist/`, which is not part of the repository. It exports nothing if the catalog has errors.

To copy a single finding, the [site](https://ryarmst.github.io/open-appsec-findings-standard/) is easier. It also publishes the current [`oafs.json`](https://ryarmst.github.io/open-appsec-findings-standard/oafs.json).

| Output | Use |
| --- | --- |
| `dist/html/` | Clean HTML with no styling, for editors that apply their own |
| `dist/html-inline/` | The same pages with inline styles, for editors that remove CSS classes |
| `dist/oafs.json` | The whole catalog, for tools |

| Option | Effect |
| --- | --- |
| `--concepts` | Places the text of a finding's concepts before its Background |
| `--output` | Writes to another folder. The folder must be empty, new, or hold an earlier export, which is replaced. |

## Pages

Each HTML folder has a page for every finding, example, and concept.

- **Findings** contain only the fields that the [design plan](design-plan.md#finding-fields) marks as part of a report. Scope, baseline risk, modifiers, and Reporting Guidance are for the tester, so they are left out.
- **Examples** show the same page completed with fictional results.
- **The line at the top** gives the ID, revision, and status. It is not part of the report. Copy the text below it.

Before a page goes into a report:

- Replace `{{risk}}` and `{{technical_details}}`, which are highlighted. Reporting Guidance lists the evidence to include.
- Add a row to the Risk table for each rating.
- Affected Functionality has one blank table for each item type that suits the finding. Keep those that apply, and delete the rest. Add a row for each item.

In the inline HTML, risk cells have the following colors. In the clean HTML, they have the classes `risk` and the rating, such as `risk high`.

| Rating | Background | Text |
| --- | --- | --- |
| Critical | `#8f1031` | White |
| High | `#c2410c` | White |
| Medium | `#ffc53d` | Black |
| Low | `#a9d3f2` | Black |
| Info | `#dddcd5` | Black |

Risk is always left for the tester. The baseline is in the source file and in the JSON.

## JSON

| Key | Contents |
| --- | --- |
| `format` | Version of this structure. It increases when a change could break a tool. |
| `license` | License of the content |
| `findings`, `concepts`, `examples`, `modifiers`, `item_types`, `behaviors` | Lists of entries with the fields of the source files, as the [schemas](../schema) describe them |
| `cres` | Name of each CRE that the catalog uses |
| `wstg_4_2` | Page URL of each WSTG test that the findings use |

The export adds or completes these fields:

| Field | In | Contents |
| --- | --- | --- |
| `sections` | Findings, concepts, examples | Each section as `markdown`, `html`, and `html_inline`, under keys such as `technical_details` |
| `page` | Findings, concepts, examples | Path of the page inside either HTML folder |
| `modifiers` | Findings | Shared modifiers written out in full, together with the finding's own. Only shared modifiers have a `title`. |
| `suggested_by` | Findings | Every rule states its `result`, `candidate` or `review` |
| `related` | Findings | Related links in both directions. The source files store each on one side only. |
| `children` | Findings | IDs of the findings that name this one as their parent |
| `mappings.wstg_4_2` | Findings | WSTG tests, from OpenCRE unless the finding has its own entry. An object with `none` gives the reason why no test fits. |
| `risk` | Examples | Highest rating among the groups |

Other optional fields are left out where the source file has no value.

`technical_details` is missing from a finding that has no blank table. Escape evidence for HTML before adding it to `html` or `html_inline`, because it often contains markup.

An example's groups refer to their modifiers by ID. They keep separate ratings, so a tool can create one ticket for each group if its tracker allows only one rating.

Findings without a permanent number are not exported. The exporter prints how many files it skipped.

## Not included yet

Apart from WSTG tests, mappings are those that a finding states. Others that OpenCRE could supply, such as older editions of standards, are not derived.

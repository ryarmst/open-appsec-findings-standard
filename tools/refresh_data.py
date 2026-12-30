#!/usr/bin/env python3
"""Refresh the pinned identifier data that the validator uses.

Writes data/opencre.json (CRE names and their CWE and WSTG links), data/asvs-5.0.json and
data/wstg-4.2.json (IDs and page URLs only; the text of both is share-alike and must not be
copied here), and data/wasms.json (protocols, object types, and finding codes).
Review the diff before committing it.
"""

import datetime
import io
import json
import pathlib
import re
import tarfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor

OPENCRE = "https://opencre.org/rest/v1"
ASVS = (
    "https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/docs_en/"
    "OWASP_Application_Security_Verification_Standard_5.0.0_en.flat.json"
)
# Later WSTG versions give some of the same IDs to other tests, so a new one needs a new file.
WSTG = "https://codeload.github.com/OWASP/wstg/tar.gz/refs/tags/v4.2"
WSTG_PAGES = "https://wstg.owasp.org/v4.2/"
# WASMS has no release tags yet, so this names a commit. Change it on purpose.
WASMS = (
    "https://raw.githubusercontent.com/ryarmst/"
    "Web-Application-Surface-Area-Specification/"
    "d7ecb0795ea43c93415e68ecb60fca90b6bd09ba"
)
DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def download(url):
    # OpenCRE refuses Python's default client name.
    request = urllib.request.Request(url, headers={"User-Agent": "data-refresh/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def fetch(url):
    return json.loads(download(url))


def fetch_pages(url, key):
    first = fetch(f"{url}page=1")
    with ThreadPoolExecutor(6) as pool:
        rest = pool.map(
            lambda n: fetch(f"{url}page={n}"), range(2, first["total_pages"] + 1)
        )
        return [item for page in [first, *rest] for item in page[key]]


def cwe_number(document):
    match = re.search(r"/definitions/(\d+)\.html", document.get("hyperlink") or "")
    return int(match.group(1)) if match else int(document["sectionID"])


def wstg():
    tests = {}
    with tarfile.open(fileobj=io.BytesIO(download(WSTG))) as archive:
        for member in sorted(archive, key=lambda member: member.name):
            page = re.search(r"/document/(4-.+)\.md$", member.name) if member.isfile() else None
            text = archive.extractfile(member).read().decode("utf-8") if page else ""
            test = re.search(r"^\|\s*(WSTG-[A-Z]{4}-\d\d)\s*\|", text, re.MULTILINE)
            # A test that was merged into another one keeps its ID but has no content.
            if test and "This content has been merged into" not in text:
                tests.setdefault(test[1], f"{WSTG_PAGES}{page[1]}/")
    if len(tests) < 90:
        raise SystemExit("WSTG returned too little data; nothing was written")
    return {"source": WSTG, "tests": dict(sorted(tests.items()))}


def opencre(tests):
    cres = {}
    for cre in fetch_pages(f"{OPENCRE}/all_cres?per_page=100&", "data"):
        links = {}
        guides = set()
        for link in cre.get("links", []):
            document = link["document"]
            if document["doctype"] == "Standard" and document["name"] == "CWE":
                manual = link["ltype"] == "Linked To"
                number = cwe_number(document)
                links[number] = links.get(number, False) or manual
            elif document.get("section") in tests and link["ltype"] == "Linked To":
                guides.add(document["section"])
        cres[cre["id"]] = {
            "name": cre["name"],
            "cwe": sorted(n for n, manual in links.items() if manual),
            "cwe_automatic": sorted(n for n, manual in links.items() if not manual),
            "wstg": sorted(guides),
        }
    cwes = {cwe_number(d) for d in fetch_pages(f"{OPENCRE}/standard/CWE?", "standards")}
    if len(cres) < 100 or len(cwes) < 100:
        raise SystemExit("OpenCRE returned too little data; nothing was written")
    return {
        "source": OPENCRE,
        "retrieved": datetime.date.today().isoformat(),
        "cwes": sorted(cwes),
        "cres": dict(sorted(cres.items())),
    }


def asvs():
    ids = [r["req_id"].removeprefix("V") for r in fetch(ASVS)["requirements"]]
    return {"source": ASVS, "ids": ids}


def wasms():
    protocol = fetch(f"{WASMS}/schemas/protocols/protocol.json")
    objects = fetch(f"{WASMS}/registry/object-types.json")
    codes = fetch(f"{WASMS}/registry/finding-codes.json")
    return {
        "source": WASMS,
        "version": re.search(r"/schemas/([\d.]+)/", protocol["$id"]).group(1),
        "protocols": next(o["enum"] for o in protocol["anyOf"] if "enum" in o),
        "object_types": [e["type"] for e in objects["entries"]],
        "finding_codes": [e["term"] for e in codes["entries"]],
    }


def write(name, data):
    text = json.dumps(data, indent=1, ensure_ascii=False)
    # Keep lists of numbers and tests on one line so diffs stay readable.
    text = re.sub(r"\[(?:[\d,\s]|\"WSTG-[A-Z]{4}-\d\d\")*\]", lambda m: re.sub(r"\s+", " ", m.group()), text)
    (DATA / name).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    new_wstg = wstg()
    new_opencre, new_asvs, new_wasms = opencre(new_wstg["tests"]), asvs(), wasms()
    write("opencre.json", new_opencre)
    write("asvs-5.0.json", new_asvs)
    write("wstg-4.2.json", new_wstg)
    write("wasms.json", new_wasms)
    print(
        f"{len(new_opencre['cres'])} CREs, {len(new_opencre['cwes'])} CWEs, "
        f"{len(new_asvs['ids'])} ASVS requirements, {len(new_wstg['tests'])} WSTG tests"
    )

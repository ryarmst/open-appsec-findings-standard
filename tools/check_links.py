#!/usr/bin/env python3
"""Check the URLs in the references of findings, concepts, and behaviors.

Only references are requested. URLs in the text are often fictional or part of an attack.
See docs/design-plan.md#reference-links.
"""

import argparse
import ipaddress
import os
import pathlib
import socket
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict, namedtuple
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlsplit

from validate import ROOT, Catalog

FOLDERS = ("findings", "concepts", "behaviors")
REDIRECTS = (301, 302, 303, 307, 308)
PERMANENT = (301, 308)
MAX_REDIRECTS = 10
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; link-checker)", "Accept": "*/*"}

# "broken" needs a fix, "moved" should be updated, and "unclear" needs a person to look.
Result = namedtuple("Result", "status detail")


class NoRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


OPENER = urllib.request.build_opener(NoRedirects)


def is_private(host):
    """Tell whether a name or IP address leads to a private network or to this computer."""
    try:
        found = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    except socket.gaierror:
        return False  # The request reports this, unless a proxy can resolve the name.
    for *_, address in found:
        ip = ipaddress.ip_address(address[0].partition("%")[0])
        if not (getattr(ip, "ipv4_mapped", None) or ip).is_global:
            return True
    return False


def join(url, target):
    """Resolve a redirect. It keeps the fragment of the URL unless it has its own."""
    target = urljoin(url, target)
    fragment = urlsplit(url).fragment
    return f"{target}#{fragment}" if fragment and not urlsplit(target).fragment else target


def request(url, timeout):
    """Return the HTTP status and, for a redirect, its target."""
    message = urllib.request.Request(url, headers=HEADERS)
    # Read the host from the request, because urllib decodes it: 127%2e0%2e0%2e1 is 127.0.0.1.
    host = urlsplit(f"//{message.host}").hostname
    if not host or is_private(host):
        raise ValueError("the host is not on the public internet")
    try:
        with OPENER.open(message, timeout=timeout) as reply:
            return reply.status, None
    except urllib.error.HTTPError as reply:
        with reply:
            target = reply.headers.get("Location") if reply.code in REDIRECTS else None
            return reply.code, target and join(url, target)


def check(url, timeout=20):
    """Follow the redirects of a URL. If the last page has a problem, say which one it was."""
    current = url

    def problem(status, detail):
        return Result(status, detail if current == url else f"redirects to {current}: {detail}")

    moved = None
    permanent = True
    for _ in range(MAX_REDIRECTS):
        try:
            code, target = request(current, timeout)
        except urllib.error.URLError as error:
            reason = error.reason
            if isinstance(reason, socket.gaierror) and reason.errno == socket.EAI_NONAME:
                return problem("broken", "the host does not exist")
            return problem("unclear", str(reason))
        except (OSError, ValueError) as error:
            return problem("unclear", str(error) or type(error).__name__)
        if target:
            if urlsplit(target).scheme not in ("http", "https"):
                return problem("unclear", f"redirects to {target}")
            permanent = permanent and code in PERMANENT
            moved = target if permanent else moved
            current = target
        elif code in (404, 410):
            return problem("broken", f"HTTP {code}")
        elif code != 200:
            return problem("unclear", f"HTTP {code}")
        elif moved:
            return Result("moved", f"moved to {moved}")
        else:
            return Result("ok", "")
    return Result("unclear", "too many redirects")


def check_host(urls, delay):
    """Check the URLs of one host in turn, and try unclear ones again at the end."""
    results = {}
    for url in urls:
        results[url] = check(url)
        time.sleep(delay)
    unclear = [url for url in urls if results[url].status == "unclear"]
    if unclear:
        time.sleep(delay * 20)
    for url in unclear:
        results[url] = check(url)
        time.sleep(delay)
    return results


def check_all(urls, delay=0.25):
    hosts = defaultdict(list)
    for url in urls:
        hosts[urlsplit(url).netloc.lower()].append(url)
    results = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        for part in pool.map(lambda group: check_host(group, delay), hosts.values()):
            results.update(part)
    return results


def references(catalog, paths=()):
    """Map each URL to the files and lines that refer to it."""
    wanted = {(catalog.root / path).resolve() for path in paths}
    places = defaultdict(list)
    for folder in FOLDERS:
        for path, entry in catalog.entries[folder]:
            if wanted and path.resolve() not in wanted:
                continue
            lines = path.read_text(encoding="utf-8").splitlines()
            for reference in entry.get("references", []):
                url = reference["url"]
                line = next((n for n, text in enumerate(lines, 1) if url in text), 1)
                places[url].append((path.relative_to(catalog.root).as_posix(), line))
    return places


def annotation(level, places, message):
    """A GitHub Actions command that shows the message at the first file."""
    path, line = places[0]
    for character, code in (("%", "%25"), ("\r", "%0D"), ("\n", "%0A")):
        message = message.replace(character, code)
    return f"::{level} file={path},line={line},title=Reference::{message}"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=ROOT, help="catalog folder")
    parser.add_argument("files", nargs="*", help="check only these files (relative to the root)")
    options = parser.parse_args()
    for path in options.files:
        if not pathlib.Path(options.root, path).is_file():
            parser.error(f"no such file: {path}")
    catalog = Catalog(options.root, allow_placeholder_ids=True)
    catalog.load()
    if catalog.errors:
        print("\n".join(catalog.errors))
        print("References were not checked. Fix the errors first.")
        return 1

    places = references(catalog, options.files)
    results = check_all(places)
    counts = defaultdict(int)
    levels = {"broken": "error", "moved": "warning", "unclear": "notice"}
    for url, result in results.items():
        counts[result.status] += 1
    for status, level in levels.items():
        for url in sorted(url for url in results if results[url].status == status):
            files = ", ".join(path for path, _ in places[url])
            message = f"{url} ({results[url].detail}) in {files}"
            print(f"{status}: {message}")
            if os.environ.get("GITHUB_ACTIONS") == "true":
                print(annotation(level, places[url], f"{status}: {message}"))
    print(
        f"Checked {len(results)} URLs: "
        + ", ".join(f"{counts[status]} {status}" for status in ("ok", *levels))
    )
    return 1 if counts["broken"] else 0


if __name__ == "__main__":
    sys.exit(main())

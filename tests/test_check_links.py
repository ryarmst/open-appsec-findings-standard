"""Check the link checker against a local server, so that the tests need no network."""

import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from test_validate import ROOT, SQLI, edit, root  # noqa: F401

import check_links
from validate import Catalog

REPLIES = {
    "/ok": (200, None),
    "/missing": (404, None),
    "/gone": (410, None),
    "/blocked": (403, None),
    "/moved": (301, "/ok"),
    "/moved-twice": (308, "/moved"),
    "/temporary": (302, "/ok"),
    "/moved-then-temporary": (301, "/temporary"),
    "/moved-to-missing": (301, "/missing"),
    "/moved-to-blocked": (301, "/blocked"),
    "/loop": (302, "/loop"),
    "/file": (302, "file:///etc/passwd"),
}


@pytest.fixture(scope="module")
def server():
    requests = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            requests.append(self.path)
            code, target = REPLIES.get(self.path, (200, None))
            if self.path == "/busy-once" and requests.count(self.path) == 1:
                code = 503
            self.send_response(code)
            if target:
                self.send_header("Location", target)
            self.send_header("Content-Length", "0")
            self.end_headers()

        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as instance:
        threading.Thread(target=instance.serve_forever, daemon=True).start()
        yield f"http://127.0.0.1:{instance.server_port}"
        instance.shutdown()


@pytest.mark.parametrize(
    "path,status,detail",
    [
        ("/ok", "ok", ""),
        ("/missing", "broken", "HTTP 404"),
        ("/gone", "broken", "HTTP 410"),
        ("/blocked", "unclear", "HTTP 403"),
        ("/moved", "moved", "moved to {server}/ok"),
        ("/moved-twice", "moved", "moved to {server}/ok"),
        ("/temporary", "ok", ""),
        ("/moved-then-temporary", "moved", "moved to {server}/temporary"),
        ("/moved-to-missing", "broken", "HTTP 404"),
        ("/moved-to-blocked", "unclear", "redirects to {server}/blocked: HTTP 403"),
        ("/loop", "unclear", "too many redirects"),
        ("/file", "unclear", "redirects to file:///etc/passwd"),
    ],
)
def test_check(server, path, status, detail):
    assert check_links.check(server + path) == (status, detail.format(server=server))


def test_unclear_results_are_tried_again(server):
    url = f"{server}/busy-once"
    assert check_links.check_all([url], delay=0)[url].status == "ok"


def test_unknown_host(monkeypatch):
    def fail(*args):
        problem = check_links.socket.gaierror(check_links.socket.EAI_NONAME, "unknown")
        raise check_links.urllib.error.URLError(problem)

    monkeypatch.setattr(check_links, "request", fail)
    assert check_links.check("https://missing.example/").status == "broken"


def test_only_references_are_requested(root):  # noqa: F811
    edit(root, SQLI, "The payload", "See [this](https://attacker.example/) and the payload")
    catalog = Catalog(root)
    catalog.load()
    places = check_links.references(catalog)
    assert list(places) == ["https://cheatsheetseries.owasp.org/"]
    assert places["https://cheatsheetseries.owasp.org/"][0][0] == SQLI
    assert not check_links.references(catalog, [root / "concepts/sql.md"])


def test_every_reference_has_a_line():
    catalog = Catalog(ROOT)
    catalog.load()
    for url, places in check_links.references(catalog).items():
        for path, line in places:
            assert url in (ROOT / path).read_text(encoding="utf-8").splitlines()[line - 1]


def test_annotation_stays_on_one_line():
    text = check_links.annotation("error", [("findings/a.md", 3)], "100%\n::error::x")
    assert text == "::error file=findings/a.md,line=3,title=Reference::100%25%0A::error::x"

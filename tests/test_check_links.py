"""Check the link checker against a local server, so that the tests need no network."""

import socket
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
    "/moved-to-section": (301, "/ok#new"),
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


@pytest.fixture
def local(monkeypatch):
    """Allow requests to the test server."""
    monkeypatch.setattr(check_links, "is_private", lambda host: False)


@pytest.mark.parametrize(
    "path,status,detail",
    [
        ("/ok", "ok", ""),
        ("/missing", "broken", "HTTP 404"),
        ("/gone", "broken", "HTTP 410"),
        ("/blocked", "unclear", "HTTP 403"),
        ("/moved", "moved", "moved to {server}/ok"),
        ("/moved-twice", "moved", "moved to {server}/ok"),
        ("/moved#part", "moved", "moved to {server}/ok#part"),
        ("/moved-to-section#part", "moved", "moved to {server}/ok#new"),
        ("/temporary", "ok", ""),
        ("/moved-then-temporary", "moved", "moved to {server}/temporary"),
        ("/moved-to-missing", "broken", "redirects to {server}/missing: HTTP 404"),
        ("/moved-to-blocked", "unclear", "redirects to {server}/blocked: HTTP 403"),
        ("/loop", "unclear", "too many redirects"),
        ("/file", "unclear", "redirects to file:///etc/passwd"),
    ],
)
def test_check(server, local, path, status, detail):
    assert check_links.check(server + path) == (status, detail.format(server=server))


def test_unclear_results_are_tried_again(server, local):
    url = f"{server}/busy-once"
    assert check_links.check_all([url], delay=0)[url].status == "ok"


def test_unknown_host(monkeypatch):
    def fail(*args):
        problem = check_links.socket.gaierror(check_links.socket.EAI_NONAME, "unknown")
        raise check_links.urllib.error.URLError(problem)

    monkeypatch.setattr(check_links, "request", fail)
    assert check_links.check("https://missing.example/").status == "broken"


@pytest.mark.parametrize(
    "host",
    [
        "127.0.0.1",
        "127%2e0%2e0%2e1",
        "2130706433",
        "0x7f.1",
        "localhost",
        "user@127.0.0.1",
        "[::1]",
        "[::ffff:127.0.0.1]",
        "10.0.0.1",
        "192.168.1.1",
        "169.254.169.254",
    ],
)
def test_private_hosts_are_not_requested(monkeypatch, host):
    monkeypatch.setattr(check_links.OPENER, "open", lambda *args, **kwargs: pytest.fail("sent"))
    result = check_links.check(f"http://{host}/")
    assert result == ("unclear", "the host is not on the public internet")


def test_redirect_to_a_private_host(monkeypatch):
    request = check_links.request

    def redirect(url, timeout):
        if url == "https://public.example/":
            return 302, "http://169.254.169.254/"
        return request(url, timeout)

    monkeypatch.setattr(check_links, "request", redirect)
    result = check_links.check("https://public.example/")
    assert result.status == "unclear"
    assert result.detail.startswith("redirects to http://169.254.169.254/: the host is not")


def test_public_and_unknown_hosts_are_requested(monkeypatch):
    assert not check_links.is_private("8.8.8.8")
    assert not check_links.is_private("2606:4700:4700::1111")

    def fail(*args, **kwargs):
        raise socket.gaierror(socket.EAI_NONAME, "unknown")

    monkeypatch.setattr(socket, "getaddrinfo", fail)
    assert not check_links.is_private("missing.example")


def test_hosts_are_grouped_without_case(monkeypatch):
    groups = []
    monkeypatch.setattr(
        check_links, "check_host", lambda urls, delay: groups.append(urls) or dict.fromkeys(urls)
    )
    check_links.check_all(["https://a.example/1", "https://A.example/2", "https://b.example/"])
    assert sorted(map(len, groups)) == [1, 2]


def test_file_must_exist(root, monkeypatch, capsys):  # noqa: F811
    monkeypatch.setattr("sys.argv", ["check_links.py", "--root", str(root), "--", "findings/x.md"])
    with pytest.raises(SystemExit):
        check_links.main()
    assert "no such file: findings/x.md" in capsys.readouterr().err


def test_only_references_are_requested(root):  # noqa: F811
    edit(root, SQLI, "The payload", "See [this](https://attacker.example/) and the payload")
    catalog = Catalog(root)
    catalog.load()
    places = check_links.references(catalog)
    assert list(places) == ["https://cheatsheetseries.owasp.org/"]
    assert places["https://cheatsheetseries.owasp.org/"][0][0] == SQLI
    assert not check_links.references(catalog, [root / "concepts/sql.md"])
    assert check_links.references(catalog, [SQLI]) == places


def test_every_reference_has_a_line():
    catalog = Catalog(ROOT)
    catalog.load()
    for url, places in check_links.references(catalog).items():
        for path, line in places:
            assert url in (ROOT / path).read_text(encoding="utf-8").splitlines()[line - 1]


def test_annotation_stays_on_one_line():
    text = check_links.annotation("error", [("findings/a.md", 3)], "100%\n::error::x")
    assert text == "::error file=findings/a.md,line=3,title=Reference::100%25%0A::error::x"

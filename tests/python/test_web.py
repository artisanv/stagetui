"""The web add-on, end to end: a real page in a pane, from the Chrome/Chromium here.

Runs when the add-on (`stagetui-plugin-web`) and a browser are available — in CI the
"Web add-on" job builds it and points STAGETUI_PLUGIN_PATH at it.
"""

import json
import shutil
import time
from pathlib import Path

import pytest
import stagetui as ts
from stagetui import StageApp, StagePane

PAGE = """<!doctype html><meta charset=utf-8><title>Test مرحبا</title>
<body style="margin:0;font:20px sans-serif;background:#fff">
<button id=b style="position:absolute;left:0;top:0;width:320px;height:96px"
  onclick="window.n=(window.n||0)+1;document.getElementById('out').textContent='clicked '+window.n">
  Click me</button>
<input id=i style="position:absolute;left:0;top:128px;width:320px;height:64px;font-size:20px">
<div id=out style="position:absolute;left:0;top:224px">waiting</div>
<input id=j style="position:absolute;left:0;top:288px;width:320px;height:64px;font-size:20px">
<div style="height:4000px"></div>
<script>
window.keys = [];
addEventListener('keydown', (e) => keys.push((e.ctrlKey ? 'ctrl+' : '') + e.key));
</script>
"""

SECOND = "<!doctype html><meta charset=utf-8><title>Second page</title><h1>Two</h1>"


def browser_here() -> bool:
    import os

    if os.environ.get("STAGETUI_CHROME"):
        return True
    names = ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable",
             "microsoft-edge", "msedge", "chrome", "brave"]  # fmt: skip
    return any(shutil.which(n) for n in names) or any(
        Path(p).exists()
        for p in [
            "/Applications/Google Chrome.app",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        ]
    )


@pytest.fixture
def pages(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, Path]:
    monkeypatch.setenv("STAGETUI_HEADLESS", "1")
    if not any(p["name"] == "web" and p["installed"] for p in ts.plugins(refresh=True)):
        pytest.skip("the web add-on isn't built here")
    if not browser_here():
        pytest.skip("no Chrome/Chromium/Edge here")
    one = tmp_path / "مَرْحَبًا Hello 日本語 नमस्ते.html"
    one.write_text(PAGE, encoding="utf-8")
    two = tmp_path / "two.html"
    two.write_text(SECOND, encoding="utf-8")
    return one, two


def until(d, check, seconds: float = 30.0) -> bool:
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        d.wait(0.05)
        try:
            if check():
                return True
        except ts.StageError:
            pass
        time.sleep(0.05)
    return False


def test_a_real_page_clicks_types_navigates_and_scrolls(pages: tuple[Path, Path]) -> None:
    one, two = pages
    events: list[tuple[str, object]] = []

    class Browser(StageApp):
        def compose(self):
            return [
                StagePane(
                    "web",
                    id="w",
                    path=str(one),
                    on_title=lambda t: events.append(("title", t)),
                    on_navigated=lambda u: events.append(("navigated", u)),
                )
            ]

    with Browser().drive((100, 30)) as d:
        web = d.app.query("#w").content
        node = lambda: d.query("#w")["children"][0]
        js = lambda code: web.call("evaluate", code)
        assert until(d, lambda: web.call("state")["title"] == "Test مرحبا"), web.call("state")
        assert until(d, lambda: node()["frames"] > 0), "a picture arrived"
        assert "Starting" not in d.snapshot().text
        assert ("title", "Test مرحبا") in events
        assert web.call("state")["url"].startswith("file://")

        # Click the button: the page's top-left is the pane's picture top-left.
        b = node()["bounds"]
        d.click((b["x"] + 2, b["y"] + 1))  # a cell inside the 320x96 px button
        assert until(d, lambda: js("document.getElementById('out').textContent") == "clicked 1")

        # Click the text box and type — any language. The keys are real key presses:
        # the page's keydown listener hears them.
        d.click((b["x"] + 2, b["y"] + 4))  # 128..192 px down: row 4 (cells are 32 px)
        typed = "hello مَرْحَبًا 日本語 नमस्ते"
        d.type(typed)
        assert until(d, lambda: js("document.getElementById('i').value") == typed)
        assert js("keys.slice(0, 5).join('')") == "hello"

        # Tab goes to the next field, Shift+Tab back; Esc reaches the page.
        d.press("tab")
        assert until(d, lambda: js("document.activeElement.id") == "j")
        d.type("x")
        assert until(d, lambda: js("document.getElementById('j').value") == "x")
        d.press("shift+tab")
        assert until(d, lambda: js("document.activeElement.id") == "i")
        d.press("esc")
        assert until(d, lambda: "Escape" in js("keys"))

        # The wheel scrolls the page.
        d.scroll(5, target="#w")
        assert until(d, lambda: js("window.scrollY") > 0)

        # Go somewhere else, and back.
        web.call("navigate", two.as_uri())
        assert until(d, lambda: web.call("state")["title"] == "Second page")
        web.call("back")
        assert until(d, lambda: web.call("state")["title"] == "Test مرحبا")
        assert any(e[0] == "navigated" for e in events)
        with pytest.raises(ts.StageError, match="no method"):
            web.call("explode")


def test_the_address_line(pages: tuple[Path, Path]) -> None:
    one, two = pages

    class Browser(StageApp):
        def compose(self):
            return [StagePane("web", id="w", path=str(one))]

    with Browser().drive((100, 30)) as d:
        web = d.app.query("#w").content
        assert until(d, lambda: web.call("state")["title"] == "Test مرحبا")
        status = lambda: d.query("#w")["children"][0]["status"] or ""
        d.click("#w")
        d.press("ctrl+l")
        assert until(d, lambda: "Go to:" in status())
        d.press("esc")  # never mind
        assert until(d, lambda: "Go to:" not in status())
        d.press("ctrl+l")
        d.type(str(two))
        assert until(d, lambda: "Go to:" in (d.query("#w")["children"][0]["status"] or ""))
        d.press("enter")
        assert until(d, lambda: web.call("state")["title"] == "Second page")
        state = json.dumps(web.call("state"), ensure_ascii=False)
        assert "two.html" in state


def test_its_keys_can_be_renamed_or_turned_off(pages: tuple[Path, Path]) -> None:
    one, _ = pages

    class Browser(StageApp):
        def compose(self):
            keys = {"address": "ctrl+o", "reload": None}
            return [StagePane("web", id="w", path=str(one), keys=keys)]

    with Browser().drive((100, 30)) as d:
        web = d.app.query("#w").content
        status = lambda: d.query("#w")["children"][0]["status"] or ""
        assert until(d, lambda: web.call("state")["title"] == "Test مرحبا")
        assert until(d, lambda: "ctrl+o address" in status()), status()
        assert "reload" not in status()
        d.click("#w")
        d.press("ctrl+l")  # renamed away: it is the page's now
        assert until(d, lambda: "ctrl+l" in web.call("evaluate", "keys"))
        assert "Go to:" not in status()
        d.press("ctrl+o")
        assert until(d, lambda: "Go to:" in status())
        d.press("esc")
        assert until(d, lambda: "Go to:" not in status())


def test_a_slow_page_does_not_hold_up_the_pane(pages: tuple[Path, Path]) -> None:
    """A page still loading (here: a picture that takes its time) shows what it has,
    and a new address goes at once — not after the old page is done."""
    import functools
    import http.server
    import threading

    folder = pages[0].parent
    (folder / "slow.html").write_text(
        "<!doctype html><meta charset=utf-8><title>Slow مرحبا</title>"
        '<h1 style="font-size:80px">Slow page</h1><img src="/hang.png">',
        encoding="utf-8",
    )
    (folder / "quick.html").write_text(
        "<!doctype html><meta charset=utf-8><title>Quick 日本語 नमस्ते</title><h1>Quick</h1>",
        encoding="utf-8",
    )
    release = threading.Event()

    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args: object) -> None:
            pass

        def do_GET(self) -> None:
            if self.path == "/hang.png":
                release.wait(20)  # the page's "load" waits for this
                self.send_error(404)
                return
            super().do_GET()

    class Server(http.server.ThreadingHTTPServer):
        daemon_threads = True

        def handle_error(self, *args: object) -> None:
            pass

    server = Server(("127.0.0.1", 0), functools.partial(Handler, directory=str(folder)))
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()

    class Browser(StageApp):
        def compose(self):
            return [StagePane("web", id="w", url=f"http://127.0.0.1:{port}/slow.html")]

    try:
        with Browser().drive((80, 24)) as d:
            web = d.app.query("#w").content
            node = lambda: next(c for c in d.query("#w")["children"] if "frames" in c)
            state = lambda: web.call("state")
            assert until(d, lambda: state()["url"].endswith("/slow.html"), 10), state()
            assert until(d, lambda: node()["frames"] > 0, 10), "pictures while it loads"
            assert state()["loading"] and not release.is_set()
            web.call("go", f"http://127.0.0.1:{port}/quick.html")
            assert until(d, lambda: state()["title"] == "Quick 日本語 नमस्ते", 10), state()
            assert node()["error"] is None and "couldn't" not in (node()["status"] or "")
    finally:
        release.set()
        server.shutdown()
        server.server_close()


def test_an_address_that_fails_is_not_a_page(pages: tuple[Path, Path]) -> None:
    """Chrome's error page (its title is just the host's name) isn't reported as a
    loaded page: no title, never chrome-error://, and the status line says why."""
    titles: list[str] = []

    class Browser(StageApp):
        def compose(self):
            return [
                StagePane("web", id="w", url="http://nothere.invalid/مرحبا", on_title=titles.append)
            ]

    with Browser().drive((80, 24)) as d:
        web = d.app.query("#w").content
        node = lambda: next(c for c in d.query("#w")["children"] if "frames" in c)
        assert until(d, lambda: "couldn't open" in (node()["status"] or ""), 20), node()
        deadline = time.monotonic() + 3  # time for an error page to come, if it does
        while time.monotonic() < deadline:
            d.wait(0.1)
            state = web.call("state")
            assert not state["url"].startswith("chrome-error"), state
            assert state["title"] == "", (state, titles)
        assert not any(titles), titles
        assert node()["error"] is None

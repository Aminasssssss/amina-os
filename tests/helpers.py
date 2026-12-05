"""Shared helpers: paths, a local HTTP server for dist/, and page lists."""
import functools, http.server, json, os, pathlib, socketserver, threading

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
CONTENT = ROOT / "content"
LANGS = ["kk", "ru", "en", "ko"]
PAGES = ["index.html", "cv.html", "privacy.html"]
ALL_PAGES = [f"{l}/{p}" for l in LANGS for p in PAGES] + ["index.html", "404.html"]


def load(lang):
    return json.loads((CONTENT / f"{lang}.json").read_text(encoding="utf-8"))


class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class Server:
    """Serves dist/ on a free localhost port. Unknown paths get dist/404.html with status 404,
    like the ErrorDocument rule in .htaccess.
    If the environment variable AMINA_BASE_URL is set (for example https://name.free.nf),
    no local server is started and the browser tests run against the deployed site."""

    def __enter__(self):
        remote = os.environ.get("AMINA_BASE_URL", "").rstrip("/")
        if remote:
            self.httpd, self.url = None, remote
            return self
        handler = functools.partial(_Handler, directory=str(DIST))
        self.httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
        self.httpd.daemon_threads = True
        self.port = self.httpd.server_address[1]
        self.url = f"http://127.0.0.1:{self.port}"
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        return self

    def __exit__(self, *a):
        if self.httpd is None:
            return
        self.httpd.shutdown()
        self.httpd.server_close()


class _Handler(_Quiet):
    def send_error(self, code, message=None, explain=None):
        if code == 404 and (DIST / "404.html").exists():
            body = (DIST / "404.html").read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().send_error(code, message, explain)


def walk_strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_strings(v, f"{path}{k}.")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_strings(v, f"{path}{i}.")
    elif isinstance(obj, str):
        yield path[:-1], obj

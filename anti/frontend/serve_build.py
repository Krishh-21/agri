"""Serve the built analytics frontend and its React routes on localhost."""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
from urllib.parse import urlsplit

BUILD = Path(__file__).resolve().parent / "build"


class AnalyticsHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BUILD, **kwargs)

    def send_head(self):
        requested_path = Path(self.translate_path(self.path))
        url_path = urlsplit(self.path).path
        if not requested_path.exists() and not Path(url_path).suffix:
            self.path = "/index.html"
        return super().send_head()


if __name__ == "__main__":
    if not (BUILD / "index.html").is_file():
        raise SystemExit("The frontend build is missing. Run npm run build.")
    port = int(os.environ.get("PORT", "3000"))
    with ThreadingHTTPServer(("127.0.0.1", port), AnalyticsHandler) as server:
        print(f"Analytics frontend is available at http://localhost:{port}/", flush=True)
        server.serve_forever()

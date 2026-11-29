import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent
PHOTO_ROOT = ROOT / "photos"
PORT = int(os.environ.get("PORT", "4173"))
HOST = os.environ.get("HOST", "127.0.0.1")
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".avif"}
MIME_TYPES = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".webmanifest": "application/manifest+json", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".avif": "image/avif", ".svg": "image/svg+xml"}
def load_env():
    env_file = ROOT / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^\s*([A-Z_]+)\s*=\s*(.*?)\s*$", line)
        if match and match.group(1) not in os.environ:
            os.environ[match.group(1)] = match.group(2).strip("'\"")


def albums():
    results = []
    if not PHOTO_ROOT.exists():
        return results
    for image in sorted(PHOTO_ROOT.rglob("*")):
        if image.is_file() and image.suffix.lower() in IMAGE_EXTENSIONS:
            relative = image.relative_to(PHOTO_ROOT)
            results.append({
                "album": relative.parts[0] if len(relative.parts) > 1 else "Field archive",
                "title": image.stem.replace("-", " ").replace("_", " "),
                "src": "photos/" + "/".join(part.replace("%", "%25").replace(" ", "%20").replace("#", "%23").replace("?", "%3F") for part in relative.parts),
            })
    return results


class PortfolioHandler(BaseHTTPRequestHandler):
    def respond_json(self, status, value):
        body = json.dumps(value).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = unquote(urlparse(self.path).path)
        if path == "/api/albums":
            return self.respond_json(200, albums())
        if path == "/api/config":
            return self.respond_json(200, {
                "contactEmail": os.environ.get("CONTACT_EMAIL") or "alerophantasia@gmail.com",
                "instagramUrl": os.environ.get("INSTAGRAM_URL", ""),
                "pixiesetStoreUrl": os.environ.get("PIXIESET_STORE_URL", ""),
            })
        relative = path.lstrip("/") or "index.html"
        if not relative.startswith("photos/") and relative not in {"index.html", "manifest.webmanifest", "service-worker.js", "icon.svg"}:
            return self.respond_json(404, {"error": "Not found."})
        base = PHOTO_ROOT if relative.startswith("photos/") else ROOT
        if base == PHOTO_ROOT:
            relative = relative[len("photos/"):]
        target = (base / relative).resolve()
        if not target.is_relative_to(base.resolve()):
            return self.respond_json(403, {"error": "Forbidden."})
        if not target.is_file():
            return self.respond_json(404, {"error": "Not found."})
        content = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", MIME_TYPES.get(target.suffix.lower(), "application/octet-stream"))
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

if __name__ == "__main__":
    load_env()
    server = ThreadingHTTPServer((HOST, PORT), PortfolioHandler)
    print("Portfolio ready at http://%s:%d" % (HOST, PORT), flush=True)
    server.serve_forever()
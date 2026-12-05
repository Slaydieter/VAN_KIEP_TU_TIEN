"""Mở index.html với các tài nguyên đã lưu trong VKTT_core."""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from mimetypes import guess_type
from pathlib import Path
from urllib.parse import unquote, urlsplit

from thu_thap import captured_entries, public_url, read_har


DATA_FILES = ("cap-nen", "dia-danh", "khu", "quoc-gia", "ranh-gioi", "slot")
RESOURCE_DIRS = ("assets", "audio", "data", "img", "map", "mod", "mods")
ROOT_FILES = ("index.html", "manifest.webmanifest", "sw.js", "icon.svg",
              "pwa-192.png", "pwa-512.png", "apple-touch-icon.png")
CONTENT_TYPES = {".js": "text/javascript", ".mjs": "text/javascript",
                 ".json": "application/json", ".webmanifest": "application/manifest+json"}


def request_path(url):
    return unquote(urlsplit(url).path) or "/"


def add_extracted_files(routes, directory):
    report = directory / "bao_cao.json"
    if not report.is_file():
        return
    for entry in json.loads(report.read_bytes()):
        if not entry.get("file") or not (url := public_url(entry.get("url", ""))):
            continue
        file = (directory / entry["file"]).resolve()
        if file.is_relative_to(directory / "files") and file.is_file():
            routes[request_path(url)] = file


def add_har_files(routes, archive_path):
    har = read_har(archive_path)
    # A partial response is insufficient to serve the whole resource.
    har["log"]["entries"] = [
        entry for entry in har["log"]["entries"]
        if entry["response"]["status"] == 200 and request_path(entry["request"]["url"]) not in routes
    ]
    for url, (data, _) in captured_entries(har).items():
        if data is not None:
            routes.setdefault(request_path(url), data)


def load_routes(root):
    routes = {}
    for folder in ("vktt-offline", "vktt-web"):
        add_extracted_files(routes, root / folder)

    for folder in RESOURCE_DIRS:
        for file in (root / folder).rglob("*"):
            if file.is_file() and file.resolve().is_relative_to(root):
                routes["/" + file.relative_to(root).as_posix()] = file

    aliases = {"/" + name: root / name for name in ROOT_FILES}
    aliases.update({f"/data/{name}.json": root / f"{name}.json" for name in DATA_FILES})
    aliases["/map/tiles/meta.json"] = root / "meta.json"
    for file in root.glob("content-*.json"):
        aliases["/assets/" + file.name] = file
    for path, file in aliases.items():
        if file.is_file() and file.resolve().is_relative_to(root):
            routes.setdefault(path, file)
    routes["/index.html"] = root / "index.html"
    routes["/"] = routes["/index.html"]

    for har in sorted(root.glob("*.har"), reverse=True):
        add_har_files(routes, har)
    return routes


def handler_for(routes):
    class LocalHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_resource(include_body=True)

        def do_HEAD(self):
            self.send_resource(include_body=False)

        def send_resource(self, include_body):
            path = request_path(self.path)
            source = routes.get(path)
            if source is None:
                self.send_error(404, "Resource unavailable in VKTT_core")
                return
            try:
                data = source.read_bytes() if isinstance(source, Path) else source
            except FileNotFoundError:
                self.send_error(404, "File no longer available")
                return

            if path == "/":
                path = "/index.html"
            content_type = CONTENT_TYPES.get(Path(path).suffix) or guess_type(path)[0]
            self.send_response(200)
            self.send_header("Content-Type", content_type or "application/octet-stream")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            if include_body:
                try:
                    self.wfile.write(data)
                except (BrokenPipeError, ConnectionResetError):
                    pass

        def log_request(self, code="-", size="-"):
            if str(code).startswith(("4", "5")):
                self.log_message("%s %s", code, request_path(self.path))

    return LocalHandler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent,
                        help="Thư mục VKTT_core chứa index.html")
    parser.add_argument("--port", type=int, default=8765, help="Cổng HTTP cục bộ")
    args = parser.parse_args()
    root = args.root.resolve()
    if not (root / "index.html").is_file():
        parser.error(f"Thiếu index.html trong {root}")
    if not 0 <= args.port <= 65535:
        parser.error("Cổng HTTP phải nằm trong khoảng 0–65535")

    try:
        routes = load_routes(root)
        with ThreadingHTTPServer(("127.0.0.1", args.port), handler_for(routes)) as server:
            print(f"Mở http://127.0.0.1:{server.server_port}/index.html", flush=True)
            print(f"Đã lập chỉ mục {len(routes)} đường dẫn. Bấm Ctrl+C để dừng.", flush=True)
            server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng máy chủ cục bộ.")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Lỗi mở VKTT_core: {error}\n")


if __name__ == "__main__":
    main()

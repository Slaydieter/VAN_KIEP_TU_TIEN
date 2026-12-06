"""Mở index.html và các tài nguyên cùng đường dẫn trong thư mục core."""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from mimetypes import guess_type
from pathlib import Path
from urllib.parse import unquote, urlsplit

CONTENT_TYPES = {".js": "text/javascript", ".mjs": "text/javascript",
                 ".json": "application/json", ".webmanifest": "application/manifest+json"}


def request_path(url):
    return unquote(urlsplit(url).path) or "/"


def load_routes(root):
    root = root.resolve()
    routes = {
        "/" + file.relative_to(root).as_posix(): file
        for file in root.rglob("*")
        if file.is_file() and file.resolve().is_relative_to(root)
    }
    routes["/"] = routes["/index.html"]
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
                self.send_error(404, "Resource unavailable in core")
                return
            try:
                data = source.read_bytes()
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
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1] / "core",
                        help="Thư mục tài nguyên chứa index.html")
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
        parser.exit(1, f"Lỗi mở thư mục core. {error}\n")


if __name__ == "__main__":
    main()

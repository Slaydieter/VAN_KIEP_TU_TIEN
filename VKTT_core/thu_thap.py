"""Export captured web resources and optionally follow explicit public references."""
import argparse
import base64
from collections import deque
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import time
from urllib.error import URLError
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from zipfile import ZipFile

ORIGIN = "https://van-kiep-tu-tien.vuhaiquan2k1.workers.dev"
HOST = urlsplit(ORIGIN).netloc
MAX_BYTES = 32 * 1024 * 1024
SOURCE_MAP = re.compile(r"[#@]\s*sourceMappingURL\s*=\s*([^\s*]+)")
IMPORT = re.compile(r"""(?:\bimport\s*\(\s*|\bimport\s+|\bfrom\s*)["']((?:\.{1,2}/|/)[^"']+\.(?:m?js|css|json))["']""")


def public_url(value):
    parts = urlsplit(value)
    if parts.scheme == "https" and parts.netloc == HOST and not parts.query:
        return parts._replace(fragment="").geturl()
    return None


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class PageReferences(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
        self.inline = []
        self.in_script = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script":
            self.in_script = not attrs.get("src")
            if not self.in_script:
                self.paths.append(attrs["src"])
        elif tag == "link" and attrs.get("href"):
            if set((attrs.get("rel") or "").split()) & {"modulepreload", "stylesheet", "manifest"}:
                self.paths.append(attrs["href"])

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False

    def handle_data(self, data):
        if self.in_script:
            self.inline.append(data)


def read_har(path):
    if path.suffix.lower() != ".zip":
        return json.loads(path.read_bytes())
    with ZipFile(path) as archive:
        candidates = [info for info in archive.infolist() if info.filename.lower().endswith(".har")]
        if len(candidates) != 1:
            raise ValueError("ZIP phải chứa đúng một tệp HAR.")
        return json.loads(archive.read(candidates[0]))


def captured_entries(har):
    captured = {}
    for entry in har["log"]["entries"]:
        request, response = entry["request"], entry["response"]
        url = public_url(request["url"])
        private_headers = {"authorization", "cookie", "proxy-authorization", "x-api-key"}
        if (not url or request["method"] != "GET" or request.get("cookies")
                or request.get("postData") or any(
                    h["name"].lower() in private_headers for h in request.get("headers", []))):
            continue
        content = response.get("content", {})
        text = content.get("text")
        data = None
        if 200 <= response["status"] < 300 and isinstance(text, str):
            data = base64.b64decode(text, validate=True) if content.get("encoding") == "base64" else text.encode()
        if url not in captured or data is not None:
            captured[url] = (data, content.get("mimeType", ""))
    return captured


def filename(url):
    parts = [unquote(s) for s in urlsplit(url).path.split("/") if s]
    if not parts or url.endswith("/"):
        parts.append("index.html")
    safe = [re.sub(r"[^A-Za-z0-9_.-]", "_", part)[:120] for part in parts]
    safe = [part if part not in {"", ".", ".."} else "_" for part in safe]
    # Keep URL variants distinct even when their local path normalizes the same way.
    return Path(sha256(url.encode()).hexdigest()[:16], *safe)


def references(url, data, mime):
    extension = urlsplit(url).path.rsplit(".", 1)[-1]
    if "html" in mime:
        page = PageReferences()
        page.feed(data.decode("utf-8", "replace"))
        scripts = "\n".join(page.inline)
        paths = page.paths
    elif "javascript" in mime or extension in {"js", "mjs", "cjs", "css"}:
        scripts = data.decode("utf-8", "replace")
        paths = []
    else:
        return []
    return list(dict.fromkeys(
        target for path in paths + IMPORT.findall(scripts) + SOURCE_MAP.findall(scripts)
        if (target := public_url(urljoin(url, path)))
    ))


def collect(har, output, fetch, limit):
    captured = captured_entries(har)
    queue = deque(captured)
    if fetch and ORIGIN + "/" not in captured:
        queue.append(ORIGIN + "/")
    output.mkdir(parents=True)
    report = []
    seen = set()
    requests = 0
    opener = build_opener(NoRedirect())
    while queue:
        url = queue.popleft()
        if url in seen:
            continue
        seen.add(url)
        data, mime = captured.get(url, (None, ""))
        source = "har"
        if data is None:
            row = {"url": url, "status": "missing"}
            if fetch and requests < limit:
                requests += 1
                try:
                    with opener.open(Request(url), timeout=15) as response:
                        data = response.read(MAX_BYTES + 1)
                        mime = response.headers.get_content_type()
                    if len(data) > MAX_BYTES:
                        raise ValueError("vượt giới hạn phản hồi 32 MiB")
                    source = "web"
                except (OSError, URLError, ValueError) as error:
                    row["error"] = str(error)
                    data = None
                time.sleep(0.2)
            if data is None:
                report.append(row)
                continue
        relative = Path("files") / filename(url)
        target = output / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        report.append({"url": url, "status": source, "file": relative.as_posix(),
                       "bytes": len(data), "sha256": sha256(data).hexdigest()})
        queue.extend(references(url, data, mime))

    (output / "bao_cao.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Đã lưu {sum(row['status'] != 'missing' for row in report)} tệp, "
          f"còn thiếu {sum(row['status'] == 'missing' for row in report)} mục. Báo cáo: {output / 'bao_cao.json'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("har", type=Path, help="Tệp .har hoặc ZIP chứa một tệp HAR")
    parser.add_argument("--output", type=Path, required=True, help="Thư mục kết quả mới")
    parser.add_argument("--fetch", action="store_true", help="Tải tài nguyên công khai còn thiếu từ web")
    parser.add_argument("--max-requests", type=int, default=30)
    args = parser.parse_args()
    if args.output.exists() or not 1 <= args.max_requests <= 500:
        parser.error("Cần thư mục kết quả mới và giới hạn request từ 1 đến 500.")
    collect(read_har(args.har), args.output, args.fetch, args.max_requests)


if __name__ == "__main__":
    main()

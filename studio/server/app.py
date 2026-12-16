"""制作スタジオのローカルサーバー。

自分のPCの中だけで動く（127.0.0.1）。画面（web/）と作品フォルダ（works/）を配り、
台帳が変わったら画面に知らせる。いまは読むだけ（開発の段取り STEP 1）。
"""

import argparse
import json
import mimetypes
import os
import sys
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from server import ledger  # noqa: E402

APP = "anime-studio"
VERSION = "0.1.0"
STUDIO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(STUDIO, "web")
BOOT_ID = uuid.uuid4().hex[:12]

mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("image/svg+xml", ".svg")
mimetypes.add_type("image/webp", ".webp")


def safe_join(base, rel):
    """base の外に出るパスは None。"""
    rel = rel.replace("\\", "/").lstrip("/")
    path = os.path.realpath(os.path.join(base, rel))
    base = os.path.realpath(base)
    if path != base and not path.startswith(base + os.sep):
        return None
    return path


def signature(paths):
    sig = []
    for p in paths:
        try:
            st = os.stat(p)
            sig.append((p, st.st_mtime_ns, st.st_size))
        except OSError:
            sig.append((p, None, None))
    return tuple(sig)


def web_files():
    out = []
    for root, dirs, files in os.walk(WEB):
        out.extend(os.path.join(root, f) for f in files)
    return sorted(out)


class Handler(BaseHTTPRequestHandler):
    server_version = "AnimeStudio/" + VERSION
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):  # 1行ずつログへ
        sys.stderr.write("%s %s\n" % (time.strftime("%H:%M:%S"), fmt % args))

    # ---- 共通
    def _host_ok(self):
        # ほかのサイトから自分のPCのサーバーを操作されないよう、宛先は自分だけに限る
        host = (self.headers.get("Host") or "").split(":")[0]
        return host in ("127.0.0.1", "localhost")

    def _send(self, code, body, ctype="application/json; charset=utf-8", extra=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        elif isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _file(self, path):
        if not path or not os.path.isfile(path):
            return self._send(404, {"error": "見つかりません"})
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype in ("application/json",):
            ctype += "; charset=utf-8"
        with open(path, "rb") as f:
            data = f.read()
        self._send(200, data, ctype)

    # ---- GET
    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        if not self._host_ok():
            return self._send(403, {"error": "このPCの中からだけ使えます"})
        url = urlparse(self.path)
        path = unquote(url.path)
        q = parse_qs(url.query)
        works = self.server.works

        if path == "/api/ping":
            return self._send(200, {"app": APP, "version": VERSION, "boot": BOOT_ID, "pid": os.getpid()})
        if path == "/api/works":
            return self._send(200, {"works": ledger.list_works(works)})
        if path == "/api/project":
            name = (q.get("work") or [""])[0] or (ledger.list_works(works) or [""])[0]
            if not name:
                return self._send(200, {"ok": False, "error": {"text": "作品フォルダがまだありません", "file": "", "line": None, "message": ""}})
            try:
                data = ledger.load_work(works, name)
            except ledger.LedgerError as e:
                return self._send(200, {"ok": False, "work": name, "error": e.to_dict()})
            return self._send(200, {"ok": True, "work": name, "data": data, "loaded_at": time.strftime("%H:%M:%S")})
        if path == "/api/events":
            return self._events((q.get("work") or [""])[0])
        if path.startswith("/files/"):
            rest = path[len("/files/"):]
            name, _, rel = rest.partition("/")
            base = safe_join(works, name)
            return self._file(safe_join(base, rel) if base else None)
        if path in ("/", "/index.html"):
            return self._file(os.path.join(WEB, "index.html"))
        return self._file(safe_join(WEB, path))

    def _events(self, name):
        """台帳や画面のファイルが変わったら知らせる（Server-Sent Events）。"""
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "keep-alive")
        self.end_headers()
        works = self.server.works

        def send(event, data):
            self.wfile.write(("event: %s\ndata: %s\n\n" % (event, json.dumps(data, ensure_ascii=False))).encode("utf-8"))
            self.wfile.flush()

        try:
            send("hello", {"boot": BOOT_ID})
            web_sig = signature(web_files())
            led_sig = signature(ledger.ledger_files(works, name)) if name else None
            beat = 0
            while not self.server.stopping:
                time.sleep(0.4)
                w = signature(web_files())
                if w != web_sig:
                    web_sig = w
                    send("web", {})
                if name:
                    s = signature(ledger.ledger_files(works, name))
                    if s != led_sig:
                        led_sig = s
                        send("ledger", {"work": name})
                beat += 1
                if beat % 25 == 0:
                    self.wfile.write(b": keep-alive\n\n")
                    self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError):
            pass
        self.close_connection = True

    # ---- POST
    def do_POST(self):
        if not self._host_ok():
            return self._send(403, {"error": "このPCの中からだけ使えます"})
        path = urlparse(self.path).path
        if path == "/api/shutdown":
            self._send(200, {"ok": True})
            self.server.stopping = True
            threading.Thread(target=self.server.shutdown, daemon=True).start()
            return
        self._send(404, {"error": "見つかりません"})


class Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, addr, works):
        super().__init__(addr, Handler)
        self.works = works
        self.stopping = False


def main(argv=None):
    ap = argparse.ArgumentParser(description="制作スタジオのローカルサーバー")
    ap.add_argument("--port", type=int, default=8770)
    ap.add_argument("--works", default=os.path.join(STUDIO, "works"))
    args = ap.parse_args(argv)
    srv = Server(("127.0.0.1", args.port), os.path.abspath(args.works))
    sys.stderr.write("制作スタジオ http://127.0.0.1:%d  作品フォルダ: %s\n" % (args.port, srv.works))
    sys.stderr.flush()
    try:
        srv.serve_forever(poll_interval=0.3)
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()

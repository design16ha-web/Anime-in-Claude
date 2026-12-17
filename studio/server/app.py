"""制作スタジオのローカルサーバー。

自分のPCの中だけで動く（127.0.0.1）。画面（web/）と作品フォルダ（works/）を配り、
台帳が変わったら画面に知らせる。いまは読むだけ（開発の段取り STEP 1）。

アプリの管理（画面右上の ⚙ メニューが使う）：/__anime-studio/
  GET  ping          … 動いているか（pid と版）
  GET  info          … 版・コミット・日付・自動更新できるか・合言葉（token）
  GET  check-update  … 新しい版があるか（git fetch して比べる）
  GET  update-status … 更新のようす（running / done / failed といまの段階）
  POST update        … 更新を始める（別のプロセスで。終わると同じポートで新しい版に入れ替わる）
  POST stop          … サーバーを止める

安全のため：
  - 127.0.0.1 だけで待ち受ける
  - Host が localhost:ポート / 127.0.0.1:ポート 以外なら断る（DNS リバインディング対策）
  - POST は「自分の画面から（Origin）」かつ「起動ごとの合言葉（X-Anime-Studio-Token）」がそろったときだけ
  - 合言葉は info でだけ渡す。info には CORS の許可を付けないので、ほかのサイトからは読めない
"""

import argparse
import hmac
import json
import mimetypes
import os
import sys
import threading
import subprocess
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from server import ledger, manage  # noqa: E402

APP = "anime-studio"
VERSION = "0.2.0"
MANAGE = "/__anime-studio/"
TOKEN_HEADER = "X-Anime-Studio-Token"
TOKEN = uuid.uuid4().hex  # 起動ごとに変わる合言葉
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
        # ほかのサイトから自分のPCのサーバーを操作されないよう、宛先は自分だけに限る（ポート番号まで）
        port = self.server.server_address[1]
        return (self.headers.get("Host") or "") in ("127.0.0.1:%d" % port, "localhost:%d" % port)

    def _post_ok(self):
        # 操作は「この画面から」かつ「合言葉が合う」ときだけ
        port = self.server.server_address[1]
        origin = self.headers.get("Origin") or ""
        token = self.headers.get(TOKEN_HEADER) or ""
        return origin in ("http://127.0.0.1:%d" % port, "http://localhost:%d" % port) \
            and hmac.compare_digest(token.encode("utf-8"), TOKEN.encode("utf-8"))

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
        if path.startswith(MANAGE):
            return self._manage_get(path[len(MANAGE):])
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

    # ---- アプリの管理
    def _manage_get(self, name):
        if name == "ping":
            return self._send(200, {"app": APP, "version": VERSION, "boot": BOOT_ID, "pid": os.getpid()})
        if name == "info":  # CORS の許可は付けない（合言葉をほかのサイトに読ませない）
            info = manage.repo_info()
            return self._send(200, {"app": APP, "version": VERSION, "commit": info["commit"], "date": info["date"],
                                    "can_update": manage.can_update(), "token": TOKEN, "pid": os.getpid(), "boot": BOOT_ID})
        if name == "check-update":
            try:
                return self._send(200, dict(ok=True, **manage.check_update()))
            except manage.GitError as e:
                sys.stderr.write("check-update: %s\n" % (e.detail or e.message))
                return self._send(502, {"ok": False, "error": e.message})
        if name == "update-status":
            return self._send(200, manage.read_status())
        return self._send(404, {"error": "見つかりません"})

    def _manage_post(self, name):
        if not self._post_ok():
            return self._send(403, {"error": "この操作は、制作スタジオの画面からだけできます"})
        if name == "update":
            if not manage.can_update():
                return self._send(400, {"error": "Git で取ってきたフォルダではないので、自動では更新できません。"})
            st = manage.read_status()
            if st.get("state") == "running" and time.time() - (st.get("started_at") or 0) < 15 * 60:
                return self._send(409, {"error": "いま更新しています。終わるまでお待ちください。"})
            manage.write_status("running", "更新を始めています…", **{"from": manage.repo_info()["commit"]})
            try:
                spawn_updater(self.server.server_address[1], self.server.works)
            except OSError as e:
                manage.write_status("failed", "更新を始められませんでした", error=str(e))
                return self._send(500, {"error": "更新を始められませんでした：%s" % e})
            return self._send(202, {"ok": True})
        if name == "stop":
            self._send(200, {"ok": True})
            threading.Timer(0.2, stop_server, args=(self.server,)).start()
            return None
        return self._send(404, {"error": "見つかりません"})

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
        path = unquote(urlparse(self.path).path)
        length = int(self.headers.get("Content-Length") or 0)
        if length:
            self.rfile.read(min(length, 65536))
        if path.startswith(MANAGE):
            return self._manage_post(path[len(MANAGE):])
        self._send(404, {"error": "見つかりません"})


def stop_server(server):
    server.stopping = True
    server.shutdown()


def spawn_updater(port, works):
    """更新は別のプロセス（launcher.py update --from-app）で。サーバーが入れ替わっても動き続ける。"""
    os.makedirs(manage.RUN, exist_ok=True)
    py = sys.executable
    if manage.WIN and os.path.basename(py).lower() == "pythonw.exe":
        py = os.path.join(os.path.dirname(py), "python.exe")  # 窓は NO_WINDOW で隠す
    cmd = [py, os.path.join(STUDIO, "launcher.py"), "update", "--from-app", "--port", str(port)]
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1",
               ANIME_STUDIO_PORT=str(port), ANIME_STUDIO_WORKS=works)
    log = open(manage.LOG_FILE, "a", encoding="utf-8")
    log.write("\n==== %s 画面から更新 ====\n" % time.strftime("%Y-%m-%d %H:%M:%S"))
    log.flush()
    kw = {"cwd": STUDIO, "stdin": subprocess.DEVNULL, "stdout": log, "stderr": log, "env": env}
    if manage.WIN:
        kw["creationflags"] = 0x00000200 | manage.NO_WINDOW  # NEW_PROCESS_GROUP / NO_WINDOW
    else:
        kw["start_new_session"] = True
    subprocess.Popen(cmd, **kw)
    log.close()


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

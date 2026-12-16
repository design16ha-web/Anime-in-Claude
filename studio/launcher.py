"""ダッシュボードを開く・止める・更新する。

ダブルクリック用のファイル（Windows用/・Mac用/）から呼ばれる。Python の標準機能だけで動く。

  python studio/launcher.py start    サーバーを起動してブラウザで開く（起動済みなら開くだけ）
  python studio/launcher.py stop     サーバーを止める
  python studio/launcher.py update   止める → 最新版を取得 → 必要な部品を入れ直す → 開く
  python studio/launcher.py status   動いているかを表示
  python studio/launcher.py shortcuts  デスクトップにアイコンつきのショートカットを作る
"""

import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import urllib.request
import webbrowser

STUDIO = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(STUDIO)
VENV = os.path.join(STUDIO, ".venv")
RUN = os.path.join(STUDIO, ".run")
WORKS = os.path.join(STUDIO, "works")
SAMPLE = os.path.join(STUDIO, "sample")
REQ = os.path.join(STUDIO, "requirements.txt")
PORT = int(os.environ.get("ANIME_STUDIO_PORT", "8770"))
URL = "http://127.0.0.1:%d/" % PORT
WIN = os.name == "nt"


def say(msg):
    print(msg, flush=True)


def venv_python(windowless=False):
    if WIN:
        return os.path.join(VENV, "Scripts", "pythonw.exe" if windowless else "python.exe")
    return os.path.join(VENV, "bin", "python")


def ping(timeout=0.6):
    try:
        with urllib.request.urlopen(URL + "api/ping", timeout=timeout) as r:
            j = json.loads(r.read().decode("utf-8"))
            return j if j.get("app") == "anime-studio" else None
    except Exception:
        return None


def port_busy():
    import socket
    s = socket.socket()
    s.settimeout(0.5)
    try:
        return s.connect_ex(("127.0.0.1", PORT)) == 0
    finally:
        s.close()


def req_hash():
    with open(REQ, "rb") as f:
        return hashlib.sha256(f.read() + sys.version.encode()).hexdigest()


def ensure_env():
    """専用の Python 環境（.venv）を用意し、必要な部品を入れる。2回目からはすぐ終わる。"""
    stamp = os.path.join(VENV, ".requirements-hash")
    if not os.path.exists(venv_python()):
        say("はじめての準備をしています（1〜2分）…")
        import venv
        venv.create(VENV, with_pip=True)
    want = req_hash()
    have = open(stamp).read().strip() if os.path.exists(stamp) else ""
    if want != have:
        say("必要な部品を入れています…")
        r = subprocess.run([venv_python(), "-m", "pip", "install", "--disable-pip-version-check", "-q", "-r", REQ])
        if r.returncode != 0:
            raise SystemExit("部品を入れられませんでした。インターネットにつながっているか確かめて、もう一度押してください。")
        with open(stamp, "w") as f:
            f.write(want)


def ensure_works():
    """作品フォルダがなければ、サンプル作品を写して用意する。"""
    os.makedirs(WORKS, exist_ok=True)
    has = [d for d in os.listdir(WORKS) if os.path.isfile(os.path.join(WORKS, d, "project.yaml"))]
    if has:
        return
    for name in os.listdir(SAMPLE):
        src = os.path.join(SAMPLE, name)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(WORKS, name))
            say("サンプル作品を用意しました：works/%s" % name)


def start(open_browser=True):
    if ping():
        say("ダッシュボードはもう動いています。ブラウザで開きます。")
        if open_browser:
            webbrowser.open(URL)
        return
    if port_busy():
        raise SystemExit("ポート %d をほかのアプリが使っています。そのアプリを閉じるか、環境変数 ANIME_STUDIO_PORT で番号を変えてください。" % PORT)
    ensure_env()
    ensure_works()
    os.makedirs(RUN, exist_ok=True)
    log = open(os.path.join(RUN, "server.log"), "a", encoding="utf-8")
    cmd = [venv_python(windowless=True), os.path.join(STUDIO, "server", "app.py"), "--port", str(PORT), "--works", WORKS]
    kw = {"cwd": STUDIO, "stdin": subprocess.DEVNULL, "stdout": log, "stderr": log}
    if WIN:
        kw["creationflags"] = 0x00000008 | 0x00000200 | 0x08000000  # DETACHED / NEW_PROCESS_GROUP / NO_WINDOW
    else:
        kw["start_new_session"] = True
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")
    proc = subprocess.Popen(cmd, env=env, **kw)
    with open(os.path.join(RUN, "server.pid"), "w") as f:
        f.write(str(proc.pid))
    for _ in range(60):
        if ping():
            break
        if proc.poll() is not None:
            raise SystemExit("サーバーが起動できませんでした。くわしくは studio/.run/server.log を見てください。")
        time.sleep(0.25)
    else:
        raise SystemExit("サーバーの起動に時間がかかっています。少し待ってから、もう一度押してください。")
    say("ダッシュボードを開きました：%s" % URL)
    if open_browser:
        webbrowser.open(URL)


def stop():
    info = ping()
    if not info:
        say("ダッシュボードは動いていません。")
        return False
    try:
        req = urllib.request.Request(URL + "api/shutdown", data=b"", method="POST")
        urllib.request.urlopen(req, timeout=2).read()
    except Exception:
        pass
    for _ in range(40):
        if not ping(0.3):
            break
        time.sleep(0.25)
    else:  # 止まらないときは、プロセスを直接止める
        pid = info.get("pid")
        if pid:
            if WIN:
                subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True)
            else:
                try:
                    os.kill(pid, signal.SIGTERM)
                except OSError:
                    pass
            time.sleep(0.5)
    try:
        os.remove(os.path.join(RUN, "server.pid"))
    except OSError:
        pass
    say("ダッシュボードを止めました。")
    return True


def update():
    stop()
    if os.path.isdir(os.path.join(REPO, ".git")):
        if shutil.which("git") is None:
            say("Git が見つからないので、最新版の取得はとばします（Git を入れると取得できます）。")
        else:
            say("最新版を取得しています…")
            r = subprocess.run(["git", "-C", REPO, "pull", "--ff-only"], capture_output=True, text=True)
            out = (r.stdout + r.stderr).strip()
            if r.returncode == 0:
                say("すでに最新です。" if "Already up to date" in out or "すでに最新" in out else "最新版にしました。")
            else:
                say("最新版を取得できませんでした。いまの版のまま開きます。\n" + out[-800:])
    else:
        say("Git で取得したフォルダではないので、最新版の取得はとばします。")
    ensure_env()
    start()


def status():
    info = ping()
    say("動いています：%s（pid %s）" % (URL, info.get("pid")) if info else "止まっています。")


def shortcuts():
    sys.path.insert(0, STUDIO)
    import shortcuts as sc
    sc.main()


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "start"
    actions = {"start": start, "stop": stop, "update": update, "status": status, "shortcuts": shortcuts}
    if cmd not in actions:
        raise SystemExit("使い方：launcher.py start | stop | update | status | shortcuts")
    if sys.version_info < (3, 9):
        raise SystemExit("Python 3.9 以上が必要です（いま %d.%d）。" % sys.version_info[:2])
    actions[cmd]()


if __name__ == "__main__":
    main()

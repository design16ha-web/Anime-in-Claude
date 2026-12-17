"""ダッシュボードを開く・止める・更新する。

ダブルクリック用のファイル（Windows用/・Mac用/）とデスクトップのアイコンから呼ばれる。Python の標準機能だけで動く。
ふだんの更新・停止は、アプリ画面の右上（⚙）からできる。ここの update / stop は、画面が開けないときの予備。

  python studio/launcher.py start      サーバーを起動してブラウザで開く（起動済みなら開くだけ）
  python studio/launcher.py stop       サーバーを止める
  python studio/launcher.py update     最新版にする（新しい版が動くと確かめてから入れ替える。失敗したら今の版のまま）
  python studio/launcher.py status     動いているかを表示
  python studio/launcher.py shortcuts  デスクトップに「開く」アイコンを作る
"""

import hashlib
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import time
import urllib.request
import webbrowser

STUDIO = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, STUDIO)
from server import manage  # noqa: E402  （標準機能だけ。PyYAML は使わない）

REPO = os.path.dirname(STUDIO)
VENV = os.path.join(STUDIO, ".venv")
RUN = os.path.join(STUDIO, ".run")
WORKS = os.environ.get("ANIME_STUDIO_WORKS") or os.path.join(STUDIO, "works")
SAMPLE = os.path.join(STUDIO, "sample")
REQ = os.path.join(STUDIO, "requirements.txt")
PORT = int(os.environ.get("ANIME_STUDIO_PORT", "8770"))
URL = "http://127.0.0.1:%d/" % PORT
WIN = os.name == "nt"
HINT = "更新・停止は、アプリ画面の右上（⚙）からできます。"


def set_port(port):
    global PORT, URL
    PORT = int(port)
    URL = "http://127.0.0.1:%d/" % PORT


def say(msg):
    try:
        print(msg, flush=True)
    except (AttributeError, OSError, ValueError):  # 窓のない起動では表示先がないことがある
        pass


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


def manage_info(timeout=2):
    """管理用の情報（合言葉つき）。古い版のサーバーなら None。"""
    try:
        with urllib.request.urlopen(URL + "__anime-studio/info", timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception:
        return None


def manage_post(name, token, timeout=3):
    req = urllib.request.Request(URL + "__anime-studio/" + name, data=b"", method="POST",
                                 headers={"Origin": URL.rstrip("/"), "X-Anime-Studio-Token": token})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def port_busy():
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
        say(HINT)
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
    say(HINT)
    if open_browser:
        webbrowser.open(URL)


def stop():
    info = ping()
    if not info:
        say("ダッシュボードは動いていません。")
        return False
    try:
        m = manage_info()
        if m:
            manage_post("stop", m["token"])
        else:  # 0.1.0 までの版
            urllib.request.urlopen(urllib.request.Request(URL + "api/shutdown", data=b"", method="POST"), timeout=2).read()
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


# ---- 更新：新しい版が動くと確かめてから、同じポートで入れ替える。失敗したら今の版のまま。

def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def trial_start():
    """新しい版を、空いている別のポートで試しに起動してみる（いま動いている版はそのまま）。"""
    port = free_port()
    log = open(manage.LOG_FILE, "a", encoding="utf-8")
    cmd = [venv_python(), os.path.join(STUDIO, "server", "app.py"), "--port", str(port), "--works", WORKS]
    kw = {"creationflags": manage.NO_WINDOW} if WIN else {}
    proc = subprocess.Popen(cmd, cwd=STUDIO, stdin=subprocess.DEVNULL, stdout=log, stderr=log,
                            env=dict(os.environ, PYTHONIOENCODING="utf-8"), **kw)
    ok = False
    try:
        for _ in range(80):
            if proc.poll() is not None:
                break
            try:
                with urllib.request.urlopen("http://127.0.0.1:%d/__anime-studio/ping" % port, timeout=0.5) as r:
                    ok = json.loads(r.read().decode("utf-8")).get("app") == "anime-studio"
                    break
            except Exception:
                time.sleep(0.25)
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(5)
            except subprocess.TimeoutExpired:
                proc.kill()
        log.close()
    return ok


def code_version():
    """ファイルに書かれている版（app.py の VERSION）。"""
    try:
        with open(os.path.join(STUDIO, "server", "app.py"), encoding="utf-8") as f:
            m = re.search(r'^VERSION = "([^"]+)"', f.read(), re.M)
        return m.group(1) if m else ""
    except OSError:
        return ""


def update(from_app=False):
    def step(text):
        say(text)
        manage.write_status("running", text)

    was_running = bool(ping())
    if not from_app:
        manage.write_status("running", "更新を始めています…", **{"from": manage.repo_info()["commit"]})
    before = None
    swapped = False
    try:
        if not manage.can_update():
            raise manage.GitError("Git で取ってきたフォルダではないので、自動では更新できません。")
        before = manage.head()
        step("最新版を取得しています…")
        manage.git("pull", "--ff-only", timeout=180)
        after = manage.head()
        if after == before:
            manage.write_status("done", "すでに最新です", changed=False, to=after[:7], version=code_version())
            say("すでに最新です。")
            if not from_app:
                start()
            return
        changed = manage.git("diff", "--name-only", before, after, timeout=20).splitlines()
        if "studio/requirements.txt" in changed:
            step("必要な部品を入れ直しています…")
        else:
            step("必要な部品を確かめています…")
        try:
            ensure_env()  # requirements.txt が変わったときだけ入れ直す（ビルドはなし）
        except SystemExit:
            if not (WIN and ping()):
                raise
            # Windows では、動いているサーバーが使っている部品は上書きできない。いったん止めて入れ直す
            say("部品を入れ直すため、いったん止めます…")
            stop()
            ensure_env()
        step("新しい版を試しに起動しています…")
        if not trial_start():
            raise RuntimeError("新しい版がうまく起動できませんでした。くわしくは studio/.run/update.log を見てください。")
        step("新しい版に入れ替えています…")
        if ping():
            stop()
        swapped = True
        start(open_browser=not from_app and not was_running)
        manage.write_status("done", "最新版に更新しました", changed=True, to=after[:7], version=code_version())
        say("最新版に更新しました（v%s）。" % code_version())
    except (SystemExit, Exception) as e:  # どこで失敗しても、今までの版で動き続けるように
        msg = e.message if isinstance(e, manage.GitError) else str(e)
        if isinstance(e, manage.GitError) and e.detail:
            say(e.detail)
        if before:  # 取ってきた版を戻して、今までの版に
            try:
                if manage.head() != before:
                    manage.git("reset", "--keep", before, timeout=30)
                    say("今までの版に戻しました。")
            except manage.GitError as e2:
                say("今までの版に戻せませんでした：" + (e2.detail or e2.message))
        manage.write_status("failed", "更新できませんでした", error=msg)
        if (was_running or swapped or from_app) and not ping():
            try:
                start(open_browser=False)
            except SystemExit as e3:
                say(str(e3))
        raise SystemExit(msg + "\n今までの版はそのまま使えます。")


def status():
    info = ping()
    say("動いています：%s（pid %s）" % (URL, info.get("pid")) if info else "止まっています。")


def shortcuts():
    sys.path.insert(0, STUDIO)
    import shortcuts as sc
    sc.main()


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else "start"
    from_app = "--from-app" in argv
    if "--port" in argv:
        set_port(argv[argv.index("--port") + 1])
    actions = {"start": start, "stop": stop, "update": lambda: update(from_app), "status": status, "shortcuts": shortcuts}
    if cmd not in actions:
        raise SystemExit("使い方：launcher.py start | stop | update | status | shortcuts")
    if sys.version_info < (3, 9):
        raise SystemExit("Python 3.9 以上が必要です（いま %d.%d）。" % sys.version_info[:2])
    actions[cmd]()


if __name__ == "__main__":
    main()

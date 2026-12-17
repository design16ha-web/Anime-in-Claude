"""アプリの管理（版の情報・更新の確認・更新の状態）。

サーバー（app.py）と launcher.py の両方から使う。Python の標準機能だけで動く（PyYAML なし）。
git はパスワードなどを聞いてこないようにし（GIT_TERMINAL_PROMPT=0）、時間を区切って動かす。
"""

import json
import os
import shutil
import subprocess
import time

STUDIO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(STUDIO)
RUN = os.path.join(STUDIO, ".run")
STATUS_FILE = os.path.join(RUN, "update.json")
LOG_FILE = os.path.join(RUN, "update.log")
WIN = os.name == "nt"
NO_WINDOW = 0x08000000  # Windows：git の黒い窓を出さない


class GitError(Exception):
    """git がうまくいかなかった。message はやさしい日本語。detail は git の出力。"""

    def __init__(self, message, detail=""):
        super().__init__(message)
        self.message = message
        self.detail = detail


def can_update():
    """Git で取ってきたフォルダで、Git が入っていれば自動更新できる。"""
    return os.path.isdir(os.path.join(REPO, ".git")) and shutil.which("git") is not None


def git(*args, timeout=30):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="", SSH_ASKPASS="", LC_ALL="C", LANG="C",
               GIT_SSH_COMMAND=os.environ.get("GIT_SSH_COMMAND", "ssh -o BatchMode=yes"))
    kw = {"creationflags": NO_WINDOW} if WIN else {}
    try:
        r = subprocess.run(["git", "-C", REPO] + list(args), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout, env=env,
                           stdin=subprocess.DEVNULL, **kw)
    except FileNotFoundError:
        raise GitError("Git が見つかりません。Git を入れると自動で更新できます。")
    except subprocess.TimeoutExpired:
        raise GitError("時間がかかりすぎたので止めました。インターネットにつながっているか確かめてください。")
    if r.returncode != 0:
        out = (r.stderr or "") + (r.stdout or "")
        raise GitError(explain(out), out.strip()[-1500:])
    return r.stdout.strip()


def explain(out):
    """git のエラーを、やさしい日本語に言いかえる。"""
    o = out.lower()
    if "could not resolve host" in o or "unable to access" in o or "could not read from remote" in o \
            or "does not appear to be a git repository" in o or "connection" in o or "timed out" in o:
        return "更新元につながりませんでした。インターネットにつながっているか確かめてください。"
    if "authentication" in o or "terminal prompts disabled" in o or "permission denied" in o:
        return "更新元にログインが必要と言われました。GitHub Desktop で一度「Fetch origin」をしてから、もう一度試してください。"
    if "would be overwritten" in o or "uncommitted" in o or "unmerged" in o:
        return "このPCで書き換えたファイルがあるので、自動では更新できません。GitHub Desktop で変更を確かめてください。"
    if "not possible to fast-forward" in o or "diverg" in o:
        return "このPCの版と更新元の版が枝分かれしているので、自動では更新できません。GitHub Desktop で確かめてください。"
    if "no upstream" in o or "no tracking" in o or "@{u}" in o:
        return "更新元のブランチが決まっていません。GitHub Desktop でブランチを選び直してください。"
    return "Git がうまく動きませんでした。くわしくは studio/.run/update.log を見てください。"


def head():
    return git("rev-parse", "HEAD")


def repo_info():
    """いまの版：コミットと日付。Git がなければ空。"""
    if not can_update():
        return {"commit": "", "date": ""}
    try:
        out = git("log", "-1", "--format=%h%x09%cI", timeout=10)
        commit, _, date = out.partition("\t")
        return {"commit": commit, "date": date}
    except GitError:
        return {"commit": "", "date": ""}


def check_update():
    """更新元から最新を取ってきて比べる。behind：まだ入っていない変更の数。"""
    if not can_update():
        raise GitError("Git で取ってきたフォルダではないので、自動では更新できません。")
    git("fetch", "--quiet", timeout=60)
    behind = int(git("rev-list", "--count", "HEAD..@{u}", timeout=10) or 0)
    changes = git("log", "--format=%s", "-n", "8", "HEAD..@{u}", timeout=10).splitlines() if behind else []
    return {"behind": behind, "changes": changes}


# ---- 更新の状態（.run/update.json）

def read_status():
    try:
        with open(STATUS_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"state": "idle", "step": ""}


def write_status(state, step, **extra):
    """state：running（更新中）/ done（終わった）/ failed（失敗。今までの版のまま）"""
    os.makedirs(RUN, exist_ok=True)
    old = read_status()
    fresh = state == "running" and old.get("state") != "running"  # 新しい更新の始まり
    data = {"state": state, "step": step, "updated_at": time.time(),
            "started_at": time.time() if fresh else old.get("started_at", time.time())}
    if not fresh and "from" in old:  # 同じ更新の続き：更新前の版を引き継ぐ
        data["from"] = old["from"]
    data.update(extra)
    tmp = STATUS_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    os.replace(tmp, STATUS_FILE)
    return data

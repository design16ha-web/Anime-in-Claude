"""デスクトップに、アイコンつきのショートカット（開く・更新・止める）を作る。

  Windows：デスクトップに .lnk を作る（中身は Windows用/ の .bat を呼ぶだけ）
  Mac    ：デスクトップに小さなアプリ（.app）を作る（ターミナルの窓は出ない）

  python studio/launcher.py shortcuts
"""

import os
import plistlib
import shutil
import subprocess
import sys

STUDIO = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(STUDIO)
ICONS = os.path.join(STUDIO, "icons")

# (表示名, launcher.py の動作, アイコン（3つとも同じ絵）, Windows用の .bat, 説明)
ITEMS = [
    ("制作スタジオを開く", "start", "studio", "ダッシュボードを開く.bat", "ダッシュボードを開きます"),
    ("制作スタジオを更新", "update", "studio", "アプリを更新.bat", "最新版にして開き直します"),
    ("制作スタジオを止める", "stop", "studio", "ダッシュボードを止める.bat", "ダッシュボードを止めます"),
]


def _ps_quote(s):
    return "'" + s.replace("'", "''") + "'"


def windows_script():
    """ショートカットを作る PowerShell の中身。"""
    lines = [
        "$ErrorActionPreference = 'Stop'",
        "$ws = New-Object -ComObject WScript.Shell",
        "$desk = [Environment]::GetFolderPath('Desktop')",
    ]
    for name, _, icon, bat, desc in ITEMS:
        lines += [
            "$l = $ws.CreateShortcut((Join-Path $desk %s))" % _ps_quote(name + ".lnk"),
            "$l.TargetPath = %s" % _ps_quote(os.path.join(REPO, "Windows用", bat)),
            "$l.WorkingDirectory = %s" % _ps_quote(REPO),
            "$l.IconLocation = %s" % _ps_quote(os.path.join(ICONS, icon + ".ico") + ",0"),
            "$l.Description = %s" % _ps_quote(desc),
            "$l.Save()",
        ]
    lines.append("Write-Output $desk")
    return "\r\n".join(lines) + "\r\n"


def make_windows(run_dir):
    os.makedirs(run_dir, exist_ok=True)
    ps1 = os.path.join(run_dir, "make_shortcuts.ps1")
    with open(ps1, "w", encoding="utf-8-sig") as f:  # 日本語を正しく読ませるため BOM つき
        f.write(windows_script())
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1],
                       capture_output=True, text=True, errors="replace")
    if r.returncode != 0:
        raise SystemExit("ショートカットを作れませんでした。\n" + (r.stderr or r.stdout)[-800:])
    return r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "デスクトップ"


def _sh_quote(s):
    return "'" + s.replace("'", "'\\''") + "'"


def mac_run_script(action, name):
    """.app の中で動くスクリプト。結果は通知やダイアログで知らせる。"""
    note = {"start": "起動しています…（はじめては1〜2分）", "update": "最新版にしています…", "stop": "止めています…"}[action]
    return """#!/bin/bash
# %(name)s（制作スタジオ）。studio/shortcuts.py が作りました。
export PATH="/opt/homebrew/bin:/usr/local/bin:/Library/Frameworks/Python.framework/Versions/Current/bin:/usr/bin:/bin:/usr/sbin:/sbin"
REPO=%(repo)s
notify() { osascript - "$1" "$2" >/dev/null 2>&1 <<'OSA'
on run argv
  if item 2 of argv is "dialog" then
    display dialog (item 1 of argv) with title "制作スタジオ" buttons {"OK"} default button 1 with icon caution
  else
    display notification (item 1 of argv) with title "制作スタジオ"
  end if
end run
OSA
}
if [ ! -d "$REPO/studio" ]; then
  notify "制作スタジオのフォルダが見つかりません。フォルダを動かしたときは、もう一度「デスクトップにアイコンを作る」を押してください。" dialog
  exit 1
fi
if ! command -v python3 >/dev/null 2>&1; then
  notify "Python 3 が必要です。https://www.python.org/downloads/ から入れてください。" dialog
  exit 1
fi
notify %(note)s note
cd "$REPO" || exit 1
out=$(python3 studio/launcher.py %(action)s 2>&1)
code=$?
if [ $code -ne 0 ]; then
  notify "$out" dialog
  exit $code
fi
notify "$(printf '%%s' "$out" | tail -n 1)" note
""" % {"name": name, "repo": _sh_quote(REPO), "action": action, "note": _sh_quote(note)}


def make_mac(dest):
    os.makedirs(dest, exist_ok=True)
    made = []
    for name, action, icon, _, desc in ITEMS:
        app = os.path.join(dest, name + ".app")
        if os.path.isdir(app):
            shutil.rmtree(app)
        macos = os.path.join(app, "Contents", "MacOS")
        res = os.path.join(app, "Contents", "Resources")
        os.makedirs(macos)
        os.makedirs(res)
        shutil.copyfile(os.path.join(ICONS, icon + ".icns"), os.path.join(res, "icon.icns"))
        run = os.path.join(macos, "run")
        with open(run, "w", encoding="utf-8", newline="\n") as f:
            f.write(mac_run_script(action, name))
        os.chmod(run, 0o755)
        with open(os.path.join(app, "Contents", "Info.plist"), "wb") as f:
            plistlib.dump({
                "CFBundleName": name, "CFBundleDisplayName": name, "CFBundleExecutable": "run",
                "CFBundleIdentifier": "local.anime-studio." + action, "CFBundleIconFile": "icon",
                "CFBundlePackageType": "APPL", "CFBundleShortVersionString": "1.0", "CFBundleVersion": "1",
                "CFBundleGetInfoString": desc, "LSMinimumSystemVersion": "10.13", "LSUIElement": True,
                "NSHighResolutionCapable": True,
            }, f)
        os.utime(app, None)  # Finder にアイコンを読み直させる
        made.append(app)
    return made


def desktop_dir():
    return os.path.join(os.path.expanduser("~"), "Desktop")


def main(target=None, dest=None):
    target = target or ("windows" if os.name == "nt" else "mac" if sys.platform == "darwin" else "")
    if target == "windows":
        where = make_windows(os.path.join(STUDIO, ".run"))
        print("デスクトップにアイコンを3つ作りました：%s" % where)
    elif target == "mac":
        made = make_mac(dest or desktop_dir())
        print("デスクトップにアイコンを3つ作りました：%s" % os.path.dirname(made[0]))
        print("Dock に入れたいときは、アイコンを Dock へドラッグしてください。")
    else:
        raise SystemExit("ショートカット作りは Windows と Mac だけです。")
    print("フォルダを動かしたときは、もう一度これを押すと作り直します。")

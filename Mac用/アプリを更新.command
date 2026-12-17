#!/bin/bash
# 予備：ふだんの更新は、アプリ画面の右上（⚙）からできます。画面が開けないときにダブルクリックしてください。
# 更新の途中でこのファイル自体が書き換わっても大丈夫なように、全体を { } で囲んで先に読み込ませています。
{
cd "$(dirname "$0")/.." || exit 1
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 が必要です。https://www.python.org/downloads/ から入れてください。"
  read -r -p "Enter で閉じます" _
  exit 1
fi
python3 studio/launcher.py update
code=$?
if [ $code -ne 0 ]; then read -r -p "Enter で閉じます" _; fi
echo "このウィンドウは閉じてかまいません。"
exit $code
}

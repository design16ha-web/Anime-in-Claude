#!/bin/bash
# 予備：ふだんの停止は、アプリ画面の右上（⚙）からできます。
# ダブルクリックで動きます。初回は右クリック →「開く」が必要なことがあります。
cd "$(dirname "$0")/.." || exit 1
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 が必要です。https://www.python.org/downloads/ から入れてください。"
  read -r -p "Enter で閉じます" _
  exit 1
fi
python3 studio/launcher.py stop
code=$?
if [ $code -ne 0 ]; then read -r -p "Enter で閉じます" _; fi
echo "このウィンドウは閉じてかまいません。"
exit $code

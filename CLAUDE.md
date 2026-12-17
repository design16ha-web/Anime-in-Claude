# Anime-in-Claude

Claude と無料・手持ちのツールでアニメ・ゲーム・Webサイトを作るための、制作スタジオ（ローカルのWebアプリ）と調査資料。

- `studio/`：制作スタジオ本体。使い方は `studio/README.md`
- `docs/開発の段取り.md`：開発の順番。1つのステップで足すのは1つだけ。「確かめ方」で動いたことを見てから次へ
- `reports/`・`research_notes/`：調査レポート

## 台帳のルール

- 作品は `studio/works/<作品名>/`。`shots.yaml`（台本・カット・素材）と `project.yaml`（設定・工程）が唯一の元。画面もAIもここだけを見る
- 台帳を直すよう頼まれたら、**頼まれた箇所だけ**を書き換える。ほかの行・コメント・並び順・書式は変えない
- `duration` は秒の数字（例：`3.0`）。カットの `id` は `C01` の形
- `studio/works/` は Git に入れない（ユーザーの作品なので）

## 開発

- サーバーは Python（標準ライブラリ＋PyYAML）。画面は `studio/web/`（Preact＋htm、ビルドなし）
- 確かめ：`python -m unittest discover -s studio/tests`
- 版は `studio/server/app.py` の `VERSION`。更新・停止は画面右上の「⚙」メニュー（`studio/web/appmenu.js` と `/__anime-studio/`）。デスクトップのアイコンは「開く」1つだけ
- 画面の文言は日本語。ユーザー向けの説明はやさしい言葉で

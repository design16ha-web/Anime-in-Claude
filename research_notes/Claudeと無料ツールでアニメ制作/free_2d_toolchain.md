# 個人で2Dアニメ（アニメ調）を作るための「無料ツールチェーン」調査ノート（2026年12月時点）

> 調査日: 2026-12-15。調査環境の制約: krita.org と live2d.com はこのセッションから直接取得できず（ネットワーク許可外）、GitHub API も利用不可。Krita / Live2D は検索結果スニペット経由の情報で、一次ページ本文は未確認。GitHubのリリースページ（Web）は取得できた。

## Q1. 作画系（フレーム・バイ・フレーム／伝統的手描き）ツールの現状

### Takeaway
2026年は主要OSS作画ツールがそろって更新された「当たり年」。OpenToonz 1.8（2026年6月、約3年ぶりの正式版）、Tahoma2D 1.6系（2026年3月〜9月）、Krita 5.3/6.0（2026年3月）、Pencil2D 0.7.2（2026年3月）、Blender 5.0 Grease Pencil（2025年11月）。いずれも無料・商用利用可で、個人の手描きアニメの定番は今も「Krita（作画）＋ OpenToonz/Tahoma2D（タイムシート・仕上げ・撮影）＋ DaVinci Resolve（編集）」。

### Cited Findings
**OpenToonz**
- OpenToonz 1.8.0は2026年6月19日リリースで、正式版としては約3年ぶりのアップデート。スクリーントーン機能、ストローク複製、ブラシ/塗りつぶし/指先/図形ツールの改良、パース定規などの作画補助、新エフェクト「Smoother Fx Iwa」「naru lazy brush fx」、コーナーピンのケージ操作、OCA入出力などが追加 — [窓の杜（Impress Watch）](https://forest.watch.impress.co.jp/docs/news/2118799.html)
- GitHubリリース一覧: V1.8（Latest, 6/19）、V1.8 RC（5/29）。V1.8ノートには「Assistant tool」「Screentones」「sub-Xsheet navigation bar」「custom panel editor」「OCA import」「日本語・スペイン語・中国語翻訳」など。直前は V1.7.1（2023年5月）。2026年11月にもnightlyビルドが出ており、オープンIssue 189件・オープンPR 50件、V1.8ノートには約20数名のコントリビューターがクレジット — [GitHub opentoonz/opentoonz releases](https://github.com/opentoonz/opentoonz/releases)
- Wikipediaは依然 1.7.1（2023年5月）を最新安定版として記載しており古い（情報が古いソースに注意） — [Wikipedia: Toonz](https://en.wikipedia.org/wiki/Toonz)
- 公式サイト: 前身「Toonz」はスタジオジブリ作品の仕上げ・撮影工程で長年使われてきた。商用・非商用問わず誰でも無料で使用可。Kritaで描いた作画をOpenToonzに読み込める — [OpenToonz公式](https://opentoonz.github.io/)（検索結果経由）
- 機能更新の系譜: V1.7（2023）でPreproduction Board、OCA export、リニアカラー合成、MOV/APNG対応。V1.6でXsheet PDF出力、セルマーク。V1.5でAotz MyPaintブラシ、Bloom/Glare/Fractal Noise Fx — [GitHub releases](https://github.com/opentoonz/opentoonz/releases)

**Tahoma2D（OpenToonzのフォーク、より初心者向けUI）**
- 1.6（2026-03-01）: Raster/Smart Raster用の新ブラシ先端、スタイラス設定ポップアップ、Column Alpha Lock、Loop Frames、Paint Behindなど。その後 1.6.1（5/1）、1.6.2（7/1, Wayland対応・macOS 15のApple Silicon/Intelビルド）、1.6.3（9/1, 最新修正版）。12月にもnightly（Windows ARM64ビルド修正）あり — [GitHub tahoma2d/tahoma2d releases](https://github.com/tahoma2d/tahoma2d/releases)
- 2か月ごとに修正版を出すペースが2025〜2026年を通じて継続（1.5.1: 2025/2, 1.5.2: 3月, 1.5.3: 6月, 1.5.4: 8月） — [GitHub tahoma2d releases](https://github.com/tahoma2d/tahoma2d/releases)

**Krita**
- Krita 6.0は2026年3月24日リリース（Qt6移植、Wayland/HDR対応、新テキストツール、コマ割りエディタ）。Krita 6と5.3は機能が共通 — [AlternativeTo](https://alternativeto.net/news/2026/3/krita-6-0-debuts-with-linux-wayland-and-hdr-support-new-text-tools-and-comic-panel-editor); [Phoronix](https://www.phoronix.com/news/Krita-6.0-Released?=0)
- 5.3/6.0サイクルでは「新しいアニメーションシステム」が導入されたとされるが、詳細は一次ノート未取得。Krita 6でキーフレームのコピペが動作するよう修正。5.3.4/6.0.4でモバイル版にもアニメのレンダリング（動画書き出し）が来た。開発者は実作業には5.3（Qt5版）を推奨し、6.0系は「より実験的」扱い — [Krita 5.3/6.0 Release Notes](https://krita.org/cs/release-notes/krita-5-3-release-notes); [Linuxiac](https://linuxiac.com/krita-5-3-4-and-6-0-4-are-out-with-android-and-qt-6-updates/)（検索結果スニペット経由）
- 日本語紹介記事: Krita/OpenToonz/Pencil2Dは「機能を解放する有料版がない」完全無料ソフト — [kawari-soft.com](https://kawari-soft.com/animation-software-free/)（検索結果スニペット経由）

**Pencil2D**
- 最新安定版 0.7.2（2026年3月13日、バグ修正リリース）。0.7系は2024年10月の0.7.0から — [Pencil2D公式ブログ](https://www.pencil2d.org/2026/03/pencil2d-0.7.2-release.html); [Wikipedia](https://en.wikipedia.org/wiki/Pencil2D)
- 一般紹介記事では「まず気軽に短い手描きアニメを作るならPencil2D」が定番の位置づけ — [PremiumBeat](https://www.premiumbeat.com/blog/best-free-animation-software-ready-to-download-right-now)（検索まとめ経由）

**Blender Grease Pencil（v3, Blender 4.3以降）**
- Blender 5.0（2025年11月）: Grease Pencilにモーションブラー、Edit Modeでのペンツール、Round/Sharp/Flatのポイント別コーナー、新ノード（Set Grease Pencil Color/Softness/Depth）、レイヤー単位合成用のGrease Pencil Render Pass — [Blender 5.0 Release Notes: Grease Pencil](https://developer.blender.org/docs/release_notes/5.0/grease_pencil/); [CG Channel](https://www.cgchannel.com/?p=171940)
- ただし「Animation 2025」プロジェクトで予定されていた2D向け機能の大半は5.0に入らなかった — [CG Channel](https://www.cgchannel.com/?p=171940)（検索まとめ経由）
- 日本語ニュース: [CGWORLD Blender 5.0](https://cgworld.jp/flashnews/01-202511-Blender50.html)

**FireAlpaca / MediBang / ibisPaint / CLIP STUDIO**
- FireAlpacaは「アニメーション」モード（旧オニオンスキンモード）を持ち、レイヤーを連番PNGで出力可能。後にAPNGの読み書き（v2.3.13）、アニメーションGIF書き出し（v2.3.17）に対応。本格的な動画書き出しは別ソフトが必要という位置づけ。広告収入で運営、有料化の予定なしと表明 — [pixiv百科事典 FireAlpaca](https://dic.pixiv.net/a/FireAlpaca); [窓の杜 2015](https://forest.watch.impress.co.jp/docs/news/727005.html)

### Inferences
- 「OpenToonzは開発停滞」という2023〜2025年頃の評価は、2026年6月の1.8リリースで覆った。ただしIssue/PR数から見てメンテナ負荷は依然高く、Tahoma2Dの方がリリース頻度は安定している。
- Krita 6.0系はQt6移行直後で開発者自身が5.3を推奨しているため、アニメ用途ではKrita 5.3.x を推奨するのが安全。
- FireAlpaca/MediBang/ibisPaintは「GIF・短いループ」程度向けで、数十秒以上の作品の主力にはならない。
- Grease Pencilは3Dカメラ・ライティングと2D作画を融合できる点が強み（2.5D演出）だが、純粋な手描き作画の快適さではKrita/OpenToonz系が勝るという一般的評価と整合（要裏付け）。

### Gaps
- Krita 5.3の「新アニメーションシステム」の具体内容（krita.org本文が取得不可）。
- MediBang Paint・ibisPaintのアニメ機能の現状（検索で一次情報が出ず）。ibisPaintにはアニメーション機能があるという認識だが未検証。
- CLIP STUDIO PAINTの無料枠（PRO/EXの無料体験、DEBUT版、スマホ版の毎日1時間無料など）とアニメ機能の枚数制限（PROは24フレームまで、EXは無制限という記憶）は今回のソースで未確認。購入前提の有料ソフトであり「無料ツールチェーン」の外と扱うべき。
- OpenToonz 1.8で「保存先・UIの難しさ」がどこまで改善されたかの実ユーザー評価（2026年後半の日本語記事）が見つからず。

## Q2. カットアウト／リグ（ボーン・メッシュ変形）系ツール

### Takeaway
無料で実用的なのは Synfig Studio（1.5系が新安定版、2026年）、Live2D Cubism FREE（年商1,000万円未満なら商用可、ただし機能制限あり）、Blender Grease Pencil のアーマチュア、OpenToonz/Tahoma2D のPlastic Tool。Spine・Moho は有料（参考扱い）、DragonBonesは事実上停滞（未検証）。

### Cited Findings
- Synfig: 1.5系が新安定版に。1.5.4（2026-01-18）が新安定版として告知、1.5.5（2026-03-22）リリース。旧安定版1.4系の最終は1.4.4 — [Synfig News](https://www.synfig.org/news/); [Synfig 1.4.4 Release Notes](https://synfig.readthedocs.io/en/latest/releases/stable/1.4.4.html)
- Live2D Cubism Editor: 直近年間売上1,000万円未満の個人・小規模事業者はFREE版/PRO版いずれも商用利用可。年商1,000万円以上の企業の商用利用はPRO版が必要 — [Live2D Help](https://help.live2d.com/en/?p=2446)（検索結果スニペット経由）
- Live2D FREE版はパラメータ上限（100と案内）などの制限があり、上限を超えるとファイル保存不可 — [Live2D製品比較](https://www.live2d.com/en/?p=465)（検索結果スニペット経由。数値は一次ページ未確認）
- Live2D FREE版で第三者からの受注制作を行うことは禁止事項に含まれない — [Live2D Help](https://help.live2d.com/en/?p=2425)（検索結果スニペット経由）
- 注意: 上記Live2D FAQは2019年付けで、2026年時点で条件が変わっていないかは未確認 — （検索まとめの注記）
- OpenToonz/Tahoma2DにはPlastic Tool（メッシュ変形リグ）があり、Tahoma2D 1.5.3ではPlastic Tool関連のクラッシュ修正が入っている — [GitHub tahoma2d releases](https://github.com/tahoma2d/tahoma2d/releases)

### Inferences
- アニメ調キャラを「1枚絵から動かす」紙芝居・VTuber風表現なら Live2D FREE が最短。ただしFREEの制限内で作る必要があり、規約は必ず最新版を確認。
- 長尺のカットアウト作品なら Synfig（完全OSS、制限なし）だが、UIの癖と日本語情報の少なさが課題（要裏付け）。
- Blender GPならリグ・3Dカメラ・合成まで1本で完結するため、Claudeによるスクリプト（Python API）自動化と相性が良い可能性。

### Gaps
- Live2D FREE版の2026年時点の正確な制限値（パラメータ数、テクスチャサイズ、アートメッシュ数、アニメーションワークスペースの制限）— live2d.comに直接アクセス不可。
- DragonBonesの2026年の開発状況、Spine（Esoteric Software, 有料）の価格、Moho（有料）の価格は未調査。
- Synfig 1.5系の具体的新機能と安定性評判。

## Q3. コード生成型2D（モーショングラフィックス、紙芝居・スライドショー型アニメ）

### Takeaway
Remotion（Reactで動画を書く）は個人なら商用でも無料、3人以下の組織も無料。Riveは無料プランあり（書き出しにスプラッシュ、共同編集ファイル3つ）。Motion Canvas・Lottie系はOSS（ライセンス詳細は未確認）。Claudeなどがコードを書けるため、立ち絵＋背景＋字幕のパラパラ／紙芝居アニメの自動化に最適。

### Cited Findings
- Remotion無料ライセンス: 個人（個人・商用問わず）、最大3人の組織/チーム、非営利団体が対象。法人格の有無ではなく人数で判定。無料版と有料Company Licenseで機能差なし。無料ライセンスでもローカル/クラウドのレンダー自動化は無制限 — [Remotion LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md); [Remotion License FAQ](https://www.remotion.dev/docs/license/faq)
- Remotion有料: 「Remotion for Creators」$25/シート/月、Enterpriseは月$500から — [Remotion Pricing](https://www.remotion.dev/docs/license/pricing)
- Rive Free: 共同編集ファイル3つ、.riv書き出し可（スプラッシュ画面付き）。有料Cadet（$9/シート/月）でスプラッシュなし・ファイル無制限。Editorからの書き出しはどのプランでも可。Freeにも制限付きAIエージェントあり — [Rive Pricing](https://rive.app/pricing); [Rive blog: $9/mo plan](https://rive.app/blog/rive-s-new-9-mo-plan); [Rive docs: monthly allowance](https://rive.app/docs/cli/monthly-allowance)
- Riveの「1プロジェクトのみ」「インポート10MB上限」はサードパーティ情報で公式未確認、矛盾あり — [frontdeskreview](https://frontdeskreview.com/software/design-tools/rive/)（公式ページでは未記載）

### Inferences
- 「AI＋コードで作るアニメ」を志向する場合、Krita等で描いた素材（立ち絵差分・背景）をRemotionで配置・カメラワーク・字幕・音声同期する構成が最も自動化しやすい。個人なら商用利用もライセンス上問題なし。
- Riveはインタラクティブ用途（Web/ゲーム）寄りで、動画作品の主力にはしにくい（Free版スプラッシュの影響範囲は要確認）。

### Gaps
- Motion Canvas の2026年の開発状況とライセンス（MITという認識だが今回未検証）。
- Lottie（lottie-web, dotLottie）で動画書き出しするための無料パイプラインの具体例。
- 日本語コミュニティ（Zenn/Qiita）でのRemotion・Motion Canvasを使ったアニメ制作事例は今回の検索で見つけられず。

## Q4. 日本のクリエイターの推奨・組み合わせ・よくある不満

### Takeaway
日本語圏の定番は「Krita（またはクリスタ）で作画 → OpenToonzで仕上げ・撮影 → DaVinci Resolveで編集」、補助にBlender（背景・演出）とAudacity（音声）。OpenToonzは「無料で高機能だがクセが強く挫折しやすい」という評価が根強く、挫折してKritaに移る例も。

### Cited Findings
- 日本の入門記事の定番構成: Krita/OpenToonzで作画、Blenderで背景や演出、Audacityで音声、DaVinci Resolveで編集・色補正（記事は「プロ並みのパイプラインを完全無料で」と主張） — [artceleb 自作アニメの作り方](https://artceleb.iinaa.net/ebetsunaka/4003620.html); [JaPic 自主制作アニメの作り方完全ガイド](https://japic.jp/indie-anime-production-guide/)（検索まとめ経由）
- 個人制作者の実践例: 仕上げ・撮影にOpenToonz、編集にDaVinci Resolve。DaVinci Resolveは無料版でもかなりの機能が使える — [TAKA note 自主制作アニメ60秒CM](https://note.com/taka_studio777/n/na9f5d9c32aee)（検索まとめ経由）
- OpenToonzは解説書・チュートリアルが少ないという声、DaVinci Resolveは解説が豊富 — [kouhokudougakoubou](https://kouhokudougakoubou.jp/column/ffce69ed-cba5-4418-a94b-49a189d98b40)（検索まとめ経由）
- クリスタからOpenToonzへ「仕上げだけ」移行する個人制作者向けの解説（レイヤー構成、キャラ用カラーパレット作成） — [ポアレ note](https://note.com/w11rest/n/ne3e6c6bdee03)
- OpenToonz普及に関わる人物も「クセの強いソフトで、初めて使う人にはハードルが高い」と認める。Qt製UIで各OSの操作感と異なる — [senzui note「OpenToonzについて」](https://note.com/senzui/n/n7796c3553607)
- 初心者のつまずき: 新規プロジェクト作成で早速つまずき、保存先の扱いに困った — [たけこ note「OpenToonzを使ってみる」](https://note.com/cheeky_liger9566/n/nc513dd8ec981)
- 描き心地への不満: 「線を描き始められないし思ったところで終わらせられない」 — [すたぶろ「Opentoonzはつらいよ」（2017）](https://stablo.hateblo.jp/entry/2017/12/10/233010) ※古い記事
- 5ch自主制作アニメスレ: OpenToonzで描きにくさを感じてKritaに移った書き込み — [5ch 自主制作アニメを作ろう21作目](https://mevius.5ch.net/test/read.cgi/cg/1515122974/591-n) ※古い
- プロ団体の関心: 日本アニメーター・演出協会（JAniCA）がOpenToonzのラインテスト機能の見学会を実施 — [JAniCA](https://www.janica.jp/course/digital/opentoonz.html)
- 日本語版ドキュメント（What's New）あり — [OpenToonz docs（日本語）](https://opentoonz.readthedocs.io/ja/latest/whats_new.html)

### Inferences
- 作画の描き味はKrita（またはクリスタ）、タイムシート・彩色・撮影処理はOpenToonz、という「役割分担」が日本の個人制作で最も推奨される形。OpenToonzで描画まで全部やろうとすると挫折しやすい。
- OpenToonzの不満の多くは2017〜2021年頃の記事で、1.8（日本語翻訳更新、アシスタントツール等）でどれだけ改善したかは不明。ユーザーには「古い記事の不満は割り引いて読む」と伝えるべき。
- Tahoma2Dは日本語情報がOpenToonzよりさらに少ないと推測（未検証）。

### Gaps
- X（旧Twitter）・YouTubeでの2026年の日本人クリエイターの推奨動向は直接取得できず。
- Zenn/Qiitaでの「Claude/AI＋無料ツールでアニメ」事例は今回の検索で未発見。
- CGWORLD等のプロ媒体による2026年の無料ツール比較記事は見つからず。

## Q5. 学習曲線・描画スキル／ペンタブ要否・初成果までの時間

### Takeaway
手描き系（Krita/OpenToonz/Pencil2D/Grease Pencil）は描画スキルとペンタブ（または液タブ/iPad）がほぼ必須。描けない人はLive2D（素材が必要）、Synfig/Rive（ベクター図形）、Remotion/Motion Canvas（コード）でカバー可能。初成果までの時間はPencil2D/Krita＜Tahoma2D＜OpenToonz＜Blender GP の順と一般に言われる。

### Cited Findings
- 目安: イラストを描きながら動かしたいならKrita、本格的な2D制作工程を学びたいならOpenToonz（Xsheet・レベル・パレット・カラムの概念で学習コスト高め）、まず気軽に試すならPencil2D — [Creative Bloq](https://www.creativebloq.com/3d/animation-software/the-best-free-animation-software-for-bringing-your-work-to-life); [PremiumBeat](https://www.premiumbeat.com/blog/best-free-animation-software-ready-to-download-right-now)（検索まとめ経由）
- Kritaは本格的な2Dアニメツールとしては扱いにくい面もあるという評価 — 同上（検索まとめ経由）
- OpenToonzは初めて使う人にはハードルが高い — [senzui note](https://note.com/senzui/n/n7796c3553607)

### Inferences
- Claudeを活用する個人制作の現実的ルート: ①Remotion/Motion Canvasで「紙芝居アニメ」（描画スキル最小、初成果は数時間〜1日）→ ②Kritaで短いループ作画（ペンタブ必要、初成果は1日〜数日）→ ③OpenToonz/Tahoma2Dで本格的な作画・仕上げ・撮影（数週間の学習）。
- Blender GPはPython APIでClaudeがシーン構築を補助できる余地が最も大きいが、UI学習コストは最大。

### Gaps
- 「初成果までの時間」を定量的に示した信頼できるソースは見つからなかった（上記は推論）。
- ペンタブなし（マウスのみ）でのアニメ制作の実例・評価は未調査。
- ライセンス一次情報（OpenToonz: BSD 3-Clause、Krita: GPL、Tahoma2D: BSD、Synfig: GPL、Pencil2D: GPL、Blender: GPL、Motion Canvas: MIT という認識）は今回のセッションで一次ページを確認できておらず要検証。いずれも出力作品の商用利用に制限はないと一般に理解されている。

# AIコーディングエージェント＋画像生成を使った個人小規模ゲーム開発の最適な手順（2026年12月時点）

> 調査メモ（researcher）。2026-12-15 作成。
> **調査上の制約**: この環境では WebFetch が全ドメインで DNS 解決不可（unity.com / dev.classmethod.jp / pcgamer.com / vivecuervo7.github.io で失敗）。そのため以下は **WebSearch の検索結果要約・スニペットに基づく**。原文の全文確認はできていない。重要な数値・規約文言は公式ページで再確認すること。
> 古い情報（2024年以前）には【旧情報】と付記。

---

## Q1. 標準フェーズと、個人開発で省略・並べ替えが推奨される点

### Takeaway
個人開発の定番順序は「コンセプト → 1枚企画書 → 捨てプロトタイプ（仮素材）で核ループ検証 → 縦切り（vertical slice）→ 量産 → 磨き込み → テスト → リリース」。「面白さが確認される前に vertical slice や素材制作に手を出さない」ことが最大の原則として繰り返し語られている。一方で Unity は「仮素材だとプレイテストの評価が歪む」と警告しており、**手触り検証の段階では“最低限それっぽい”仮素材**を使うのが折衷案。

### Cited Findings
- 推奨順序: まず粗いプロトタイプで「核メカニクスが面白いか」を証明し、その後 vertical slice で「完成品らしく見せられるか」を証明する。面白さ確認前に slice を作るのは労力の無駄 — [Bugnet: Vertical slice vs prototype](https://bugnet.io/blog/vertical-slice-vs-prototype-what-to-build-first)
- プロトタイプは使い捨てで粗いもの。「プロトタイプを磨き始めたら目的を忘れている」 — [Bugnet](https://bugnet.io/blog/vertical-slice-vs-prototype-what-to-build-first)
- 反対意見: Unity公式ブログは「greybox先・アート後」に異議。プレイテスターは見た目の品質とゲーム品質を分離できず、硬い見た目の仮アートだと操作感まで硬く感じられる、と主張 — [Unity Blog: The placeholder asset problem](https://unity.com/blog/placeholder-asset-problem)
- vertical slice のスコープ例: 「1エリア・敵1種・武器強化1つ」 — [Wayline: Vertical slice vs full prototype](https://www.wayline.io/blog/vertical-slice-vs-full-prototype)
- 別の slice 定義: 「プレイヤーファンタジー1つ・完結したインタラクションループ1つ・代表的な遭遇1つ・終了条件1つ。それ以外は全部切る」 — [Seele AI blog](https://www.seeles.ai/resources/blogs/solo-developer-playable-vertical-slice-weekend)（※AIツール販売企業の記事）
- ソロ開発者の事後分析: タスクごとに厳格な時間制限を置き、時間を食う機能は容赦なく削った — [Wayline: Gold From Grit postmortem](https://www.wayline.io/blog/gold-from-grit-solo-dev-postmortem)
- 「不完全なフィードバックでも、ないよりまし」＝早期プレイテスト推奨 — [Wayline: Solo dev survival guide](https://www.wayline.io/blog/solo-dev-survival-guide-idea-to-demo)
- unity1week（unityroom の1週間ゲームジャム）参加者の知見: お題発表直後に1週間で作り切れる企画へ素早く絞る／スコアアタック系はプレイ時間〜60秒程度に短く／インスペクターから調整できる変数を多めに用意して微調整を効率化／まず簡単なプロトタイプで操作の直感性を確かめてから本体を作る／音量調整を入れる（連続で多数遊ぶ人が多い） — 検索要約より、出典は [Zenn (qemel)](https://zenn.dev/qemel/articles/bde4ccf4e15cee)、[Zenn (kawtech)](https://zenn.dev/kawtech/articles/21d45c413899aa)、[Qiita (kaessan0910)](https://qiita.com/kaessan0910/items/09c0ff56d210d768b9b2)、[ピクシブ百科事典 unityroom](https://dic.pixiv.net/a/unityroom) のいずれか（どの記事がどの主張かは原文未確認）

### Inferences
- 個人＋AI開発での推奨フェーズ順（上記を踏まえた統合案）:
  1. **コンセプト＆1枚企画書**（人間が決める。ジャンル・核ループ・プレイ時間・対象プラットフォーム・AI素材の使用範囲）
  2. **技術選定＋公開先の決定**（エンジン／Web書き出し要否／Steam か itch か unityroom か。公開先で容量・AI開示要件が変わるため早期に決める）
  3. **CLAUDE.md／仕様書の作成**（エージェント用の規約・ディレクトリ構成・禁止事項）
  4. **捨てプロトタイプ**（仮素材。ただし Unity の警告を踏まえ、キャラは ChatGPT/Codex で「それっぽい」仮立ち絵を数分で作る程度は許容）→ **人間が遊んで面白さを判定**（ゲート1）
  5. **アートスタイル確定（スタイルガイド・キャラ設定シート）** — 量産前に固定しないとAI生成素材の画風がぶれる
  6. **vertical slice**（本番品質の1ステージ／1章）→ **外部プレイテスト**（ゲート2）
  7. **量産**（ステージ・シナリオ・立ち絵差分・音声）
  8. **磨き込み・QA・自動テスト整備**
  9. **ストアページ・AI開示・リリース**（Steamはストアページを早期公開してウィッシュリストを貯めるのが一般論だが、今回の調査では出典未確認→Gaps）
  10. **ポストローンチ（バグ修正・アップデート）**
- 小規模（ゲームジャム規模）なら 6 と 7 を統合し、「プロト→即本番化」でよい。unity1week の知見はこの規模の現実的な手本になる。

### Gaps
- GDC の公式トークや大規模ポストモーテムを直接確認できず（WebFetch 不可）。
- 「Steamストアページはリリースの何か月前に公開すべきか」の一次情報は未取得。

---

## Q2. AIエージェント（Claude Code / Codex）× エンジンの実体験（2025–2026）

### Takeaway
2D・小規模ロジックは Claude Code が短時間で「動くもの」を作れる一方、**3Dのシーン品質（マテリアル統一・ライティング）と「実際に遊べるか」（到達可能性など）の判定はAI単独では破綻しやすく、人間レビューが必須**。実践者の共通パターンは「CLAUDE.md＋仕様→計画→小さな単位で実装→自分で遊ぶ→修正」のループ、コンテキストを1機能に絞る、レビュー用サブエージェント、ゴミファイルの掃除。

### Cited Findings
**Unity**
- Unity は Claude Code 向け公式プラグインを公開。Unity のエンジニアリングスキル、Unity CLI、ライブエディタ操作用の Unity MCP サーバーをまとめて導入できる — [Unity Blog: Official Unity Plugin for Claude Code](https://unity.com/ja/blog/unity-plugin-for-claude-code)（公開日は未確認）
- Classmethod の検証: Unity公式 MCP パッケージ `com.unity.ai.assistant` で Claude Code に TPS テンプレートを改造させた（ステージ追加・ライティング調整・カスタムツール作成）。3D改造はマテリアルの不統一やライティングの破綻が課題で、AI単独での完結は難しいという結論 — [Classmethod: Unity MCP で TPS ゲームを Claude Code に改造させたら](https://dev.classmethod.jp/articles/unity-mcp-tps-game-claude-code-modification/)
- 同筆者の2D検証: Claude Code は約7.5分で完了し初回出力で動作。弾数増加の指示でオブジェクトプール設計に作り直し、物理計算を距離計算に置換、目立ったフレーム落ちなし — [Classmethod: Unity MCP × Claude Code に 2D ゲームの弾幕処理…](https://dev.classmethod.jp/articles/unity-mcp-claude-code-2d-game-verification/)
- 同2D検証: エージェントは MCP 経由で Play モードの開始/停止、コンソールログ取得、オブジェクト状態確認、スクリーンショット取得による自己修正ループを実行。7テスト中5件の問題を自力修正したが、**部屋のレイアウトロジックだけ確認して、プレイヤーが実際に部屋間を移動できるかを確認せず、出入口の通行バグを見逃した** — [Classmethod (英語版)](https://dev.classmethod.jp/en/articles/unity-mcp-claude-code-2d-game-verification/)
- Classmethod 記事群は2026年3月前後のもので、仕様変更の可能性あり（検索要約による注記）
- プレリリース版パッケージ利用時は Project Settings の「Enable Pre-release Packages」をオンにする必要 — [saiteki-ai: Claude Code × Unity ガイド](https://saiteki-ai.com/basics/ai-tool/claude-code/claude-code-unity/)
- **規約リスク（2026年6月30日 Unity 利用規約改訂）**: 17.2項で「AIエージェント、LLM、MCPクライアント/サーバーは Unity が運用または指定するフレームワークを通じてのみプラットフォームとやり取りできる」と規定。サードパーティ MCP（Unity CLI Loop 等）禁止と読めるとして騒動に。Unity サポートは Reddit で「ローカルのエディタとプロジェクトファイルだけで動く MCP/AI 連携には適用されない」「スクレイピング・リバースエンジニアリング対策」と説明したと報道。ただし Roboin は公開時点で公式声明なしとしており、報道間で食い違いあり — [AUTOMATON](https://automaton-media.com/articles/newsjp/20260701-452836/)、[Roboin](https://roboin.io/article/en/2026/07/02/unity-denies-concerns-over-ban-on-third-party-ai/)、[hashout](https://hashout.jp/ai/2755/)、[Unity Terms of Service](https://unity.com/legal/terms-of-service)

**Godot**
- Claude Code でほぼ全面的に Godot ゲーム UI を構築した開発者ブログ: ターミナルでシーンファイル（.tscn）とスクリプトを直接編集し、テストランナーで検証 — [Claude Code as a Godot Editor](https://vivecuervo7.github.io/dev-blog/p/claude-code-godot)
- coding-solo 版 godot-mcp: エディタ起動、プロジェクト実行、デバッグ出力取得、シーン/ノード操作 — [godot-mcp (docsearch)](https://docsearch.algolia.com/mcp/docs/repo/coding-solo/godot-mcp)
- 拡張版（yanhuifair）: ノード操作・シグナル接続・ブレークポイント・実行中ゲーム停止、全編集が Godot の undo スタックに乗る（README の自己申告） — [Godot-MCP README](https://raw.githubusercontent.com/yanhuifair/Godot-MCP/HEAD/README.md)
- Claude Code×Godot 4 の CLAUDE.md 設定・godot-mcp 導入ガイド（2026-07-12時点の公式ドキュメントに基づくと明記） — [vegcale](https://vegcale.com/2026/07/12/godot-claude-code-guide/)
- Zenn 実践: Godot-mcp でリバーシ作成→BlenderMCP を追加して3Dゲームに挑戦（Claude Desktop, Godot 4.4.1, Godot-MCP 0.1.0） — [Zenn (yurinchi)](https://zenn.dev/yurinchi/articles/a9143ce725d2d3)
- Qiita: 既存無料 MCP は「ゲームを起動して確認する」ところまで対応していなかったため、AIが自分でデバッグまでする MCP サーバーを自作 — [Qiita (y1uda)](https://qiita.com/y1uda/items/15b665222b79e75d3bde)
- 「AI生成の Godot コードの多くは実行されないまま出荷される」→ テストをループに入れるべき、という論考 — [DEV: Testing Godot code is harder than testing a webapp](https://dev.to/ziva/testing-godot-code-is-harder-than-testing-a-webapp-heres-what-helps-5gb1)

**Unreal**
- Epic 公式 Unreal MCP は UE 5.8 に同梱だが **Experimental**（API・データ形式は随時変更あり）。エディタプロセス内のローカル MCP サーバー、クライアント設定の既定は Claude Code、Claude Code プラグインに create-toolset スキルあり。呼び出しはゲームスレッドで直列実行 — [Epic: Unreal MCP in Unreal Editor](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor)、[Crypto Briefing](https://cryptobriefing.com/unreal-engine-5-8-mcp-server-support/)
- UE5.8 リリース日は 6/17 説と 6/23 説で食い違い。Epic は MCP を UE6 の中核と位置付け、State of Unreal 2026 で Claude Code デモ — [Edge Online: State of Unreal 2026 takeaways](https://knowledge.edge-online.com/p/ai-goes-native-in-unreal-engine-the-five-main-takeaways-from-state-of-unreal-2026)

**ワークフローの実践知（エンジン横断、主に Substack 個人ブログ）**
- CLAUDE.md にプロジェクト構造と避けるべきパターンを書き、コード前に「コードベース調査から始まる段階的な計画」を必須にする — [mrphilgames: How I Use Claude Like a Junior Dev](https://mrphilgames.substack.com/p/how-i-use-claude-like-a-junior-dev)
- エージェントと仕様書を作りタスク化。一発で正しくならないので「実装を仕様と比較させる」を繰り返す — [liminalwarmth: Roguelike Vibecoding Tips](https://liminalwarmth.substack.com/p/claude-code-context-lessons)
- ブラウザゲーム開発で「遊ぶ→フィードバック→修正」ループが、事前に全部仕様化するより10倍生産的。長い CLAUDE.md は逆効果になりうるので少数のルールに蒸留 — [gonzoml: Full browser game in two evenings](https://gonzoml.substack.com/p/how-we-built-a-full-browser-game)
- 1会話でゲーム全体を理解させようとしない／1ウィンドウ1機能 — [liminalwarmth](https://liminalwarmth.substack.com/p/claude-code-context-lessons)、[mrphilgames](https://mrphilgames.substack.com/p/how-i-use-claude-like-a-junior-dev)
- コードレビュー用サブエージェント（約10分、小さな修正が複数出る）。Claude は不要な md、壊れた古いテスト、コードファイルのコピー等のゴミを残す — [mrphilgames](https://mrphilgames.substack.com/p/how-i-use-claude-like-a-junior-dev)

### Inferences
- **仕様ファースト vs 遊んで直す**は対立ではなく段階の違い: プロト段階は「遊ぶ→直す」ループを優先（gonzoml）、vertical slice 以降は仕様書・CLAUDE.md・テストで固める（mrphilgames / liminalwarmth）のが合理的。
- 人間レビューの必須ポイント: ①核ループの面白さ判定、②アートスタイル／キャラ一貫性、③3Dのライティング・マテリアル、④「実際に通れる・クリアできるか」の通しプレイ（Classmethod の見逃し事例）、⑤ストア提出物とAI開示内容。
- Unity 規約17.2項は「公式プラグイン/公式 MCP を使う」ことでリスクを最小化できる（ユーザーの環境はまさに公式プラグイン）。サードパーティ Unity MCP を使う場合は規約本文を再確認。

### Gaps
- Reddit r/gamedev・r/Unity3D・Hacker News の個別スレッドは今回の検索でヒットせず、一次の掲示板体験談は未収集。
- Unity 公式 Claude Code プラグインの公開日・対応 Unity バージョンは原文未確認。
- Codex CLI をコーディング主体にした Unity/Godot 実例は見つからなかった。

---

## Q3. 自動テスト・検証（Unity Test Framework / GUT）とエージェント

### Takeaway
エージェントに「自分で検証させる」ための土台は、Unity は PlayMode テストのバッチ実行（XML結果を正とする）、Godot は GUT のヘッドレス CLI 実行。スクリーンショット確認だけでは到達可能性などの挙動バグを見逃すため、**挙動テストを明示的に書かせる**必要がある。

### Cited Findings
- Unity PlayMode テストはランタイムでゲームコードを実行し、`[UnityTest]` 属性のコルーチンとして複数フレームにまたがる検証が可能 — [Unity Manual: Test Framework (6.3 LTS)](https://docs.unity3d.com/Manual/test-framework/test-framework-introduction.html)、[Unity How-to](https://unity.com/how-to/unity-test-framework-video-game-development)
- PlayMode テストをバッチモードで実行し XML 結果を出力、終了コードではなく XML を正とする推奨（コミュニティスキル） — [Tessl: unity-test-framework skill](https://tessl.io/registry/testland/unity-test-framework/files)
- 画像比較は Unity Graphics Test Framework が公式ルート — [Unity Graphics Test Framework docs](https://docs.unity3d.com/Packages/com.unity.testframework.graphics@9.0/manual/test-authoring/running-graphics-tests.html)
- GUT は GDScript でテストを書くフレームワーク。GUT 9.x が Godot 4.x 用、GUT 7 は Godot 3 用。`godot --headless --script addons/gut/gut_cmdln.gd` でヘッドレス実行でき、Claude Code から端末で回せる — [GitHub bitwes/Gut](https://github.com/bitwes/Gut)
- Claude Code 向けの GUT/gdUnit4 TDD スキルがコミュニティに複数存在（品質未検証、Anthropic 公式ではない） — [Claude Marketplaces: godot-testing-patterns](https://claudemarketplaces.com/skills/thedivergentai/gd-agentic-skills/godot-testing-patterns)、[skillsdirectory: godot-generate-tests](https://www.skillsdirectory.com/skills/majiayu000-godot-generate-tests)
- MCP による自己修正ループ（Play開始/停止・ログ・スクショ）は有効だが、出入口の通行バグを見逃した — [Classmethod](https://dev.classmethod.jp/en/articles/unity-mcp-claude-code-2d-game-verification/)

### Inferences
- テスト整備のタイミング: 捨てプロトでは不要。vertical slice 着手時に「ゲームロジック（ダメージ計算、フラグ、セーブ/ロード、シナリオ分岐）」のユニットテストと、「スタート→クリアまで通せるか」のスモークテストを入れるのが費用対効果が高い。
- ノベルゲームの場合、テスト対象は「全分岐に到達できるか・未定義変数がないか」。Ren'Py なら `renpy lint` 相当のチェックをエージェントに回させるのが自然（※lint の詳細は本調査で未確認）。

### Gaps
- Claude Code が GUT を使ってフルゲームを開発した詳細事例は見つからず。
- Ren'Py / TyranoScript の自動テスト事情は未調査。

---

## Q4. ジャンル別エンジン選択とWeb書き出し

### Takeaway
ノベル系は Ren'Py（機能・資料豊富、Web版はベータ扱いで重いという声）か TyranoScript/TyranoBuilder（日本語・Web公開志向、Live2D対応）。2D/2.5D は Unity か Godot、AI連携の成熟度は Unity 公式プラグイン＞Godot コミュニティ MCP＞Unreal 公式 MCP（Experimental）。Web共有を重視するなら unityroom（Unity WebGL）や itch.io の HTML5 枠が現実的で、WebGL のメモリは〜300MB程度が目安という声がある。

### Cited Findings
- Ren'Py は Emscripten ベースの HTML5 出力に対応 — [GitHub renpy/renpyweb](https://github.com/renpy/renpyweb)
- Ren'Py Web 版は「まだベータで完全ではない」「かなり遅く、ダウンロード版の方が良い体験」というユーザー書き込み（個人の体験談、時期不明） — [itch.io post](https://itch.io/post/5915594)
- Ren'Py はオープンソースで商用利用無料 — [alternativeto: Ren'Py](https://alternativeto.net/software/renpy)
- TyranoScript は日本語で作られた Web 志向のエンジン、TyranoBuilder は商用GUIツールで Live2D 対応が特徴 — [Wikipedia: List of visual novel engines](https://en.wikipedia.com/wiki/KiriKiri)（※検索結果上でURLとタイトルが不一致、信頼度注意）
- Monogatari は Web 向けビジュアルノベルエンジン（MIT） — [alternativeto: Visual Novel Engine](https://alternativeto.net/software/visual-novel-engine)
- itch.io には Ren'Py 製 Web 版ゲームの一覧枠が存在 — [itch.io: made with Ren'Py, platform web](https://itch.io/games/newest/made-with-renpy/platform-web)
- unityroom 投稿作のほとんどは WebGL 形式で、ブラウザで即プレイ可能 — [ピクシブ百科事典: unityroom](https://dic.pixiv.net/a/unityroom)
- WebGL で使えるメモリは 300MB 程度が現実的な限度（技術的目安であり unityroom 規約上の上限ではない） — Zenn 記事（[1stscratch](https://zenn.dev/1stscratch/articles/a2718d682d89f2) または [althenasoft](https://zenn.dev/althenasoft/articles/4dc9a28480e0a0) のいずれか、原文未確認）
- Unreal MCP は Experimental（上記 Q2） — [Epic docs](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor)

### Inferences
- 推奨マトリクス（個人＋AI、アニメ調）:
  - **ノベル（Web共有重視・日本向け）**: TyranoScript。テキスト（.ks）ベースなので Claude Code が直接編集しやすい。
  - **ノベル（Steam・英語圏も）**: Ren'Py。Python/テキストベースで同様にエージェント向き。Web版は「体験版用」と割り切る。
  - **2D アクション/パズル**: Unity（公式 Claude Code プラグイン＋unityroom 公開）または Godot（軽量・Web書き出し・テキストシーン形式でエージェントと相性良）。
  - **2.5D / 3D（VRoid キャラ流用）**: Unity（VRM 対応ライブラリが豊富、Classmethod も Unity MCP で 3D 検証）。Unreal は MCP が Experimental のため、小規模個人作では優先度低。
- いずれもテキストベースのソース（スクリプト・シーンファイル）比率が高いほど AI エージェントの効率が上がる、という観点でエンジンを選ぶのが AI 時代特有の判断軸。

### Gaps
- unityroom 公式の容量上限・生成AI作品の扱いは検索で確認できず（公式ガイドライン要確認）。
- TyranoScript の 2026 年時点の最新バージョン・Web 性能比較は未取得。
- VRoid / VRM 利用規約（モデルごとの利用条件）と VOICEVOX のキャラ別クレジット表記要件は本調査範囲外として未確認。

---

## Q5. AI画像生成のパイプライン（Codex CLI / ChatGPT）とフェーズ配置

### Takeaway
Codex CLI は 2026年に gpt-image-2 を `$imagegen` スキルとして同梱（とする二次情報）。ゲーム素材化には「クロマキー背景で生成→スクリプトで切り抜き・分割・検証→エンジンへ書き出し」という決定論的な後処理パイプラインが推奨されている。スプライトシートの空間・時間的一貫性はまだ弱い。

### Cited Findings
- Codex CLI には gpt-image-2 をラップする `$imagegen` スキルが同梱。2026年4月の gpt-image-2 公開後に既定化。画像ターンは同等のテキストターンより使用量上限を3〜5倍速く消費 — [Daniel Vaughan: Image Generation in Codex CLI (2026-04-27)](https://codex.danielvaughan.com/2026/04/27/codex-cli-image-generation-gpt-image-2-visual-development-workflows/)、[同 (2026-06-04, v0.137)](https://codex.danielvaughan.com/2026/06/04/codex-cli-visual-workflows-image-input-gpt-image-2-generation-asset-pipelines-v0137/)
- 矛盾情報: 古い記事では「画像生成は CLI のエージェントループにネイティブではなく App のみ」 — [Daniel Vaughan (2026-03-28)](https://codex.danielvaughan.com/2026/03/28/codex-cli-image-workflows/)（新しい記事の方を優先すべき）
- 透過 PNG スプライトはクロマキー（#ff00ff や #00ff00 など被写体にない色）で生成、「no text, no watermark, no extra objects, blank background」等の制約をプロンプトに入れる — [imagegen2 skill (skillsmp)](https://skillsmp.com/skills/zeveck-imagegen2-codex-skills-imagegen2-skill-md)
- Agent Sprite Forge: Codex がアセットパイプラインを計画→内蔵画像生成→ローカル処理でクリーン・分割・検証→Godot/Unity 向けに書き出し — [agent-sprite-forge README](https://raw.githubusercontent.com/0x0funky/agent-sprite-forge/main/README.md)
- gpt-image-2 のスプライトシートは見た目は良いが「空間・時間の認識にはまだ伸びしろ」 — [OpenAI Community: Developing sprite sheets with gpt-image-2](https://community.openai.com/t/developing-sprite-sheets-with-gpt-image-2/1379831?page=2)

### Inferences
- フェーズ配置: 
  - プロト段階 → 画像生成は「仮素材」用途に限定（数分で出せる＝Unity が警告する“プログラマーアート問題”の緩和策になる）。
  - プロト検証後 → **キャラ設定シート・スタイルガイドを人間が確定**（ChatGPT でキャラ原案→人間が選定）。これを参照画像として量産時の画風を固定。
  - 量産 → Codex `$imagegen`＋後処理スクリプトを Claude Code が書く分業（画像は Codex、統合・コードは Claude Code）。
  - 画像ターンは使用量消費が大きいので、量産バッチは計画的に（プロンプトとパラメータを先にファイル化）。
- 既存アニメキャラの「流用」は著作権・各社ガイドライン（二次創作規約）の確認が必須で、Steam 等の商用配信では特にリスクが高い（本調査では個別規約は未確認）。

### Gaps
- OpenAI 公式ドキュメントでの Codex `$imagegen` の仕様・商用利用条件は未確認（二次情報ベース）。
- VRoid→Blender→エンジン、VOICEVOX 音声生成のパイプライン事例は未調査。

---

## Q6. リリース先（itch.io / Steam / unityroom）の要件とAI開示

### Takeaway
Steam は1作品100ドル（売上1,000ドルで回収）、AI生成コンテンツの開示が必須。2026年1月の改訂で「開発効率化ツール（コーディング支援等）」は開示対象外と明確化され、**プレイヤーが消費するAI生成物（画像・音声・テキスト等）とライブ生成**が対象。itch.io は2024年11月からアセット出品者にAI開示を義務化（ゲームへの適用は曖昧）。unityroom の AI 規定は未確認。

### Cited Findings
- **Steam AI 開示（2026年1月改訂）**: 「効率化のためのツール使用はこの項目の焦点ではない」と明確化。プレイヤーに出荷されない開発ツールは開示不要。ゲーム内の AI 生成コンテンツは引き続き開示必須で、ストアページに表示 — [PC Gamer](https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/)、[VGC](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use)、[GamingOnLinux](https://gamingonlinux.com/2026/01/valve-tweak-steam-ai-disclosure-form-for-developers-to-clarify-its-for-content-consumed-by-players)、[TechPowerUp](https://www.techpowerup.com/345302/steam-ai-disclosure-gets-clarification-for-ai-in-dev-tools)
- Steam の2区分: 「事前生成（Pre-generated）」は非AIコンテンツと同じ規則が適用、「ライブ生成（Live-generated）」はガードレールの説明が必要。オーバーレイに違法ライブ生成コンテンツ通報ボタン、制御できなければストア削除の可能性 — 同上（検索要約）
- 矛盾: 法律事務所のまとめはライブ生成を開示不要と記載しているが、他の報道と矛盾 — [legalmoveslawfirm](https://legalmoveslawfirm.com/steam-ai-policy/)（他ソース優先）
- **Steam Direct 手数料**: 1製品100ドル、返金不可。調整後総収益1,000ドル到達後の支払いで回収 — [Steamworks Documentation: App fee](https://partner.steamgames.com/doc/gettingstarted/appfee?l=japanese)、[Steam Direct](https://partner.steamgames.com/steamdirect)
- 二次情報: 2026年10月時点でも上記数値をSteamworksで確認したとのこと — [Steam Page Analyzer](https://www.steampageanalyzer.com/blog/steam-direct-fee-explained)
- **itch.io【旧情報: 2024年11月】**: プロジェクト編集ページに「Generative AI disclosure」欄を追加。「yes」で AI Generated タグ、「no」で No AI タグ。サブタグ（グラフィック・サウンド・テキスト/会話・コード）。アセット出品者には必須、ゲームへの適用は不明確（「No AI」タグはゲーム一覧にも出るが、ユーザーコメントではゲームは対象外）。未対応ページは猶予期間後にユーザー通報で対処、デリスト可能性 — [PC Gamer](https://pcgamer.com/software/platforms/indie-distribution-platform-itch-io-now-requires-asset-creators-to-disclose-the-use-of-generative-ai-in-their-work)、[Engadget](https://www.engadget.com/ai/itchio-marketplace-now-requires-asset-creators-to-disclose-their-use-of-generative-ai-130031999.html)、[GamingOnLinux](https://gamingonlinux.com/2024/11/itchio-store-now-requires-ai-generated-content-disclosures-for-assets/page=1)
- **unityroom**: 投稿の大半が WebGL、インストール不要 — [ピクシブ百科事典](https://dic.pixiv.net/a/unityroom)。容量上限・生成AI規定は検索で確認できず。

### Inferences
- Claude Code / Codex で**コードを書いたこと自体**は Steam の開示対象外と読めるが、**Codex/ChatGPT で生成した立ち絵・背景・UI、VOICEVOX 音声（AI音声合成）、AI生成シナリオ**はプレイヤーが消費するので開示対象（Pre-generated）と考えるのが安全。
- 「どの素材をAIで作ったか」を制作中から台帳化（asset manifest）しておくと、Steam/itch の開示フォーム記入と著作権確認が楽になる。これは Claude Code に manifest 更新を CLAUDE.md で義務付けることで自動化可能。
- 公開順の現実的な案: unityroom / itch.io（無料・Web）で体験版を出してフィードバック → 手応えがあれば Steam（100ドル）。

### Gaps
- Steam ストアページ公開・ウィッシュリスト・Next Fest 等のマーケティング時期の一次情報は未取得。
- itch.io の2025〜2026年の AI 方針更新（ゲームへの拡大の有無）は未確認。
- unityroom 公式利用規約の AI 条項・容量制限は未確認（公式サイトの直接確認が必要。本環境では unityroom.com へのフェッチを試行できなかった）。

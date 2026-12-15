# Claudeでアニメを作る: 連携手段(MCP・スクリプト)と2D/3Dどちらが向くか

調査日: 2026-12-15。ネットワーク制限のため remotion.dev、dev.classmethod.jp、mindstudio.ai、digitalproduction.com、renoise.ai の本文は直接取得できなかった。これらは検索結果の抜粋(スニペット)経由の情報で、本文では未確認。GitHub API も使えなかったため、スター数は github.com のページ表示(blender-mcp のみ)か集計サイトの値。

## Q1. Claudeとアニメ制作ツールをつなぐMCPサーバー・連携手段には何があるか

### Takeaway
最も成熟しているのは Blender 関連。公式の Blender Lab 製 MCP コネクタ(2026年4月公開、Anthropic verified)と、コミュニティ製の ahujasid/blender-mcp(約39.2kスター)がある。2D専用ツール(Krita、OpenToonz、Synfig など)向けの MCP は小規模か存在せず、成熟度は低い。

### Cited Findings
**Blender(公式)**
- 2026年4月28日、Anthropic は Blender、Adobe、Ableton、Affinity by Canva、Autodesk Fusion、Resolume、SketchUp、Splice 向けのクリエイティブツール用コネクタ9種を同時に公開した。対象プランは Individual / Team / Enterprise — [Claude changelog](https://claude.com/changelog/creative-tool-connectors)、[9to5Mac](https://9to5mac.com/2026/04/28/anthropic-releases-9-new-claude-connectors-for-creative-tools-including-blender-and-adobe/)、[MacRumors](https://macrumors.com/2026/04/28/claude-creative-tool-connectors/)
- Blender コネクタは Blender の開発者(Blender Lab、Blender Foundation の実験的プログラム)が作ったもので、公式の説明は「Blender の Python API とドキュメントへの自然言語の入口」。用途は画像生成ではなくスクリプト作成と解析 — [Claude changelog](https://claude.com/changelog/creative-tool-connectors)、[検索まとめ(mcpplaygroundonline / creativeainews 等)](https://mcpplaygroundonline.com/blog/blender-mcp-server)
- コネクタディレクトリでの表示は「Anthropic verified」。使うには Blender 側のアドオンが必要で、Claude Code など他の MCP クライアントからも接続できる — [claude.com connectors/blender](https://claude.com/connectors/blender)、[Classmethod(日本語)](https://dev.classmethod.jp/articles/claude-blender-connector-desktop-and-code/)
- 必要な Blender のバージョンは資料によって食い違う(4.2以上とするものと、5.1以上とするものがある)。Free プランを含む全プランで使えるという記述もあるが、一次ソースでは確認できていない — [mcpplaygroundonline](https://mcpplaygroundonline.com/blog/blender-mcp-server.md)、[strayspark](https://www.strayspark.studio/blog/official-blender-mcp-server-comparison-2026)
- Anthropic は Blender に年額€240,000以上の Corporate Patron として寄付すると発表した。2026年5月1日の追記では、Blender 側の判断で一回限りの寄付として受け取る形に変わった — [検索まとめ(digitalproduction / Anthropic post)](https://digitalproduction.com/2026/04/30/anthropic-funds-blender-ships-claude-connector.md)
- 2026年10月時点の比較記事によると、公式コネクタとコミュニティ版の MCP for Blender は既定で同じポートを使う。両方を同時に起動すると片方がつながらない — [検索スニペット経由、元記事未確認](https://www.strayspark.studio/blog/official-blender-mcp-server-comparison-2026)

**Blender(コミュニティ版: ahujasid/blender-mcp)**
- 2026年12月時点で約39.2kスター、3.7kフォーク。READMEでは「Blender Foundation 製ではない第三者製のプラグイン」と明記されている。v2.4.0 でライセンスが GPL-3.0 に変わり、2.3.4 までは MIT — [GitHub](https://github.com/ahujasid/blender-mcp)
- スター数の推移: 2025年6月に約12k、2026年9月に約28.6k、同12月に39.2k — [ClaudeLog](https://claudelog.com/addons/blender-mcp)、[Star History](https://www.star-history.com/ahujasid/blender-mcp)、[GitHub](https://github.com/ahujasid/blender-mcp)
- 主な機能は次のとおり — [GitHub](https://github.com/ahujasid/blender-mcp)
  - `execute_blender_code`: 任意の bpy コードを実行する
  - `look`: ビューポートやカメラのスクリーンショット、マルチアングル、アニメーションのストリップを取得し、AI 自身が結果を目で確認できる
  - `generate_video`: カメラアニメーションを動画にする
  - Poly Haven: CC0 素材、APIキー不要
  - Sketchfab: APIキーが必要
  - Hyper3D Rodin、Hunyuan3D、Meshy、Tripo などの3D生成、fal.ai 経由の画像・動画生成: いずれも外部サービスのキーが必要で、多くは有料
- 既知の制限 — [GitHub](https://github.com/ahujasid/blender-mcp)
  - 任意コードを実行するので、作業前に保存しておく必要がある
  - ソケットに認証がない
  - 複雑な依頼はステップに分けないとタイムアウトする
  - MCP サーバーは同時に1つだけ起動できる
  - 匿名の利用記録が既定でオンになっている
- 対応クライアント: Claude Desktop、Claude Code、Codex、Cursor、VS Code ほか。Claude Code では `claude mcp add blender uvx blender-mcp` で追加できる — [GitHub](https://github.com/ahujasid/blender-mcp)、[検索まとめ](https://claudelog.com/addons/blender-mcp)
- 派生版や有償版もある。BlenderMCP Pro は100以上のツールを持つ。Armature、ボーン、コンストレイントを追加したフォークもあり、その作者は「元の版にはアニメーション機能がなく、ジオメトリノードは読み取り専用だった」と述べている — [BlenderArtists](https://blenderartists.org/t/blender-mcp-pro-100-tool-mcp-server-for-controlling-blender-from-ai-assistants/1633350)、[DEV](https://dev.to/glglgl/from-blender-mcp-to-3d-agent-the-evolution-of-ai-powered-blender-modeling-1m7d)

**Blender の 2D(Grease Pencil)**
- 「Blender 2D MCP」は Blender 5.x の Grease Pencil v3 API を使い、Grease Pencil の描画、キーフレーム、マテリアル、レンダリングを Claude Desktop / Claude Code から操作できるとしている — [glama.ai](https://glama.ai/mcp/servers/mbwemsb1u9)
- sandraschi/blender-mcp には `blender_grease_pencil` ツールがあり、Grease Pencil の2Dアニメーション操作12種類を1つのツールにまとめている — [glama.ai](https://glama.ai/mcp/servers/sandraschi/blender-mcp/tools/blender_grease_pencil)
- Grease Pencil v3 の API はそれ以前の版から変わっているので、古いスクリプトはそのままでは動かない可能性がある — [Blender API 5.2](https://docs.blender.org/api/5.2/bpy.ops.grease_pencil.html)、[skills.sh](https://skills.sh/terminalskills/skills/blender-grease-pencil)

**2Dペイントツール**
- Krita には小規模な MCP が複数ある。
  - maryfellowes 版(PyPI): Claude が Krita で描画する
  - halby24/KritaMCP: 日本語、MIT ライセンス、SSE 方式
  - cyyprezz/krita-codex-mcp: Windows 優先
  - PaintBridge: itch.io で販売されている有料版

  — [PyPI](https://pypi.org/project/iflow-mcp_maryfellowes-krita-mcp/)、[glama Krita一覧](https://glama.ai/mcp/servers/integrations/krita)、[itch.io PaintBridge](https://thunda10.itch.io/paintbridge)
- Aseprite(ドット絵)向けの MCP もある — [GitHub rkdfx/aseprite-mcp](https://github.com/rkdfx/aseprite-mcp)
- Synfig、OpenToonz、Motion Canvas の MCP サーバーは検索で見つからなかった — [検索結果(該当なし)](https://mcpservers.org/servers/abhiemj/manim-mcp-server)

**コード系の動画ツール**
- Remotion は公式の Agent Skills を提供している。導入方法は `npx remotion skills add` のほか、Claude Code プラグインとして `claude plugin marketplace add remotion-dev/claude-code-plugin` → `claude plugin install remotion@remotion` でも入れられる。スキルには remotion-best-practices や remotion-multimedia などがある — [Remotion docs: skills](https://www.remotion.dev/docs/ai/skills)、[Tella解説](https://www.tella.com/blog/how-to-use-remotion-agent-skills-with-claude-code)
- Manim 向けの MCP は複数あるが、いずれも小規模。
  - Stelath/manim-mcp: Claude Desktop 向け
  - manimgl-mcp / mcp-manimgl: ManimGL 向け
  - abhiemj/manim-mcp-server: ヘルススコア0と表示されており注意が必要

  — [GitHub Stelath](https://github.com/Stelath/manim-mcp)、[PyPI manimgl-mcp](https://pypi.org/project/manimgl-mcp/)、[mcpservers.org](https://mcpservers.org/servers/abhiemj/manim-mcp-server)

**ゲームエンジン**
- Coding-Solo/godot-mcp は約3.6k〜6.7kスター、CoplayDev/unity-mcp は約5.8k〜15kスター。集計サイトごとの値の幅が大きく、正確な現在値は未確認 — [enterprisedna](https://enterprisedna.co/directories/mcp/coding-solo-godot-mcp)、[chatforest](https://chatforest.com/reviews/game-development-mcp-servers/)
- Claude Desktop、Godot、BlenderMCP 1.2.0、Blender 4.5.3 を組み合わせて3Dゲームを作った日本語の検証記事がある — [Zenn](https://zenn.dev/yurinchi/articles/a9143ce725d2d3)

### Inferences
- 「Claude がアプリを直接操作する」という意味で実用レベルにあるのは、現状 Blender だけと考えてよい。公式コネクタとコミュニティ版の2系統があり、無料で使える。
- 2D 作画ソフト(Krita / OpenToonz / CLIP STUDIO など)の MCP は、個人製の小規模なものしかない。アニメ制作の中心工程である作画をここに任せるのは難しい。
- Blender の Grease Pencil 系 MCP は「2D アニメを Claude から操作する」数少ない経路になる。ただし成熟度は低い。

### Gaps
- 公式 Blender コネクタの正確な最低バージョン、ツール一覧、Free プランで使えるかどうかを一次ソース(blender.org/lab/mcp-server)で確認できていない。
- Godot / Unity / Remotion / Motion Canvas / Manim の正確な GitHub スター数(API が使えなかったため)。
- After Effects 系について。Adobe コネクタ(Creative Cloud の50以上のツール)に After Effects が含まれるかは未確認。いずれにせよ有料ツールで、今回の範囲(無料)外。

## Q2. Claudeが直接コードを書く「コード駆動アニメ」の選択肢と、アニメ風の結果が出るか

### Takeaway
Remotion(React で動画を作る)、Manim、SVG/CSS、Three.js(+VRM)、Blender Python(bpy)は、どれも Claude が得意なコードで成果物を作れる。ただし出てくるのは、モーショングラフィックス、図形、テロップ、既存素材の動き付けが中心。「作画アニメ」の見た目は、キャラクター素材(VRM モデル、立ち絵など)を人が用意したときに初めて近づく。

### Cited Findings
- Remotion の仕組みは、Claude Code がコードを生成し、それを Remotion が動画としてレンダリングするというもの。タイムラインを手で操作する方式ではない — [WEEL](https://weel.co.jp/media/innovator/claude-code-video-editing/)、[WEEL Remotion](https://weel.co.jp/media/tech/remotion/)
- Remotion のライセンス
  - 個人は商用を含めて無料。従業員3人以下の営利組織と非営利団体も無料で、無料版と有料版で機能差はない
  - それ以外は Company License が必要。料金は席課金で $25/月/席、自動化用途はレンダー1回あたり $0.01(最低 $100/月)
  - Remotion 5.0 でライセンスが一部変わると予告されている

  — [Remotion pricing(検索スニペット)](https://www.remotion.dev/docs/license/pricing)、[LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)、[Remotion FAQ](https://www.remotion.dev/docs/license/faq)
- Qiita の体験談では、Claude Code と Remotion で動画を作るのに約5回の修正が必要だった。「ここがダサい」のような抽象的な指示は意図どおりに直りにくい。また AI が事実(年や結果)を誤って生成することがあった — [Qiita(検索スニペット経由)](https://qiita.com/kawasaki031677/items/09d32ae087022bd76125)
- Remotion を字幕オーバーレイ専用に使う実践例もある。透過動画を書き出して Premiere に重ねる — [Qiita(検索スニペット経由)](https://qiita.com/sarap422/items/61a3ad9176512e55ccb5)
- Claude Code でイラストをコードで動かし、「漫画のコマが描かれていくような短いアニメ」を作る日本語記事がある(2026/10/01、閲覧には会員登録が必要) — [libecity](https://library.libecity.com/articles/01M3VG4K173530V4NSZB9YYCR0)
- Three.js でアニメ調の 3D キャラを動かす経路
  - `@pixiv/three-vrm`(v3系)で VRM モデル(VRoid Studio 製など)を読み込み、モーション(GLB など)を再生できる
  - AI エージェントから VRM キャラのモーションを制御する構成例もある
  - 「Claude Code と組み合わせた」と明記した記事は見つからなかった

  — [pixiv/three-vrm](https://github.com/pixiv/three-vrm/)、[DEV(VRM×AIエージェント)](https://dev.to/yokomachi/controlling-vrm-character-motions-for-an-ai-agent-on-the-web-3gga)、[DEV(Three.js+DeepMotion)](https://dev.to/masaakiimai/how-to-make-your-favorite-anime-character-dance-in-3d-on-the-web-threejs-deepmotion-57fp)、[AITuberKit VRM](https://deepwiki.com/tegnike/aituber-kit/2.2.1-vrm-models)
- Blender MCP 経由の Claude は、キーフレーム、アニメーション、カメラ、ライトの設定をプロンプトから作れる。一方で、カメラアニメーションでは人の介入が必要だったという報告がある。ベンダーのガイドは、タイムラインを動かしながらカーブを手で詰める作業には向かないとしている — [検索まとめ: LinkedIn投稿/blendermcp.org](https://blendermcp.org/use-cases/animation)
- Manim は数学・図解アニメ向けのツール(上記 MCP 群を参照) — [Stelath/manim-mcp](https://github.com/Stelath/manim-mcp)

### Inferences
- 「アニメっぽさ」に近い順に並べると、次のようになる。
  1. Blender + トゥーン(セル)シェーディング + VRoid などの既存モデル
  2. Three.js + VRM
  3. Blender Grease Pencil
  4. Remotion / SVG で立ち絵・切り絵を動かす(紙芝居・モーションコミック風)
  5. Manim(アニメ風には向かない)
- Remotion は無料で、Claude との相性がもっとも良い(公式スキルがある)。向いているのは「静止画素材+動き+字幕+音声」で作るモーションコミックや PV 的な映像で、作画アニメそのものではない。
- Synfig(XML 形式の .sif)や OpenToonz にはスクリプトの余地がある。ただし Claude 向けの連携例は見つからず、初心者向けの経路としては弱い。

### Gaps
- Motion Canvas、Synfig スクリプト、OpenToonz と Claude を組み合わせた具体的な作例は見つからなかった。
- Blender のトゥーンシェーダーを Claude に組ませて「アニメ調レンダリング」を実現した、具体的な事例記事は見つからなかった。

## Q3. Claudeが画像を生成できないことは、2D作画と3Dにとって何を意味するか

### Takeaway
Claude は写真やイラストを生成できない。視覚的な出力はコード(HTML / SVG など)に限られる。そのため、手描きのフレームを大量に必要とする 2D 作画アニメの中核工程を Claude は担えない。3D はモデル、リグ、カメラ、ライトをコードで組み立てられるので、Claude の得意分野と重なる部分が大きい。

### Cited Findings
- Anthropic のヘルプセンターは「Claude は画像生成ツールのように写真やイラストを生成しない」と明記している。図、チャート、インタラクティブな可視化は HTML / SVG で作る(この機能は web / desktop でベータ)。アップロードされた画像の閲覧・解析はできる — [Claude Help Center](https://support.claude.com/en/articles/9002504-can-claude-generate-images)
- 日本語の解説記事も、代替手段として SVG などを挙げている — [clauder-navi](https://clauder-navi.com/articles/can-claude-generate-images/)
- Blender MCP で Claude が一から作るキャラクターは、箱や塊のような「ブロックアウト」止まりで完成アセットにはならない、という評価がある(販売元 Meshy の記事なので割り引いて読む必要あり) — [Meshy ガイド](https://www.meshy.ai/ja/tutorials/blender-mcp-guide)
- ahujasid 版は、画像・動画・3D の生成を外部サービス(Hyper3D、Hunyuan3D、fal.ai 等、多くはキーが必要・有料)に任せる設計になっている — [GitHub](https://github.com/ahujasid/blender-mcp)
- Claude を絵コンテ・脚本係として使い、映像は外部の動画生成AIで作る流れも紹介されている(最初は480pで試すことを推奨) — [Renoise(検索スニペット経由)](https://renoise.ai/ja/blog/how-to-make-anime-with-claude)
- Claude は `look` ツールでビューポートやレンダー結果を見て、自分の作業を検証できる — [GitHub](https://github.com/ahujasid/blender-mcp)

### Inferences
- 2D で Claude が担えるのは、脚本、絵コンテ、ショットリスト、タイミング表(タイムシート)、SVG の単純な図形キャラ、既存イラストの動き付け(Remotion / CSS / Live2D 的な切り絵)、そして作業の自動化。キャラクターの作画そのものは、人が描くか画像生成AI(別ツール)に任せることになる。
- 3D では、「モデルは VRoid Studio(無料)などで人が作るか入手する。Claude はシーン、カメラ、ライト、トゥーンマテリアル、モーション適用、レンダリングの自動化を担う」という分担が成り立ちやすい。一度モデルを作れば何カット・何話でも再利用できるので、作画枚数の問題を避けられる。
- Claude はレンダー結果を「見て」直せる(MCP の look やスクリーンショット)。これは 3D の反復作業との相性が良い。

### Gaps
- Claude の画像出力に関する方針が2026年後半に変わったかどうかについて、ヘルプセンター以外の一次情報は確認できていない(現時点では「生成しない」が公式見解)。

## Q4. 実例・評判(英語・日本語、2025〜2026年)

### Takeaway
報告が多いのは「シーン組み立て・単純形状・3Dプリント部品・モーショングラフィックス動画」の成功例。「キャラクター造形・カメラアニメ・細かいタイミング調整」は苦手、という評価が一貫している。Claude でアニメ(物語のあるキャラアニメ)を完成させた日本語の具体的な事例はほとんど見つからなかった。

### Cited Findings
- 日本語の記事
  - Classmethod が公式 Blender コネクタを Claude Desktop と Claude Code から接続して試した記事 — [Classmethod](https://dev.classmethod.jp/articles/claude-blender-connector-desktop-and-code/)
  - Zenn の BlenderMCP 構成解説 — [Zenn](https://zenn.dev/yuichi_ai/articles/2d689e5f848068)
  - Claude Desktop と Godot、BlenderMCP でゲームを作った検証 — [Zenn](https://zenn.dev/yurinchi/articles/a9143ce725d2d3)
- Lifehacker Japan は、Claude で実用的な3Dプリント用パーツを設計できたという好意的な体験を紹介している — [Lifehacker](https://www.lifehacker.jp/article/2606taught-claude-3d-design-prints-real-parts/)
- 窓の杜の連載では、ローカルLLM(Gemma 4 E4B)で Blender を操作することを断念している。モデルの性能がボトルネックになるという示唆 — [窓の杜 Blenderウォッチング](https://forest.watch.impress.co.jp/docs/serial/blenderwthing/2111760.html)
- 苦手なこととして報告されている点
  - ジオメトリノードは壊れやすい
  - Blender の API は版ごとに変わり、Claude の学習データと手元の版が合わないことがある
  - ドーナツ1個のモデリングで $200/月プランの60%を消費したという報告がある(トークン消費が大きい)

  — [MindStudio(検索スニペット経由)](https://www.mindstudio.ai/blog/claude-blender-mcp-60-percent-tokens-donut-test-results)、[検索まとめ](https://www.mindstudio.ai/blog/claude-blender-mcp-real-world-performance)
- リギング: アドオンの開発者本人が「リグ用ツールは新しく、まだ粗い」と述べている。Claude がリグツールを使わずにメッシュのプリミティブで済ませてしまう問題も調整中 — [BlenderArtists](https://blenderartists.org/t/released-blendermcp-pro-ai-scene-control-built-into-the-n-panel-claude-cursor-windsurf/1646573)
- Hackaday(2025年5月、古い情報)は BlenderMCP を「AIがツールを握る」アドオンとして紹介している — [Hackaday](https://hackaday.com/2025/05/18/mcp-ble)
- Blender MCP の作者は AI Engineer World's Fair 2025 で講演している(2025年、古い情報) — [ai.engineer](https://ai.engineer/talks/nnktgWtfJHE-blender-mcp-future-creative-tools)
- Remotion と Claude Code の組み合わせは日本語記事が豊富。動画制作の知識がなくても形になったという評価の一方で、抽象的な修正指示には弱い — [Qiita](https://qiita.com/kawasaki031677/items/09d32ae087022bd76125)、[OpenReplay日本語](https://blog.openreplay.com/ja/%E5%8B%95%E7%94%BB%E4%BD%9C%E6%88%90-claude-code-remotion/)、[aquallc](https://www.aquallc.jp/remotion-ai-video-guide/)
- 生成AIアニメ全般では、AI 生成物の著作権は国内で未確定で、商用利用にはツールの規約確認が必要とされる — [genai-ai.co.jp](https://genai-ai.co.jp/ai-kanri/blog/cc-ai-anime-creation/)

### Inferences
- 評判をまとめると、Claude は「技術監督・スクリプト係・自動化係」としては高く評価されている。「作画監督・アニメーター」の代わりとしては評価が低い。
- トークン消費が大きいので、無料プランや低価格プランでは長い Blender セッションがすぐ上限に達する可能性が高い。依頼は小分けにして、生成されたスクリプトをファイルに保存して再利用する運用が向く。

### Gaps
- Reddit(r/ClaudeAI、r/blender)、Hacker News、X、YouTube の個別スレッドや動画は、検索で直接ヒットしなかった。
- 「Claude を使って短編アニメを完成させた」日本語の note / X の具体的な事例は見つからなかった。

## Q5. 結論: 「Claudeでアニメを作りたい」初心者には2Dと3Dのどちらが実用的か

### Takeaway
Claude を中心に据える(Claude に手を動かさせる)なら、3D(Blender + 無料の既存キャラクターモデル + トゥーンシェーディング)のほうが実用的。理由は3つある。公式 MCP 連携があること。コードでシーンやカメラを組めること。モデルを再利用できること。一方、手描き作画の 2D は Claude が描けないので、Claude の役割は脚本、コンテ、自動化、動き付けに限られる。ただし「既存の静止画を動かすモーションコミック/PV」なら、2D(Remotion)がもっとも手軽で確実。

### Cited Findings
- 3D側の根拠
  - 公式 Blender コネクタがある — [Claude changelog](https://claude.com/changelog/creative-tool-connectors)
  - コミュニティ版は約39.2kスターで最大規模 — [GitHub](https://github.com/ahujasid/blender-mcp)
  - シーン構成、ライト、カメラの組み立ては比較的うまくいく — [検索まとめ(Meshy等)](https://www.meshy.ai/ja/tutorials/blender-mcp-guide)
  - Claude はレンダー結果を目で確認できる — [GitHub](https://github.com/ahujasid/blender-mcp)
- 3D側の弱点
  - キャラクター造形はブロックアウト止まり — [Meshy](https://www.meshy.ai/ja/tutorials/blender-mcp-guide)
  - カメラアニメーションやリギングが不安定 — [blendermcp.org](https://blendermcp.org/use-cases/animation)、[BlenderArtists](https://blenderartists.org/t/released-blendermcp-pro-ai-scene-control-built-into-the-n-panel-claude-cursor-windsurf/1646573)
  - トークン消費が大きい — [MindStudio](https://www.mindstudio.ai/blog/claude-blender-mcp-60-percent-tokens-donut-test-results)
- 2D側の根拠
  - Claude は画像を生成しない — [Claude Help Center](https://support.claude.com/en/articles/9002504-can-claude-generate-images)
  - 2D作画ソフトの MCP は小規模 — [glama Krita](https://glama.ai/mcp/servers/integrations/krita)
  - Remotion は公式スキルがあり個人は無料 — [Remotion skills](https://www.remotion.dev/docs/ai/skills)、[LICENSE](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)

### Inferences
状況ごとの推奨は次のとおり。

- **3Dが向く場合**
  - 同じキャラを何カットも動かしたい
  - カメラワークや背景のある「アニメ調3D」(VRoid Studio → Blender のトゥーンレンダー、または Three.js + VRM)で満足できる
  - コードやスクリプトの自動化を楽しめる

  モデル作成は人が行うか入手し(VRoid など無料)、Claude には「シーン構築、ライト、トゥーンマテリアル、カメラ、モーション適用、レンダリングのバッチ処理」を任せる。キャラのモデリングやリギングを Claude にゼロからやらせるのは避ける。
- **2Dが向く場合**
  - 自分で絵が描ける、あるいは立ち絵・背景素材(自作・フリー素材・画像生成AI)がある
  - 紙芝居、モーションコミック、MV、PV 的な表現でよい

  この場合は Remotion(個人無料)か SVG / CSS で、「素材を Claude にコードで動かしてもらう」のが最短経路になる。セル画的なフレームごとの作画アニメを Claude 主導で作るのは現実的でない(作画は人、Claude はタイムシート、コンテ、自動化の補助)。
- **ハイブリッド**: 3D で動かしてトゥーン調にレンダリングし、Remotion や動画編集で字幕・効果・音を重ねる。それぞれの強みを活かせる、初心者にも現実的な構成。
- **共通**: Claude の強み(脚本、絵コンテの文章化、ショットリスト、スクリプト生成、エラー修正、作業手順の説明)は、2D でも 3D でも等しく効く。

### Gaps
- 初心者が実際に各経路で1本の短編を完成させるまでの所要時間や挫折率を比較したデータは見つからなかった。
- 公式 Blender コネクタとコミュニティ版のどちらが初心者のアニメ用途に向くかを直接比較した、信頼できる検証記事は見つからなかった。

# 尺と基準を先に固め、量産は最後に回す

アニメ動画・ゲーム・Webサイトのどれを作る場合も、最適な手順は**「企画 → 設計 → プロトタイプ → 素材制作 → 組み立て → レビュー → 公開」という同じ7段階**に収まる。手戻りを最小にする原則は一つで、**人がキャラクターの基準（基準立ち絵・配色・表情リスト）と「何を作るか」の検証結果を凍結してから、Codexの画像差分やVOICEVOX音声の量産に入る**ことだ。3つの制作物で違うのは「プロトタイプ」の中身である。アニメではVOICEVOXの本番音声を入れたVコン（尺ロック）、ゲームでは仮素材で作る捨てプロトタイプ（面白さの判定）、Webではコンテンツモデルとテキストワイヤーがこれにあたる。Claude Codeは監督としてSPEC.mdと工程表を持ち、各ツールにはチャットではなくスクリプトで発注する（`claude -p`、VOICEVOXエンジン、Blenderのバックグラウンド実行、Remotion CLI、Resolve StudioのPython API）。人の確認は「量産の直前」と「公開の直前」に集め、承認ゲートは7つ前後に絞る。モデルの使い分けはこうなる。Claude Codeは既定のmediumで回し、統合・難しいバグ・仕様との最終照合だけhigh/xhighに上げ、ブレストはlowにする。Codexの画像ターンはテキストの3〜5倍の速さで利用枠を減らすので、プロンプトをファイルにまとめてバッチで流す。制作ダッシュボードの最上段には、承認待ちキュー、現在のフェーズとゲート条件、実行中のAIジョブ、利用枠メーター（5時間窓・週次・モデル別）の4つを置く。業界標準のショット×工程表は下の階層に回す。なお、ここで示す工程順の多くは、業界の慣行と公式ガイドから組み立てた推論である。この組み合わせで手順を比べた定量データは存在しない。

## 3つの制作物は同じ7段階で動き、違いは「プロトタイプ」の中身だけ

アニメ制作は一般に「プリプロダクション・プロダクション・ポストプロダクション」の3工程に分かれ、シナリオ、絵コンテ、キャラクター設定、美術設定はプリプロに入る ([スタディサプリ進路](https://shingakunet.com/journal/career/20230603000001/))。厚生労働省の資料には、演出 → 絵コンテ → レイアウト → 原画 → 動画 → 彩色 → 仕上げ検査 → 音響 → ダビング → 編集という流れが載っている ([厚生労働省 PDF](https://www.mhlw.go.jp/content/11901000/001152417.pdf))。ゲームの段階は、プロトタイプ（面白さの検証）→ バーティカルスライス（品質と量産ペースの検証）→ プリアルファ → アルファ（機能がそろう）→ ベータ（コンテンツ固定と磨き込み）→ ゴールドと進み、**段階を移るたびに承認が要る** ([Unity Learn](https://learn.unity.com/tutorial/the-stages-of-game-development))。Webには、見た目より先に「何を載せるか」を決めるcontent-firstの考え方がある。Jeff Zeldmanが2008年ごろから唱えてきたものだ ([Balsamiq](https://balsamiq.com/blog/content-first-design/))。段階の数そのものに標準はなく、3段階から7段階まで流派がある ([Game Dev Foundry](https://rikukat.github.io/game-dev-foundry/StagesOfGameDevelopment.html))。それでも、3つを並べると次の7段階に無理なく対応する。

| 統一フェーズ | アニメ動画 | ゲーム | Webサイト | 出口の承認ゲート |
|---|---|---|---|---|
| 1 企画 | 企画・ログライン・台本 | コンセプト・1枚企画書 | 目的・ターゲット・成功指標 | SPEC.md承認 |
| 2 設計 | キャラ表・基準立ち絵・美術ボード、2D/2.5D/3Dの決定 | 技術選定・公開先・CLAUDE.md | サイトマップ・コンテンツモデル | 基準の凍結 |
| 3 プロトタイプ | VOICEVOX音声入りVコン | 捨てプロトタイプ | テキストワイヤー・モック | 尺ロック／面白さ判定／構成承認 |
| 4 素材制作 | 表情差分・背景・口パク素材 | スタイル確定 → 縦切り → 量産 | 実コピー・KV・デザイントークン | 素材の一括チェック |
| 5 組み立て | Remotion/Blenderで合成・カメラ | 実装（アルファ） | コンポーネント → ページ | 通しで再生・プレイ・閲覧できる |
| 6 レビュー | DaVinciで編集・MA | ベータ・QA・自動テスト | レスポンシブ・a11y・SEO・CWV | 最終承認 |
| 7 公開 | 書き出し・配信・クレジット | ストア・AI開示・リリース | デプロイ・計測 | 公開判断 |

この表を貫く依存関係は3つある。**「基準 → 差分」**（基準立ち絵やスタイルガイドを凍結する前に差分を量産しない）、**「中身 → 器」**（台本・音声が尺を決め、コンテンツがレイアウトを決める）、**「検証 → 量産」**（尺・面白さ・構成を人が承認するまで素材を量産しない）。商業アニメでも、レイアウトは監督と作画監督のチェックを受けてから清書に進む ([imitsu](https://imitsu.jp/matome/movie/animation-production-period))。つまり「量産の直前にゲートを置く」のは業界の慣行そのものだ。AIで実装と素材のコストが大きく下がった今、ボトルネックは「何を作るか」と「どう見せるか」を決める工程に移った。そのため、この順序を守る価値はむしろ上がっている。2D・2.5D・3Dの選択は設計フェーズで下す決定とし、選んだ時点で素材制作と組み立てで使う道具の組み合わせ（工程テンプレート）を切り替える、と考えると整理しやすい。

## アニメ動画は「音声先行のVコン」で尺を固めてから描く

アニメ動画で最も効く一手は、**本制作の前にアニマティック（Vコン）で尺をロックすること**である。尺の修正はアニマティックの段階なら「数日ではなく数分」で済み、承認されたアニマティックの尺がそのまま編集とアニメーションの基準になる ([Boords](https://boords.com/animatic/how-to-make-an-animatic))。仮音声はこの尺ロックに必須で、リップシンクと感情表現の参照にもなる ([Binus University](https://animation.binus.ac.id/?p=5113))。Pixarは3Dで1キャラも動かす前に、映画全体をアニマティックとして何度も組み直す ([Celtx](https://blog.celtx.com/?p=13141))。ただし、Vコンが工数をどれだけ減らすかを数値で示した一次資料は見つからなかった。

声を先に作るか、映像を先に作るか。ここでVOICEVOXは日本の慣行をひっくり返す。日本の商業アニメは映像先行のアフレコが主流で、理由は制作スピードにある。欧米は声を先に録るプレスコ（プレレイ）が主流だ ([Filmora](https://filmora.wondershare.jp/audio-editing/difference-from-dubbing-and-athelete.html))。プレレイは脚本の確定と収録をアニメ制作の前に済ませる必要があり、リードタイムが長くなる ([ANN Answerman](https://www.animenewsnetwork.com/answerman/2017-12-11/.125115))。しかし合成音声なら収録コストはほぼゼロなので、プレレイの欠点が消え、正確な口パクと尺の確定という利点だけが残る。だから**「台本確定 → VOICEVOXで全セリフを生成 → 音声の長さから各カットの尺をClaude Codeのスクリプトで算出 → Vコン」**という音声先行の順が合理的になる。個人動画の現場ではすでにこの順が前提になっている。YMM4ではセリフを入力するとVOICEVOXの音声がタイムラインに置かれ、口パクが音声に連動する ([vip-jikkyo](https://vip-jikkyo.net/ymm4-lip-sync-blink))。例外は、人間の声優や自分の声を後から入れる場合だ。そのときはVOICEVOXをタイミング確認用の仮音声に限定し、細かなリップシンクは本番音声が届いてから作る。仮音声でリップシンクまで作り込むのは悪手で、本番の演技は大きく変わるからである ([Packt](https://subscription.packtpub.com/book/game-development/9781118877166/39/ch39lvl1sec64/finding-your-voice))。

もう一つの軸はキャラクターの一貫性だ。商業作品の『ツインズひなひま』（2025年）は**本編の95%以上のカットでAIを支援的に使った**が、最終的な加筆修正は人の手で行っている ([AIsmiley](https://aismiley.co.jp/ai_news/ai-assists-animation-production/))。実態は、3DCGやモーキャプの連番を素材にAIで1枚ずつ変換するもので、静止画を1万〜1万5000枚使っていた。AIが常に省力化になったわけではない、と報じられている ([ITmedia](https://www.itmedia.co.jp/news/article/2506/05/1250605048/2))。個人向けの指南では、基準になる「golden reference」画像を1枚決め、絵がずれたらそこへ戻る方法が勧められている ([Dreamina](https://dreamina.capcut.com/ai-video/best-ai-animation-tools-for-creators))。50ページのAI漫画を作った個人は、同じプロンプトの繰り返しやシード固定だけでは人物の同一性を保てなかったと報告している ([DEV Community](https://dev.to/lidevtools/ai-manga-in-2026-what-i-learned-from-creating-50-pages-solo-33g3))。ここから順序の原則が出てくる。ChatGPTで作る基準立ち絵は**Vコンより前**に凍結する。Codexによる表情差分・背景の量産は、Vコンから必要アセットのリストを抽出した**後**に回す。基準立ち絵を後から変えると全差分の作り直しになり、Vコン前に差分を量産すると、使わない差分と足りない差分が同時に出るからだ。

3つのスタイルの違いは「設計」と「組み立て」に何が挟まるかにある。3DCGでは、プリプロの後にモデリング → テクスチャ → リギング → アニメーション → ライティングが続く ([Tripo](https://www.tripo3d.ai/ja/blog/3d-animation-pipeline))。Blender Studioはprevisを仮のジオメトリと仮リグで作り、承認されてから本番アセットでショットを組み直す（レイアウト）。ライティングはレイアウトの後に並行して始める ([Blender Studio](https://studio.blender.org/projects/gold/production-log/266/))。VRoidで作ったモデルはVRMで書き出してBlenderに取り込める ([GameFromScratch](https://gamefromscratch.com/easy-anime-character-creation-with-vroid-studio-and-blender/))。

| スタイル | 推奨手順（【】は人の承認ゲート） | 順序の要点 |
|---|---|---|
| 2D（立ち絵モーションコミック） | 企画 → 台本【】→ キャラ表・基準立ち絵（ChatGPT）【凍結】→ VOICEVOX全セリフ → Vコン【尺ロック】→ アセットリスト抽出 → 表情差分・背景（Codex）【一括チェック】→ 口パク・瞬きのレイヤー化 → Remotionで合成・カメラ【ラッシュ】→ Resolve Studioで編集・BGM・SE・MA【最終】 | 差分の量産はVコンの後。口パクにはレイヤー分けした立ち絵が要る |
| 2.5D（3D空間に板ポリの立ち絵） | 2Dの手順のVコン直後に「Blender/Unityでカメラと奥行きを配置するレイアウト」を挟む | 前景・中景・背景のレイヤー分けを設計段階で決める。後から分けると再生成になる |
| 3D（VRoidトゥーン） | 企画 → 台本 → キャラデザ（ChatGPT）→ VRoidモデル → VRMでBlenderへ → リグ・表情シェイプ・トゥーンシェーダー【ルック凍結】→ VOICEVOX → Vコン/previs（仮リグ可）【尺ロック】→ 本番レイアウト → アニメーション（音素から口パク）→ ライティング（並行）→ レンダー → Resolve Studioで編集・MA | ルックとリグはレイアウトより前に凍結する。表情シェイプを後から足すとアニメーションのやり直しになる |

2Dの合成をRemotionに任せるのは、コードで尺とカメラを管理できるからだ。Remotionは個人と3人以下の組織なら無料で、有料版との機能差はない ([Remotion License FAQ](https://www.remotion.dev/docs/license/faq))。最終編集をDaVinci Resolve **Studio**にする意味も大きい。**Resolve 21ではPython scripting APIがStudio限定になった** ([Videomaker](https://www.videomaker.com/reviews/software/davinci-resolve-21-review-blackmagic-turns-its-editor-into-a-full-creative-hub/))。裏を返せば、Studioを持っていれば、Claude Codeがタイムラインの組み立てや書き出しをスクリプトで自動化できる。映像作品の3Dの主軸は、工程が少ないBlenderで完結させるのが基本になる。Unity（公式のUnity Toon ShaderはBuilt-in/URP/HDRPのすべてで動く）は、ゲームと素材を共用したいときやTimelineでリアルタイム映像を作るときに選ぶ ([Unity Toon Shader docs](https://docs.unity3d.com/Packages/com.unity.toonshader@0.13/manual/index.html))。音素タイミングからブレンドシェイプを動かす手順は理屈の上では自然だが、VOICEVOXエンジンの音素出力をリップシンクに使う公式ドキュメントは確認できていない。

## ゲームは「面白い」と判定されるまでアートを凍結しない

ゲームで最も繰り返し語られる原則は、**面白さが確認される前にバーティカルスライスや本番素材に手を出さない**ことだ。プロトタイプで「核メカニクスが面白いか」を証明し、そのあとスライスで「完成品らしく見せられるか」を証明する ([Bugnet](https://bugnet.io/blog/vertical-slice-vs-prototype-what-to-build-first))。これに対しUnityは、見た目が硬い仮アートだとプレイテスターは操作感まで硬く感じる、と反論している ([Unity Blog](https://unity.com/blog/placeholder-asset-problem))。両方を満たす解は、**プロト段階ではChatGPTやCodexで「それっぽい」仮立ち絵を数分で作り、本番のスタイルガイドは面白さの判定を通過してから凍結する**ことだ。推奨手順は次のとおり。1枚企画書 → 技術選定と公開先の決定（容量やAI開示の要件が変わるので早く決める）→ CLAUDE.md → 捨てプロトタイプ【人が遊んで面白さを判定】→ アートスタイルとキャラ設定シートの凍結 → バーティカルスライス【外部プレイテスト】→ 量産 → QA → ストアページとAI開示 → リリース。ゲームジャム規模なら、スライスと量産を一つにまとめてよい。

この順序は、AIエージェントが得意なことと苦手なことにも合っている。Classmethodの検証では、Claude CodeはUnity MCP経由で2Dの弾幕処理を約7.5分で作り、初回の出力で動いた。Playモードの開始と停止、ログやスクリーンショットの取得で自分を修正するループも回し、7テスト中5件の問題を自力で直した。ところが**部屋のレイアウトロジックだけを確認し、プレイヤーが実際に部屋の間を移動できるかは確かめず、出入口の通行バグを見逃した** ([Classmethod](https://dev.classmethod.jp/en/articles/unity-mcp-claude-code-2d-game-verification/))。3Dのテンプレート改造では、マテリアルの不統一やライティングの破綻が課題として残り、AIだけで完結させるのは難しいという結論だった ([Classmethod](https://dev.classmethod.jp/articles/unity-mcp-tps-game-claude-code-modification/))。だから、人の通しプレイと「挙動を確かめる」自動テストは省けない。テストを入れるのはスライスに着手した時点が費用対効果が高い。UnityならPlayModeテストをバッチで実行してXMLの結果を正とし ([Tessl](https://tessl.io/registry/testland/unity-test-framework/files))、GodotならGUTをヘッドレスで回す ([GitHub bitwes/Gut](https://github.com/bitwes/Gut))。プロトタイプの段階では「遊ぶ→直す」のループのほうが、事前に全部仕様化するより10倍生産的だったという報告がある ([gonzoml](https://gonzoml.substack.com/p/how-we-built-a-full-browser-game))。仕様とテストで固めるのはスライス以降でよい。

2D/2.5D/3Dの違いはエンジン選択に表れる。ノベルならテキストベースで編集しやすいTyranoScriptかRen'Pyを選ぶ。2DならUnityかGodot。VRoidキャラを流用する2.5D/3DならVRM関連のライブラリが豊富なUnityがよい。AI連携の成熟度で見ると、Unityは**Claude Code向けの公式プラグイン**（スキル、Unity CLI、Unity MCPサーバー）を出している ([Unity Blog](https://unity.com/ja/blog/unity-plugin-for-claude-code))。Unrealの公式MCPはUE 5.8に同梱されたものの、まだ**Experimental**扱いだ ([Epic](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor))。個人の小規模作でUnrealを選ぶ優先度は低い。注意すべき点として、Unityは2026年6月30日の規約改訂（17.2項）で、AIエージェントとMCPの接続を自社指定の枠組みに限ると読める条文を加えた。サポートは「ローカル完結の連携には適用しない」と説明したと報じられているが、報道の間で食い違いがある ([AUTOMATON](https://automaton-media.com/articles/newsjp/20260701-452836/))。公式プラグインを使うのが最も安全だ。素材は、Codex CLIが同梱する`$imagegen`（gpt-image-2）で生成する ([Daniel Vaughan](https://codex.danielvaughan.com/2026/06/04/codex-cli-visual-workflows-image-input-gpt-image-2-generation-asset-pipelines-v0137/))。被写体にないクロマキー色の背景で出力し、切り抜き・分割・検証はスクリプトで決定論的に行う ([skillsmp](https://skillsmp.com/skills/zeveck-imagegen2-codex-skills-imagegen2-skill-md))。gpt-image-2のスプライトシートは、空間と時間の一貫性がまだ弱い ([OpenAI Community](https://community.openai.com/t/developing-sprite-sheets-with-gpt-image-2/1379831?page=2))。歩行アニメなどの連番は人の検品を前提にする。

公開の段階では、AI開示の線引きが手順を左右する。Steamは2026年1月の改訂で、**開発効率化のためのツール（コーディング支援など）は開示の対象外**で、**プレイヤーが消費するAI生成コンテンツは開示が必須**だと明確にした ([PC Gamer](https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/))。Claude CodeやCodexでコードを書いたことは開示不要と読める。一方、ChatGPTやCodexで作った立ち絵・背景、VOICEVOXの音声は、事前生成コンテンツとして開示するのが安全だ。Steamの登録料は1作品100ドルで、売上1,000ドルで回収できる ([Steamworks](https://partner.steamgames.com/doc/gettingstarted/appfee?l=japanese))。そこで、どの素材をどのAIで作ったかを記録する台帳（asset manifest）を、制作の初日からClaude Codeに更新させておくとよい。開示フォームの記入とクレジット表記が、台帳の書き出しだけで済む。

## Webサイトは「載せるもの」を決めてから、トークン → コンポーネントの順で組む

Webの手順は、コンテンツモデル（何をどの単位で載せるか）を、ワイヤーフレーム、デザイン、開発、さらにはコピーライティングよりも前に置く ([Balsamiq](https://balsamiq.com/learn/articles/wireframes-content-modeling/))。ワイヤーにはlorem ipsumではなく実際の文言を使う ([Adobe Blog](https://blog.adobe.com/en/publish/2022/01/27/using-real-content-in-wireframes-prototypes))。ただし、骨組みができた時点でコピーがそろっていればよいという幅のある意見もある ([Zoho](https://www.zoho.com/sites/articles/content-at-core-of-design-sitemap.html))。最終稿までそろえる必要はなく、実物に近い長さの仮文で足りる。AIで作る場合の推奨手順は次のとおり。目的とホスティングの制約を1枚にまとめる → サイトマップとコンテンツモデル（News、Character、Trailer、Storeなど）→ 素材の棚卸し（KV・ロゴ・基準立ち絵はデザインを縛るので先に確定）→ テキストワイヤー【構成承認】→ デザイントークンとスタイルガイドページ【見た目承認】→ コンポーネント、ページの順に実装【スクリーンショット承認】→ 品質パス【公開前チェック】→ デプロイと計測。

AIエージェントでの実践は、プランモードで方針に合意し、トークン（tailwind.configやglobals.css）を先に作り、コンポーネントを1つずつ組んでスクリーンショットで反復する、という形に収れんしている ([implicator.ai](https://www.implicator.ai/how-to-build-professional-web-designs-using-claude-code/)、[Builder.io](https://www.builder.io/blog/claude-code-for-designers))。トークンを最初からセマンティックに定義しておけば、ダークモードはほぼ無償で付く。後から入れるとハードコードした値の書き換えが要る ([designproject.io](https://designproject.io/blog/claude-code-designer-workflow/))。Playwright MCPで複数のビューポートを撮り、Claude自身に描画結果を批評させるループも定着している ([Builder.io](https://www.builder.io/blog/playwright-mcp-server-claude-code))。モデルは「分布の中心」にある無難な見た目に寄りがちだ。これを避けるには、Anthropic公式のfrontend-designスキルで、ありきたりなフォントや紫グラデーションを外させる ([claude.com](https://claude.com/resources/articles/improving-frontend-design-through-skills))。Claude CodeとCodex CLIを併用するなら、AGENTS.mdを正本にしてCLAUDE.mdをシンボリックリンクにすれば、ルールの二重管理を避けられる ([DEV](https://dev.to/takashimatsuyama/ending-the-claudemd-agentsmd-copilot-instructionsmd-sprawl-declare-one-source-verify-the-1gbb))。

技術的な既定解は**Astroの静的出力＋Cloudflare**だ。CloudflareはAstroの開発元を2026年1月に買収している ([Cloudflare](https://www.cloudflare.com/press/press-releases/2026/cloudflare-acquires-astro-to-accelerate-the-future-of-high-performance-web-development/))。作品の宣伝・販売サイトは商用と見なされやすく、**Vercel Hobbyは非商用限定** ([Vercel](https://vercel.com/docs/plans/hobby))、GitHub Pagesは商取引が主目的のサイトに使えない ([GitHub Docs](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits))。Netlifyの無料枠は月300クレジットで、本番デプロイは1回15クレジットかかる ([Netlify](https://netlify.com/pricing))。AIで頻繁に本番デプロイする運用だと、月20回で止まる計算になる。品質目標は、Core Web VitalsのLCP 2.5秒以下、INP 200ms以下、CLS 0.1以下だ ([web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds))。画像サイズの指定や動画の遅延読み込みは、後付けではなくコンポーネント設計の段階で決めておく。

アニメやゲームの宣伝サイトに固有の事情が、手順の位置づけを変える。公式アニメサイトは、ティザービジュアル・ティザーPV・メインスタッフを同時に公開し ([anime.eiga.com](https://anime.eiga.com/news/101689))、キャラクター設定を順に解禁していく段階公開型が定番だ ([Gamer](https://www.gamer.ne.jp/news/201810050087/))。つまりWebサイトは、アニメやゲームの素材（KV、トレーラー、キャラ設定）を受け取る**下流の制作物**であり、NewsとCharacterを差分で追加しやすい構造にしておく必要がある。一つの作品世界でアニメ・ゲーム・サイトの3つを作るなら、順番はこうなる（推論）。キャラ基準をまず凍結し、アニメのVコンかゲームのプロトを進め、KVとティザーができた時点でサイトをティザー公開し、本編の完成に合わせて段階的に更新する。トレーラーはRemotionのPlayerを埋め込まず、事前にレンダリングしたMP4（poster画像付き）で載せるのが軽い。Unity WebGLのゲームを載せるなら、`Content-Encoding`と`application/wasm`のヘッダ設定が必要になる ([Unity Docs](https://docs.unity.com/en-us/engine/current/manual/platform-specific/webgl/building-distribution/deploying))。Cloudflare Pagesは1ファイル25 MiBが上限なので ([CF Pages limits](https://developers.cloudflare.com/pages/platform/limits/))、ゲームは別ページに隔離する。クレジットには「VOICEVOX:キャラ名」の表記が必要だ ([crystal-method](https://crystal-method.com/blog/voicevox-commercial/))。AI利用の開示は日本では法的義務ではないが、2026年8月に政府の知財本部が透明性に関するプリンシプル・コードを公表した ([カレントアウェアネス](https://current.ndl.go.jp/car/284024))。FAQかCreditsにAIの利用範囲を書いておくのが妥当だ。

## 人の判断は「量産の直前」と「公開の直前」に集める

AIが作業の大半を担うほど、人の役割は「作る」から「通す・止める」に変わる。各制作物のゲートを並べると次のようになる。

| ゲート | アニメ動画 | ゲーム | Webサイト | 判断材料（AIに用意させる証拠） |
|---|---|---|---|---|
| G1 企画承認 | ログライン・台本 | 1枚企画書 | 目的・サイトマップ | SPEC.md |
| G2 基準の凍結 | キャラ表・基準立ち絵・（3Dは）ルックとリグ | アートスタイル・キャラ設定シート | KV・デザイントークン・`/styleguide` | 候補の並列比較 |
| G3 プロトの判定 | Vコンで尺ロック（最重要） | 人が遊んで面白さを判定 | テキストワイヤー | 再生できる動画／遊べるビルド／ワイヤー |
| G4 量産品の一括検品 | 表情差分・背景をgolden referenceと並べる | スライスの外部プレイテスト、素材の画風 | 主要ページのスクショ（375/768/1440px） | 比較シート・スクショ |
| G5 通し確認 | 合成後のラッシュ | 通しプレイ（到達できるか、クリアできるか） | 全ページ巡回 | 通し動画・テスト結果 |
| G6 最終承認 | MA後の最終チェック | ベータの品質 | Lighthouse・a11y・OGP・リンク切れ | 計測値・チェックリスト |
| G7 公開判断 | クレジット・AI開示 | ストアのAI開示・権利 | 権利表記・AI開示 | asset manifest |

ゲートの外側では、AI自身にループを閉じさせるのが公式の推奨だ。テスト、ビルドの終了コード、lint、スクリーンショットなど**合否が返るチェックを渡し、完了報告には証拠を求める**。そして「必ず守らせたいルール」は、CLAUDE.mdに強調して書くのではなく、hookや拒否ルールで強制する。CLAUDE.mdの行を強調しても守られないなら、それはhookにすべきというサインだとされる ([Claude Code Best practices](https://code.claude.com/docs/en/best-practices))。たとえばStop hookで終了コード2を返せば、型チェックが通るまでClaudeの終了をブロックできる。無人で走らせる前には5つの問いに答えておく。完了の定義、自己検証の手段、触れてよい範囲、停止条件（`--max-turns`や`--max-budget-usd`）、成果物の行き先と承認者である ([Best practices](https://code.claude.com/docs/en/best-practices))。レビューをサブエージェントに任せるときは、diffをSPEC.mdと照合させ、スタイルは無視させる。そうしないと、レビュアーは必ず何かを見つけ、不要な抽象化が増える ([Best practices](https://code.claude.com/docs/en/best-practices))。逆に、AIに委ねてはいけない判断ははっきりしている。面白さ、キャラクターと画風の一貫性、3Dのライティングとマテリアル、実際に通れるか、そして権利とAI開示の5つだ。

## AIの使い分けは「監督1・絵2・声1」、effortは手戻りの重さで選ぶ

役割分担は、各ツールの「再現性」で決めるとぶれない。Claude Codeはコードとスクリプトを書く監督で、画像は作らない。ChatGPTとCodexは絵を作るが、出力は毎回揺れる。VOICEVOX、Remotion、Blender、エンジン、Resolve Studioは、同じ入力から同じ出力を出す決定論的な道具だ。揺れる生成は「基準づくり」と「差分の量産」に閉じ込め、残りはすべて決定論的なスクリプトに寄せる。これがこの組み合わせの設計思想になる。

| ツール | 主な担当フェーズ | 担当すること | 注意点 |
|---|---|---|---|
| Claude Code | 全フェーズ（監督） | SPEC.mdのインタビュー、タスク分解、各ツールへの発注スクリプト、実装、統合、仕様照合レビュー、asset manifestの更新 | SPEC.mdができたら新しいセッションで実装する ([Best practices](https://code.claude.com/docs/en/best-practices)) |
| ChatGPT | 設計 | キャラデザの探索、基準立ち絵、美術ボードの候補（人が選んで凍結） | プラン別の画像生成上限は公式で未確認 |
| Codex CLI | 素材制作 | `$imagegen`による表情差分・背景・スプライトの一括生成。別の視点のレビュアー役（推論） | 画像ターンは利用枠を3〜5倍速く消費 ([Daniel Vaughan](https://codex.danielvaughan.com/2026/04/27/codex-cli-image-generation-gpt-image-2-visual-development-workflows/)) |
| VOICEVOX | プロトタイプ〜素材制作 | 全セリフの生成、尺の決定 | キャラごとのクレジット表記と禁止用途 |
| Remotion | プロトタイプ・組み立て（2D） | Vコン、合成、カメラ、字幕 | 個人は無料 |
| Blender | 設計〜組み立て（2.5D/3D） | レイアウト、トゥーン、レンダー | MCPのセッションはトークン消費が重い |
| Unity / Unreal | ゲームの全工程、リアルタイム映像 | 実装、PlayModeテスト | Unityは公式プラグインを使う。Unreal MCPはExperimental |
| DaVinci Resolve Studio | レビュー・公開 | 最終編集、カラー、MA、書き出し（Python APIで自動化） | APIはStudio限定 |

effortは「間違えたときの手戻りの重さ」で選ぶ。Claude Codeでは、Opus 5.5を含む各モデルの**既定effortはmedium**で、範囲の明確な日常の開発には十分とされる。high/xhighに上げるのは、見落としやすいケースが成否を分けるとき（他人が書いたコードのバグ、不安定なテスト、スキーマ変更）だ。lowに下げるのは、毎回結果を見ながら素早く往復するとき（ブレスト、初稿、数ファイルのリネーム）。maxは無人で取り組ませる難問向けで、普通のタスクでは考えすぎてコストが増え、highより良くならないこともある ([Best practices](https://code.claude.com/docs/en/best-practices))。APIのドキュメントは、xhighを30分を超える長時間のエージェント作業向け、lowを単純なサブエージェント向けとしている ([Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/effort))。モデルは、ほとんどのコーディングを既定のOpus 5.5に任せ、定型作業はSonnet、単純なサブエージェントはHaikuに回す ([Best practices](https://code.claude.com/docs/en/best-practices))。ただし、Haikuをlowで動かすと、長いエージェントプロンプトでチェックを飛ばしやすくなる ([Effort](https://platform.claude.com/docs/en/build-with-claude/effort))。検品役にはHaikuを使わない。会話の途中でトップレベルのeffortを変えるとプロンプトキャッシュが無効になることがあるので、effortはセッションかメッセージ単位で固定する。Codexでは`model_reasoning_effort`（minimal〜xhigh。受け付ける値はCLIのバージョンによる）をconfig.tomlのプロファイルで固定できる ([Codex Advanced Configuration](https://developers.openai.com/codex/config-advanced))。非査読のベンチマークでは、GPT-5.5のスコアがlow 40.89、medium 45.52、high 52.38と上がった ([SlackBench](https://arxiv.org/pdf/2611.05512))。画像差分の量産に向くeffortの公式指針は見つからなかった。

| 作業の種類 | Claude Code | Codex CLI |
|---|---|---|
| ブレスト・台本の初稿・コピー案 | low | — |
| 通常の実装、発注スクリプト、素材の一括発注 | medium（既定） | medium（画像バッチのプロファイル） |
| 統合、難しいバグ、SPECとの最終照合、3Dのシーン修正 | high / xhigh | high（レビュアー役） |
| 長時間の無人実行（夜間の一括レンダー監督など） | xhigh、停止条件を必ず付ける | — |
| 単純なファイル整理・検索のサブエージェント | Haiku（検品役には使わない） | — |

利用枠の管理は、ツールごとに「何が共通の枠を減らすか」を知ることから始まる。Claude Codeの割り当ては**5時間のローリング窓と週次の窓**で回復し、Claudeのチャットとも共有される。セッションや週次の上限は`/model`で切り替えても回復しないが、モデル別の上限ならモデルを替えて作業を続けられる ([Manage costs effectively](https://code.claude.com/docs/en/costs.md))。`/usage`では、プランの使用量に加え、skill、サブエージェント、MCPごとの消費割合と改善提案が見られる。消費を押し上げるのは、長いコンテキスト、約1時間で切れるキャッシュのミス、`/loop`、サブエージェント、そして`/compact`そのものだ。Agent teamsは通常の約7倍のトークンを使う ([Manage costs effectively](https://code.claude.com/docs/en/costs.md))。BlenderをMCPで操作すると重く、ドーナツ1個のモデリングで$200/月プランの枠の60%を使ったという報告もある ([MindStudio](https://www.mindstudio.ai/blog/claude-blender-mcp-60-percent-tokens-donut-test-results))。CodexはChatGPTの他の機能とクレジットプールを共有し、残量は`/status`で確かめる ([OpenAI Help](https://help.openai.com/en/articles/11369540-codex-usage-limits))。実務上の手は三つある。第一に、量産は`claude -p`や`codex exec`のスクリプトにして、**まず3件で試してからプロンプトを直し、全件を流す** ([Best practices](https://code.claude.com/docs/en/best-practices))。第二に、画像の大量生成は週次枠に余裕のある時間帯にまとめる。第三に、Blenderの操作は会話で探らず、生成したスクリプトをファイルに保存して再実行する。なお、MaxとUltraへの改名や5時間上限の撤廃については二次情報しかなく、Anthropicの一次情報では確認できていない。

## ダッシュボードは「次に人がやること」と「残りの枠」を最上段に置く

映像・アニメ系の制作管理ツールには、共通の画面がそろっている。Kitsuの既定ステータスは**To Do・WIP・承認待ち・リテイク・完了の5つ**だ。レビューはプレイリストで行い、2つのタスクを並べて比較したり、動画に直接描き込んだりでき、承認かリテイクをその場で付けられる ([Kitsu Playlists](https://www.mintlify.com/cgwire/kitsu/features/playlists))。Blender Studioも自社のパイプラインでKitsuを使っている ([Blender Studio](https://studio.blender.org/tools/user-guide/kitsu))。Autodesk Flow Production Tracking（旧ShotGrid）は、ショットとアセットの追跡、バーンダウン、プレイリストまで備える ([Autodesk](https://www.autodesk.com/products/flow-production-tracking/features))。ただし、プロジェクトごとに構築・保守する専任者の求人が出るほど運用が重い ([Greenhouse](https://job-boards.greenhouse.io/swayboxstudios/jobs/4001208009))。ゲーム向けのHacknplanは、分野別のカンバンと「生きた設計ドキュメント」をつないでいる ([HacknPlan](https://hacknplan.com/features/boards))。一方で「story・task・design itemの区別が分かりにくい」という不満もある ([Capterra](https://www.capterra.com/p/170907/HacknPlan/))。個人のマルチAI制作に持ち込むべきなのは、Kitsuの5状態とプレイリスト、Hacknplanの「仕様と作業の連結」だ。Flow PTの設定の重さとエンティティの種類の多さは持ち込まない。

ダッシュボードUXの定説は、ひと目で状況がわかること、上位の指標を**4〜6個**に絞ること、詳細は段階的開示でドリルダウンに回すことだ ([UX Pilot](https://uxpilot.ai/blogs/dashboard-design-principles)、[IxDF](https://ixdf.org/literature/topics/progressive-disclosure))。ただし、これらはNN/gの一次記事ではなく第三者の推奨である。ダークUIは、AppleのHIGが言う「コンテンツを際立たせ、UIを背景に退かせる」慣習に合う。BlenderやResolveとも揃う。「暗い背景だと色を正確に判断できる」という主張はベンダーのものなので、テキストのコントラスト比4.5:1以上とライトテーマへの切り替えは確保しておく ([LogRocket](https://blog.logrocket.com/ux-design/dark-mode-ui-design-best-practices-and-examples/))。この2つの知見と、ここまでの手順論を重ねると、表示すべきものは次のようになる。

| 階層 | 表示要素 | 中身 | 根拠 |
|---|---|---|---|
| 最上段 | ①承認待ちキュー | G1〜G7のうち人の判断を待つもの。比較対象（golden reference、SPEC、前のバージョン）と並べて承認／リテイク | Kitsuの承認待ちとプレイリスト。人が最終決定する原則 |
| 最上段 | ②現在フェーズとゲート条件 | 7段階のどこにいるか、次のゲートの合格条件と未達項目 | ゲームのマイルストーン承認 |
| 最上段 | ③実行中・待機中のAIジョブ | ツール、model/effort、経過時間、停止条件、バックグラウンドの`/loop`やサブエージェント | `claude agents`の一覧ビューが先例 |
| 最上段 | ④利用枠メーター | Claudeの5時間窓・週次・モデル別、Codex/ChatGPTの残量。手入力かCLI出力の取り込み | `/usage`と`/status`。公開APIで自動取得できるかは未確認 |
| 2段目 | 工程マトリクス | 行＝ショット／アセット／ページ／ステージ、列＝工程、セル＝5状態の色＋文字ラベル＋担当ツール＋model/effort | Kitsu・Flow PTの標準形 |
| 2段目 | 工程テンプレート切替 | アニメ2D/2.5D/3D、ゲーム、Webで列（工程）とツールの組み合わせを切り替え | 設計フェーズの決定 |
| ドリルダウン | タスクカード | `prompts/`・`scripts/`にある再現可能な発注内容、完了定義・検証・範囲・停止・承認者の5項目 | Claude Codeの無人実行5問 |
| ドリルダウン | ツール設定プリセット | 作業種別ごとの既定model/effort | effortの公式指針 |
| ドリルダウン | asset manifest | 素材ごとの生成ツール、プロンプトのファイル、承認者、AI開示の区分、クレジット | Steam/itch.ioの開示、VOICEVOXのクレジット |

設計で大事なのは、最上段を進捗のガントチャートにしないことだ。AIが並列で素材を出す制作では、律速になるのは人の承認と利用枠の残りであって、作業時間ではない。だから「人が今日見るべき束」と「今日あとどれだけ回せるか」を最初に見せる。全体のフェーズ（マクロ）とショット単位のステータス（ミクロ）を2層に分ければ、制作全体の見通しと個々の差し戻しを両方追える。生成画像や音声はGit LFSで管理し、`.gitattributes`はエンジンの素材を入れる前にコミットしておく ([Outlook Respawn](https://respawn.outlookindia.com/gaming/gaming-guides/how-to-use-git-and-version-control-for-game-projects))。そうしておけば、ダッシュボードの各セルを特定のコミットと承認記録に結びつけられる。並列作業は`claude -w`のworktreeで分ける ([Best practices](https://code.claude.com/docs/en/best-practices))。

## Conclusion

この調査でいちばん大きく見方が変わったのは、AI前提の制作では工程表の重心が「作業」から「決定」に移るという点だ。描く、組む、書き出すコストが下がるほど、価値は手戻りを生む決定をどの順で凍結するかに集まる。決定とは、キャラの基準、尺、面白さ、載せる中身の4つである。VOICEVOXは日本の商業アニメのアフレコ慣行を逆転させ、個人制作を「声が先、絵が後」の欧米型にする。同じ理屈で、ゲームでは面白さの判定、Webではコンテンツモデルが「声」の役を果たす。3つの制作物が一つの手順書と一つのダッシュボードで回せるのはこのためだ。ダッシュボードの本質も、ガントチャートではなく「承認キュー＋利用枠メーター」にある。

残る不確実性もはっきりしている。Vコンによる工数削減、音声先行の効果、AIエージェントでの手戻り率を測った定量データはなく、ここでの工程順は慣行と公式ガイドからの推論だ。ChatGPTとCodexのプラン別の上限値、VOICEVOXの音素出力をリップシンクに使う公式の手順、Unity規約17.2項の正式な解釈、Claudeのプラン改名は、どれも一次情報で確認できていない。制作を始める前に公式ページで確かめてほしい。最初の一本としては、30秒・1キャラ・6ショット程度の2D短編を作り、7つのゲートとダッシュボードの4つのタイルが実際に回るかを試すのがよい ([Elser AI](https://www.elser.ai/ja/blog/how-to-make-a-30-second-anime-short-with-ai-a-practical-beginner-workflow))。そこで得たスクリプトとプリセットを、ゲームとサイトに流用するのが最もリスクの小さい順序である。

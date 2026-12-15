# アニメ制作パイプラインの無料周辺ツールと、Claudeと組み合わせる無料AI生成ツール（2026年12月時点の調査メモ）

> 調査日: 2026-12-15。対象読者は日本語話者。
> **調査環境の制約:** このセッションのネットワーク設定では、voicevox.hiroshiba.jp（VOICEVOX公式規約）、book.st-hakky.com、hashout.jp の取得が名前解決エラーで失敗しました。そのため、VOICEVOXの規約は公式本文ではなく、二次情報（wiki・ブログ）で確認しています。公式規約の本文を参照するには、これらのホストをセッションのネットワーク設定で許可する必要があります。
> 多くの数値・規約はブログや検索要約経由の情報です。「一次情報」と書いたもの以外は、レポートに記載する前に公式ページで確認してください。

## Q1. 音声合成（VOICEVOX / COEIROINK / AivisSpeech / Style-Bert-VITS2）の品質・クレジット・評判

### Takeaway
どのツールも本体は無料で、商用利用も可能です。ただし、実際に守るべき条件（クレジット表記、収益化の可否、禁止用途）は**キャラクターや音声モデルごとの規約**で決まり、ここが落とし穴になります。VOICEVOXは「VOICEVOX:キャラ名」のクレジット表記が基本です。AivisSpeechはモデルのライセンス（ACMLかACML-NCか）次第です。Style-Bert-VITS2は自然さの評価が最も高い一方、開発停滞気味という指摘とAGPLライセンスの点に注意が必要です。

### Cited Findings
- **VOICEVOX:** 個別キャラクター音源の規約では、商用・非商用とも利用可能で、「VOICEVOX:ずんだもん」形式のクレジット表記が求められます。表記場所は、動画なら説明欄や動画内など視聴者が気づける場所です — [VOICEVOX wiki（東北きりたん等の規約ページ）](https://wikiwiki.jp/voicevox/%E6%9D%B1%E5%8C%97%E3%81%8D%E3%82%8A%E3%81%9F%E3%82%93)、[crystal-method: VOICEVOX商用](https://crystal-method.com/blog/voicevox-commercial/)
- **VOICEVOX:** 「VOICEVOX全体の規約」と「キャラごとの規約」は別物で、両方の確認が必要です。キャラクターごとに禁止事項が異なり、例えばずんだもんは政治・宗教目的での利用が不可、成人向け表現は原則不可と整理されています。申請の要否などは記事によって記述が食い違っています — [re-birth-ai: VOICEVOX商用ガイド](https://re-birth-ai.com/voicevox-commercial-use-credit-guide/)、[aipicks: VOICEVOX評判2026](https://aipicks.jp/mag/voicevox-reputation-review-2026)
- **AivisSpeech:** 本体は商用利用可能です。生成した音声を収益化動画や広告に使えるかは、選んだ音声モデルのライセンスで決まります。ACML 1.0は営利・非営利を問わず幅広く使えますが、ACML-NC 1.0は非営利に限られます — [issoh.co.jp 比較記事](https://www.issoh.co.jp/tech/details/10818/)、[libecity 解説](https://library.libecity.com/articles/01M894SACCD4R628YGP5BSF3AC)
- **AivisSpeech と VOICEVOX:** 2026年時点の比較記事では、AivisSpeechの方が自然さの評価が高いとされています。ただし、根拠はレビューベースで、厳密なベンチマークではありません — [crystal-method: VOICEVOX比較](https://crystal-method.com/blog/voicevox-comparison/)、[Hakky AI（取得失敗、検索要約のみ）](https://book.st-hakky.com/data-science/aivisspeech-vs-voicevox-comparison)
- **Style-Bert-VITS2:** 最新リリースはv2.7.0（2025年8月）で、ある解説記事は「開発が止まり気味」と指摘しています。コードはAGPL-3.0で、同梱モデルはそれぞれのコーパス規約に従います。一部のモデルではクレジット表記が必須です — [issoh.co.jp](https://www.issoh.co.jp/md/tech/10818)
- **Style-Bert-VITS2（学術評価）:** 2025年12月のarXiv論文では、Style-Bert-VITS2 JP Extraのキャラクター音声の自然さがMOS 4.37で、人間の録音（4.38）とほぼ同等でした。一方で計算負荷は高めです — [Comparative Evaluation of Expressive Japanese Character TTS with VITS and Style-BERT-VITS2](https://aitopics.org/doc/arxivorg:6F050E1B)
- **COEIROINK:** 本体は法人を含めて無料で商用利用可能とされていますが、規約は変更される可能性があります。音声モデルごとに個別の条件があり、クレジットが必要なモデルもあります。この情報は2024年4月時点の個人ブログです — [hitbug0 blog](https://hitbug0.github.io/posts_en/2024-04-25-CoeiroinkGUI.html)
- **COEIROINK の最新版:** 2026年3月時点の最新版はv2.13.0と紹介されています（個人ブログの記載） — [aipicks: COEIROINK使い方](https://aipicks.jp/mag/coeiroink-usage-guide)
- **各ソフトの規約一覧:** ニコニコ大百科に、ソフトウェアトーク関連の利用規約をまとめたページがあります — [ニコニコ大百科: ソフトウェアトーク関連の利用規約一覧](https://dic.nicovideo.jp/a/%E3%82%BD%E3%83%95%E3%83%88%E3%82%A6%E3%82%A7%E3%82%A2%E3%83%88%E3%83%BC%E3%82%AF%E9%96%A2%E9%80%A3%E3%81%AE%E5%88%A9%E7%94%A8%E8%A6%8F%E7%B4%84%E4%B8%80%E8%A6%A7)

### Inferences
- 個人のアニメ制作では、次の使い分けが現実的です。
  - 手軽さとキャラクター人気（ずんだもん等の認知度）を重視するなら VOICEVOX。
  - 自然な演技を重視するなら AivisSpeech（ACMLモデルを選ぶ）。
  - 自前の声やモデルを学習させたいなら Style-Bert-VITS2。
- 収益化するなら、制作前に「使用キャラ・モデル一覧とクレジット文言」を決めておくべきです。Claudeにクレジット欄の文面を作らせる運用は相性が良いと考えられます。
- 学習データや声の権利が不明確な非公式モデル（声優の声を無断で学習したRVC系モデル等）は、日本では評判リスクが高いです。ただし、今回は具体的な炎上事例の出典を確認できていません。

### Gaps
- VOICEVOX公式規約の本文（voicevox.hiroshiba.jp/term）は取得できず、最新のエンジン・キャラ規約の改定有無は未確認です。
- つくよみちゃんなど、COEIROINK主要キャラの最新クレジット規約は公式で確認できませんでした。
- AivisSpeechの最新版番号と、2026年のACML改定の有無は確認できませんでした。

## Q2. 音楽・効果音（フリー素材、無料DAW、AI音楽の無料枠）

### Takeaway
フリーBGMの定番であるDOVA-SYNDROMEは、クレジット不要・無料です。ただし、AI学習への利用は禁止されており、作曲者ごとの個別条件もあります。2026年9月に「OpenTracks」へ改名予定と報じられています。AI音楽の無料枠は商用に使えません。Sunoの無料プランは非商用のみで、Udioは2025年10月のUMGとの和解以降ダウンロードが停止しています。無料DAWについては、Cakewalk by BandLabが終了・移行期にあり、状況が流動的です。

### Cited Findings
- **DOVA-SYNDROME の基本条件:** 著作権表示や提供元クレジットは不要で、利用料もかかりません。ただし、作曲者が個別の利用条件を設定している場合があります — [DOVA-SYNDROME License usage](https://dova-s.jp/en/help/articles/license-usage/)
- **DOVA-SYNDROME の禁止事項:** AI学習への利用、作曲者の名誉・信用を損なう用途が禁止されています。個別の許諾問い合わせには応じないとしています。YouTubeでは、規約違反の利用にContent IDを含む権利主張が行われ得るとしています — [DOVA-SYNDROME License（一次）](https://dova-s.jp/EN/contents/license)
- **DOVA-SYNDROME の演奏・歌唱利用:** 2026年6月22日から、YouTube・TikTok等のSNS投稿に限り、演奏・歌唱利用の禁止が解除されました — [DOVA-SYNDROME News](https://dova-s.jp/en/news/detail/3)
- **DOVA-SYNDROME の改名:** 2026年9月15日から新名称「OpenTracks」に変更予定と記載されています（ピクシブ百科事典。改名が実施済みかは未確認） — [ピクシブ百科事典: DOVA-SYNDROME](https://dic.pixiv.net/a/DOVA-SYNDROME)
- **効果音ラボ:** 「無料、商用利用可能（一部制限あり）」と紹介されています（Filmoraの二次記事） — [Filmora: VTuber向け無料効果音](https://filmora.wondershare.jp/vtuber/best-free-sound-effect-for-virtual-youtuber.html)
- **Suno の無料プラン:** 無料プランで作った曲は非商用のみで、収益化できません。後から有料プランに加入しても、過去の曲に商用権は遡及しません — [neonmusic: Suno ownership terms](https://neonmusic.co.uk/suno-ai-music-ownership-terms-of-service)、[dev.to: Suno shifts commercial rights](https://dev.to/autonainews/suno-upgrades-ai-music-models-shifts-commercial-rights-2ka3)
- **Suno の有料プラン:** 有料プランでも、規約改定後は「商用利用権はあるが、一般に楽曲の所有者とはみなされない」という表現に変わりました — [Music in Africa: Suno adjusts ownership terms](https://www.musicinafrica.net/magazine/suno-adjusts-ai-music-ownership-terms-after-warner-music-partnership)
- **Suno と Warner の和解:** Sunoは訴訟で和解し、ライセンス契約を結びました。現行モデルは2026年の新モデル投入時に廃止され、ダウンロードは有料アカウント限定になるとされています。財務条件は非公開です — [Billboard](https://billboard.com/pro/suno-warner-music-sign-ai-licensing-deal-settle-lawsuit/)、[Rolling Stone](https://www.rollingstone.com/music/music-features/suno-warner-music-group-AI-music-settlement-lawsuit-1235472868/)
- **Udio と UMG の和解:** 2025年10月29日にUMGと和解し、全ユーザー（有料会員を含む）のダウンロード機能が停止されました。旧規約でダウンロードできたのは48時間の猶予期間のみでした — [RouteNote](https://routenote.com/blog/udio-stops-user-downloads-after-umg-deal-heres-why/)、[VCPost](https://www.vcpost.com/articles/129929/20251103/udio-users-scramble-save-creations-universal-settlement-forces-policy-shift.htm)
- **Udio の新プラットフォーム:** UMGとの新しいライセンス型プラットフォームは、2026年開始予定と発表されていました。2026年8月時点の情報でも、ヘルプ記事上でダウンロードは無効のままとされています — [Hypebeast](https://hypebeast.com/2025/10/umg-x-udio-settle-launch-licensed-ai-music-platform-in-2026)、[UMG/Udio press release](https://tools.prnewswire.com/en-us/live/20813/release/20251029EN10848)
- **Cakewalk:** BandLabは2023年に、無料の「Cakewalk by BandLab」を終了し、「Cakewalk Sonar」と「Cakewalk Next」に置き換える方針を表明しました — [MusicRadar](https://www.musicradar.com/news/free-cakewalk-daw-discontinued)、[Bedroom Producers Blog](https://bedroomproducersblog.com/2023/06/06/bandlab-cakewalk-discontinued/)
- **Cakewalk Sonar の無料枠（情報が衝突）:** Cakewalk SonarにFree Tierが導入されたとする報道があります。一方で、「新アプリはBandLab会員（有料）が必要」とする読者コメントもあり、情報が衝突しています — [GearNews: Cakewalk Sonar free](https://www.gearnews.com/cakewalk-sonar-free-daw-studio/)、[Reverb News](https://applink.reverb.com/news/cakewalk-is-back-and-now-its-free)

### Inferences
- BGM・効果音は、日本の定番フリー素材サイト（DOVA-SYNDROME / OpenTracks、魔王魂、効果音ラボ）で十分まかなえます。いずれもサイト規約と作曲者別の条件を確認する必要があります。DOVAが「AI学習禁止」を明記している点は、AIパイプラインを組む際の注意点です（素材をAIに読み込ませる・学習させる用途は不可）。
- AI音楽は「無料枠＝非商用」が実態です。AI音楽そのものへの反発も根強いため、日本のアニメ文脈では人間作曲のフリー素材を推奨する方が無難です。
- 無料DAWについて、LMMSとWaveform Freeは今回の検索で現況を確認できていません（下記Gaps）。

### Gaps
- 魔王魂（クレジット表記の要否、2026年時点の規約）と効果音ラボの詳細規約は、検索で一次情報を得られませんでした。
- DOVA-SYNDROMEのOpenTracksへの改名が実施されたかは未確認です。
- Waveform Free（Tracktion）とLMMSの2026年時点の現況は調べられていません。
- Sunoの2026年新モデル以降の無料枠の詳細と、Udioの新プラットフォームが実際に開始されたかは確認できていません。

## Q3. 動画編集・撮影（コンポジット）ツール

### Takeaway
アニメの撮影・コンポジット（エフェクト、合成、カメラワーク）に最も推せる無料ツールは、**DaVinci Resolve 無料版（内蔵のFusionページ）**です。UHD・60fpsまでの出力制限はあるものの、ノード合成が無料で使えます。ただし、Resolve 21では**Python scripting APIがStudio（有料）限定**になりました。そのため、Claudeから無料版をスクリプト操作する道は狭まっています。日本ではAviUtl2（ExEdit2）が2026年7月に正式版になり、国内での情報量と手軽さで根強い人気があります。

### Cited Findings
- **Resolve 無料版の処理品質:** Blackmagic公式によると、無料版のDaVinci Resolve 21はStudioと同じ高品質な処理を備え、無制限の解像度を扱えます — [About DaVinci Resolve 21（公式readme）](https://www.blackmagicdesign.com/us/support/content/readme/59dd4eef1f4941c29fb8dc48b33f5c87)
- **Resolve 無料版のFusion:** Fusionは無料版でも利用でき、最大画像解像度は16k×16k、ネットワークレンダリングは不可です。Fusion Studio 21.1が2026年9月にリリースされています — [CG Channel: Fusion Studio 21.1](https://www.cgchannel.com/2026/09/blackmagic-design-releases-fusion-studio-21-0/)
- **Resolve 無料版の出力制限:** 書き出しは4K（UHD）・60fpsまでで、ハードウェアアクセラレーションには制限があります — [TechRadar: Resolve 21 review](https://techradar.com/pro/software-services/davinci-resolve-21-2026-video-editing-software-review)、[DaVinci Resolve Club](https://davinciresolveclub.com/davinci-resolve-free-version-features.md)
- **Resolve 21 の Studio 限定機能:** Python scripting APIがStudio限定になりました。理由は「Python APIで無料版にStudio機能を解放するハックが使われていたため」です。Resolve Studio 21の新AIツール群は、無料版では使えません。Studioは$295です — [TechRadar](https://techradar.com/pro/software-services/davinci-resolve-21-2026-video-editing-software-review)、[Videomaker: Resolve 21 review](https://www.videomaker.com/reviews/software/davinci-resolve-21-review-blackmagic-turns-its-editor-into-a-full-creative-hub/)、[CineD: Resolve 21 final](https://www.cined.com/davinci-resolve-21-final-release-now-available-new-photo-page-expanded-ai-toolset-krokodove-in-fusion-and-wide-raw-support/)
- **Fusion と After Effects の比較:** Fusionは無料版に内蔵されていますが、ノード操作は初心者には複雑で学習曲線が急です。サードパーティのエコシステムがAfter Effectsより小さく、プリミティブから組む場面が多くなります — [InVideo FAQ: Fusion vs After Effects](https://invideo.io/faq/davinci-resolve-fusion-vs-after-effects-for-motion/)、[CyberLink: AE代替無料ソフト](https://jp.cyberlink.com/blog/video-effects/257/best-free-after-effects-alternative)
- **AviUtl2:** 2026年7月7日公開のv2.0.54でベータ版を卒業し、正式版になりました（初公開から1年）。本体と拡張編集を統合し、ゼロから作り直したものです。動作要件は64bit Windows 10以降、AVX2対応CPU、DirectX 11.3以上、ROV対応GPUです。無料です — [窓の杜](https://forest.watch.impress.co.jp/docs/news/2123628.html)、[GIGAZINE（ベータ公開時）](https://www.gigazine.net/news/20250708-aviutl-exedit2-beta1/)
- **AviUtl の短所:** 無料で拡張性が高い一方、テンプレートがなく、細かい編集が手間になるという指摘があります — [CyberLink](https://jp.cyberlink.com/blog/video-effects/257/best-free-after-effects-alternative)
- **Natron:** 2018年に支援機関が手を引いて「衰退」が報じられ、2019年に開発継続が報じられました。2026年の動向を示す情報は見つかりませんでした — [Libre Arts: The demise of Natron (2018)](https://librearts.org/2018/11/the-demise-of-natron/)、[Digital Production (2019)](https://digitalproduction.com/2019/08/08/natron-wird-weiterentwickelt/)

### Inferences
- 推奨順位（アニメ撮影・コンポジット用途）:
  1. DaVinci Resolve（Fusion）。編集・合成・カラー・音声（Fairlight）を1本で完結できます。
  2. AviUtl2。日本語情報とプラグイン文化が豊富で、手軽に使えます。Windows専用です。
  3. Blender（コンポジターとVSE）。3D併用時に有効です。
  4. Kdenlive / Shotcut。カット編集のみなら十分です。
  - Natronは開発の勢いが弱く、新規の学習先としては推しにくいです。
- **Claude連携の観点:** Resolve無料版はPython APIがStudio限定になったため、Claudeに直接操作させるのは難しいです（Fusionの.settingやマクロのテキスト生成、FFmpegコマンド生成などの間接支援は可能と考えられます）。Blender（Python）やFFmpegの方が、Claude Codeとの自動化の相性が良いです。
- Kdenlive / Shotcutの2026年時点の版や評判は、今回は調べていません。

### Gaps
- Resolve無料版のFusionで、どのツールが使えないかの網羅的な一覧は、公式比較表がStudio列とFusion Studio列を混在させているため確定できませんでした。
- Kdenlive、Shotcut、Natronの2026年の最新版と、日本の個人アニメ制作者の間でのシェアは確認できていません。
- 「Python APIがStudio限定」がFusionのLuaスクリプトにも及ぶかは未確認です。

## Q4. 絵コンテ・脚本（Storyboarder、Krita、Claude）

### Takeaway
Wonder UnitのStoryboarder（無料・オープンソース）は「放棄された」という確証はないものの、2020年のv2.0以降、目立った更新情報が見当たりません。公式ページは別の開発中製品を前面に出しています。Claudeは、脚本・シナリオ、文字コンテ（カット番号、秒数、画面内容、セリフ、SE指示の表）の作成に向きます。作画を伴う絵コンテは、Krita等の無料ペイントツールで描く分担が現実的です。

### Cited Findings
- **Storyboarder v2.0:** 2020年に無料で発表され、ショット計画機能（Shot Generator）が拡張されました — [CGPress: Storyboarder v2.0](https://cgpress.org/archives/storyboarder-v2-0-announced-free.html)、[Digital Production (2020)](https://digitalproduction.com/2020/06/08/kostenlos-storyboarder-2-0/)
- **Wonder Unit の現在の公式ページ:** 「Producer」「Assistant Director」を開発中として掲げていますが、Storyboarderの状況は記載されていません — [Wonder Unit Software](https://wonderunit.com/software)
- **Storyboarder の第三者情報:** 2026年のディレクトリ記載では、「Wonder Unitによる無料・オープンソースの絵コンテアプリ」と説明されています。ただし、これは開発状況の更新情報ではありません — [geo.sig.ai: Storyboarder](https://geo.sig.ai/brands/storyboarder.md)

### Inferences
- Storyboarderは、現時点でもダウンロードして使える可能性が高いです。ただし、長期の保守は期待しにくいと考えられます（2020年以降のリリース情報を確認できなかったため。推測です）。
- **Claudeを使う絵コンテ工程の例:**
  1. Claudeでプロット・シナリオを作る。
  2. Claudeで文字コンテ（カット表をCSVやMarkdownで）を作る。
  3. Krita（無料）やStoryboarderでラフを描く。
  4. 動画編集ソフトでビデオコンテ（アニマティック）にする。
  - この流れが、無料ツールのみで構成できる現実的な経路です。

### Gaps
- StoryboarderのGitHubにおける最終リリース日とコミット状況は直接確認できていません（GitHubの取得を試みていません）。
- Kritaの2026年時点の最新版とアニメ機能（タイムライン）の状況、日本の絵コンテ制作者のツール選好に関する調査データは得られていません。

## Q5. 無料AI画像・動画生成（ComfyUI、アニメ系モデル、動画モデル）、ハードウェア要件、ClaudeからのComfyUI操作、日本での評判と法的文脈

### Takeaway
ローカル生成はComfyUIが中心です。アニメ画像はIllustrious / NoobAI / Animagine系のSDXL派生モデル、動画はWan 2.x、LTX-2、FramePackなどが無料で使えます。FramePackは6GB VRAMから動作し、LTX-2はFP8で約16GBが目安です。ただし、**モデルライセンスに商用制限があるもの**が多い点に注意が必要です（NoobAIは商用禁止、Illustriousは収益化を非推奨）。ClaudeはComfyUI公式のMCPサーバー（ローカル版とクラウド版）や、コミュニティ製のClaude Codeプラグインで、ComfyUIを操作できます。日本では2026年も生成AIアニメへの反発が強いです。国の支援を受けたアニメ動画AI「AnimeGen」の炎上（2026年7月）や、CODA・集英社の声明が出ており、著作権法30条の4の「但書」をめぐる議論が続いています。

### Cited Findings
**ClaudeからのComfyUI操作（MCP）**
- **公式のMCPサーバー:** ComfyUIは公式に2つのMCPサーバーを提供し、AIエージェントが画像・動画・音声・3Dを生成できます — [Comfy Docs: MCP](https://docs.comfy.org/development/mcp)、[comfy.org/mcp](https://comfy.org/mcp)
  - ローカル版「comfy-local-mcp」は、ローカル環境を操作する公式の方法です。`server_info` で起動確認、`run_workflow` でワークフローJSONを実行、`fetch_outputs` で結果を取得します。Claude Codeには1コマンドで登録できます — [Comfy Docs: local agent tools](https://docs.comfy.org/agent-tools/local.md)、[GitHub: Comfy-Org/comfy-mcp](https://github.com/Comfy-Org/comfy-mcp)
  - クラウド版は cloud.comfy.org/mcp で、ローカルのインストールが不要です。MCP経由で生成した画像にはワークフローJSONがメタデータとして含まれません — [Comfy Docs: Cloud MCP server](https://docs.comfy.org/development/cloud/mcp-server.md)
- **コミュニティ製（artokun/comfyui-mcp）:** Claude Codeプラグインとして提供されています。README記載で96ツールを持ち、画像・動画生成、ワークフローの作成・実行、モデルやカスタムノードの管理、起動中のComfyUIグラフの編集ができます。モデル別の生成ガイド（例: LTXV2動画スキル）をスキルとして同梱しています — [comfyui-mcp README (npm 0.48.10)](https://unpkg.com/comfyui-mcp@0.48.10/README.md)、[LTXV2 skill](https://unpkg.com/comfyui-mcp@0.48.10/plugin/skills/ltxv2-video/SKILL.md)
- **その他のコミュニティ製:** shawnrushefsky/comfyui-mcp や alecc08/comfyui-mcp などもあります — [GitHub shawnrushefsky](https://github.com/shawnrushefsky/comfyui-mcp)、[GitHub alecc08](https://github.com/alecc08/comfyui-mcp)

**アニメ画像モデルとライセンス**
- **NoobAI-XL:** Illustrious-XLの条件に制限を追加したライセンスです。モデル、派生モデル、生成物の収益化・商用利用を禁止しています。他のNoobAIページは「fair-ai-public-license準拠、派生物はオープンソース維持」と記載しています — [HF: Laxhar/noobai-XL-1.0](https://huggingface.co/Laxhar/noobai-XL-1.0)、[HF: noobai-XL-Vpred-0.5 README](https://huggingface.co/Laxhar/noobai-XL-Vpred-0.5/blob/be4ccd9bd22784056bffc65cc48243bfd2b7e95d/README.md)
- **NoobAI の制限の有効性:** Civitaiの記事は、NoobAIの追加制限がベースライセンスと矛盾しており、執行不能の可能性があると主張しています。これは意見であり、法的判断ではありません — [Civitai article 18619](https://civitai.com/articles/18619)
- **Illustrious-XL:** early releaseはfair-ai public licenseですが、収益化やクローズドソースでの利用を非推奨としています — [HF: Illustrious-xl-early-release-v0](https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0)
- **Animagine XL 4.0:** CreativeML Open RAIL++-Mで商用利用可とされています（ブログ情報で、公式モデルカードは未確認） — [LocalAIMaster: best local anime image model](https://localaimaster.com/blog/best-local-anime-image-model)
- **Fair AI Public License 1.0-SD:** 独占を認めず、ファインチューンやマージでもライセンスの明記が必要です（Animagine 3.1のFAQ） — [HF: animagine-xl-3.1 License FAQ](https://huggingface.co/cagliostrolab/animagine-xl-3.1/discussions/1)

**動画モデルとVRAM要件**
- **FramePack:** lllyasviel（Lvmin Zhang）とスタンフォード大のManeesh Agrawalaによるもので、13Bモデルで60秒の動画を6GB VRAMで生成できます。RTX 30/40/50シリーズ（最低6GB）に対応し、Windows・Linuxで動きます — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/framepack-can-generate-ai-videos-locally-with-just-6gb-of-vram)
- **FramePack の速度:** RTX 4090で1フレームあたり約2.5秒（TeaCache使用で約1.5秒）、ノートPC向けGPUでは4〜8倍遅くなります — [PC Watch](https://pc.watch.impress.co.jp/docs/news/2009311.html)
- **LTX-2（19B）:** 目安はBF16で約32GB、FP8で約16GB、NVFP4で約10GB（RTX 40系）です。別の資料では最低32GBで、RTX 4090（24GB）は最適化すれば動くとしています。RAMオフロードで8GBでも動作するとの報告もあります（コミュニティ情報で、数値はばらつきがあります） — [NVIDIA: LTX-2 in ComfyUI quick start](https://www.nvidia.com/en-gb/geforce/news/rtx-ai-video-generation-guide)、[WaveSpeed: LTX-2 quickstart](https://wavespeed.ai/blog/posts/blog-ltx-2-comfyui-quickstart)、[LTX公式: run locally](https://ltx.io/model/model-blog/run-video-generation-model-locally)
- **Wan 2.x:** 1.3B版は8〜16GBの一般向けGPUで動作します。ComfyUIはWan 2.2向けのメモリ最適化（VAEデコードのVRAMを約10%削減、5B I2Vの大幅改善）を発表しています — [Comfy Blog: Wan2.2 memory optimization](https://blog.comfy.org/p/wan22-memory-optimization)、[Evetech: local AI video with Wan and LTX-2](https://evezone.evetech.co.za/build-lab/how-to-set-up-local-ai-video-generation-with-wan-and-ltx-2)

**日本での評判・法的文脈**
- **AnimeGen の炎上:** 2026年7月、国の支援を受けたアニメ動画生成AI「AnimeGen」（AIdeaLab）が炎上しました。開発元は「約半年のベータテストで重大な権利侵害は確認されなかった」「30条の4に沿ったデータ収集」と説明しました。一方、SNSでは「公式サンプルの段階でエヴァ・京アニ・ジブリの学習データが出ているのに商用利用可能と言っている」と批判されました。税金による支援が厳しい目を招いたとの見方もあります（記事本体は取得できず、検索要約経由） — [hashout.jp: 国が支援したアニメ動画AIが炎上した3日間](https://hashout.jp/ai/3481/)
- **30条の4の整理:** 学習段階は原則適法です。ただし、「享受目的」が併存する場合や、権利者の利益を不当に害する場合は例外になるとされます（2026年6月時点の解説） — [AI総合研究所: 生成物と著作権](https://www.ai-souken.com/article/ai-generated-copyright-explanation)
- **政府の検討会資料:** 生成物が学習元に類似する場合の30条の4の適用が論点とされています。平成30年改正時には生成AIが念頭になかった経緯も示されています — [内閣府 AI時代の知的財産権検討会 資料](https://www.kantei.go.jp/jp/singi/titeki2/ai_kentoukai/gijisidai/dai4/siryou2.pdf)
- **集英社の声明:** 2025年10月の文書で、Sora 2公開後に類似映像が大量発生したことを挙げ、オプトアウト方式以上の対応を求めています — [集英社 2025-10-31 声明PDF](https://www.shueisha.co.jp/wp-content/uploads/2025/10/shueisha20251031.pdf)
- **CODAの声明:** 2026年5月、CODA（ジブリ等が参加）が、既存著作物に酷似した画像・映像が無許諾で学習・生成・出力されている現状は著作権侵害に該当するとして、事業者に防止策や無許諾学習の停止を求める声明を出したと報じられています（検索要約経由。原文は未確認。報道元の候補は [SBクリエイティブ ビジネス+IT](https://www.sbbit.jp/article/cont1/185532)）
- **経産省のガイドブック:** 経済産業省が、コンテンツ制作における生成AI利活用のガイドブックを公表しています — [METI: AIガイドブック](https://www.meti.go.jp/policy/mono_info_service/contents/ai_guidebook_set.pdf)

### Inferences
- **ハードウェア目安（推測を含む）:**
  - 画像生成（SDXL系アニメモデル）は8GB以上で実用的です。
  - 動画は、FramePackなら6GB以上、Wan 1.3Bなら8〜16GB、LTX-2なら16GB以上（FP8）が快適の目安です。RTX 4060 Ti 16GBやRTX 4090/5090が個人の現実的な選択肢です。
  - クラウドGPU（RunPod等）は有料なので、「無料」の範囲外です。
- **「完全無料かつ商用可」を厳密に求める場合:**
  - NoobAI系は避けるのが無難です。
  - Animagine XL 4.0（RAIL++-M、要確認）やWan（ライセンスは今回未確認）の確認が必要です。
  - 動画モデルのライセンス（Wan、LTX-2、HunyuanVideoの地域制限など）は個別に確認が必要です。
- **日本向けの推奨スタンス:**
  - AIは「中割り補助」「背景のたたき台」「コンテのイメージボード」など、補助的な使い方に留めます。
  - 既存作品や特定作家の画風を狙うプロンプトやLoRAは避けます。
  - AI使用を明示します。
  - こうした使い方が、炎上リスクを下げる現実的な線と考えられます（AnimeGen、CODA声明などの反発状況からの推論）。
- **Claude（Claude Code）とComfyUI MCPの組み合わせでできること:**
  - Claudeがワークフローを組む、バッチ生成する、プロンプトを管理するなどの「オーケストレーション役」です。
  - 画像を描くのはローカルのモデルで、Claude自体は画像を生成しません。

### Gaps
- ToonCrafter（アニメ中割り生成）とHunyuanVideoの2026年時点の状況、VRAM、ライセンスは検索で得られませんでした。
- Wan 2.xの最新版（2.5や2.6等の存在とオープン性）とライセンス条項は未確認です。
- Animagine XL 4.0とIllustrious-XLの最新版（v1.x〜v2）の正式ライセンス本文は確認できていません。Illustriousについては「dxl-license」タグの記載があるとの情報もあり、混乱しています。
- AnimeGen炎上の結末（公開停止の有無など）と、文化庁「AIと著作権に関する考え方について」の2026年の更新有無は、一次情報で確認できていません。
- r/StableDiffusion や r/comfyui での評判比較は、今回は調べていません。

## Q6. Claudeの料金プラン（無料プランとProでできること、Claude Codeの要件）

### Takeaway
2026年12月時点の公式料金ページでは、**Claude Codeは無料プランに含まれず、Pro（月$20、年払いで月$17）以上が必要**です。無料プランでも、利用量の制限付きでチャットとコネクタ（アプリやツールの連携、デスクトップ拡張）は使えます。脚本や文字コンテの作成は無料プランでも可能ですが、ComfyUIをMCPで自動操作するような開発的な使い方にはProが現実的です。

### Cited Findings
- 公式料金ページ（anthropic.com/pricing は claude.com/pricing へ301リダイレクト）の内容 — [Claude Pricing（一次）](https://claude.com/pricing)
  - **Free:** $0。5時間ごと・週ごとに「Limited usage」があります。「Connect your apps and tools」（コネクタ）とDesktop extensionsが含まれます。比較表ではClaude Codeが「No」です。
  - **Pro:** 年払いで月$17、月払いで$20。Claude Code、Projects、「Hand off and schedule tasks」が含まれ、Freeより多い利用量です。
  - **Max:** 月$100。Proの5倍の利用量で、月$100分のAPIクレジットが付きます。
  - **Team:** 1席あたり年払いで月$20、月払いで$25（2〜150席）。
  - **Ultra:** 認証済みアカウントは5時間制限なし、週あたりProの10倍の利用量（ページ上の記載）。
  - **利用制限:** 使うモデル、チャットの長さ、ファイルサイズによって、上限に達する速さが変わります。

### Inferences
- **無料で完結させたい場合:** Claude無料プランで脚本、文字コンテ、クレジット文面、規約の要約などを作成し、生成や編集はローカルの無料ツールで行う、という分担になります。
- **Proを使う場合:** Claude Code、MCPによるComfyUI操作、Blender・FFmpegのスクリプト自動化を使うなら、Pro（月$20）が最低ラインです。
- 料金ページはMCPに明示的に触れていません。そのため、無料プランのClaude DesktopでローカルMCPサーバー（comfy-local-mcp等）をどこまで使えるかは、「コネクタ/Desktop extensionsは無料でも可」という記載からの推測にとどまります。

### Gaps
- 無料プランの具体的なメッセージ数・トークン上限（公式は数値を非公開）は不明です。
- 無料プランのClaude Desktopで任意のローカルMCPサーバーを設定できるかについて、公式に明記されたドキュメントは確認できていません。
- 日本円での価格（App Store経由の価格など）は調べていません。

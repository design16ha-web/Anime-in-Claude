# Claudeは描けない、だから3Dトゥーンで動かす

**Claudeに実際に手を動かさせてアニメを作るなら、3D（アニメ調のトゥーンレンダリング）のほうが向いている。** 推奨する無料の組み合わせは「VRoid Studio（キャラ）→ Blender 5.3＋VRM Add-on（トゥーン化・カメラ・レンダリング）→ Mixamo／XR Animator（モーション）→ VOICEVOXかAivisSpeech（音声）→ DOVA-SYNDROME（BGM）→ DaVinci Resolve無料版（編集）」。決め手は三つある。Claudeは公式に「画像を生成しない」とされていること。一方でBlenderには2026年4月に公式コネクタが出ており、コミュニティ版のblender-mcpも約3.9万スターを集めていること。そして3Dモデルは一度作れば何カットでも使い回せるので、手描きアニメの「作画枚数の壁」を避けられること。2Dを選ぶべきなのは、自分で絵が描けるか、立ち絵などの素材を持っている場合だ。そのときは、素材をRemotionで動かすモーションコミック型が、Claudeとの相性も完成までの速さも最も良い。本格的な手描きアニメなら、定番は「Krita 5.3＋OpenToonz 1.8（またはTahoma2D）」になるが、このルートでClaudeが担えるのは脚本・コンテ・タイムシートの補助に限られる。注意点は四つある。Claude Codeを使うにはPro（月$20）以上が必要なこと。「無料ツール」でも、モーションや音声、AIモデルごとに商用条件が細かく違うこと。2026年の日本ではAI生成アニメへの反発が強いこと。そして、Claudeだけで物語のある短編アニメを完成させた日本語の事例がまだほとんど見つからないことである。

## 2Dか3Dかを分けるのは「Claudeは絵を描けない」という一点

判断の出発点は、Claudeの視覚的な出力がコードに限られるという事実にある。Anthropicのヘルプセンターは、**Claudeは画像生成ツールのように写真やイラストを生成しない**と明記している。図やチャートはHTML／SVGで作り、アップロードされた画像は読み取れる、という説明だ ([Claude Help Center](https://support.claude.com/en/articles/9002504-can-claude-generate-images))。手描きの2Dアニメでは、数百〜数千枚のフレームを描く作画が工程の中心になる。そこをClaudeは担当できない。これに対して3Dでは、モデル、ライト、カメラ、マテリアル、レンダリングのすべてをPythonコードで組み立てられる。つまりClaudeの得意分野と工程の中心が重なる。

連携ツールの成熟度にも同じ差がある。**2026年4月28日、AnthropicはBlender、Adobe、Abletonなどクリエイティブツール向けのコネクタを一斉に公開した** ([Claude changelog](https://claude.com/changelog/creative-tool-connectors))。Blenderコネクタは「Anthropic verified」の扱いで、Claude Codeからも接続できる ([claude.com connectors/blender](https://claude.com/connectors/blender)、[Classmethod](https://dev.classmethod.jp/articles/claude-blender-connector-desktop-and-code/))。コミュニティ版の**ahujasid/blender-mcpは2026年12月時点で約39.2kスター**ある。任意のbpyコードを実行でき、`look`ツールでビューポートやレンダー結果をClaude自身が見て確認できる ([GitHub](https://github.com/ahujasid/blender-mcp))。2D作画ソフト側はというと、KritaのMCPは個人製の小さなものが数本あるだけだ ([glama Krita一覧](https://glama.ai/mcp/servers/integrations/krita))。Synfig、OpenToonz、Motion Canvas向けのMCPサーバーは、調査では見つからなかった。

ただし、3Dが全面的に有利なわけではない。**Claudeが一からモデリングしたキャラクターは「ブロックアウト（箱や塊）」止まり**だという評価がある ([Meshy ガイド](https://www.meshy.ai/ja/tutorials/blender-mcp-guide)。販売元の記事なので割り引いて読む必要がある)。カメラアニメーションには人の手直しが必要で、細かいカーブ調整には向かない ([blendermcp.org](https://blendermcp.org/use-cases/animation))。リグ用ツールについては、開発者本人が「まだ粗い」と認めている ([BlenderArtists](https://blenderartists.org/t/released-blendermcp-pro-ai-scene-control-built-into-the-n-panel-claude-cursor-windsurf/1646573))。トークン消費も重い。ドーナツ1個のモデリングで$200/月プランの利用枠の60%を使ったという報告がある ([MindStudio](https://www.mindstudio.ai/blog/claude-blender-mcp-60-percent-tokens-donut-test-results)。検索スニペット経由で本文は未確認)。報告をまとめると、Claudeは「技術監督・スクリプト係・自動化係」としては評価が高く、「アニメーター」の代わりとしては評価が低い。この前提に立つと最適な分担が見えてくる。**キャラクターは人がVRoidなどで用意し、シーン構築・トゥーンマテリアル・カメラ・モーション適用・一括レンダリングをClaudeに任せる。** 3Dルートの推奨はこの分担を前提にしている。

2D派の反論にも理がある。本物の手描きの質感は3Dトゥーンでは出しきれない。またVRoid・Blender・Mixamoの連携は、英語圏のブロガーが「3つとも優れた製品だが、一緒に使うと非常にイライラする」と書き、手順を固めるのに何週間もかかったほど面倒だ ([nathanbelue.blogspot.com](https://nathanbelue.blogspot.com/2025))。それでも、この「ツール間の受け渡し」（書き出し形式、ボーン名、スケールの不一致）は、まさにClaudeがスクリプトで肩代わりできる種類の作業である。この点で、3DはClaudeを入れたときの伸びしろが大きい。

## 3Dルート：VRoidで作り、Blender 5.3でトゥーンに仕上げる

3Dルートの部品は、2026年後半にそろって更新されている。**Blender 5.3（2026年11月10日リリース）では、EEVEEに「Material Lighting」ノード群が加わった**。マテリアルが個々のライトにどう反応するかを指定でき、トゥーンのような意図的に非物理的なライティングを狙った機能と報じられている ([CG Channel](https://www.cgchannel.com/?p=180007)、[tutkit.com](https://www.tutkit.com/en/news/1415-blender-material-lighting-eevee-nodes))。5.1ではトゥーン表現にも使えるRaycastノードが入った ([CG Channel](https://www.cgchannel.com/2026/03/discover-5-key-features-in-blender-5-1))。キャラクターの入口になるVRM Add-on for Blenderは、**v4.10.5（2026年11月11日）でBlender 5.3に対応済み**で、新しい版への追従が速い ([GitHub releases](https://github.com/saturday06/VRM-Addon-for-Blender/releases))。かつてアニメ調3Dの代名詞だったGoo Engineは、確認できた最新版がBlender 4.4ベース（2025年12月）で、ビルド済み版はPatreon経由の配布になる ([Patreon](https://www.patreon.com/posts/145563519))。本体のNPR機能が育ってきた今、新規の利用者が選ぶ理由は薄い。

| 工程 | 推奨ツール（無料） | 評判・注意点 |
|---|---|---|
| キャラ | VRoid Studio | GUIでアニメ調アバターを作れる。配布モデルは作者ごとに利用条件が異なる ([pixiv百科事典](https://dic.pixiv.net/a/Vroid)) |
| 取り込み・トゥーン化 | Blender 5.3＋VRM Add-on | MToonのまま使うか、初心者はShader to RGB＋Color Rampから始め、慣れたらMaterial Lightingへ |
| モーション（汎用） | Mixamo | 個人・商用ともロイヤリティフリー。ファイル単体の再配布とAI学習への利用は不可。二足歩行専用 ([Adobe FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html)) |
| モーション（自演） | XR Animator／Rokoko Vision | XR AnimatorはWebカメラ1台でVRM／MMDに対応し、VMD・BVHで書き出せる。作ったコンテンツに権利を主張しない ([GitHub](https://github.com/ButzYung/SystemAnimatorOnline)) |
| Claude連携 | 公式Blenderコネクタ／blender-mcp | 両者は既定で同じポートを使うため、同時に起動しない ([strayspark](https://www.strayspark.studio/blog/official-blender-mcp-server-comparison-2026)) |
| 線・エフェクト | Grease Pencil v3／Line Art | 4.3で全面的に書き直され、古いGP用アドオンは動かない ([Blender docs](https://developer.blender.org/docs/release_notes/4.3/grease_pencil_migration/)) |

モーションでは、Mixamoの運用リスクを知っておく必要がある。2026年7月に障害があり、その後復旧した ([isdown.app](https://isdown.app/status/adobe/incidents/628181-outage-in-mixamo))。Adobeのサポートが手薄だという不満も根強い ([Adobe Community](https://community.adobe.com/questions-696/mixamo-is-not-end-of-life-it-s-broken-and-fixable-589870))。ダウンロードしたモーションは必ず手元に保存しておく。モーキャプ補正ソフトのCascadeurは魅力的だが、**無料版はいかなる商用利用も認めていない** ([Cascadeur Education](https://cascadeur.com/education))。練習用と割り切るべきだ。MMD（PMXモデル＋VMDモーション＋MMD Tools）にも別ルートとしての価値がある。ダンスなどの既存モーション資産が豊富で ([crystal-method](https://crystal-method.com/?p=11573))、MMD Toolsも2026年9月まで更新が続いている ([GitHub](https://github.com/MMD-Blender/blender_mmd_tools/releases))。ただ、配布モデルの規約が厳しいことが多い。オリジナル作品や収益化を考えるなら、VRoidで自作したモデルのほうが権利関係ははっきりする。

## 2Dルート：素材があればRemotion、手描きならKrita＋OpenToonz

2Dは二つの道に分かれる。一つ目は**「静止画素材をコードで動かす」モーションコミック型**で、Claudeとの相性はすべてのルートの中で最も良い。Remotionは公式のAgent Skillsを提供していて、Claude Codeのプラグインとしても導入できる ([Remotion docs](https://www.remotion.dev/docs/ai/skills))。ライセンスは、**個人なら商用を含めて無料、3人以下の組織や非営利団体も無料**で、有料版との機能差はない ([LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)、[License FAQ](https://www.remotion.dev/docs/license/faq))。それ以外の組織は席課金（$25/席/月）になる ([Remotion Pricing](https://www.remotion.dev/docs/license/pricing))。日本語の体験談では、動画の知識がなくても形になる一方、約5回の修正が必要で、「ここがダサい」のような抽象的な指示は通りにくかったという ([Qiita](https://qiita.com/kawasaki031677/items/09d32ae087022bd76125))。素材はKritaで描くか、既存の立ち絵を使う。1枚絵をVTuberのように動かしたいなら、Live2D Cubism FREEが近道になる。直近の年間売上が1,000万円未満なら商用利用もできる ([Live2D Help](https://help.live2d.com/en/?p=2446))。ただしFREE版にはパラメータ数などの制限があり、規約のFAQは2019年付けなので、最新条件を公式で確認してほしい。

二つ目は**フレームごとに描く本格的な手描きアニメ**だ。2026年は無料作画ツールの当たり年になった。**OpenToonz 1.8が2026年6月19日に約3年ぶりの正式版として出た**。スクリーントーン、パース定規、OCA入出力などが加わっている ([窓の杜](https://forest.watch.impress.co.jp/docs/news/2118799.html)、[GitHub](https://github.com/opentoonz/opentoonz/releases))。前身のToonzはスタジオジブリ作品の仕上げ・撮影で長年使われてきた ([OpenToonz公式](https://opentoonz.github.io/))。より初心者向けのUIを持つフォークのTahoma2Dは、2か月ごとに修正版を出していて、最新は1.6.3（2026年9月）だ ([GitHub](https://github.com/tahoma2d/tahoma2d/releases))。作画にはKritaを使う。6.0（2026年3月）はQt6へ移行した直後なので、**開発者自身が実作業には5.3を勧めている** ([Linuxiac](https://linuxiac.com/krita-5-3-4-and-6-0-4-are-out-with-android-and-qt-6-updates/))。日本の個人制作で定番の役割分担は「Krita（またはクリスタ）で作画 → OpenToonzで仕上げ・撮影 → DaVinci Resolveで編集」である ([JaPic](https://japic.jp/indie-anime-production-guide/)、[TAKA note](https://note.com/taka_studio777/n/na9f5d9c32aee))。OpenToonzは「クセが強く、初めての人にはハードルが高い」と普及に関わる人自身も認めている ([senzui note](https://note.com/senzui/n/n7796c3553607))。描画までOpenToonzで済ませようとすると挫折しやすい。ただし不満の多くは2017〜2021年頃の記事なので、1.8でどこまで改善したかは確認できていない。まず気軽に試すならPencil2D 0.7.2（2026年3月）がよい ([Pencil2D](https://www.pencil2d.org/2026/03/pencil2d-0.7.2-release.html))。どの手描きツールでも、ペンタブレットか液タブはほぼ必須になる。

## 音声・音楽・編集は両ルート共通、ただし規約は素材ごとに違う

脚本と絵コンテは、Claudeが最も確実に役立つ工程で、2Dでも3Dでも同じように効く。プロットやシナリオ、カット番号・秒数・セリフ・SE指示を並べた文字コンテを書かせ、ラフはKritaで描き、編集ソフトでビデオコンテにまとめる。この流れは無料ツールだけで組める。無料の絵コンテソフトStoryboarderは2020年のv2.0以降、目立った更新が見当たらない ([CGPress](https://cgpress.org/archives/storyboarder-v2-0-announced-free.html)、[Wonder Unit](https://wonderunit.com/software))。長く頼る前提にはしにくい。

音声合成はどれも本体は無料で商用利用もできる。ただし、**守るべき条件は「キャラクター／音声モデルごとの規約」で決まる**。VOICEVOXは「VOICEVOX:ずんだもん」形式のクレジット表記が基本で、キャラごとに禁止用途が違う ([VOICEVOX wiki](https://wikiwiki.jp/voicevox/%E6%9D%B1%E5%8C%97%E3%81%8D%E3%82%8A%E3%81%9F%E3%82%93)、[re-birth-ai](https://re-birth-ai.com/voicevox-commercial-use-credit-guide/))。公式規約の本文は今回確認できていない。より自然な演技を求めるならAivisSpeechで、ACML 1.0のモデルなら営利でも使えるが、ACML-NCのモデルは非営利に限られる ([issoh.co.jp](https://www.issoh.co.jp/tech/details/10818/))。Style-Bert-VITS2は、学術評価で**キャラクター音声の自然さがMOS 4.37と、人間の録音（4.38）にほぼ並んだ** ([arXiv論文](https://aitopics.org/doc/arxivorg:6F050E1B))。その一方で、最新リリースは2025年8月で開発は停滞気味、コードはAGPL-3.0である ([issoh.co.jp](https://www.issoh.co.jp/md/tech/10818))。

BGMは、**DOVA-SYNDROMEがクレジット不要・無料で定番**だが、AI学習への利用は禁止で、作曲者ごとの個別条件もある ([DOVA-SYNDROME License](https://dova-s.jp/EN/contents/license))。2026年9月に「OpenTracks」へ改名する予定と報じられたが、実施されたかは確認できていない ([ピクシブ百科事典](https://dic.pixiv.net/a/DOVA-SYNDROME))。AI作曲の無料枠は商用には使えない。Sunoの無料プランで作った曲は非商用のみで、後から有料プランに入っても商用権はさかのぼって付かない ([neonmusic](https://neonmusic.co.uk/suno-ai-music-ownership-terms-of-service))。UdioはUMGとの和解後、ダウンロード自体を止めている ([RouteNote](https://routenote.com/blog/udio-stops-user-downloads-after-umg-deal-heres-why/))。

編集と撮影（コンポジット）には、**DaVinci Resolve無料版を第一に推す**。内蔵のFusionでノード合成ができ、書き出しはUHD・60fpsまでという制限がある ([TechRadar](https://techradar.com/pro/software-services/davinci-resolve-21-2026-video-editing-software-review)、[CG Channel](https://www.cgchannel.com/2026/09/blackmagic-design-releases-fusion-studio-21-0/))。ただし見落としやすい点がある。**Resolve 21ではPython scripting APIが有料のStudio（$295）限定になった** ([Videomaker](https://www.videomaker.com/reviews/software/davinci-resolve-21-review-blackmagic-turns-its-editor-into-a-full-creative-hub/))。Claudeに無料版のResolveを直接操作させることはできない。自動化したい部分は、BlenderのVSE、FFmpeg、Remotionに寄せるのが筋になる。Windowsユーザーなら、2026年7月に正式版になったAviUtl2も、日本語情報の多さと手軽さから有力な選択肢だ ([窓の杜](https://forest.watch.impress.co.jp/docs/news/2123628.html))。

## Claudeのプラン、商用条件、日本のAI生成への視線

**Claudeのプランが、どこまでClaudeに任せられるかを決める。** 公式の料金ページでは、Freeプランにチャットとコネクタ／Desktop extensionsが含まれる一方、**Claude Codeは含まれず、Pro（月払い$20、年払いなら月$17）以上が必要**だ。Maxは月$100でProの5倍の利用量になる ([Claude Pricing](https://claude.com/pricing))。Blenderなどのクリエイティブ系コネクタの対象は、発表時点でIndividual／Team／Enterpriseとされた ([Claude changelog](https://claude.com/changelog/creative-tool-connectors))。Freeプランで使えるとする記事もあるが、一次ソースでは確認できなかった。実際の線引きはこうなる。脚本、文字コンテ、クレジット文面、規約の要約といった文章仕事だけなら無料プランで足りる。BlenderやComfyUIをMCPで操作したり、Remotionのコードを回したりするなら、Proが最低ラインになる。Blenderのセッションはトークン消費が大きいので、依頼を小分けにし、生成されたスクリプトをファイルに保存して再利用すると上限に当たりにくい。

| 対象 | 無料で使える範囲 | 商用・配布の主な制限 |
|---|---|---|
| Remotion | 個人・3人以下の組織・非営利 | 4人以上の営利組織は有料ライセンス |
| Mixamo | 全機能 | ファイル単体の再配布とAI学習は不可 |
| Cascadeur | Free／Educational | 商用はすべて不可 |
| Live2D Cubism FREE | 機能制限あり | 年商1,000万円以上の企業はPRO版が必要 |
| VOICEVOX／AivisSpeech | 本体 | キャラ別のクレジット・禁止用途、ACML-NCは非営利のみ |
| Suno無料／Udio | 生成のみ | Sunoは非商用、Udioはダウンロード停止中 |
| NoobAI-XL／Illustrious-XL | モデル利用 | NoobAIは生成物の商用利用を禁止、Illustriousは収益化を非推奨 ([HF NoobAI](https://huggingface.co/Laxhar/noobai-XL-1.0)、[HF Illustrious](https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0)) |

画像生成AIや動画生成AIを足せば、Claudeの「描けない」は技術的には補える。ComfyUIは公式のMCPサーバーを出していて、Claude Codeからワークフローを実行できる ([Comfy Docs](https://docs.comfy.org/development/mcp))。FramePackはVRAM 6GBで動画を生成でき ([Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/framepack-can-generate-ai-videos-locally-with-just-6gb-of-vram))、LTX-2はFP8で約16GBが目安とされる ([NVIDIA](https://www.nvidia.com/en-gb/geforce/news/rtx-ai-video-generation-guide))。しかし、ここで日本特有の壁にぶつかる。**2026年7月、国の支援を受けたアニメ動画生成AI「AnimeGen」は、公式サンプルに既存作品の学習の痕跡が見えるとしてSNSで炎上した** ([hashout.jp](https://hashout.jp/ai/3481/)。本文は取得できず、検索要約経由)。集英社は2025年10月の声明で、オプトアウト方式以上の対策を求めた ([集英社声明](https://www.shueisha.co.jp/wp-content/uploads/2025/10/shueisha20251031.pdf))。2026年5月には、ジブリなどが参加するCODAが無許諾学習の停止を求める声明を出したと報じられている ([ビジネス+IT](https://www.sbbit.jp/article/cont1/185532))。著作権法30条の4は学習を原則適法としているが、生成物が学習元に似ている場合の扱いは政府の検討会でも論点のままだ ([内閣府 検討会資料](https://www.kantei.go.jp/jp/singi/titeki2/ai_kentoukai/gijisidai/dai4/siryou2.pdf))。経済産業省はコンテンツ制作での生成AI活用ガイドブックを出している ([METI](https://www.meti.go.jp/policy/mono_info_service/contents/ai_guidebook_set.pdf))。実務上の結論は三つある。画像・動画AIは、背景のたたき台やイメージボードといった補助に留めること。特定の作品や作家の画風を狙うプロンプトやLoRAは使わないこと。AIを使ったことを明示すること。この点で、本レポートが推す「人が作ったVRoidモデルをClaudeがコードで動かす」3Dルートは、評判リスクの面でも有利だ。画像生成AIを使わずに作品を完成させられるからである。

## Conclusion

この調査で見えてきたのは、「Claudeでアニメを作る」の実体が、AIに絵を描かせることではなく、**人が用意した素材と無料ツール同士の「つなぎ」をClaudeに肩代わりさせること**だという点だ。初心者が挫折しやすいのは、各ツールの操作そのものよりも、VRM・FBX・ボーン構造の受け渡しや、レンダリングと書き出しの繰り返しのほうである。そこはスクリプトで解決できる領域で、Claudeの強みと一致する。だから3Dを推す。そしてこの選択は、日本で強まる生成AIへの反発を避けやすいという副次的な利点も持つ。最初の一歩としては、VRoidで作ったキャラ1体をClaudeにBlenderでトゥーン化させ、Mixamoのモーションで15秒動かし、Remotionで字幕を、VOICEVOXでセリフを重ねる「ハイブリッド構成の試作」が最もリスクが小さい。2Dの道具立てを最初から捨てる必要もない。

残る不確実性も正直に書いておく。各ルートで初心者が短編を完成させるまでの時間や挫折率を比べたデータはなく、本レポートの所要時間の見立ては推論である。日本語圏の個人クリエイターの評判は、2Dでは厚いが、3DとClaude連携では裏付けが薄い。公式Blenderコネクタの対応バージョンや無料プランでの可否、VOICEVOXとVRoidの最新規約の本文も、制作を始める前に公式ページで確かめてほしい。Claudeでアニメを作るという分野は、2026年4月のコネクタ公開からまだ1年足らずである。完成事例が出そろうのはこれからで、今始める人はその最初の作例を作る側に回ることになる。

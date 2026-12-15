# 無料ツールで作る3Dアニメ調（セルルック/トゥーン）アニメーション：個人向けツールチェーン調査（2026年12月時点）

調査日: 2026-12-15。注意: このセッションのネットワーク制限で、developer.blender.org、extensions.blender.org、vroid.com、rokoko.com、digitalproduction.com の本文は取得できなかった。これらに関する記述は検索スニペットや二次報道に頼っている。GitHub と一部の報道（CG Channel、80.lv など）は参照できた。

## Q1. Blender（2026年時点の最新版）のトゥーン/NPR機能とアニメ向けアドオン

### Takeaway
2026年12月時点の最新安定版は Blender 5.3（2026年11月10〜11日リリース）。2026年にトゥーン向け機能が本体に入り始めた。5.1 で Raycast ノード、5.3 で EEVEE の「Material Lighting」ノード群（ライトごとのシェーディング制御）が加わった。2024年の「EEVEE NPR Prototype」ブランチは、専用NPRノードツリー案から別の設計に移っている。これまでの定番だった Shader to RGB + Color Ramp の手法も引き続き使える。Goo Engine（DillonGoo Studios の Blender フォーク）は、確認できた最新が Blender 4.4 ベース（2025年12月）。ビルド済み版は Patreon 経由で、ソースからのビルドは無料。

### Cited Findings
- **Blender 5.0（2025年11月）**: 主な新機能は HDR/広色域、ACES 1.3/2.0 のワークフロー、シェーダーノードでのバンドル/クロージャ/リピートゾーン対応、Radial Tiling ノード。トゥーン専用の新機能は目立たない — [CG Channel](https://www.cgchannel.com/2025/11/blender-5-0-is-out-check-out-its-5-key-features); [GIGAZINE](https://gigazine.net/news/20251119-blender-5-0)
- **Blender 5.1（2026年3月）**: 新しい Raycast ノードで、トゥーンシェーディング、X線表現、デカール投影などの効果を作れる。Cycles と EEVEE の両方で使える。重い場合はベイクが推奨されている — [CG Channel: 5 key features in Blender 5.1](https://www.cgchannel.com/2026/03/discover-5-key-features-in-blender-5-1); [80.lv](https://80.lv/articles/blender-5-1-now-available)
- **Blender 5.3（2026年11月10日リリース）**: EEVEE に「Material Lighting」ノード群（報道では6種）が追加され、マテリアルが個々のライトにどう反応するかを決められるようになった。Material Lighting ノードから Light Accumulation までの間のノードは「Light Iteration Zone」（ライト版のリピートゾーン）に入る。報道はこれを、物理ベースでは難しかった意図的に非物理なライティング（トゥーンなど）向けの機能と位置づけている。Attribute ノードに Light モード、Vector Transform に Light space も加わった。ほかに EEVEE のパノラマカメラ対応、Windows/Linux で Vulkan がデフォルトになった — [CG Channel (2026-11-11)](https://www.cgchannel.com/?p=180007); [tutkit.com news](https://www.tutkit.com/en/news/1415-blender-material-lighting-eevee-nodes); [AlternativeTo](https://alternativeto.net/news/2026/11/blender-5-3-adds-3d-gaussian-splats-vulkan-by-default-on-windows-linux-and-a-dlss-denoiser/); [GamingOnLinux](https://www.gamingonlinux.com/2026/11/the-incredible-open-source-3d-creation-suite-blender-5-3-is-out-with-vulkan-by-default/)（※公式リリースノート [developer.blender.org 5.3 EEVEE](https://developer.blender.org/docs/release_notes/5.3/eevee/) は取得できず、二次情報による）
- **NPR プロジェクトの経緯**: 2024年12月、Blender Foundation が DillonGoo Studios と共同で実験的な NPR Prototype ビルド（Windows/Linux/macOS）を公開した。Goo Engine のリード開発者 Lateasusual（Chris Clyne）が EEVEE 担当の Miguel Pozo と協力した。Dillon Gu は、本体への完全統合に「2年かかるかもしれない」と見積もっていた — [CG Channel (2024-12-17)](https://www.cgchannel.com/2024/12/check-out-blenders-experimental-non-photorealistic-rendering-build/); [80.lv](https://80.lv/articles/goo-engine-devs-team-up-with-blender-foundation-on-blender-npr-prototype)
- プロトタイプは BSDF ノードを使えない独立した NPR ノードツリーだった。設計提案は #120403（Miguel Pozo）で、目標は「PBR の制約を受けないスタイライズド表現のファーストクラス対応」 — [projects.blender.org #120403](https://projects.blender.org/blender/blender/issues/120403); [devtalk フィードバックスレッド](https://devtalk.blender.org/t/eevee-npr-prototype-feedback/37098)
- 日本のコミュニティWikiは、プロトタイプブランチは終了し、後継は「NPR Project」だと記している（二次情報） — [Scrapbox b3dbox](https://scrapbox.io/b3dbox/NPR_Prototype)。AI生成の要約サイトは、NPR がシェーダー中心の設計から多段のコンポジット設計へ移ったと書いている。ただしAI要約なので要確認 — [engineered.at](https://engineered.at/articles/npr-project)
- **Grease Pencil v3**: Blender 4.3（2024年11月）で全面的に書き直された。レイヤーグループと Geometry Nodes に対応した。GP モディファイアが通常のモディファイアになり、Line Art も移行された（Python API の型名が GP_LINEART から LINEART に変更）。4.3 より前の GP API を使うアドオンは動かなくなる見込み — [CG Channel 4.3](https://www.cgchannel.com/2024/10/blender-4-3-lets-you-control-grease-pencil-with-geometry-nodes); [developer.blender.org GP migration](https://developer.blender.org/docs/release_notes/4.3/grease_pencil_migration/); [code.blender.org 4.3 beta](https://code.blender.org/2024/10/blender-4-3-beta-is-here/)
- NPR Prototype の制約として、GP オブジェクトは EEVEE で描画されないため、GP マテリアルに NPR マテリアルを重ねられなかった — [devtalk](https://devtalk.blender.org/t/eevee-npr-prototype-feedback/37098)
- **Goo Engine**: 3Dアニメ/スタイライズド描画向けの Blender カスタムビルドで、2022年に一般公開された。DillonGoo Studios の自社アニメ制作に使われている — [CG Channel 2023](https://www.cgchannel.com/2023/07/check-out-goo-engine-blender-for-anime); [Wikipedia: DillonGoo](https://en.wikipedia.org/wiki/DillonGoo)
- Goo Engine のビルド済みバイナリは Patreon で配布され、ソースからのコンパイルは無料。2025年12月12日の Patreon 投稿で Blender 4.4 互換版への更新が告知された。2026年版（5.x ベース）は確認できなかった — [Patreon post](https://www.patreon.com/posts/145563519); [80.lv (Flattice, Goo Engine 3.6〜4.4対応)](https://80.lv/articles/create-perfect-anime-faces-at-extreme-angles-with-this-blender-tool)。DillonGoo は公式 NPR ブランチと並行して Goo Engine の開発を続けると表明していた — [CG Channel 2024](https://www.cgchannel.com/2024/12/check-out-blenders-experimental-non-photorealistic-rendering-build/)
- 注意: 「Goo Engine MIT License」で検索すると、無関係な WebGL ゲームエンジン「Goo Engine / goojs」（Goo Technologies AB、2015年）が出てくる。Blender フォークの Goo Engine とは別物 — [GameFromScratch](https://gamefromscratch.com/goo-engine-now-open-source-under-mit-license/)
- **MMD Tools（blender_mmd_tools）**: 2026年も更新が続いている。最新は v4.5.14（9月2日）。v4.5.5 で「Blender 5.0+」の不具合を修正、v4.5.13 は Blender Extensions Platform の要件に合わせたメンテナンスリリース — [GitHub releases](https://github.com/MMD-Blender/blender_mmd_tools/releases)
- **無料の学習教材**: Blender Studio の「Toon Character Workflow」講座 — [Blender Studio](https://studio.blender.org/training/toon-character-workflow/)。CGWORLD の連載記事は Blender 3.0 でトゥーンシェーダーを2通り作る方法を解説しているが、バージョンが古い — [CGWORLD](https://cgworld.jp/regular/studio-q-02.html)
- 有料の日本語講座の例として、Udemy の「セルルック」キャラ制作講座（Blender 3.6、評価4.4/260件）がある — [Udemy](https://www.udemy.com/course/cell_look3d/)

### Inferences
- 2026年12月時点の現実的な選択は、Blender 5.3 の EEVEE で、従来の Shader to RGB + Color Ramp に Material Lighting ノードを組み合わせる方法と考えられる。Material Lighting は出たばかりなので、日本語のチュートリアルはまだ少ないはず。初心者はまず Shader to RGB 方式から始めるのが無難だろう。
- Goo Engine は Blender 4.4 ベースのまま止まっているように見える（5.x 対応は未確認）。本体側の NPR 機能が成熟してきたので、2026年末の新規利用者が Goo Engine を選ぶ理由は薄れている可能性がある。
- Grease Pencil v3 は「3Dモデル + 2D手描き線/エフェクト」のハイブリッド制作に使えるが、古い GP 向けアドオンが動かない点に注意。

### Gaps
- Blender 5.3 の公式リリースノート（EEVEE/NPR 項目）の原文を確認できなかった（developer.blender.org へアクセスできず）。Material Lighting ノード6種の正式名称も未確認。
- 公式の「NPR Project」がプロトタイプ後にどう進んでいるか（code.blender.org のブログ記事）の原文が見つからなかった。
- Goo Engine の2026年時点の価格、ライセンス（GPL フォークなのでソースは GPL のはずだが未確認）、5.x 対応の予定。
- MMD Tools と VRM Add-on のライセンス表記は、リリースページに記載がなかった。
- 無料のトゥーンシェーダーアセット（BOOTH 等で配布されている日本の Blender 用セルルックシェーダー）の具体的な評判は調査できなかった。

## Q2. キャラクター制作：VRoid Studio、VRM Add-on for Blender、MMD/PMX、ライセンス

### Takeaway
「VRoid Studio でキャラを作る → VRM で書き出す → VRM Add-on for Blender で読み込む」は、2026年末も無料で回せる定番ルートである。VRM Add-on は Blender 5.3 への対応が2026年11月11日（v4.10.5）に済んでいる。ライセンス面では、VRM ファイルに埋め込む利用条件や BOOTH 素材の規約（再配布禁止が多い）、配布モデルごとの条件を必ず確認する必要がある。

### Cited Findings
- VRM Add-on for Blender（saturday06）は2026年に頻繁に更新されている。v4.10.5（2026-11-11）で「support blender 5.3」。v4.10.0（2026-10-10）でスプリングボーンの制限機能（実験的）。v4.9.0（2026-09-27）から PyPI でも公開 — [GitHub releases](https://github.com/saturday06/VRM-Addon-for-Blender/releases)
- 同アドオンは VRM の読み書き、VRM Humanoid の追加、MToon シェーダーの設定などに対応している — [Blender Extensions](https://extensions.blender.org/add-ons/vrm/)（スニペットのみ）
- Blender 5.x 向けに、VRoid モデルを調整する有償/無償の補助ツールが BOOTH に複数ある（例:「VRM 0.x Adjuster Ultimate (Blender 5.0.1 対応版)」「Malloc's VRoid Blender Tools」） — [BOOTH 7888978](https://booth.pm/ja/items/7888978); [BOOTH 8828972](https://booth.pm/en/items/8828972)
- VRoid Studio は無料で、テクスチャ付きでアニメーションできるアニメ調アバターを作れる。Blender と組み合わせて Godot や Mixamo へ書き出す流れが紹介されている — [GameFromScratch](https://gamefromscratch.com/easy-anime-character-creation-with-vroid-studio-and-blender/)
- 英語の個人ブログ（2025年5月、Blender 4.4 / VRoid Studio 2.1.5）は、「3つとも優れた製品だが、一緒に使うと非常にイライラする」と書き、何週間もかけて確立した手順を公開している。VRM0.0 形式での書き出しを推奨 — [nathanbelue.blogspot.com](https://nathanbelue.blogspot.com/2025)
- VRoid Hub にアップロードしたモデルでは、VRM に含まれるライセンス情報（商用利用の可否など）を設定できる。法人と個人で分けて設定でき、非営利の同人活動だけを許可することもできる — [MoguLive](https://www.moguravr.com/vroid-hub-3/)
- 配布アバターの利用条件はモデルごとにクリエイターが決めており、「商用利用可」「改変可」など条件が細かく違う。配布ページのライセンス欄を必ず確認する必要がある — [pixiv百科事典 VRoid](https://dic.pixiv.net/a/Vroid)
- 他クリエイターの BOOTH 素材を含むモデルは、商用利用が許可されていても再配布は禁止されていることが多い — [uptogo.com.tw](https://uptogo.com.tw/?p=1096497)（二次情報）
- VRoid Studio 公式ガイドラインのページ — [vroid.com/en/studio/guidelines](https://vroid.com/en/studio/guidelines)（本文は取得できず）
- 形式の違い: VRM は VR/メタバース向けで、初心者向けの評価が最も高い。PMX/MMD は日本の二次創作文化と共に発展し、モーションデータが非常に豊富でダンス動画などに向くが、他ツールで使うには変換が必要 — [crystal-method.com](https://crystal-method.com/?p=11573)

### Inferences
- VRM Add-on が Blender の新版に数週間以内で追従していることから、VRoid → Blender の経路は2026年末時点で最も保守が行き届いた無料ルートの一つと言える。
- MMD/PMX モデルは配布モデルが多い反面、モデルごとの規約（原作の二次創作ガイドライン、商用不可など）が厳しいことが多い。オリジナル作品や収益化を考えるなら、VRoid で自作したモデルの方が権利関係が明快だろう。

### Gaps
- VRoid Studio の2026年時点の最新バージョン番号と、公式ガイドライン原文（VRoid Studio で作ったモデルの商用利用条件、プリセット素材の扱い）を直接確認できなかった（vroid.com にアクセスできず）。
- VRM 1.0 と 0.x のどちらで書き出すべきか、2026年時点の推奨は確認できなかった（2025年のブログは 0.0 を推奨）。

## Q3. モーション：Mixamo、無料モーキャプ、MMD モーション

### Takeaway
Mixamo は2026年も稼働している（2026年7月の障害後に復旧）。公式 FAQ ではキャラクターとアニメーションを個人・商用・非営利でロイヤリティフリーで使える。ただし二足歩行のヒューマノイド専用で、ファイル単体の再配布と機械学習の学習データへの利用は不可。無料のモーキャプは、手軽なのが Rokoko Vision（シングルカメラ無料）、オープンソースなのが FreeMoCap、VRM/MMD と相性が良いのが XR Animator（無料、VMD/BVH/glTF 書き出し）。

### Cited Findings
- **Mixamo のライセンス**: 公式 FAQ によると、Mixamo は無料で追加購入やサブスクは不要。キャラクターとアニメーションは個人・商用・非営利のプロジェクト（映画、ゲーム、イラスト、3Dプリント等）でロイヤリティフリーで使える。Enterprise ID と Federated ID では使えず、国コードが中国のユーザーも使えない — [Adobe Mixamo FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html)
- Adobe Community の FAQ 投稿（2022年）は、作品に組み込んで使うのはよいが、ファイル自体を顧客や非チームメンバーに配布してはいけないとしている。研究用途では機械学習モデルの学習に使うことだけが禁止。オートリガーとアニメーションライブラリは二足歩行のヒューマノイド専用。当時は「期間限定の技術プレビュー」と書かれていた — [Adobe Community FAQ](https://community.adobe.com/t5/mixamo-discussions/mixamo-faq-licensing-royalties-ownership-eula-and-tos/td-p/13234775)
- **Mixamo の稼働状況**: 2026年7月に障害があり、その後通常稼働に戻った — [isdown.app](https://isdown.app/status/adobe/incidents/628181-outage-in-mixamo)。2025年6月にはログインやアップロード/ダウンロードの不具合が多数報告され、ユーザーは「サポートが手薄」と不満を述べている — [Adobe Community "Mixamo is not end of life, it's broken and fixable"](https://community.adobe.com/questions-696/mixamo-is-not-end-of-life-it-s-broken-and-fixable-589870); [Mixamo down](https://community.adobe.com/questions-696/mixamo-down-589830)
- ※検索で出てくる TechCrunch の「Mixamo のサブスク終了、Adobe へ統合」という記事は2015年の買収時のもので、現在の終了予告ではない — [TechCrunch](https://techcrunch.com/?p=1165625)（日付はページから確認できなかったが、内容は2015年の Adobe による買収と一致する）
- Mixamo は「完全無料でブラウザから使える」が、短編アニメに仕上げるには追加作業が必要 — [GarageFarm (日本語)](https://garagefarm.net/jp-blog/creating-mixamo-animations-with-blender)
- **Rokoko Vision**: ブラウザ上で動く無料のAIモーキャプ。Webカメラか動画アップロードで使え、アカウントがあれば無料。シングルカメラは無料で、デュアルカメラは有料の年額プラン。FBX/BVH で書き出せる。精度はハードウェアのモーキャプに及ばず、細かい動きや速い動きは崩れやすいので、ラフ作りやプリビズ向け — [aipicks.jp](https://aipicks.jp/tool/rokoko-vision); [Rokoko 公式 Vision 3.0](https://www.rokoko.com/ja/products/vision)（本文は取得できず、スニペットのみ）
- **FreeMoCap**: Windows/macOS/Linux 対応の無料オープンソースのデスクトップアプリで、マーカーレスでモーキャプできる — [SourceForge](https://www.sourceforge.net/software/product/FreeMoCap/alternatives); [itechguides](https://www.itechguides.com/compare/rokoko-create-vs-freemocap/)
- **XR Animator（ButzYung）**: Google MediaPipe ベースで、Webカメラ1台か動画ファイルから全身・顔・手をトラッキングする。Web アプリまたは Electron 版（Win/Linux/Mac）で動く。VRM と MMD モデルに対応。モーキャプを VMD/BVH/glTF で書き出せる。FBX/BVH/VRMA を VMD に変換できる。ARKit 互換の52ブレンドシェイプ（Perfect Sync）、VMC プロトコル出力にも対応。無料（寄付/Ko-fi/FANBOX で支援）。ソースコードのライセンスは CC BY-NC-SA 4.0 だが、アプリで作ったコンテンツには権利を主張しない — [GitHub SystemAnimatorOnline](https://github.com/ButzYung/SystemAnimatorOnline)
- **Cascadeur**: 無料プランは非商用のみ。Free と Educational ではいかなる商用利用も不可で、商用には Indie（年商10万ドル未満）以上が必要。第三者レビューによると、無料版は .casc 形式でしか書き出せない（未確認）。価格は集計サイトによって食い違う — [Cascadeur Education](https://cascadeur.com/education); [Cascadeur plans](https://cascadeur.com/plans); [aisotools review](https://aisotools.com/blog/cascadeur-review-2026)
- MMD モーション（VMD）は非常に豊富で、ダンス動画制作に向く — [crystal-method.com](https://crystal-method.com/?p=11573)。MMD Tools を使えば Blender で VMD を読み込める（Q1 の GitHub 参照）

### Inferences
- 無料かつ商用も視野に入れるなら、モーションは「Mixamo（汎用動作）+ XR Animator または Rokoko Vision（自分で演技したオリジナル動作）+ Blender での手付け修正」の組み合わせが現実的。Cascadeur の無料版は商用不可で、書き出し形式も制限されている可能性があるため、練習用と割り切るのがよい。
- XR Animator は VRM と VMD の両方を扱えるので、VRoid と MMD の両方の流儀を橋渡しできる。日本の個人制作者には特に相性が良いと考えられる。
- Mixamo は「無料・商用可」だが、Adobe のサポートが手薄で障害も起きるため、依存しすぎると制作が止まるリスクがある。ダウンロードしたモーションはローカルに保存しておくべき。

### Gaps
- TDPT（ThreeDPoseTracker）と MediaPipe ベースのその他のツールについて、2026年時点の状況は調べられなかった。
- MMD モーション配布物の典型的な規約（「MMD 以外での使用不可」「商用不可」など）について、具体的な出典は確保できなかった。
- Rokoko Vision の無料枠の書き出し本数制限や、商用利用条件の原文は確認できなかった。

## Q4. その他の無料3Dアニメツール（Unity/Unreal のトゥーンシェーダー、MMD、Cascadeur、Godot）

### Takeaway
Unity では、公式の Unity Toon Shader（UTS3）が「セルアニメ調の3DCGアニメ制作」を目的に作られており、Built-in/URP/HDRP のすべてで動く。lilToon（MIT）は VRChat などのアバター向けが中心。映像制作の主軸を Blender にするか Unity にするかで選ぶものが変わる。

### Cited Findings
- UTS3 は「セルアニメ調の3DCGアニメーション制作に向けて設計されたトゥーンシェーダー群」で、Built-in/URP/HDRP のすべてに対応する。光と影の色をシーンのライト色とは別に指定できる点が、セルシェーディングのキャラクターデザインで重要とされる。前身の UTS2 は Built-in 専用で、Package Manager からは入れられなかった — [Unity Toon Shader docs](https://docs.unity3d.com/Packages/com.unity.toonshader@0.13/manual/index.html)
- lilToon は VRChat などのアバターサービス向けに作られたシェーダーで、MIT ライセンス。リムライト、マットキャップ、アウトラインなどを持つ。テッセレーションは高負荷なので映像制作向けと説明されている — [lilToon BOOTH (無料)](https://booth.pm/ko/items/3087170); [GitHub mirror](https://github.com/CuteWaterBeary/shaders.lilxyzw.liltoon)
- Cascadeur は Q3 を参照（無料版は非商用）
- Godot: VRoid → Blender → Godot へ書き出す流れが紹介されている — [GameFromScratch](https://gamefromscratch.com/easy-anime-character-creation-with-vroid-studio-and-blender/)

### Inferences
- 個人が映像としてのアニメを作るなら、Blender で完結させる方が工程が少ない。Unity + UTS3 は、ゲームやリアルタイム映像、Timeline を使った制作に向く。Unreal は今回十分に調べられなかった。

### Gaps
- Unity Personal と Unreal Engine の2026年時点のライセンス条件（収益の上限など）、Unreal のトゥーン表現（無料のセルシェーダー等）は調査できなかった。
- MikuMikuDance 本体（Windows 専用の無料ソフト）の2026年時点の状況と評判は調べられなかった。
- Godot のトゥーン表現と、VRM 読み込み（godot-vrm 等）の現状は未調査。

## Q5. 日本のユーザー/クリエイターが勧める組み合わせ、評判、よくある不満

### Takeaway
「VRoid Studio + Blender（VRM Add-on）+ Mixamo」は、英語圏・日本語圏の両方で、無料で3Dアニメ調キャラを動かす定番として紹介されている。最大の不満は、3つを連携させる手間（形式変換、ボーンの不一致、書き出し設定）である。MMD 系（PMX + VMD + MMD Tools）は、ダンスなど既存モーションの豊富さが強み。ただし今回の検索では、note/Zenn/Qiita の個人記事を引用できる形で見つけられなかった。

### Cited Findings
- VRoid Studio / Blender / Mixamo を組み合わせた手順の紹介と、「一緒に使うのは非常にイライラする」という評価 — [nathanbelue.blogspot.com (2025)](https://nathanbelue.blogspot.com/2025); [elvneko: vroid-blender-mixamo](https://elvneko.pages.dev/posts/vroid-blender-mixamo/)
- VRoid → Blender の連携には無料の VRM Add-on が必要。有料の代替として Auto-Rig Pro（40ドル）や Quick Rig（10ドル）でリグを変換する手法もある — [GameFromScratch](https://gamefromscratch.com/?p=24292)
- 日本語の比較記事は、VRM を初心者向け、PMX/MMD をモーション資産が豊富なダンス・アニメ向けと整理している — [crystal-method.com](https://crystal-method.com/?p=11573)
- 日本語の Mixamo × Blender 解説記事は「Mixamo はすべて無料、ブラウザで完結」としつつ、短編アニメには追加作業が要るとしている — [GarageFarm 日本語ブログ](https://garagefarm.net/jp-blog/creating-mixamo-animations-with-blender)
- Mixamo に対する英語圏コミュニティの不満: ログインやアップロード/ダウンロードの不具合、Adobe の対応が遅いこと — [Adobe Community](https://community.adobe.com/questions-696/this-mixamo-outage-has-proven-one-thing-589813)
- DillonGoo Studios の Goo Engine による「Blender でアニメ」の事例が、海外の Blender NPR コミュニティを引っ張ってきた — [CG Channel](https://www.cgchannel.com/2023/07/check-out-goo-engine-blender-for-anime); [80.lv](https://80.lv/articles/thrilling-3d-blender-made-animation-that-looks-like-an-anime-scene)
- BlenderNation: NPR（非フォトリアル）に転向した理由を語る記事 — [BlenderNation (2025-06)](https://www.blendernation.com/2025/06/03/why-i-switched-to-non-photorealistic-style-npr/)

### Inferences
- 個人向けの推奨構成（調査結果からの推論）:
  1. **最短で結果を出す構成**: VRoid Studio →（VRM）→ Blender 5.3 + VRM Add-on（MToon のまま、または Shader to RGB でトゥーン化）→ Mixamo か XR Animator のモーション → EEVEE でレンダリング。
  2. **MMD 資産を活かす構成**: PMX モデル + VMD モーション → Blender + MMD Tools → EEVEE トゥーン。ただしモデルとモーションの規約が厳しいことが多い。
  3. **表現を追い込む構成**: Blender でフルスクラッチのモデリング + Rigify → Blender 5.3 の Material Lighting ノードなどで独自のトゥーンシェーダー → Grease Pencil v3 / Line Art で線とエフェクト。
- よくある不満として推測されるのは、VRM/Mixamo/MMD の間でボーン名や軸、スケールが合わないこと、VRM のバージョン（0.x と 1.0）の差、Blender のバージョンアップでアドオンが動かなくなること（GPv3 で GP 系アドオンが壊れた例がある）、Mixamo の不安定さ。

### Gaps
- note、Zenn、Qiita、X、YouTube の日本人クリエイターによる2026年の推薦や評判を、引用できる形で取得できなかった（検索で個人記事がヒットしなかった）。日本語圏の評判は今回の結論の中で最も裏付けが弱い。
- CGWORLD の2026年の個人3Dアニメ事例記事は見つからなかった。

## Q6. 学習曲線と、初心者が最初の成果を得るまでの時間

### Takeaway
信頼できる「何時間で最初の結果が出るか」という定量データは見つからなかった。ただ各ツールの性質から見て、VRoid（GUI でキャラ作成）+ Mixamo（ブラウザで自動リグ）は数時間〜1日程度でキャラが動く段階に届くと推測できる。Blender でのトゥーン化、カメラ、レンダリングまで含めると数週間かかり、フルスクラッチのモデリングとリギングは月単位になると見込まれる（いずれも推論）。

### Cited Findings
- Mixamo はアップロードしたキャラクターに、人型のスケルトンを自動で付けてアニメーションできるようにする — [GameFromScratch](https://gamefromscratch.com/?p=24292)
- VRoid + Blender + Mixamo の連携を確立するのに、英語ブロガーは「何週間も」かかったと書いている — [nathanbelue.blogspot.com](https://nathanbelue.blogspot.com/2025)
- Blender Studio にはコンセプトから完成までのトゥーンキャラクター制作講座が無料である — [Blender Studio](https://studio.blender.org/training/toon-character-workflow/)
- Rokoko Vision はブラウザだけで、アカウントがあれば費用ゼロでモーションを作れる — [aipicks.jp](https://aipicks.jp/tool/rokoko-vision)

### Inferences
- 初心者にとって難しいのはツールごとの操作よりも、ツール間の受け渡し（書き出し形式、VRM のバージョン、ボーン構造）である。「最初の15秒の動くトゥーンキャラ」までの壁は、Blender の基本操作と VRM/FBX 連携の2つ。

### Gaps
- 学習時間を定量的に示す調査や信頼できる記事はなかった。所要時間の数字はすべて推論として扱うこと。

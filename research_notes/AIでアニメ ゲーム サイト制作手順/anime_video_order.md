# AI支援の個人アニメ動画制作における最適な工程順(2026年12月時点)

> 調査メモの前提と制約
> - 調査日: 2026-12-15。WebSearch の結果要約(スニペット)を中心に調べた。この環境では animenewsnetwork.com、blog.frame.io、itmedia.co.jp、aipicks.jp、substack.com への WebFetch が DNS で拒否され、本文を全文で確認できていない。以下の引用は検索結果の抜粋に基づく。重要な主張は、可能な範囲で本文を再確認してから使うこと。
> - VOICEVOX、Remotion、DaVinci などユーザー固有のツールを組み合わせた「最適な順序」は、調べた範囲では一次資料が見つからなかった。その部分は Inferences(推論)として扱っている。

## Q1. 日本のアニメ制作の標準的な工程順と、個人・AI支援の短編で必須の工程と省ける工程

### Takeaway
商業アニメの基本の流れは「企画→脚本→絵コンテ→(設定)→レイアウト→原画→動画→仕上げ→背景→撮影→編集→アフレコ→ダビング/MA」。個人のモーションコミックでは原画・動画・仕上げ(中割りや彩色)の大部分がAI生成の立ち絵や差分に置き換わる。一方で、**企画・脚本・絵コンテ(またはVコン)・設定(キャラ表)・編集・音響**は省けない。

### Cited Findings
- 一般的な流れは「企画・脚本→絵コンテ→レイアウト→原画→動画→彩色・仕上げ→背景・撮影→編集・音響(アフレコ・MA)」。絵コンテは「アニメーターが作画する際の設計図」とされる。30分のTVアニメ1話で約300カットが必要 — [imitsu「アニメの作り方とは?流れや制作期間」](https://imitsu.jp/matome/movie/animation-production-period)
- 厚生労働省の資料に、演出から撮影までの工程図がある(公的資料で工程順を確認できる) — [厚生労働省 PDF](https://www.mhlw.go.jp/content/11901000/001152417.pdf)
- レイアウトは監督・作画監督のチェックを受けてから清書に進む。工程の境目にチェックが組み込まれている — [imitsu](https://imitsu.jp/matome/movie/animation-production-period)
- 絵コンテは「こういう画面にしたい」というラフ絵に、セリフ・ト書き・1カットあたりの秒数を書き込んだもの。つまり**秒数(尺)は絵コンテの段階で決まる** — [静岡新聞 at-s「アニメのセリフができるまで」](https://www.at-s.com/life/article/ats/1662108.html)
- 経済産業省の2022年度報告書にもアニメ制作工程の整理がある(詳細は未確認) — [経産省 PDF](https://www.meti.go.jp/meti_lib/report/2022FY/000254.pdf)
- 3DCG作品では、モデリング・モーション付け・レンダリングなどの工程が加わる — [imitsu](https://imitsu.jp/matome/movie/animation-production-period)

### Inferences
- 個人の2Dモーションコミックへの対応関係(推論):
  - 企画/脚本 → Claude Code と人間で作る台本(セリフ・ト書き・尺の目安)
  - 設定 → ChatGPT で作るキャラデザ・基準立ち絵、色指定、表情差分のリスト
  - 絵コンテ → 静止画コンテ、またはVコン(仮音声付き)
  - レイアウト → カメラ・構図・立ち絵の配置(Remotion のコンポジション、Blender のカメラ)
  - 原画/動画/仕上げ → Codex(gpt-image-2)の表情差分生成と人による修正。中割りはほぼ使わず、口パク・瞬き・揺れで代替する
  - 背景 → 生成または素材。背景は「設定」段階で美術ボードとして先に決めておくと、全カットのトーンが揃う
  - 撮影 → Remotion や Blender での合成とカメラワーク
  - 編集 → DaVinci Resolve(Python API で自動化できる)
  - 音響/MA → VOICEVOX の本番音声、BGM、SE、ラウドネス調整
- 省ける・縮められる工程: 動画(中割り)、仕上げの彩色の大部分、レイアウトの清書。省けない工程: 尺を決める絵コンテ/Vコン、キャラ一貫性の基準になる設定、最終的なMA。

### Gaps
- 日本アニメーター・演出協会(JAniCA)の工程解説は今回取得できていない。
- 厚労省・経産省の資料は存在を確認しただけで、図の細部は読めていない。

## Q2. ビデオコンテ(Vコン)・アニマティックを先に作り、仮音声で尺を固めると手戻りが減るか

### Takeaway
業界ソースは一致して「本制作の前にアニマティックで尺(ペーシング)をロックする」ことを手戻りを減らす中心策として挙げる。日本でもフルCG作品ではVコンが定着している。ただし削減効果を数値で示したデータは見つからなかった。

### Cited Findings
- アニマティックの目的は Pacing Lock(Edit Lock)を確立すること — [Binus University「Animatic Creation and Pacing Lock」(2025-12)](https://animation.binus.ac.id/2025/12/09/animatic-creation-and-pacing-lock/)
- フレームを削る、間を詰めるといった修正は、アニマティックの段階なら「数日ではなく数分」で済む。承認済みアニマティックの尺が、そのまま編集とアニメーションの基準になる — [Boords「How to make an animatic」](https://boords.com/animatic/how-to-make-an-animatic)
- アニマティックは、変更が手遅れになったり高くついたりする前に関係者が意見を出せる機会になる — [Adobe「What are animatics」](https://www.adobe.com/uk/creativecloud/animation/discover/animatics.html)
- Pixar/Disney は3Dで1キャラクターも動かす前に、映画全体をアニマティックとして何度も組み直す — [Celtx blog](https://blog.celtx.com/?p=13141)
- 仮音声(scratch track)は「アニマティックの尺ロックに必須」で、アニメーターにとってリップシンクや感情表現の参照になる — [Binus「Dialogue and Scratch Track Recording」](https://animation.binus.ac.id/?p=5113)
- 日本の事例(2019年、古い情報)では、Vコンは実写VFXやモーキャプを使うフルCG作品ではすでに定着しつつあり、キーフレームアニメへの導入は珍しいとされる。アニメ『モンスターストライク』では、アクションパートはVコンを基にレイアウトを作り、芝居パートは絵コンテを基にモーキャプしていた — [CGWORLD「モンスターストライク」Vコンテ導入](https://cgworld.jp/feature/201910-cgw253-mnstn-2.html)
- Blender Studio は、承認を何度か経た絵をアニマティックにまとめ、previs が承認されてからアニメーションに入る — [Blender Studio「Project Gold storyboarding in Blender」](https://studio.blender.org/blog/project-gold-storyboarding-in-blender); [Blender Studio production log (Gold)](https://studio.blender.org/projects/gold/production-log/264/)
- Blender 本体の Storyboarding 機能は、2D作画・3Dレイアウト・動画編集を一つの非破壊ワークフローにまとめる — [Blender Manual: Storyboarding](https://docs.blender.org/manual/nl/dev/video_editing/storyboarding/index.html)
- 留意点: 時間削減の主張の多くはベンダーやブログのもので、定量データはない(検索結果自体もそう指摘している)。

### Inferences
- VOICEVOX は合成音声で、何度でも同じ品質で出せる。商業アニメと違い「仮音声」と「本番音声」の差が小さいので、**Vコンの時点でほぼ本番の VOICEVOX 音声を入れて尺をロックする**のが最も手戻りが少ない(推論)。
- Vコンは Remotion(静止画とテキストのスライド、自動尺計算)か DaVinci のタイムラインで作るとよい。立ち絵が未完成でも、ChatGPT のラフ絵や仮の立ち絵で十分機能する。

### Gaps
- Vコンによる工数削減を定量化した日本語・英語の一次資料は見つからなかった。

## Q3. 音声先行(プレスコ/プレレイ)と映像先行(アフレコ)。AI・VOICEVOX のリップシンクにはどちらが向くか

### Takeaway
日本の商業アニメは**アフレコ(映像先行)**が主流で、理由はコストと速度。欧米は**プレレイ(音声先行)**が主流。ただし日本のアフレコでも、尺そのものは絵コンテの段階で決まっており、線撮(ラフ映像)に合わせて収録する。VOICEVOX のように音声を即座に作れて音素タイミングも取れるパイプラインでは、**音声先行(実質プレスコ)**が合理的。

### Cited Findings
- アフレコは映像を先に作り、後から声を録る方式。プレスコは声を先に録り、それに合わせて映像を作る方式。欧米は多くがプレスコ寄りで、日本はアフレコが主流。プレスコは演技の自由度が高いが、日本では制作スピードが重視されるためアフレコが主流 — [Filmora「アフレコとアテレコの違い」](https://filmora.wondershare.jp/audio-editing/difference-from-dubbing-and-athelete.html); [声優用語 アフレコ](https://seiyuu.yakuaru.com/アフレコ)
- 線撮は、アフレコ用に線画素材へ背景や小道具、セリフ字幕などを重ねたラフ動画で、芝居・動きのタイミングとセリフとの間を確認するために欠かせない — [CGWORLD 用語連載 vol04](https://cgworld.jp/regular/vol04-cut.html)(検索要約による。本文は未確認)
- ANN Answerman(Justin Sevakis)は、日本方式は「安くて速い」、欧米のプレレイは脚本確定と音声の収録・編集をアニメ制作前に済ませる必要があるのでリードタイムが長くなる、と説明している。アニメの口パクは単純な開閉が多く、プレレイの例は『AKIRA』など少数 — [ANN Answerman 2017-12-11](https://www.animenewsnetwork.com/answerman/2017-12-11/.125115)(フォーラム情報を含む。業界の定量データではない)
- 欧米では口の動きに使うフレームが多いので、リップシンクの重要度が高い — [ANN forum](https://www.animenewsnetwork.com/bbs/phpBB2/viewtopic.php?p=4934718)
- 仮音声でリップシンクまで作り込むのは悪手で、本番の演技は仮の演者と大きく変わる。仮音声はタイミングとブロッキングにだけ使うべき — [Packt「Finding Your Voice」(ゲーム開発書)](https://subscription.packtpub.com/book/game-development/9781118877166/39/ch39lvl1sec64/finding-your-voice)
- 逆の実務例として、仮セリフで「アニメーションの90%を先に作れる」という報告もある — [Reallusion forum](https://forum.reallusion.com/420944/Forum53.aspx)
- 録音した台詞から音素を抽出して仮リップシンクを自動生成し、手で調整する手法がある — [Valve SFM wiki「Recording new dialog」](https://developer.valvesoftware.com/wiki/SFM/Recording_new_dialog)
- 個人動画の現場(YMM4 など)では、セリフを入力するとタイムラインに VOICEVOX の音声アイテムが生成され、口パクは音声に連動する(PSD立ち絵が必要で、1枚絵では口パク不可)。つまり**音声→映像の順が前提** — [vip-jikkyo「YMM4 立ち絵を口パクさせる方法」](https://vip-jikkyo.net/ymm4-lip-sync-blink); [vip-jikkyo「AviUtl2 PSDToolKit2」](https://vip-jikkyo.net/aviutl2-psdtoolkit2-setup)
- 映像だけ作って音を後付けすると安っぽくなる、という2026年の指摘がある — [aipicks.jp「AIアニメ動画のコツ 9つの失敗」](https://aipicks.jp/mag/ai-anime-video-quality-tips-2026)(検索要約経由)

### Inferences
- VOICEVOX パイプラインの推奨順(推論): 台本確定 → VOICEVOX で全セリフを生成(話速・間・抑揚を調整)→ 音声長から各カットの尺を自動算出(Claude Code のスクリプト)→ Vコン → 映像制作。音声は「仮」ではなく、本番候補として最初から作る。
- 日本式アフレコの利点(映像側の自由度、収録コストの低さ)は、人間の声優を使う場合に効く。合成音声では収録コストがほぼゼロなので、プレレイの欠点(リードタイムの長さ)が消え、利点(正確な口パク、尺の確定)だけが残る。
- 例外として、人間の声優や自分の声を後から使う場合は、VOICEVOX を仮音声にして尺をロックし、本番収録は「線撮」相当の映像に合わせる二段構えにする。リップシンクの細かい調整は本番音声が来てから行う(Packt の指摘に沿う)。
- 3D(VRoid)の場合は、VOICEVOX が出す音素タイミング(.lab など)からブレンドシェイプ「あいうえお」を駆動できるので、音声先行の利点がさらに大きい(推論。VOICEVOX の音素出力仕様は今回未確認)。

### Gaps
- VOICEVOX のエンジン API(audio_query)の音素長をリップシンクに使う公式ドキュメントは今回確認していない。
- ANN の本文は取得できず、検索要約に依存している。

## Q4. 2025〜2026年のインディー・AI支援アニメのワークフロー事例(順序、落とし穴、チェックポイント、キャラ一貫性)

### Takeaway
商業事例(『ツインズひなひま』2025年)でも「AIで自動生成」ではない。3DCGやモーキャプで作った素材を、AIで1枚ずつ手描き風に変換し、人が加筆する工程だった。個人向けの指南は「キャラの基準(golden reference)を先に固定」「ショット単位で生成・修正」「小さく作る」でほぼ一致している。

### Cited Findings
- 『ツインズひなひま』(2025年)は「本編95%以上のカットでAIを支援的に使用」。最終的な加筆修正は人の手。絵コンテからのセル素材生成や、3Dモデルの手描き風仕上げにAIを使った — [AIsmiley](https://aismiley.co.jp/ai_news/ai-assists-animation-production/)
- 背景は実写写真をAIでアニメ風に変換し、美術スタッフが修正 — [unwire.hk](https://unwire.hk/2024/12/14/twins-hinahima/ai/)
- 実態はモーキャプ、ゲームエンジン、3DCGの連番を演出意図に合わせて間引き、AIの追従度をパラメータで制御しながら1枚ずつ生成するというもの。静止画を1万〜1万5000枚使い、物量は作画アニメと大差ない。AIが常に省力化につながったわけではない — [ITmedia まつもとあつし「アニメノミライ」(2025-06)](https://www.itmedia.co.jp/news/article/2506/05/1250605048/2)(検索要約経由)
- 追加学習はスタッフ自身の素材に限定し、弁護士の法的チェックも受けた — [ASCII.jp](https://ascii.jp/elem/000/004/299/4299329/)
- 単発クリップは容易だが、複数ショットを一つの物語に見せるのは難しい(顔が変わる、小物の位置がずれる)。基準になる「golden reference」画像を1枚決め、ずれたら戻る — [Dreamina(CapCut)「How to Make AI Animation」](https://dreamina.capcut.com/ai-video/best-ai-animation-tools-for-creators)(ベンダー記事)
- 顔の形・髪型・服のシルエット・配色・感情のトーンは、ショット間で変えてはいけない固定要素として先に決める — [Elser AI「AI補助アニメキャラクター制作 2026」](https://www.elser.ai/ja/blog/anime-character-creation-with-ai)(ベンダー記事)
- AI動画はショット単位で制御・修正するほうが管理しやすい。小さな題材(例: 6ショット・1キャラ・1シーン・30秒)から始めるとよい — [Elser AI「30秒のアニメ短編を作る方法」](https://www.elser.ai/ja/blog/how-to-make-a-30-second-anime-short-with-ai-a-practical-beginner-workflow)(ベンダー記事)
- カメラの動きを詰め込みすぎると背景が崩れ、ちらつきが増える — [aipicks.jp(2026)](https://aipicks.jp/mag/ai-anime-video-quality-tips-2026)(検索要約経由)
- 個人でAI漫画を50ページ作った経験談: 同じプロンプトの繰り返しやシード固定だけでは人物の同一性を保てない — [DEV Community「AI manga in 2026」](https://dev.to/lidevtools/ai-manga-in-2026-what-i-learned-from-creating-50-pages-solo-33g3)

### Inferences
- 手戻りが起きやすい箇所と、順序による回避策(推論):
  1. **キャラデザの後出し変更**: 表情差分を量産した後で基準立ち絵を変えると、全差分を作り直すことになる。→ 設定(キャラ表、基準立ち絵、カラーパレット、表情リスト)を**人間がレビューして確定(凍結)してから** Codex で差分を量産する。
  2. **台本変更による尺の崩れ**: → 台本確定と VOICEVOX 生成の後に Vコンで尺をロックし、それ以降のセリフ変更はカット単位の差し替えだけにする。
  3. **カット数・差分数の見積もり漏れ**: → Vコンから「必要な表情差分・背景・ポーズのアセットリスト」を自動抽出(Claude Code)し、その後に生成する。**アセット生成はVコンの後**にする。ただし基準立ち絵だけはVコンより前に作る。
  4. **AI生成の破綻(顔・手・衣装のずれ)**: → 差分生成の直後にバッチで人がチェック(golden reference と並べて比較)。
- 人のレビューを置くべき場所(推論): ①企画・ログライン ②台本 ③キャラ表・基準立ち絵(凍結) ④Vコン(尺ロック。最重要) ⑤アセット一括チェック ⑥ラッシュ(合成後の通し) ⑦MA後の最終チェック。商業アニメでレイアウトを監督・作監がチェックするのと同じく、「量産の直前」にゲートを置く。

### Gaps
- note や Zenn の個人クリエイターによる2026年の詳細な制作記(VOICEVOX + 立ち絵 + AI差分)は、今回の検索では見つからなかった。
- Elser AI、Dreamina はベンダーで、自社ツールの宣伝を兼ねている。

## Q5. 3Dアニメ(VRoid/Blender)と2Dモーションコミック、2.5Dの工程順の違い

### Takeaway
3Dは「プリプロ(コンセプト・ストーリー・絵コンテ)→アセット(モデリング・テクスチャ・リギング)→レイアウト/previs→アニメーション→ライティング→レンダー→コンポジット→編集・音響」。2Dモーションコミックは「パネルや立ち絵の準備→カメラ・動き・尺の定義→合成・出力」。どちらも**尺(アニマティック)を先に決める**点は共通。違いは、3Dではアセット(リグ)の完成がレイアウトの前提になる点。

### Cited Findings
- 3DCGの3フェーズ: プリプロ(コンセプト、ストーリー、絵コンテ)、プロダクション(モデリング→テクスチャ→リギング→アニメーション→ライティング)、ポストプロ(レンダリング、VFX、コンポジット、サウンド) — [Tripo「3Dアニメーションパイプライン 2026年版」](https://www.tripo3d.ai/ja/blog/3d-animation-pipeline); [AWN「Producing Animation: 3D CGI Production Process」](https://www.awn.com/articles/prodani/producing-animation-3d-cgi-production-process)
- Blender Studio: previs は仮ジオメトリと仮リグで作り、承認後に本番アセットでショットを作り直す(レイアウト)。レイアウトは本番アセットでショットを組み、アニメーションとライティングに渡す工程。レイアウトや最初のブロッキングができた段階でライティングを並行して始める — [Blender Studio production log (Gold)](https://studio.blender.org/projects/gold/production-log/266/); [Blender Studio「Wing It: from concept to render」](https://studio.blender.org/blog/wing-it-from-concept-to-render/); [Blender Studio pipeline](https://studio.blender.org/blog/the-blender-studio-pipeline)
- VRoid Studio は人型アバター制作に特化しており、素体が用意されているので、モデリング知識が少なくても使える — [pixiv百科事典 VRoid](https://dic.pixiv.net/a/VRoid)
- VRoid → VRM 書き出し → Blender(VRMインポーター)→ アニメーション、という流れ — [GameFromScratch「Easy Anime Character Creation with VRoid Studio and Blender」](https://gamefromscratch.com/easy-anime-character-creation-with-vroid-studio-and-blender/)
- セルルックの主要3要素は陰影・アウトライン・リムライト — [Speaker Deck「セルルック表現」](https://speakerdeck.com/drumath2237/fei-dezainagaqing-lu-nishi-meruserurutukubiao-xian)
- Blenderでのトゥーンシェーダー自作と、コンポジット用素材のレンダリング(Project Studio Q、Blender 2.93〜3.0 時代の記事なので**古い**) — [CGWORLD「Project Studio Q」連載](https://cgworld.jp/regular/studio-q-02.html)
- モーションコミック: パネルをショットに展開し、SE・ボイス・アニメーションを加える。パララックスやカメラ移動はレイヤーの移動で付ける — [Wikipedia「Motion comic」](https://www.Wikipedia.com/wiki/Motion_comic); [Creative Bloq「Cartoon Animator 5 で motion comic」](https://creativebloq.com/features/how-to-create-motion-comics-cartoon-animator)
- モーションコミックの典型的なワークフローと、アマチュア支援を専門家インタビューで扱った研究(2025年) — [arXiv「DancingBoard」](https://arxiv.org/html/2503.09061v1)
- 日本の3DCGアニメでも、モーキャプやゲームエンジンで作った連番を素材にする工程が実用化されている(ひなひまの事例) — [ITmedia](https://www.itmedia.co.jp/news/article/2506/05/1250605048/2)

### Inferences
- **2D(立ち絵モーションコミック)の推奨順(推論)**: 企画 → 台本 → 【レビュー】→ キャラ表・基準立ち絵(ChatGPT)【凍結レビュー】→ VOICEVOX 全セリフ生成 → Vコン(仮絵と本番音声で尺ロック)【最重要レビュー】→ アセットリスト抽出 → 表情差分(Codex/gpt-image-2)と背景の生成【一括チェック】→ PSD やレイヤーで口パク・瞬き素材を作る → Remotion で合成・カメラ → DaVinci で編集・BGM・SE・MA【最終レビュー】→ 書き出し。
- **2.5D(3D空間に板ポリの立ち絵を配置)**: 2Dの順序に「レイアウト(Blender/Unity でのカメラと奥行き配置)」を加え、**Vコンの直後**に置く。立ち絵は奥行き分けのために前景・中景・背景のレイヤーに分けて生成する必要があるので、レイヤー分割の方針は**設定段階で決めておく**(後から分けると再生成が必要になる)。
- **3D(VRoid トゥーン)の推奨順**: 企画 → 台本 → キャラデザ(ChatGPT 画像)→ VRoid モデリング → VRM で Blender/Unity へ → リグ・表情ブレンドシェイプ・トゥーンシェーダーのルック確定【ルック凍結レビュー】→ VOICEVOX 音声 → Vコン/previs(仮リグでも可)【尺ロック】→ レイアウト(本番アセット)→ アニメーション(音素から口パク)→ ライティング(レイアウト後に並行可)→ レンダー → コンポジット → DaVinci で編集・MA。3Dは**ルック(シェーダー)とリグの凍結がレイアウトより前**でなければならない。後から表情シェイプを足すとアニメーションを作り直すことになる。
- 3つのスタイルに共通する不変の依存関係: 台本 → 音声 → 尺(Vコン)→ 量産。キャラ基準 → 差分・モデル → 量産。MA は映像のロック後。

### Gaps
- VRoid + Blender + VOICEVOX で短編アニメを作った個人の2025〜2026年の制作記は見つからなかった。
- Unity / Unreal での個人アニメ制作の順序に関する資料は今回調べていない。
- 「2.5D」をモーションコミック文脈で明確に定義した資料は見つからなかった。

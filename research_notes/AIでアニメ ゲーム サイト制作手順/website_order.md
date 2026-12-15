# 個人×AIコーディングエージェントによるWebサイト制作の最適な手順（アニメ/ゲーム公式・宣伝サイト、ポートフォリオ）— 2026年12月時点

調査メモ（2026-12-15）。注意: この調査セッションではWebFetch（ページ本文取得）がネットワーク制限で失敗したため（vercel.com, developers.cloudflare.com, docs.github.com, docs.netlify.com が名前解決不可）、以下は検索結果スニペットに基づく。数値は公式ページで最終確認すること。

## Q1. 標準フェーズの順序と「コンテンツファースト」の根拠

### Takeaway
業界の定説は「目的・要件 → 情報設計（サイトマップ/コンテンツモデル）→ コンテンツ（実コピー・素材）→ ワイヤー → ビジュアル/デザインシステム → 実装 → 品質（レスポンシブ/a11y/SEO/OGP/CWV）→ デプロイ → 計測 → 運用」。特に「見た目より先に何を載せるか（コンテンツモデル）を決める」ことには一貫した支持がある。ただし最終コピーを完全にそろえるのはワイヤーと並行でよい、という幅のある見解もある。

### Cited Findings
- Content-firstとは見た目より先に「何を言うか」を決める考え方で、Jeff Zeldmanが2008年ごろから提唱。「適切なデザインを作るには、デザイン開始前にコンテンツが何かを知る必要がある」— [Balsamiq: Content-first design](https://balsamiq.com/blog/content-first-design/)
- Balsamiqは、コンテンツモデリングを「ワイヤーフレーム・デザイン・UX・開発、さらにコピーライティングよりも前」に行うステップと位置づけ、ワイヤー上でコンテンツの問いに答えること（＝最初のコンテンツモデル）を推奨 — [Balsamiq: wireframes for content modeling](https://balsamiq.com/learn/articles/wireframes-content-modeling/)
- A List Apartは、各ページの内容をGoogle Docsで書き出して「テキストでワイヤーを引く」Priority Guides手法を紹介 — [A List Apart: Priority Guides](https://alistapart.com/article/priority-guides-a-content-first-alternative-to-wireframes/)
- Adobeはワイヤー/プロトタイプでlorem ipsumではなく実際の文言を使い、レイアウト定義と同時かそれ以前にコンテンツ定義を始めるよう推奨 — [Adobe Blog](https://blog.adobe.com/en/publish/2022/01/27/using-real-content-in-wireframes-prototypes)（2022年、やや古い）
- IMPACTは「デザイン先行の方が速いと思われがちだが一発で決まることは稀」とし、コンテンツ整理を最重要とする — [IMPACT](https://impactplus.com/blog/planning-website-redesign-content-first)
- 一方Zohoは「サイトの骨組みができた時点で文章が用意できているのが良い」とし、骨組み（構造）とコピーの前後関係には幅がある — [Zoho Sites](https://www.zoho.com/sites/articles/content-at-core-of-design-sitemap.html)
- Core Web Vitalsの合格基準（75パーセンタイル）: LCP ≤2.5s、INP ≤200ms、CLS ≤0.1。3指標すべて満たして合格。安定指標は年1回以上は変更しない方針 — [web.dev: Defining CWV thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds)（2026年の変更は検索では見当たらず）

### Inferences
- AIエージェント時代の推奨順序（個人向けに再構成）:
  0. 目的・ターゲット・成功指標・予算/ホスティング制約を1枚に（商用か否か＝ホスティング選定に直結）
  1. サイトマップ/IA＋コンテンツモデル（例: News{date,title,body,tags}, Character{name,cv,image,profile}, Trailer{youtubeId/mp4}, Store{platform,url}）
  2. コンテンツ素材の棚卸し・実コピー下書き（ChatGPTで画像、テキストは仮でも「実物に近い長さ」で）。キービジュアル/ロゴ/キャラ立ち絵の確定は以降のデザイン判断を拘束するため早めに
  3. ローファイ・ワイヤー（テキストワイヤーでも可）→ ここで人間レビュー①
  4. ビジュアル方向性＋デザイントークン（色・タイポ・余白）→ 人間レビュー②（スクショ比較）
  5. 実装（コンポーネント単位、1ページずつ）→ Playwrightスクショで自己レビュー＋人間レビュー③
  6. 品質パス: レスポンシブ/a11y/SEO・OGP/CWV（Lighthouse）→ レビュー④
  7. デプロイ（独自ドメイン）→ 8. 計測（Cloudflare Web Analytics等）→ 9. 運用（News追加をMarkdown/コンテンツコレクションで回す）
- AIで実装コストが劇的に下がった結果、ボトルネックは「何を載せるか」「どう見せたいか」の決定と素材制作に移る → content-firstの重要性はむしろ増す。
- CWV/OGPは後付けでも直せるが、画像サイズ指定（CLS）・動画の遅延読み込み（LCP）はコンポーネント設計時に決めておく方が手戻りが少ない。

### Gaps
- 「content-first」が成果（CVR・工数）を改善したという定量研究は見つからなかった（実務家の主張・事例ベース）。

## Q2. AIエージェントによるWeb制作の実践（2025–2026）: 仕様駆動、CLAUDE.md/AGENTS.md、スクショレビュー、コンポーネント先行

### Takeaway
実践者の共通パターンは「プランモード/仕様書で先に合意 → デザインシステム（トークン）を先に作る → コンポーネントを1つずつ → Playwrightでスクショを撮って自己批評・反復 → 人間レビュー」。ルールはAGENTS.mdを正本にCLAUDE.mdをシンボリックリンクにする方法でClaude CodeとCodex CLIを併用できる。AI特有の「ありがちな見た目（AI slop）」対策としてAnthropic公式のfrontend-designスキルがある。

### Cited Findings
- 仕様駆動開発: CodeZine記事では、CLAUDE.mdの開発ルール自体（約250行、ドキュメント種別・作業フォルダ構成）をClaude Codeに生成させ、要件定義→設計書→タスクリスト→確認後に実装、の流れ。要点は「作業単位のファイル管理」と「マスター仕様書の継続更新」— [CodeZine](https://codezine.jp/article/detail/23470?p=2)
- CLAUDE.mdには常に有効なルールを置き、テスト/ビルド成否など検証可能なチェックをエージェントに渡すことを推奨 — [Spec-driven development with Claude Code 実践ガイド](https://pasqualepillitteri.it/ja/news/29484/spec-driven-development-claude-code-jissen-gaido)
- Astro向けCLAUDE.mdでは、Astroのバージョンと出力モード（static/SSR）を明記、`.astro`コンポーネント基本で状態を持つ部分だけReact等のアイランド、`src/pages/ src/layouts/ src/content/` 構成を明記する、という助言 — [DEV: CLAUDE.md for Astro](https://dev.to/olivia_craft/claudemd-for-astro-13-rules-that-stop-ai-from-shipping-too-much-javascript-n9b); [DEV: Rebuilt company website with Astro and Claude Code](https://dev.to/aimiten/i-rebuilt-our-company-website-with-astro-and-claude-code-heres-what-actually-worked-4c3o)
- 「雑な指示だけで任せると画一的なサイトになりやすい」「人のレビュー前提」— 上記検索結果の複数記事の共通指摘（[CodeZine](https://codezine.jp/article/detail/23470?p=2) ほか）
- プランモードで、ファイル構成・デザイントークン・アニメーション方針をレビューしてから承認。「make it beautiful」と頼まず、構造化されたデザインシステムを先に作る。推奨順序は「デザインシステム（tailwind.config/globals.css）→ コンポーネントを1つずつ → スクショをレビューして反復」— [implicator.ai](https://www.implicator.ai/how-to-build-professional-web-designs-using-claude-code/); [Builder.io: Claude Code for designers](https://www.builder.io/blog/claude-code-for-designers)
- スクショ駆動フィードバックは単発コンポーネントには有効だが、ライブラリ全体ではコードの一貫性が崩れやすいので既存パターンから組む方がよい、という指摘 — [Builder.io](https://www.builder.io/blog/claude-code-for-designers)
- セマンティックトークンにするとダークモードがほぼ無償で付く／後からだとハードコード値の書き換えが必要 — [designproject.io](https://designproject.io/blog/claude-code-designer-workflow/)
- Playwright MCPループ: Brief → Generate → Capture（複数ビューポートでスクショ）→ Critique（Claudeが描画結果を読んで欠陥を探す）→ Iterate — [claude-codex.fr: workflow design playwright](https://claude-codex.fr/en/mcp/workflow-design-playwright/)。導入は `claude mcp add playwright npx @playwright/mcp@latest` — [Builder.io: Playwright MCP + Claude Code](https://www.builder.io/blog/playwright-mcp-server-claude-code); Zennでも Claude Code + Playwright MCP + Figma MCP でデザイン反映・VRT — [Zenn (rgbkids)](https://zenn.dev/rgbkids/articles/e93e6e9ade48f2)
- Classmethod: Claude Code + Playwright MCPでスクショ作成を自動化／対話型UIテスト構築 — [DevelopersIO](https://dev.classmethod.jp/articles/claude-code-playwright-screenshot-automation/); [DevelopersIO UIテスト](https://dev.classmethod.jp/articles/building-interactive-ui-tests-with-claude-code-and-playwright-mcp/)
- Anthropic公式「Improving frontend design through Skills」（2025-11-12）: モデルは「分布の中心」の汎用的出力（いわゆるAI slop）に収束しがち。frontend-designスキルはランディングページ/Reactコンポーネント構築時のみ読み込まれ、常時コンテキストを消費せずUI品質を上げる。Inter/Roboto/Arial/システムフォントや紫グラデーション等の陳腐な選択を避けるよう指示 — [claude.com](https://claude.com/resources/articles/improving-frontend-design-through-skills); 改訂（2026年6月）があったとの第三者記事は未検証 — [DEV](https://dev.to/kenimo49/anthropic-rewrote-frontend-design-skill-3-ai-design-cliches-named-with-hex-codes-22m4)
- AGENTS.md/CLAUDE.md併用: `git mv CLAUDE.md AGENTS.md && ln -s AGENTS.md CLAUDE.md` で正本を一本化 — [DEV (takashimatsuyama)](https://dev.to/takashimatsuyama/ending-the-claudemd-agentsmd-copilot-instructionsmd-sprawl-declare-one-source-verify-the-1gbb); [SSW Rules](https://www.ssw.com.au/rules/symlink-agents-to-claude)。Codex CLIは AGENTS.override.md → AGENTS.md → fallback名 の順に読む — [Codex CLI portability (2026-05)](https://codex.danielvaughan.com/2026/05/27/agent-instruction-files-agents-md-claude-md-cross-tool-portability-codex-cli/)。Claude CodeがAGENTS.mdを直接読むかは情報源間で矛盾（symlinkならどちらでも動く）。Windowsではsymlinkに注意点ありとの言及
- 体験談（Zenn）: Astro 6移行時にPages＋Workers分離構成を単一の「Workers with Assets」に統合（SSR中の自己API呼び出し不可、ASSETS予約語の競合が理由）— [Zenn (motimotinotch)](https://zenn.dev/motimotinotch/articles/da1002094396de)。Claude Codeがwrangler.tomlを.gitignoreに追加してデプロイ失敗した事例 — [Zenn (razokulover)](https://zenn.dev/razokulover/articles/7f4b4d21622bda)。Claude Codeに大半のコーディングを任せ人は指示とQAに集中 — [Zenn (nappa)](https://zenn.dev/nappa/articles/240a21eac1370b)

### Inferences
- 個人向け推奨ワークフロー:
  1. `docs/spec.md`（目的・サイトマップ・コンテンツモデル・非機能要件: CWV目標、対応ブラウザ、多言語有無）と `AGENTS.md`（スタック、コマンド、禁止事項、デザイン原則、完了条件＝`npm run build`成功＋Playwrightスクショ確認）を先に作る。CLAUDE.mdはsymlink。
  2. Claude Codeをプランモードで起動し、仕様→タスク分解→承認。
  3. トークン（色/フォント/余白/角丸/モーション）を先に実装し、スタイルガイドページ（`/styleguide`）を作らせてスクショで人間が判断。frontend-designスキルを有効化し「複数のデザイン方向性を出させて選ぶ」。
  4. コンポーネント → ページの順に実装、各段階で Playwright で 375px/768px/1440px のスクショを撮らせて自己批評。
  5. Codex CLIは「別視点のレビュアー」（差分レビュー、a11y/SEOチェック）として使うと役割分担しやすい（推論。直接の出典なし）。
- 人間のレビューチェックポイントは「仕様承認」「トークン/スタイルガイド承認」「主要ページのスクショ承認」「公開前チェックリスト（OGP/権利表記/リンク切れ/Lighthouse）」の4つが最低限。

### Gaps
- Claude Code Max/Codexの2026年12月時点の最新機能（例: 組み込みブラウザ検証機能等）の一次情報は未確認（公式ドキュメント取得不可）。
- 日本語のnote/HNでの「アニメ/ゲーム公式サイトをAIで作った」直接事例は見つからなかった。

## Q3. 推奨スタックと無料/低価格ホスティング（2026年）

### Takeaway
静的中心の宣伝サイト/ポートフォリオには Astro（静的出力）＋ Cloudflare（Workers Static Assets または Pages）が最有力。Cloudflareは2026年1月にAstroチームを買収しており、統合が進んでいる。Vercel Hobbyは非商用限定のため、作品の販売・宣伝（商用）サイトには規約上不適。GitHub Pagesは商用取引主体のサイトを禁止。Netlify無料枠は2025年9月以降クレジット制（月300クレジット、超過で一時停止）。

### Cited Findings
- Cloudflareは2026-01-16にAstro Technology Companyの買収を発表。Astroはオープンソースのまま — [Cloudflare プレスリリース](https://www.cloudflare.com/press/press-releases/2026/cloudflare-acquires-astro-to-accelerate-the-future-of-high-performance-web-development/); [Astro Blog](https://astro.build/blog/joining-cloudflare/)
- Astro 6: 本番と同じランタイムで動くVite製devサーバー、Live Content Collections安定化、CSP対応、Zod 4。GAは2026年3月との二次情報（未確認）。Rust製コンパイラが実験的 — [Cloudflare Blog](https://blog.cloudflare.com/astro-joins-cloudflare/); [heise](https://heise.de/-11207142); [DEV](https://dev.to/polliog/astro-in-2026-why-its-beating-nextjs-for-content-sites-and-what-cloudflares-acquisition-means-6kl)
- Astro公式: オンデマンドレンダリングを使う場合は `@astrojs/cloudflare` アダプター — [Astro Docs (ja)](https://docs.astro.build/ja/guides/deploy/cloudflare)
- Cloudflare Pages 無料: 月500ビルド、1サイト20,000ファイル、1ファイル最大25 MiB、ビルドタイムアウト20分。有料は2026-01から100,000ファイルに拡大（無料は20,000のまま）— [CF Pages limits](https://developers.cloudflare.com/pages/platform/limits/); [CF changelog 2026-01-23](https://developers.cloudflare.com/changelog/post/2026-01-23-pages-file-limit-increase/index.md)。一部プレビュー版ページに「月100ビルド」の記載があり矛盾（本体ページの500を優先）
- Workers Builds 無料: 月3,000ビルド分、同時1 — [Workers Builds limits](https://developers.cloudflare.com/workers/ci-cd/builds/limits-and-pricing/)
- Cloudflareは新規プロジェクトにWorkers Static Assetsを推奨し新機能はそちらに集中（第三者記事による、公式文言は未確認）。Pagesからの移行ガイドあり。静的アセットへのリクエストはWorkersでもPages同様無料。Workersはデフォルトで静的アセットをスクリプトより先に配信（`assets.run_worker_first`で変更）— [CF: Migrate from Pages](https://developers.cloudflare.com/workers/static-assets/migrate-from-pages/); [DEV: Pages vs Workers in 2026](https://dev.to/rickcogley/cloudflare-pages-vs-workers-in-2026-migration-guide-ka7); [CF Blog: converging](https://blog.cloudflare.com/pages-and-workers-are-converging-into-one-experience/)
- Vercel Hobby: 「個人・非商用利用のみ。商用利用はすべてPro/Enterpriseが必要」。含有量 Fast Data Transfer 100GB/月、Edge Requests 1M/月、Fast Origin Transfer 10GB。超過時はチームの一時停止（30日待ち）や制限の可能性。Vercelは予告なくHobbyのプロジェクトを停止できる（ToS）— [Vercel Fair use guidelines](https://vercel.com/docs/limits/fair-use-guidelines); [Vercel Hobby](https://vercel.com/docs/plans/hobby); [Vercel Terms](https://vercel.com/terms); [Vercel Pricing](https://vercel.com/pricing)。フォーラムでは「課金する/する意図がある時点で商用」とのスタッフ回答 — [Vercel Community](https://community.vercel.com/t/is-hobby-plan-suitable-for-a-saas-prototype/7205)
- GitHub Pages: 公開サイト最大1GB、帯域ソフト上限100GB/月、デプロイ10分でタイムアウト、Jekyll既定ビルドは10回/時のソフト上限（Actionsは対象外）。「オンラインビジネス、EC、商取引や商用SaaSを主目的とするサイトの無料ホスティングとしての利用は不可」— [GitHub Docs: Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- Netlify: 2025-09-04以降の新規チームはクレジット制。Free=月300クレジット、超過分の購入不可で、使い切るとプロジェクトは次サイクルまで一時停止。本番デプロイ1回15クレジット（プレビュー/ブランチデプロイは無料）、同時ビルド1。2026-04更新でフォーム送信はFree/Personalで無制限。2025-09-04以前のチームはレガシー（帯域100GB・ビルド300分/月）— [Netlify Pricing](https://netlify.com/pricing); [Netlify changelog 2026-04-14](https://www.netlify.com/changelog/2026-04-14-pricing-updates-april-2026/); [Netlify Pro vs Free](https://www.netlify.com/pricing/pro-vs-free.md); [Netlify docs: how credits work](https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/how-credits-work/)

### Inferences
- 個人のアニメ/ゲーム宣伝サイト＝販売誘導を含むため「商用」と見なされる可能性が高い → Vercel Hobbyは避け、Cloudflare（無料プランに商用禁止条項の言及は検索結果になし）を第一候補。GitHub Pagesは「商取引が主目的」でなければグレーだが、ストアリンク中心の宣伝サイトはリスクを避けるならCloudflare。
- Netlify Freeは本番デプロイ15クレジット×20回で300に達するため、AIで頻繁に本番デプロイする運用とは相性が悪い（計算による推論）。
- スタック選定: ニュース＋キャラ＋トレーラー中心なら Astro（静的、Content Collections、画像最適化、ゼロJS既定）＞ Next.js（Vercel前提機能が多く、静的なら `output: 'export'`）＞ 素のHTML（1ページLPなら最速、ただしNews運用で破綻しやすい）。

### Gaps
- Cloudflare無料プランの利用規約上の商用可否を一次資料で確認できず（取得不可）。
- Next.jsの2026年最新版（静的エクスポート制約）の一次情報は未取得。

## Q4. アニメ/ゲーム宣伝サイト固有事項（トレーラー、キャラページ、OGP、ニュース、ストアリンク、権利表記、AI開示、WebGL/Remotion埋め込み）

### Takeaway
公式アニメサイトは「ティザー（KV＋PV＋スタッフ）→ キャラクター設定の段階的公開 → ニュース更新」という段階公開型が定番で、サイトはニュースとキャラを差分追加しやすい構造にすべき。WebGLビルドはContent-Encoding/Content-Typeヘッダと25MiB/ファイル制限が要注意。VOICEVOXは「VOICEVOX:キャラ名」のクレジット必須（ずんだもん等はクレジットなし商用は有償）。AI利用開示は日本では法的義務なしだが、2026年8月の政府プリンシプル・コード、EU AI法50条（2026年8月適用）で透明性の要請が強まっている。

### Cited Findings
- 典型的な公開順序: ティザー映像＋制作スタジオ＋声優情報の同時発表 — [電ファミ](https://news.denfaminicogamer.jp/news/2408082g)；ティザービジュアル・ティザーPV・メインスタッフ同時公開 — [anime.eiga.com](https://anime.eiga.com/news/101689)；公式サイトオープンと同時にKV第1弾・キャラ設定公開 — [アニメ!アニメ!](https://animeanime.jp/article/2018/02/06/36699.html)；キャラ設定画を順次解禁 — [Gamer](https://www.gamer.ne.jp/news/201810050087/)；放送に合わせサイトが変化する演出（ベルセルク）— [Real Sound](https://realsound.jp/movie/2022/12/post-1225586_2.html)
- Unity WebGL: gzip/Brotliのビルド圧縮に対応する `Content-Encoding` ヘッダを付ける必要。Brotliは主要ブラウザでHTTPSのみネイティブ対応。`.wasm` は `application/wasm`。ヘッダ制御できない場合は Decompression Fallback（`.unityweb`）— [Unity Docs: Deploy a Web application](https://docs.unity.com/en-us/engine/current/manual/platform-specific/webgl/building-distribution/deploying)
- Cloudflare Pagesは1アセット最大25 MiB — [CF Pages limits](https://developers.cloudflare.com/pages/platform/limits/)（WebGLの.data/.wasmが超える場合は分割や別ストレージ（R2等）が必要。CFがContent-Encodingを再エンコードする挙動との干渉は未検証）
- Remotion: 個人および3人以下の組織はFree License、機能差なし。Playerでのプレビューはレンダー数にカウントされない。Company License/Automators（$0.01/render、月$100最低）等の有料体系は会社向け — [Remotion License FAQ](https://www.remotion.dev/docs/license/faq); [Remotion Pricing](https://www.remotion.dev/docs/license/pricing)。Remotion 5.0でライセンスが若干変更予定との記載あり — [LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)。※検索要約に「Player埋め込みはCompany License」とする記述があったが、これは会社（4人以上）向け条項の文脈と思われ、個人には当てはまらない可能性が高い（要一次確認）
- VOICEVOX: 本体はOSSで無料商用可だがキャラごとの規約参照が必要 — [ニコニコ大百科](https://dic.nicovideo.jp/a/voicevox)。「VOICEVOX:キャラクター名」形式のクレジット、キャラごとの禁止事項（政治・宗教・成人向け等）— [crystal-method](https://crystal-method.com/blog/voicevox-commercial/)。ずんだもん関連アプリでも「VOICEVOX:ずんだもん」表記を必須と案内 — [App Store](https://apps.apple.com/app/id6468403059)。東北ずん子系キャラはクレジットなし商用利用は1キャラ40万円(+税)の契約 — [VOICEVOX wiki (wikiwiki)](https://wikiwiki.jp/voicevox/%E6%9D%B1%E5%8C%97%E3%81%8D%E3%82%8A%E3%81%9F%E3%82%93)（非公式wiki、zunko.jp公式で要確認）。Voicegerの「Voiceger:Zundamon」は別音源の規約で混同注意
- AI利用開示: 知的財産戦略本部が2026-08-25に「生成AIの適切な利活用等に向けた知的財産の保護及び透明性に関するプリンシプル・コード」を公表 — [カレントアウェアネス(NDL)](https://current.ndl.go.jp/car/284024); [内閣官房 資料](https://www.cas.go.jp/jp/seisakukaigi/titeki2/ai_kentoukai/kaisai/pdf/ai_principle_code.pdf)。経産省「コンテンツ制作のための生成AI利活用ガイドブック」（2024年7月版、ゲーム/アニメ/広告別の留意点）— [METI](https://www.meti.go.jp/policy/mono_info_service/contents/ai_guidebook_set.pdf)。日本の現行法でAI開示義務はないが任意開示推奨、EU AI法50条の透明性義務は2026年8月適用（民間解説）— [お名前.com](https://www.onamae.com/business/article/304518/)。YouTubeは2026年5月に写実的AI使用の自動検出ラベルを発表 — [ISSOH](https://www.issoh.co.jp/tech/details/12286/)

### Inferences
- サイト構成テンプレ（アニメ/ゲーム）: Top（KV＋トレーラー＋最新News3件＋ストアCTA）/ News（一覧・詳細、各記事に個別OGP）/ Story / Character（一覧＋詳細、キャスト/VOICEVOXクレジット）/ Trailer・Movie / Game（WebGLプレイ or ストアリンク）/ Staff・Credits / Special（壁紙・SNSアイコン）/ FAQ・規約（AI利用開示、ガイドライン、二次創作ポリシー）。
- 実装上の注意:
  - トレーラーはYouTube埋め込みを「ライトYouTube（サムネ画像＋クリックで iframe）」にしてLCP悪化を防ぐ。Remotion作品は事前レンダリングしたMP4（poster画像付き、preload="none"）が最も軽く、Player埋め込みは不要なことが多い。
  - OGP: ページごとの og:title/description/image（1200×630）とX用 twitter:card=summary_large_image。Astroならビルド時にOG画像を自動生成させる（Satori等）とAIに頼みやすい。
  - WebGLゲームは別ページ/別サブドメインに隔離し、トップには静止画/動画のみ（CWV保護）。ヘッダは `_headers` で設定、25MiB超ファイルはR2等。
  - 権利表記はフッター＋Creditsページ。VOICEVOX・使用フォント・BGM・AIツール（ChatGPT画像、Claude/Codexでの実装）を列挙。
- AI生成画像はC2PAメタデータが付与される場合があり、プラットフォームの自動ラベルに影響し得るため、開示方針はサイトとSNSで一貫させる（推論）。

### Gaps
- Cloudflare上でUnity Brotliビルドを配信する際のContent-Encoding挙動の公式説明は取得できず。Godot等他エンジンのWebビルド（SharedArrayBuffer用 COOP/COEP ヘッダ）も未調査。
- ずんだもん等の公式規約原文（zunko.jp, voicevox.hiroshiba.jp）は取得できず。
- OGP実装の日本語一次情報（アニメ公式サイト事例）は検索で得られず。

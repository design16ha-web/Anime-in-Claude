# マルチAI制作のオーケストレーション実践と、制作ダッシュボードの設計パターン(2026年12月時点)

調査日: 2026-12-15。対象: 個人クリエイターが Claude Code(Max プラン、ディレクター役)、Codex CLI(画像バリエーション)、ChatGPT(キャラクターアート)と VOICEVOX / Blender / Unity / Unreal / Remotion / DaVinci Resolve Studio を組み合わせて、アニメ映像・ゲーム・Web サイトを作る場合。

調査環境の制約: このセッションのネットワークでは developers.openai.com、kitsu.cg-wire.com、blog.cg-wire.com、www.nngroup.com を直接取得できなかった(DNS 解決が許可されていない)。そのため OpenAI Codex、Kitsu、NN/g に関する記述は検索結果のスニペットと二次情報に基づく。下記では該当箇所ごとに明記する。Anthropic の公式ドキュメント(code.claude.com、platform.claude.com)は全文を取得して確認した。

---

## 1. 複数AIエージェントのオーケストレーション実践(spec-first、タスク分解、CLAUDE.md / AGENTS.md、サブエージェント、人の確認ポイント、git、再現性)

### Takeaway
2026年末時点の Anthropic 公式ガイドの軸は4つある。リポジトリから読み取れない情報だけを書き残す、AI自身が実行できる合否チェックを渡す、例外を許さないルールはプロンプトではなくフックや拒否ルールで強制する、無人実行には「完了条件・自己検証・触れてよい範囲・停止条件・人の承認」の5点を揃える。spec-first は「インタビューさせて SPEC.md を書かせ、新しいセッションでそこから作らせる」形が公式に推奨されている。

### Cited Findings
**指示の種類(非決定的と決定的)**
- 指示には2種類ある。非決定的な指示(プロンプト、CLAUDE.md、skill)は守るかどうかをモデルが判断する。決定的な指示(hook、deny ルール、managed settings)は Claude Code(ハーネス)が毎回強制する。「CLAUDE.md の行を強調しても守られないなら、その行は hook にすべきというサイン」 — [Claude Code Best practices](https://code.claude.com/docs/en/best-practices)
- 同じページの対応表: 完了判定は、非決定的なら「証拠の要求、`/goal`、`/code-review`」、決定的なら「テスト、型チェック、Stop hook、CI」。支出は「effort 水準」と「`--max-turns` / `--max-budget-usd` / spend limit」。最終決定権は「Claudeの要約」と「ブランチ保護、マージを承認する人」 — [Best practices](https://code.claude.com/docs/en/best-practices)

**spec-first / plan-then-execute**
- 要件が固まっていない場合は「仕様を書けるようになるまで私にインタビューし、SPEC.md に書け」と頼む。Claude は未決事項を多肢選択で質問してくる。SPEC.md ができたら**新しいセッションを開始**して、クリーンなコンテキストと書面化された完了定義から実装を始める。SPEC.md は後のレビュー基準にもなる — [Best practices](https://code.claude.com/docs/en/best-practices)
- 複雑なタスクでは実装前に Shift+Tab で plan mode に入り、Claude にコードベースを調べさせて方針を提案させ、承認してから進める。方向違いによる高コストの手戻りを防げる — [Manage costs effectively](https://code.claude.com/docs/en/costs.md)
- レビューは仕様と照らし合わせる形で行う。例:「サブエージェントで diff を SPEC.md と照合し、全要件が実装済みかを確認、正しさに関わるギャップのみ報告し、スタイルは無視」。「skip style」を外すと、レビュアーは必ず何かを見つけ、全部直すと不要な抽象化が増える — [Best practices](https://code.claude.com/docs/en/best-practices)

**CLAUDE.md / AGENTS.md**
- CLAUDE.md は毎セッション読み込まれ、全行が毎タスクの注意を少しずつ消費する。書くのは、検証コマンド(テスト・型チェック・lint)、紛らわしい箇所、リポジトリにない決定事項、2回以上訂正したことだけにする。「アーキテクチャやファイル構成の説明はもう不要(Claude が自分で読む)」 — [Best practices](https://code.claude.com/docs/en/best-practices)
- CLAUDE.md は 200 行未満が目安。特定ワークフロー用の詳しい手順は、必要時のみ読み込まれる skill に移す — [Manage costs effectively](https://code.claude.com/docs/en/costs.md)
- Codex は `~/.codex/AGENTS.md`(グローバル)、プロジェクトの AGENTS.md、サブディレクトリの AGENTS.override.md を階層的に連結する。恒久ルールは毎回のプロンプトではなく AGENTS.md に置く(公式ページは直接取得できず、第三者ブログ経由の情報) — [Advanced AGENTS.md Patterns (Daniel Vaughan)](https://codex.danielvaughan.com/2026/03/29/agents-md-monorepo-patterns/)、[Prompting GPT-5.5 in Codex CLI](https://codex.danielvaughan.com/2026/05/09/prompting-gpt-5-5-in-codex-cli-outcome-first-agents-md-reasoning-effort/)
- AGENTS.md の効率への影響を扱った arXiv 研究があるが、対象は gpt-5.2-codex と 26 リポジトリに限られる — [arXiv 2601.20404](https://arxiv.org/pdf/2601.20404)

**サブエージェント**
- サブエージェントが役立つのは、独立作業の並列化、長い出力をメインの会話から隔離すること、書いた過程を見ていない新鮮なレビュアーを得ること、ツールを制限した役割(読み取り専用レビュアー)を作ることの4つ。コストはトークンで、メインと同じ使用枠を消費する。新しいサブエージェントはコンテキストを集め直すため、かえって遅くなることもある。「同じタスクをサブエージェントに渡しても答えは賢くならない」 — [Best practices](https://code.claude.com/docs/en/best-practices)
- 安価にする方法: 単純作業は `model: haiku`、結果は短い要約で返させる、`/usage` でサブエージェント別の消費を確認、`.claude/agents/` で `tools: Read, Grep, Glob` に制限して編集不可のレビュアーにする — [Best practices](https://code.claude.com/docs/en/best-practices)
- Agent teams は、チームメイトを plan mode で動かすと通常セッションの約7倍のトークンを使う。チームは小さく、チームメイトには Sonnet を使い、終わったら停止する — [Manage costs effectively](https://code.claude.com/docs/en/costs.md)

**人の確認ポイント(HITL)と検証**
- 合否が返るチェック(テスト、ビルドの終了コード、linter、フィクスチャとの diff スクリプト、モックアップと並べたブラウザのスクリーンショット)を渡すと、Claude が自分でループを閉じられる。完了報告には証拠(実行したコマンドと出力、スクリーンショット)を求める — [Best practices](https://code.claude.com/docs/en/best-practices)
- Stop hook は、終了コード 2 で Claude の終了をブロックして作業に戻す(例: `pnpm tsc --noEmit 1>&2 || exit 2`)。連続8回ブロックすると上限で解除される — [Best practices](https://code.claude.com/docs/en/best-practices)
- 最初の1分は見守る。逸れたら Esc。2回訂正してもだめなら `/clear` して、学んだことを反映した新しいプロンプトで出し直す。`/rewind` でコードと会話をチェックポイントに戻せる。ただし Bash だけが触ったファイルは復元されないため、git と併用する — [Best practices](https://code.claude.com/docs/en/best-practices)
- 無人実行前の5問: ①完了の定義(goal 条件、spec ファイル、緑にすべき失敗テスト) ②自己検証手段 ③触れてよい範囲(permission、sandbox、worktree、push 可能なブランチ) ④停止条件(`--max-turns`、`--max-budget-usd`) ⑤成果物の行き先と承認者(PR、要約、人によるマージ/デプロイ承認) — [Best practices](https://code.claude.com/docs/en/best-practices)

**再現性(チャットよりスクリプト)と並列化**
- `claude -p` で一回実行して終了できるので、CI・git hook・シェルループに組み込める。推奨フラグは `--allowedTools`、`--permission-mode dontAsk`、`--max-turns`、`--output-format json`。まず3件で試してプロンプトを直してから全件流す — [Best practices](https://code.claude.com/docs/en/best-practices)
- 定期実行はセッション内なら `/loop`、PC を閉じていても動かすなら `/schedule`(クラウドの scheduled task)。事前に main ブランチを保護しておく — [Best practices](https://code.claude.com/docs/en/best-practices)
- 並列作業はそれぞれ別の worktree で行う(`claude -w name`)。gitignore 対象の小さなファイルは `.worktreeinclude` でコピーする。`/batch` は大きな機械的変更を 5〜30 単位に分け、承認後に単位ごとの worktree で PR を作る。`claude agents`(リサーチプレビュー)ではバックグラウンド実行を一画面で一覧できる — [Best practices](https://code.claude.com/docs/en/best-practices)

**git によるアセット管理**
- Git LFS は大きなバイナリをポインタファイルに置き換え、実体を LFS サーバーに置く。ロック機能があり、マージできない画像・動画・3D モデルは一度に1人だけがロックできる — [Atlassian: Working with Git LFS Files](https://confluence.atlassian.com/bitbucketserver/working-with-git-lfs-files-1026535106.html)(バージョン別ページ: [例](https://confluence.atlassian.com/bitbucketserver103/working-with-git-lfs-files-1822721602.html))
- `.gitattributes` はエンジンのコンテンツを入れる前にコミットする。後から LFS を導入するのは格段に難しい。Unity は Asset Serialization を Force Text にし、UnityYAMLMerge をマージドライバに設定する。Unreal は .uasset/.umap を LFS で管理し、Saved/ と DerivedDataCache/ は除外する(二次情報のガイド) — [Outlook Respawn: How to use Git for game projects](https://respawn.outlookindia.com/gaming/gaming-guides/how-to-use-git-and-version-control-for-game-projects)
- 同じガイドは、10〜15人以上かつ 50GB 超なら Perforce が現実的とするが、ベンチマークの裏付けはない意見である — 同上

### Inferences
- ダッシュボードは「ディレクター(Claude Code)が SPEC.md / 工程表を読んで次の作業を決め、各ツールにはスクリプト(`claude -p`、`codex exec`、VOICEVOX エンジン API、Blender `--background --python`、Remotion CLI など)で発注する」という構成を可視化するのが自然だと考える。チャットに残った指示ではなく、プロジェクトの `prompts/` や `scripts/` に置かれた再現可能な指示を「タスクカード」として出すのがよい。
- 各フェーズの終わりに「人の承認ゲート」を置き、Claude 公式の5問(完了定義・検証・範囲・停止・承認者)をタスク作成フォームの必須欄にすると、ガイドラインをそのまま UI に写せる。
- 生成画像やボイスなどのバイナリは Git LFS に入れ、`.gitattributes` をプロジェクト作成時のテンプレートに含めるべきだ。個人制作なら LFS で十分と推測するが、容量の上限はホスティングサービスによって異なる。
- CLAUDE.md と AGENTS.md の内容はツールごとに分かれるので、共通ルール(命名規則、出力先フォルダ、スタイルガイドの参照先)は1つのファイルに集約し、各ファイルからはそこを参照させると二重管理を避けられる(推論。公式の推奨ではない)。

### Gaps
- OpenAI 公式の Codex ドキュメント(developers.openai.com)は直接取得できず、AGENTS.md の階層や `codex exec` の公式の推奨フラグは一次情報で確認できていない。
- ChatGPT や Codex による画像生成ワークフローの再現性(seed の固定、プロンプト履歴の保存方法)について、公式のベストプラクティスは見つからなかった。
- Blender に特化した Git LFS の推奨は検索結果になかった。

---

## 2. ツール別のモデル・effort 選択とコスト/利用上限の管理(Claude Max、ChatGPT/Codex)

### Takeaway
Claude Code では effort が思考量の主な制御手段である。Opus 5.5 の既定は medium。見落としやすいケースのある作業には high/xhigh、素早い往復には low を使い、max は無人で取り組ませる難問に限る。Codex は `model_reasoning_effort`(minimal|low|medium|high|xhigh。受け付ける値は CLI のバージョンによる)を config.toml、プロファイル、`-c` で設定できる。両社ともサブスクリプションは「5時間の窓と週次上限」型で、ダッシュボードには残量の表示が必要になる。

### Cited Findings
**Anthropic(Claude Code / API)**
- Claude Code では Fable 5.2、Opus 5.5、Sonnet 5.5、Haiku 5.5 の既定 effort が `medium` で、「明確な範囲の日常的な機能開発には十分」とされる。high/xhigh に上げるのは「見落としやすいケースが成否を分けるとき(他人が書いたコードのバグ、不安定なテスト、スキーマ変更)」。low に下げるのは「毎回結果をレビューしながら素早く往復するとき(ブレスト、初稿、数ファイルのリネーム)」。max は「無人で取り組ませる難問(セキュリティ脆弱性の探索など)」向けで、普通のタスクでは考えすぎてコストが増え、high より良くならないこともある。単発で深く考えさせたいときは `ultrathink` をプロンプトに入れる — [Best practices](https://code.claude.com/docs/en/best-practices)
- モデル選択: 既定の Opus 5.5 でほとんどのコーディングをこなせる。Sonnet は定型作業で安い。Haiku は単純なサブエージェント向け。`/model fable` で Claude Fable 5.2 を使える — [Best practices](https://code.claude.com/docs/en/best-practices)
- API の effort 水準表: `max` は最深の推論、`xhigh` は 30 分超・数百万トークン規模の長時間エージェント/コーディング、`high` は複雑な推論や難しいコーディング(Opus 5.5 と Haiku 5.5 以外では既定)、`medium` は速度・コスト・性能のバランス(Opus 5.5 / Haiku 5.5 の既定)、`low` は最も効率的で、サブエージェントなど単純なタスク向け。effort は厳密な予算ではなく行動上のシグナルで、思考・テキスト・ツール呼び出しのすべてに影響する — [Effort (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/effort)
- Haiku 5.5 は low だと長いエージェントプロンプトで「検索を飛ばす、早く止まる、チェックを飛ばす」可能性が高くなる — [Effort](https://platform.claude.com/docs/en/build-with-claude/effort)
- top-level の effort を会話の途中で変えるとプロンプトキャッシュが無効になることがある。対応モデル(Opus 5.5 など)ではメッセージ単位の effort 変更を使えばキャッシュが保たれる — [Effort](https://platform.claude.com/docs/en/build-with-claude/effort)

**Claude の利用上限(Max プラン)**
- Team/Enterprise の席ごとの割り当ては、5時間のローリング窓と週次の窓で回復し、Claude chat や Cowork と共有される(公式。個人プランも同じ構造とする二次情報が多い) — [Manage costs effectively](https://code.claude.com/docs/en/costs.md)
- 「session limit / weekly limit に達した」はモデル共通の上限で、`/model` で切り替えても回復しない。「Opus limit」のようなモデル別の上限なら、別系統のモデルに切り替えて作業を続けられる。v2.1.234 以降は、リセット後に中断したタスクを自動で再開できる — [Manage costs effectively](https://code.claude.com/docs/en/costs.md)
- `/usage` には、Pro/Max/Ultra でプラン使用量バー、skill・サブエージェント・プラグイン・MCP 別の消費割合、10% 以上を占める改善提案(例「max から high に下げる」「CLAUDE.md を削る」)、重い `/loop` が表示される。`f` キーで提案を自動適用できる — [Manage costs effectively](https://code.claude.com/docs/en/costs.md)
- 長いセッションで使用量が増える要因: 長いコンテキスト、キャッシュミス(サブスクリプションではキャッシュ寿命が約1時間)、`/loop`、バックグラウンドのチェックイン、サブエージェント、`/compact` 自体 — [Manage costs effectively](https://code.claude.com/docs/en/costs.md)、[Best practices](https://code.claude.com/docs/en/best-practices)
- 2026年の変更(二次情報で、公式では未確認): 2026年5月6日に Pro/Max/Team の5時間上限が2倍になった。2026年10月30日に Max 5x が「Max」、Max 20x が「Ultra」に改名され、認証済み Ultra は5時間上限がなくなったとの報道もある。ただし情報源の間で食い違いがある — [The New Stack: Claude Ultra session limit](https://thenewstack.io/claude-ultra-session-limit/)、[Verdent: limits doubled May 2026](https://www.verdent.ai/guides/claude-code-limits-doubled-may-2026)、[Dupple: Claude Usage Limits 2026](https://dupple.com/learn/claude-usage-limits)。なお公式の costs ページには「Pro, Max, Ultra」という3プランの表記があり、Ultra プランが存在すること自体は確認できる — [Manage costs effectively](https://code.claude.com/docs/en/costs.md)

**OpenAI Codex / ChatGPT**(公式ページは直接取得できず、検索スニペットに基づく)
- 公式のサンプル config では `model_reasoning_effort` の値が minimal | low | medium | high | xhigh とされる。plan mode 専用の `plan_mode_reasoning_effort` があり、未設定時の既定は medium。設定場所は config.toml、プロファイル、`-c model_reasoning_effort=high` による一時上書き — [Codex Sample Configuration](https://developers.openai.com/codex/config-sample.md)、[Codex Advanced Configuration](https://developers.openai.com/codex/config-advanced)、[Mintlify mirror](https://www.mintlify.com/openai/codex/configuration/advanced)
- 古いバージョンでは `minimal` が拒否された事例があり、受け付ける値は CLI のバージョンによる — [GitHub openai/codex issue #2296](https://github.com/openai/codex/issues/2296)
- Codex の使用量は、モデル、実行場所、タスクの複雑さ、コンテキスト、推論、速度、ツールによって変わる。Codex と他の ChatGPT 機能は共通の割り当てとクレジットプールを使う。残量は CLI セッション内の `/status` で確認できる。プラン別の具体的な数値は pricing ページを参照する必要があるが、取得できなかった — [OpenAI Help: Codex usage limits](https://help.openai.com/en/articles/11369540-codex-usage-limits)、[Codex Pricing](https://developers.openai.com/codex/pricing.md)
- 第三者の推奨は「大半は medium、難問は high / xhigh」。プロンプトごとではなくプロファイルごとに effort を固定するとよいとされる — [Daniel Vaughan: Prompting GPT-5.5 in Codex CLI](https://codex.danielvaughan.com/2026/05/09/prompting-gpt-5-5-in-codex-cli-outcome-first-agents-md-reasoning-effort/)
- 非査読の arXiv(SlackBench)では、Codex CLI と GPT-5.5 の総合スコアが low 40.89 → medium 45.52 → high 52.38 と上がった — [SlackBench arXiv 2611.05512](https://arxiv.org/pdf/2611.05512)

### Inferences
- ダッシュボードの「ツール設定パネル」には、ツールごとに model・effort(Claude: low/medium/high/xhigh/max、Codex: minimal〜xhigh)と既定値、推奨プリセットを並べるとよい。プリセット案: 「ブレスト・下書き → low」「通常の実装・素材発注 → medium」「統合・難バグ・最終チェック → high/xhigh」「無人の難問 → max」。これらはドキュメントの記述をタスク種別に写したものだ。
- 公式に「モデル切替では回復しない共通上限」と「モデル別上限」の区別があるので、使用量メーターは「5時間窓 / 週次 / モデル別」を分けて表示するべきだ。Claude 側の値は `/usage`、Codex 側は `/status` から取るか手入力にする。現時点で公開 API から自動取得できるかは未確認なので、モックアップでは手動更新か CLI 出力の取り込みを想定する。
- サブエージェントや `/loop` は使用量を目に見えにくい形で消費するので、ダッシュボードに「動いているバックグラウンド作業」の一覧を出すと有効だと考える。

### Gaps
- Codex と ChatGPT(画像生成を含む)のプラン別の具体的な上限値は、公式ページを取得できず確認できていない。ChatGPT 画像生成の上限とモデル名も同様。
- Max/Ultra の改名と5時間上限撤廃は二次情報のみで、Anthropic の一次情報では確認できなかった。
- Codex CLI で画像バリエーションを生成するときの推奨 effort について、公式情報は見つからなかった。

---

## 3. 制作管理ツール(Kitsu、Autodesk Flow Production Tracking、ftrack、Hacknplan、汎用ボード)の UI パターンと評判

### Takeaway
映像・アニメ系の追跡ツールに共通する画面は5つある。①ショット/アセット × 工程(パイプラインステップ)のステータス表、②タスク一覧とステータスのワークフロー(To Do → WIP → 承認待ち → リテイク → 完了)、③バージョン付きのレビュー/プレイリスト(デイリー/ウィークリー/クライアント)、④スケジュールとバーンダウンのグラフ、⑤自分の担当タスクやスーパーバイザー用キュー。ゲーム系の Hacknplan は、分野別のカンバンと「生きた設計ドキュメント」の連結が特徴だ。個人制作向けには「軽さ」が評価の分かれ目になる。

### Cited Findings
**Kitsu(CGWire、オープンソース)**
- 既定のタスクステータスは To Do、Work In Progress、Waiting For Approval、Retake、Done で、名前の変更や追加ができる。ルールによるステータスの自動変更も可能(Mintlify 上の非公式ミラーの情報) — [Kitsu task status (Mintlify mirror)](https://www.mintlify.com/cgwire/kitsu/tasks/task-status)
- レビューはプレイリストとコメントパネルで行う。コメントで Approved / Rejected を設定でき、同じショットの2つのタスクを並べて比較でき、動画に直接描き込める。プレイリストはデイリー/ウィークリー用の内部向けとクライアント向けに分かれる。クライアントのコメントはスーパーバイザーと PM にだけ見え、アーティストにはステータスのみが見える。Review Room では再生や一時停止、フレーム選択が参加者全員に同期される — [Kitsu Playlists (Mintlify mirror)](https://www.mintlify.com/cgwire/kitsu/features/playlists)、[Kitsu docs: Create a playlist](https://kitsu.cg-wire.com/playlist/)、[Client Playlists](https://kitsu.cg-wire.com/playlist-client/)、[Daily & Weekly review](https://kitsu.cg-wire.com/review-weekly/)、[Task Supervision](https://kitsu.cg-wire.com/supervisor-tasks/)(公式ページは検索スニペットで確認、本文は未取得)
- Blender Studio は自社パイプラインで Kitsu を使い、Blender アドオンで連携している — [Blender Studio: Kitsu user guide](https://studio.blender.org/tools/user-guide/kitsu)、[The Blender Studio Pipeline](https://studio.blender.org/blog/the-blender-studio-pipeline)
- CGWire のブログには、2026年版の「アニメプロデューサーが追うべき7種のレポート」と「Kitsu での 2D 制作セットアップ」の記事がある(本文は取得できず、タイトルのみ確認) — [7 Report Types All Animation Producers Need (2026)](https://blog.cg-wire.com/how-animation-producers-track-production)、[Setting Up a 2D Production in Kitsu (2026)](https://blog.cg-wire.com/kitsu-2d-production-setup)
- 評判: AlternativeTo では「中小アニメスタジオ向け」「モダンで直感的な UI、強力な Python API」と評され、「有料プランもあるオープンソース」とされる。ただし匿名コメント1件に基づく — [AlternativeTo: CGWire Kitsu](https://alternativeto.net/software/cgwire--kitsu)

**Autodesk Flow Production Tracking(旧 ShotGrid / Shotgun)**
- ショットとアセットをパイプライン全体でリアルタイムに追跡し、ダッシュボードや期限・ステータスのビューを備える。グラフウィジェット、時系列、ステータス履歴、バーンダウンチャートがある。メディアライブラリからプレイリストを作ってノートを付けられ、ブラウザまたは RV で再生できる。クライアント用の保護サイトもある。Maya、3ds Max、Blender、Unreal と連携し、Python/REST API を持つ(Autodesk のマーケティングページ) — [Key features of Flow Production Tracking](https://www.autodesk.com/products/flow-production-tracking/features)、[What is Flow Production Tracking?](https://www.autodesk.com/products/flow-production-tracking/overview)
- 運用の重さを示す間接的な証拠として、「プロジェクトごとに ShotGrid/Flow PT を一から構築・保守する」専任職の求人がある — [Greenhouse job posting (Swaybox Studios)](https://job-boards.greenhouse.io/swayboxstudios/jobs/4001208009)

**ftrack(Backlight)**
- Studio Overview は、プロジェクトや部署をまたいで全体を一画面で見て、開始から終了までスケジュールし、進捗を追う機能。Tasks Spreadsheet ではカスタム属性でグループ化できる。レビューセッションには、タイムスタンプ付きの注釈、PDF 出力、全員を同期させる Presentation Mode がある。ダッシュボードにはサムネイル、ステータス表示、タスクカテゴリが並ぶ — [ftrack features](https://www.ftrack.com/en/features)、[ftrack Studio](https://www.ftrack.com/en/studio)、[CG Channel: ftrack Studio 4](https://www.cgchannel.com/2022/03/ftrack-releases-ftrack-studio-4)(2022年の記事で古い)
- 2022年にサイドバーとレビューツールを刷新した(ベンダーのプレスリリースで、ユーザーの評価ではない) — [BusinessWire 2022](https://www.businesswire.com/news/home/20220420005361/en/ftrack-reimagines-ftrack-Review-and-launches-cineSync-5-the-next-generation-of-media-review)

**Hacknplan(ゲーム向け)**
- プログラミング、アート、デザイン、オーディオ、プロダクションごとに専用のカンバンを持ち、日付・依存関係・担当で連結する。分野ごとにステータス定義と粒度を変えられる。ブロック型でリアルタイム共同編集できるゲームデザインドキュメントがタスクと連結されている。変更履歴が残る — [HacknPlan](https://hacknplan.com/)、[Boards: Dedicated workflows per discipline](https://hacknplan.com/features/boards)、[What is HacknPlan](https://hacknplan.com/docs/introduction/what-is-hacknplan)
- 不満: Capterra のレビューには「読み込みが遅い」「story・task・design item の区別が分かりにくい」とある(少数サンプル) — [Capterra: HacknPlan reviews](https://www.capterra.com/p/170907/HacknPlan/)、[G2: HacknPlan reviews](https://www.g2.com/products/hacknplan/reviews)

**Reddit(r/vfx、r/gamedev)の声**
- 検索を2回行ったが、ShotGrid、ftrack、Kitsu の使いにくさに関する Reddit スレッドは見つからなかった(下記 Gaps を参照)。

### Inferences
- 個人のマルチAI制作では「アーティスト」が AI ツールに置き換わるので、Kitsu 式の「行 = ショット/アセット/ページ、列 = 工程、セル = ステータス色」の表に、セルごとの「担当ツール」と「model/effort」を付ければ、要求(ツール別設定)と業界標準の UI を両立できる。
- 承認待ち(Waiting For Approval)のキューは、人が最終決定するという原則に直結するので、ダッシュボードのトップに置くべき最重要ビューだと考える。Kitsu/Flow のプレイリストに相当する「今日のレビュー束」(AI が生成したバリエーションを並べて比較し、承認/リテイクを付ける)が中心機能になる。
- Flow PT のような大規模ツールは設定と保守に専任者を要するという間接的な証拠があるので、個人向けモックアップでは「既定のステータス5つ、工程はテンプレートから選ぶ」程度の軽さに抑えるのが妥当と推測する。Hacknplan のように「story / task / design の区別が分かりにくい」という不満もあるため、エンティティの種類は最小限にする。

### Gaps
- r/vfx、r/gamedev、r/animation の実際のユーザーの声(ShotGrid は複雑、ftrack は高い、Kitsu は機能不足、など)は検索で見つからず、確認できなかった。一般にそう言われていると推測はできるが、出典がないので主張はしない。
- Kitsu 公式ドキュメント(kitsu.cg-wire.com)と CGWire ブログの本文は取得できなかった。スーパーバイザー画面の具体的な列やフィルタは未確認。
- Unity や Godot のプロジェクトダッシュボード(Unity Cloud の Asset Manager や DevOps など)の UI については調査が及ばなかった。
- Trello、Notion、Linear のボード UI と制作用途での評判も今回は未調査。

---

## 4. クリエイティブツール向けダッシュボード UX のベストプラクティス

### Takeaway
信頼できる一次情報は限られる(NN/g は取得できなかった)。二次情報で共通しているのは、ひと目で状況がわかること、上位 KPI を少数に絞って詳細はドリルダウンで見せる段階的開示、重要情報を左上に置くこと、色のアクセントを絞ることの4点だ。ダーク UI は「作品を主役にする」という慣習として根拠があるが、「色の判断が正確になる」「目が疲れにくい」は主にベンダーの主張にとどまる。

### Cited Findings
- 段階的開示(progressive disclosure)は、高度な機能やあまり使わない機能を二次画面に回す考え方で、Jakob Nielsen に由来するとされる(NN/g の原文は未取得。IxDF 経由) — [IxDF: Progressive Disclosure](https://ixdf.org/literature/topics/progressive-disclosure)
- 典型的なパターンは、トップに 4〜6 個の KPI とトレンドを置き、KPI をクリックすると詳細なチャートや表、さらに元のレコードへ進むという形(第三者の推奨) — [UX Pilot: 12 Dashboard Design Principles](https://uxpilot.ai/blogs/dashboard-design-principles)、[Toptal: Dashboard design best practices](https://www.toptal.com/designers/ui/dashboard-design-best-practices)
- 「ダッシュボードの主目的はひと目で情報を伝えること。スクロールや多くの操作を必要にすると目的が損なわれる」 — [The Next Web: A designer's guide to effective dashboards (2020, 古い)](https://thenextweb.com/news/a-designers-guide-to-creating-effective-dashboards)
- 「表示要素は約5個までに抑えて過負荷を防ぐ」という経験則もある(NN/g の知見ではない) — [UX Studio: dashboard design](https://uxstudioteam.com/ux-blog/dashboard-design)
- リアルタイムダッシュボードの UX 戦略(データから意思決定へ) — [Smashing Magazine (2025-09)](https://smashingmagazine.com/2025/09/ux-strategies-real-time-dashboards/)
- ダーク UI: Apple の HIG は「コンテンツを際立たせ、周囲の UI を背景に退かせる」としている。Adobe は暗い背景で色を正確に評価できると主張するが、これはマーケティング上の主張だ。反証として、明るい背景(positive polarity)の方が細部を知覚しやすいという2013年の知見がある。Material Design はテキストのコントラスト比を最低 4.5:1 とし、純粋な黒を避け、色のアクセントを限定することを推奨している — [Adobe: benefits of dark mode for creators](https://www.adobe.com/express/learn/blog/benefits-of-dark-mode-for-creators)、[Fast Company](https://www.fastcompany.com/90421232)、[LogRocket: dark mode UI best practices](https://blog.logrocket.com/ux-design/dark-mode-ui-design-best-practices-and-examples/)、[Toptal: dark UI design](https://www.toptal.com/designers/ui/dark-ui-design)
- Claude Code の `claude agents` は「バックグラウンドで動いているものを一画面で見る」ビューであり、エージェント並列運用の UI 先例になる — [Best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- 「次にやること」を中心に設計すると、トップには ①承認待ちキュー(人がやるべきこと)、②現在のフェーズとゲート条件、③実行中・待機中の AI ジョブ、④使用量メーターを置くことになる。表や工程の詳細はドリルダウンで見せる。一般的な5要素前後という経験則にも合う。
- ステータス色は Kitsu 式の5状態(To Do 灰 / WIP 青 / 承認待ち 黄〜橙 / リテイク 赤 / 完了 緑)が業界の慣習に近い。ただし具体的な色の割り当ては各ツール公式で確認できていないので、モックアップ側の提案として扱う。色だけに頼らず、アイコンや文字ラベルを併記するのがアクセシビリティ上望ましい。
- ダーク UI は DaVinci Resolve や Blender などユーザーが日常的に使うツールの慣習に合うので既定にしてよいが、テキストのコントラスト 4.5:1 は守り、ライトテーマへの切り替えも用意する。

### Gaps
- NN/g の一次記事(ダッシュボード、段階的開示、F パターン)は直接取得できず、内容は二次情報経由でしか確認できていない。
- 制作管理ツールのステータス色について、業界標準の配色を示す一次情報は見つからなかった。

---

## 5. アニメ / ゲーム / Web サイトに共通するフェーズモデル

### Takeaway
アニメは「プリプロダクション → プロダクション → ポストプロダクション」の3区分の中に細かな工程がある。ゲームは「プロトタイプ → (バーティカルスライス) → プリアルファ → アルファ → ベータ → ゴールド」で、フェーズ間に承認ゲートがある。両者を合わせると「企画 → 設計 → プロトタイプ → 素材制作 → 組み立て → レビュー → 公開」の7段階モデルは自然に対応づけられる。ゲーム業界の慣行どおり、各段の移行には人の承認ゲートを置くのが妥当だ。

### Cited Findings
- アニメ制作は大きく「プリプロダクション」「プロダクション」「ポストプロダクション」の3工程に分かれ、シナリオ、絵コンテ、キャラクター設定、美術設定はプリプロダクションに含まれる — [スタディサプリ進路 (shingakunet)](https://shingakunet.com/journal/career/20230603000001/)
- 厚生労働省の資料は、演出 → 絵コンテ → レイアウト → 原画 → 動画 → スキャン → 彩色 → 仕上げ検査 → 音響製作 → MIX ダビング → 編集という流れを示している — [厚生労働省資料 (PDF)](https://www.mhlw.go.jp/content/11901000/001152417.pdf)
- 撮影と編集は、文化庁のアニメ講座でも独立した工程として扱われている — [文化庁 アニメ講座一覧](https://www.bunka.go.jp/animeseminar/course/)
- ゲーム開発の主なマイルストーン: プロトタイプ(核となるアイデアや面白さの検証) → バーティカルスライス(品質と量産ペースの検証。資金承認に使われることが多いが、小規模では省かれがち) → プリアルファ(コンテンツの大半を作り、削減や追加を決める) → アルファ(機能が揃う) → ベータ(コンテンツを固定し、安定性・性能・磨き込み) → ゴールド。フェーズの移行にはスポンサーやパブリッシャーの承認が要る — [Unity Learn: The Stages of Game Development](https://learn.unity.com/tutorial/the-stages-of-game-development)、[Game Developer: what you should take out of pre-production](https://www.gamedeveloper.com/game-platforms/what-you-should-take-out-of-pre-production)、[Game Studio Unlocked: 7 phases](https://gamestudiounlocked.substack.com/p/game-development-phases-indie-guide)
- 標準の段階数は決まっておらず、3段階・4段階・7段階などの流派がある — [Game Dev Foundry: Stages of Game Development](https://rikukat.github.io/game-dev-foundry/StagesOfGameDevelopment.html)

### Inferences
- 統一フェーズモデル案と各ジャンルの対応(推論):
  | 統一フェーズ | アニメ | ゲーム | Web サイト | 主担当AI/ツール例 | 承認ゲート例 |
  |---|---|---|---|---|---|
  | 企画 | 企画・シナリオ | コンセプト | 目的・要件 | Claude(インタビュー → SPEC.md) | SPEC 承認 |
  | 設計 | 絵コンテ・キャラ/美術設定 | GDD・プロトタイプ設計 | IA・ワイヤー | Claude、ChatGPT(キャラ設定画) | 設定画・コンテ承認 |
  | プロトタイプ | ビデオコンテ / アニマティック | プロトタイプ(〜バーティカルスライス) | クリックできるモック | Claude Code、Remotion、Unity/Unreal | 「面白い / 伝わる」判定 |
  | 素材制作 | 原画・背景・彩色・音声 | アート・音・レベル | 画像・コピー | Codex(画像バリエーション)、ChatGPT、VOICEVOX、Blender | 素材ごとのレビュー |
  | 組み立て | 撮影・編集 | 実装(アルファ) | 実装 | Remotion、Unity/Unreal、Claude Code | 通しで再生・プレイ・閲覧できること |
  | レビュー | 仕上げ検査・MA | ベータ(磨き込み) | QA・アクセシビリティ | Claude サブエージェント(レビュアー)、DaVinci Resolve | 最終承認 |
  | 公開 | 納品・配信 | ゴールド・リリース | デプロイ | Claude Code(スクリプト) | 公開判断(人) |
- 2D / 2.5D / 3D の選択は「設計」フェーズの決定事項としてダッシュボードに持たせるとよい。この選択によって「素材制作」と「組み立て」で使うツールの組み合わせが変わる(例: 2D は ChatGPT/Codex の画像と Remotion/DaVinci、3D は Blender と Unity/Unreal)。工程テンプレートを切り替える仕組みとして実装するのが自然と考える。このツール対応は推論であり、出典はない。
- 1本の作品の中で「ショット/シーン/ページ」単位にフェーズが進むので、全体のフェーズ(マクロ)と単位ごとの工程ステータス(ミクロ。Kitsu 式の表)の2層で表示すると、両方の見方を満たせる。

### Gaps
- AI ネイティブな制作(生成 AI 前提のアニメ制作)を対象に、標準化された工程モデルを示す一次情報は見つからなかった。
- Web 制作のフェーズについては個別に出典を集めておらず、表中の Web 列は一般的な知識に基づく推論である。

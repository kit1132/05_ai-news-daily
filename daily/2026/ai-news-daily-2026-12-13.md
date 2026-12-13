# AI News Daily Summary — 2026-12-13

> ※ 朝の版を再生成した。01 と 03 が同日に採用したソース定義（移設先の URL と新設ソース）で組み直されたため、朝は未取得だった Gemini API と GitHub Copilot の changelog の分を足している。

## 今日のハイライト

### 1. [廃止+料金] Gemini API の `gemini-4-argon` が 12/15 に Carbon へ自動で切り替わり、キャッシュ書き込みは 2027-01-12 から1.25倍になる — Argon の単価だけで組んだ費用の見積もりは、thinking とキャッシュの分で動く

**要点**: Google は 12/15 から `gemini-4-argon` への API 要求を `gemini-4-carbon` へ自動で回す。エラーが出ないので気づきにくく、単価は同じでも thinking トークンと遅延が増えうる。2027-01-12 からは Gemini 4 のキャッシュ書き込みが入力単価の1.25倍になり、既定オンのままだと使い回さない入力は25%高くなる。

**詳細**: Gemini API の changelog・退役・料金の3ページによる（01 Master・03 industry。11月初めの移設後、本日はじめて一次で読めた）。
- Argon の廃止（12/1 告知）:
  - 12/15 に AI Studio で選べなくなり、API の要求は `gemini-4-carbon` へ自動で回る。スキーマとレート制限は同じ
  - 単価も同じ（Standard で入力 $4・出力 $20、キャッシュ $0.20 / 100万トークン）。ただし Carbon は thinking トークンを多く使うことがあり、出力の費用と応答時間が増えうる
  - Google は 12/15 までに `thinking_level`・`max_output_tokens`・クライアントのタイムアウトを見直すよう案内している。速さを優先するなら `gemini-4-neon`（入力 $3・出力 $15）を挙げている
- キャッシュの料金変更（12/11 告知）:
  - 2027-01-12 から、Gemini 4 の全モデルでキャッシュ書き込みが各ティアの入力単価の1.25倍になる
  - 読み取りは従来どおり95%引き（0.05倍）で、割引が効く既定の TTL は最短5分になる
  - 外し方: リクエストに `cache_control={"mode": "off"}` を付けると新しい書き込みが止まり、入力は等倍で課金される。Gemini 3 以前のモデルと Batch API は対象外
  - Vertex AI の料金ページも同じ 1/12 発効で書き込み単価を載せた（Standard・グローバルで Neon $3.75、Hydrogen $1.875）
- 関連:
  - 12/1 に発効済み: `gemini-2.5-pro` は `gemini-3.8-flash` へ、`gemini-2.5-flash` は `gemini-3.5-flash-lite` へ自動で回る。どちらも `thinking_budget` から `thinking_level` への置き換えなど、API の非互換を伴う
  - 12/18: TTS preview 3種の最短の停止日。03 が二次から記録していた音声 preview の「11/17 停止」は一次に無く、取り下げた
  - 退役ページの日付は最短の停止日で、確定日ではない

出典:
- https://aistudio.google.com/docs/changelog
- https://aistudio.google.com/docs/deprecations
- https://aistudio.google.com/docs/pricing
- https://aistudio.google.com/docs/caching#gemini-4-caching-pricing-changes
- https://cloud.google.com/model-garden/pricing

### 2. [廃止] Viva の Copilot Agent Dashboard は GA せず 2027-01-15 で終わる — エージェント利用の履歴は期日までにエクスポートしないと失われる

**要点**: Microsoft が、Copilot Analytics のエージェントダッシュボードを GA させず、プレビューのまま終了すると告げた。エクスポート機能と、Copilot Dashboard の Adoption タブにあるエージェント指標も同時に消える。後継は Agent 365 Dashboard になる。

**詳細**: MC1166852 / MC1288531（いずれも 12/11 更新）による。Roadmap 506749（Agent Dashboard）と 560538（エクスポート）は Cancelled になった。
- 終了するもの: Copilot Agent Dashboard、そのエクスポート（匿名化したユーザー・週単位の指標を最大6か月分）、Adoption タブのエージェント指標と入口
- 期日: **2027-01-15**。履歴を残すには、それまでにエクスポートする
- 移行先: Viva Insights の Agent 365 Dashboard と Agent 365 Business Analytics アプリ。Agent 365 のエクスポートは引き続き使える
- 対象: Copilot ライセンスを50以上割り当てたテナントで、Viva Insights を使うリーダー・代理人・導入担当・管理者

出典:
- https://mc.merill.net/message/MC1166852
- https://mc.merill.net/message/MC1288531

### 3. [廃止+新機能] GitHub が Copilot の targeted model rules を 2027-01-12 に削除し、GPT-6.3 Astra を 12/11 に GA にした — モデルを組織ごとに出し分けていた enterprise は、期限までに設定を移すか、自動移行の結果を受け入れることになる

**要点**: GitHub は Copilot Business / Enterprise の targeted organization model rules を 2027-01-12 に削除し、残るルールを組織ごとのモデル設定へ自動で移す。GPT-6.3 Astra は 12/11 に Copilot で GA になり、管理者が切っていなければ自動で有効になる。

**詳細**: GitHub の changelog による（01 Master。12/2 の移設後、本日はじめて一次で読めた。12/2〜12/12 の Copilot 関連16件は、これまでの版に載っていなかった）。
- targeted model rules の終了（12/1 告知）:
  - 12/1 から、使っていない enterprise は新しく使い始められない
  - 2027-01-12 に GitHub が残りのルールを移して機能を消す。モデルを有効にするルールは、名指しした組織でそのモデルを Enabled にする
  - enterprise がそのモデルを無効にしている場合、enterprise の設定は「Let organizations decide」になり、ほかの組織では Disabled になる
- GPT-6.3 Astra（12/11）: Copilot Pro+ / Max / Business / Enterprise で選べる。提供元の表示単価で従量課金される。管理者が global default を切っていなければ、新しいモデルは自動で有効になる
- 同じ期間に出た、開発の手順が変わる機能:
  - Programmatic tool calling（12/10・public preview・既定オフ）: モデルが短い JavaScript を書き、`run_program` でツール呼び出しをまとめて実行する。Copilot CLI `v1.0.123` 以降と VS Code `v1.150.0` 以降で有効にできる
  - Decision models（12/12・public preview・全プラン）: Copilot SDK の `decisions.ask` と `copilot -p --decision` で、はい／いいえ・選択・採点の答えを確率つきで得られる

出典:
- https://blog.github.com/changelog/2026-12-01-targeted-organization-model-rules-are-closing-down/
- https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/
- https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/
- https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/

## カテゴリ別まとめ

### Anthropic / Claude

- [破壊的変更+新機能] **Claude Code `2.1.346`** — Anthropic の Claude Code `2.1.346` が npm の `latest` になり、サンドボックスと `claude -p` の終了コードが変わった（`stable` は `2.1.332` のまま）。版を固定していない環境では、更新でスクリプトと監視の判定が変わる。https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
  - Linux のサンドボックス（breaking と明記）: PATH 上に別の `bwrap` / `socat` があってもシステムのものを起動する。別のものは managed の `sandbox.bwrapPath` / `sandbox.socatPath` で指定する
  - macOS / Linux のサンドボックス: Claude Code 自身のプログラムを読み取り専用にした。Claude Code や Agent SDK を含むプロジェクトの `npm ci`・更新はサンドボックスの外で行う
  - `claude -p`: スキルやカスタムコマンドがプロンプトを組めないとき、0 ではなく 1 で終わる。`claude mcp get` は秘密のヘッダーと環境変数を `[REDACTED]` で返す
  - OpenTelemetry: 失敗したターンのスパンが status error になる
  - 追加: `sandbox.allowNewRepositories`（macOS）、`OTEL_LOG_SYSTEM_PROMPTS`（既定オフ）。auto mode は `PreToolUse` / `PermissionRequest` フックが実行するスクリプトへの編集も確認する
- [破壊的変更] **テレメトリ送信先の API キー制限** — Anthropic が、Claude Console の API キー（Admin API キーを含む）でできる操作を、テレメトリ送信先の閲覧とテストだけに絞った（release notes の 12/9 付。後から足された項目で、本日はじめて確認）。追加・変更・削除は、Console、管理者としてサインインした `ant` CLI、サービスアカウントの `org:admin` トークンで行う。https://platform.claude.com/docs/en/release-notes/overview
- [新機能] **Compliance API のプロジェクト削除** — Anthropic が Compliance API で、新しいプロジェクト体験のプロジェクトとそのファイルを削除できるようにした（12/11）。削除するとそのリモートセッションも消え、続きの会話に影響するので、残すものは先にエクスポートする必要がある。https://platform.claude.com/docs/en/release-notes/overview
- [動向] **AECI 300 到達の試算** — Anthropic の Economics チームが、AI 研究の自動化を織り込んだモデルで、2028年末までに AECI が 300 に届く確率を試算した（12/10）。著者の見解で、Anthropic の公式見解ではないと断っている。https://www.anthropic.com/research/acceleration-in-ai-capabilities
  - 確率: 219 のシナリオで、計算の弾力性が一定なら約44%、上がるなら約94%。300 は現在のフロンティアより110ポイント以上高い
  - 速度: 予測される進歩は過去2年の約2倍で、AI が Anthropic の能力向上をすでに約2倍にしている可能性があると書いた
- [廃止+料金] **Bedrock の Claude Opus 4.1 が 1/8 に終了** — AWS は Bedrock の Legacy モデル一覧で、Claude Opus 4.1 の EOL を 2027-01-08 としている（03 industry。Claude API 側の退役日とは別の日程で、一覧に本日はじめて届いた）。https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html
  - Claude Sonnet 4.5: EOL はリージョン群により 2027-04-08 か 04-27。その3か月前（1/8・1/27）から public extended access に入り、AWS は料金が上がる見込みと書いている
  - Claude Opus 4.5: extended access は 2/23 から、EOL は 5/23（Claude API 側の退役は 1/22）
  - Llama 3〜4 系・DeepSeek-R1 と V3.1・Gemma 3・Qwen3 Coder・GLM 4.7 などは EOL が 2027-03-30 で揃っている
- [セキュリティ] **Anthropic の脆弱性報告が 5,279件に** — Anthropic は協調開示ダッシュボード（12/5 更新）で、Claude で見つけた脆弱性を 718 のオープンソースプロジェクトへ 5,279件報告し、1,424件が修正済みだと公表している。識別子は 910件（CVE 311・GHSA 599）が発行された。11/2 集計は報告 5,087件・修正確認 629件だった。https://red.anthropic.com/2026/cvd/
- [据え置き] **Anthropic の定点** — `anthropic.com/news`（12/10 Risk Report 更新）、`claude.com/changelog`（12/11 Dispatch 退役）、モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5、Active 16行）、Privacy Center（最終更新 12/10）、`darioamodei.com` の論考の一覧は動いていない。

### OpenAI / ChatGPT / Codex

- [破壊的変更+新機能] **Codex CLI `0.177.3`** — OpenAI が 12/11、同梱のモデル一覧の既定を GPT-6.3 Astra に替え、Amazon Bedrock と Google Vertex AI 経由の Codex でも GPT-6.3 Astra を選べるようにした。モデルを指定していない Codex は更新すると GPT-6.3 Astra で動く。API 単価は GPT-6.2 Astra と同じ（入力 $8・出力 $40 / 100万トークン、Standard）。両プラットフォームでは Persistent の推論を、Vertex AI では Fast mode を出さない。https://github.com/openai/codex/releases
- [新機能] **Codex の Persistent Mode** — OpenAI が、GPT-6.3 Astra に目標を渡すと追加の指示なしで作業と確認を繰り返す Persistent Mode の使い方を公開した（The Decoder・12/12）。既定はオフで、デスクトップアプリの設定で有効にすると `/persistent`・`/goal` も使える。ある比較では Ultra Mode の7分に対して約25分かかり、トークン消費が大きく増えうる。サブスクの利用枠が 6.2 Astra の約3倍との報道（ITmedia・GIGAZINE）は、OpenAI ヘルプの利用枠ページに倍率の記載が無く未確認。https://the-decoder.com/openai-details-codexs-persistent-mode-for-keeping-gpt-6-3-astra-working-without-repeated-prompts/
- [新機能] **API changelog の追加2項** — OpenAI が 12/11 の API changelog に、医療向け設定とテキスト透かしの管理を加えた。https://developers.openai.com/api/docs/changelog
  - Healthcare model configurations: 対象の顧客は Responses API で GPT-6.3 Astra / GPT-6.1 Terra / GPT-6 Luna に使える。対象の条件は書かれていない
  - テキストの透かし: 透かしを使える組織は Admin API キーで、どのモデルの出力に透かしを入れるかを読み書きできる
- [据え置き] **OpenAI の定点** — API の deprecations（モデル表33行・Feature 表3行。先頭は 12/15 のセルフサービス fine-tuning）、Deployment Safety Hub（12/11 GPT-6.3 Astra）、misalignment reports は動いていない。Usage Policies の発効日は 2026-11-20 のまま。ChatGPT release notes は WebSearch の要約で最上位 12/4 のまま。

### Google / Gemini

- **Gemini API の Argon 廃止とキャッシュの料金変更**（ハイライト1参照）
- [新機能] **Gemini API の 11/4〜12/10 の追加** — Google は Gemini API に次の項目を足していた（changelog を一次で読み直して確認。モデルの GA は二次で既報）。https://aistudio.google.com/docs/changelog
  - Managed Agents Dashboard（12/8）: AI Studio で、API から動かした Managed Agents の対話・設定・トリガー・ファイル・外向きの許可リストを確認して直せる
  - 暗黙キャッシュの保持（12/4）: Gemini 4 は、追い出されたキャッシュを暗号化した SSD に最長12時間置く（追加料金なし）。ZDR の例外が承認済みのプロジェクトはメモリ内のまま
  - Gemini Transcribe 1（12/10。12/12 既報の補足）: 音声入力 $1.25・テキスト出力 $7.50（100万トークン）
  - ファイルの部分指定（11/18）: Word・PowerPoint・Excel を直接渡し、ページ範囲・シート・セル範囲を選べる。使う分だけ課金される
  - `gemini-embedding-2-preview`（11/6）: 要求は `gemini-embedding-2` へ回る。再インデックスは要らない
- [観測] **Gemini API と xAI の単価を一次で照合** — 03 が Google と xAI の料金ページを移設以来はじめて読み、記録していた単価と突き合わせた。Gemini 4（Carbon・Argon $4／$20、Neon $3／$15、Hydrogen $1.50／$7.50）と xAI（grok-4.7・4.6 は入力 $2・出力 $6）は記録と一致した。Gemini Transcribe 1 の値下げ幅は一次で37%で、12/12 の本サマリーが二次から書いた36%と1ポイント違う。xAI の一覧に Grok 4.8 は無い。https://aistudio.google.com/docs/pricing
- [据え置き] **Google の定点** — Gemini アプリの release notes（11/19）と `blog.google` の AI RSS（12/10）は動いていない。

### Microsoft / M365 Copilot / Copilot Studio

- **Viva の Copilot Agent Dashboard 終了**（ハイライト2参照）
- [新機能] **SharePoint の Site Builder の GA 展開** — 利用者が Copilot にサイトの内容を説明し、提示されたサイト計画を確認してから作成できるようになる（MC1588807・12/12 公開・Roadmap 576708）。GA は12月中旬に始まり12月下旬に終える予定で、M365 Copilot ライセンスとサイト作成権限を持つ利用者には既定で有効になる。Site Builder 専用の管理者設定は無く、止めるには既存のセルフサービス作成の設定を見直すしかない。https://mc.merill.net/message/MC1588807
- [新機能] **Cowork のプロジェクトが Chat に対応** — 利用者が、タスク・指示・コンテキストを Cowork と Chat で同じプロジェクトにまとめられるようになった（Cowork What's New の December 節・`ms.date` 12/11）。プロジェクトの指示は個人指示より優先され、プロジェクトは作成者だけが見られる。https://learn.microsoft.com/en-us/copilot/cowork/whats-new
  - 推論の effort レベル: 利用者が変えたレベルは次に変えるまで保持される。自動に戻すには「Auto adjust effort」をオンにする
  - Accounting for Cowork: GA になり、スキルが追加された
- [仕様] **computer use の対応モデルに GPT-6.2 Sol** — 作成者が、Copilot Studio の Microsoft Copilot ハーネスで Claude Opus 5.5・GPT-6.1 Sol に加えて GPT-6.2 Sol でも computer use を使えるようになった（12/12 改訂）。対応地域へ展開中で、まだ使えない地域がある。https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/computer-use-overview
- [新機能] **Work IQ の REST エンドポイントツールと ExpandedContextIQ** — エージェントが対応する REST エンドポイントをツールとして使い、利用者がプロンプト作成中に追加のエージェント・スキル・ソースを選べるようになった（Roadmap 570868 / 570854 が 12/11 の一括更新時点で Launched）。Launched へ移った日は未確認。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=570868
- [予定] **Teams 会議の AI ポリシーは2月中旬の GA に再延期** — Microsoft が、Copilot 会議ポリシーを MeetingAI と TranscriptionWithMeetingAI に分ける変更を、プレビュー2027年1月下旬〜2月上旬、GA 2月中旬〜2月末に延ばした（MC1532253・12/11 更新。従来はどちらも1月中旬）。新しい統制が有効になると旧 Copilot ポリシーは直接更新できなくなる。https://mc.merill.net/message/MC1532253
- [予定] **Purview DLP が Cowork のプロンプト内ファイルを検査** — 管理者の既存の Copilot 向け DLP ポリシーが、Cowork に添付・参照されたファイルを機密情報の種類で検査し、該当すればモデルに渡る前に処理を止めるようになる（Roadmap 580459・プレビュー2027年1月、GA 2月）。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=580459
- [予定] **Work IQ の企業プロフィール** — Work IQ MCP が `/people/me` などで M365 の企業プロフィールを読めるようになる（Roadmap 579901・GA 2026年12月予定）。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=579901
- [予定] **Teams Workflows を自然言語で作成** — 利用者が Teams の Workflows アプリで、自動化したい内容を説明して AI にワークフローの手順を作らせ、確認・修正できるようになる（Roadmap 583104・GA 2027年2月予定）。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=583104
- [据え置き] **Microsoft の他の定点** — 非推奨一覧は改訂されたが節は107本のままで、環境をまたぐコメントの終了日 2027-01-11 は既報。Copilot Studio What's New、課金ページ、Release Notes（December 01）、各ブログと TC の board に新着は無い。

### GitHub Copilot

- **targeted model rules の終了と GPT-6.3 Astra の GA**（ハイライト3参照）
- [新機能] **Copilot の 12/3〜12/10 の追加** — GitHub が Copilot に次の機能を足していた（一次を読めなかった期間の分）。https://blog.github.com/changelog/?label=copilot
  - 画像生成（12/10・GA）: チャットで頼むと GPT Image 2.5 Flare が画像を作り、プロジェクトに保存する。セッションのモデルとは別に AI クレジットを使う
  - Office ファイル（12/9・public preview）: Copilot アプリで Word・Excel・PowerPoint を作成・編集できる。Business / Enterprise は既定でオフ
  - Copilot code review（12/3・12/9）: 投稿する指摘を重大度で絞れる（GA）。追加・更新したパッケージを Advisory Database と照らす依存関係スキャンが public preview（既定オフ）になった
  - コネクタ（12/3・public preview）: Azure DevOps・Trello・Cypress・Semgrep など17サービスを、GitHub が検証した MCP サーバーとしてつなげる
  - server-to-server 認証（12/3・GA）: Copilot SDK で作ったサービスが、GitHub App の短命なトークンで組織として要求を出せる。利用は組織に課金される
- [仕様] **Copilot 利用状況の数え方** — GitHub が 12/10 分のレポートから、code review を cloud agent の利用に数えず、1回のレビューを1セッションとして数えるようにした。cloud agent の利用者数と code review のセッション数は下がって見えるが、請求は変わらない。28日レポートは、古い数え方の日が抜けるまで混在する。https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/
- [新機能] **VS Code と Visual Studio の11月分** — GitHub が VS Code `v1.145`〜`v1.148` と Visual Studio の11月更新の内容をまとめた（12/4・12/7）。https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases/
  - VS Code の Browser Use（preview）: Copilot が既定の Chrome / Edge を、サインイン済みのセッションごと操作できる。`chat.agentHost.browserUse.enabled` で有効にする
  - Visual Studio: 新しい Copilot Chat が対象アカウントの既定になった。指示ファイル・スキル・MCP サーバーのツールを個別に切り替えられる
- [予定] **GitHub Apps の期限つきトークン** — GitHub は 2027-01-05 から、新しく登録する GitHub Apps と OAuth apps に期限つきのユーザートークンだけを認める（12/4 告知）。トークンは8時間で切れ、発行済みのトークンは対象外になる。https://blog.github.com/changelog/2026-12-04-require-expiring-user-tokens-for-new-github-apps-and-oauth-apps-ga-ga/
- [版更新] **Copilot CLI の pre-release** — GitHub が Copilot CLI の pre-release `v1.0.126-0`〜`v1.0.126-2`（12/11〜12/12）を出した。安定版は `v1.0.125` のまま。https://github.com/github/copilot-cli/releases

### Cursor / Orca / その他ツール

- [新機能] **Orca `v1.4.306`〜`v1.4.308`** — Stably AI が 12/11〜12/12 に、新しい Codex のモデルを手作業なしでピッカーに出すようにした。Codex のモデル一覧はピッカーを開いたときに15分ごとに更新する。MCP Apps を Claude と Codex のチャットの中で描画し、API キーでログインした場合は当日の支出を表示する。Windows ARM64 は `v1.4.305` に留まる。https://github.com/stablyai/orca/releases
- [新機能] **Aqua Voice の Aqua Pen** — Aqua Voice が 11/14 のデスクトップ版 `0.21.51` で、話しながら画面に丸を描くと、その部分のスクリーンショットを言葉のあとに貼る Aqua Pen を出した（ソース登録後の初回確認）。Claude・ChatGPT・Cursor・Codex への音声入力で使え、Mac と Windows の全プランで無料になる。changelog の最上位は 11/22 の iOS 版 `1.1.17`。https://aquavoice.com/changelog
- [料金] **Muse Ember 1.1 の単価** — Meta は Muse Ember 1.1 を 12/7 に Muse Code と Meta Model API で出し、通常単価を入力 $0.07・出力 $0.35（100万トークン）にした（一次で確認）。Ember 1.0 から30%安く、12/8〜12/14 は $0 で使える。12/10 の本サマリーが二次をもとに書いた「12/8」「費用は約半分」は一次と合わない。https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1
- [料金+新機能] **DeepSeek のピーク時間帯の単価** — DeepSeek は `deepseek-flash` と `deepseek-v4-pro` を、平日のピーク時間帯とそれ以外で2倍の差がある単価で提供している（ソース登録後の初回確認）。https://api-docs.deepseek.com/quick_start/pricing/
  - `deepseek-flash`: ピークで入力 $0.30・出力 $1.20（100万トークン）。`deepseek-v4-pro`: ピークで入力 $1.32・出力 $3.96。オフピークはどちらも半額
  - ピークは平日の UTC 01:00〜04:00 と 06:00〜10:00。コンテキストは 1M、最大出力は 384K
  - 11/13 の更新で、Search・Fetch・OCR・ASR・TTS を単体の API でも出した
- [新機能] **Cloudflare の security-audit スキル** — Cloudflare が 12/9、コードの脆弱性を探すエージェント用スキルの新版をオープンソースで出した（ソース登録後の初回確認）。サイバー専用のモデルは要らず、典型的なサービス1つの監査はモデルの費用で約 $15〜$100 としている。https://blog.cloudflare.com/new-security-audit-skill/
- [据え置き] **Cursor・xAI・Devin・TypeSafe AI ほか** — Cursor の changelog（12/7）とフォーラム（11/30）、Devin（12/10）、TypeSafe AI は動いていない。xAI の release notes は `docs.grok.com` で読めるようになり、12月の節は無い。MCP blog・Obsidian・Apple Developer News・HF の登録 org にも新着は無い。

### AI 業界・市場動向

- [料金] **LINE WORKS AiStudio の料金体系** — LINE WORKS が 12/11、AiStudio の料金を従来の1ユーザー月950円（年額契約）から、組織単位の3プランに改めた。費用は人数ではなく月間トークン量とストレージで決まる。一次ページ（`line-works.com`）には届かず、告知の検索スニペットで確認した。https://line-works.com/notice/157699/
  - チーム: 月9,800円（年額契約・税別）、1,000万トークン・10GB
  - ビジネス: 月39,800円、5,000万トークン・30GB
  - エンタープライズ: 月99,800円、1億5,000万トークン・50GB。月額契約は各プランとも約2割高く、機能差は無い
- [動向] **Nscale が Anthropic 向けデータセンターの工事を停止** — TechCrunch（12/10）によると、Nscale はウェストバージニア州の Monarch Compute Campus（計画 8GW）の工事を段階的に縮小し、資金調達を整える間いったん止めると声明した。Nscale は初期 1.38GW の約3分の1を Anthropic に提供する予定で、Anthropic は同施設の Nvidia チップに最大 **$450億** を使うとしていた。停止は2027年にずれ込む見通しで、11月予定だった IPO は来年へ延びた。https://techcrunch.com/2026/12/10/nscales-anthropic-data-center-on-hold-as-nvidias-austerity-bites/
- [動向] **OpenAI の11月の社内目標未達** — The Decoder が WSJ を引いて、OpenAI が11月の社内目標をほぼすべて下回ったと報じた（12/12）。法人事業は目標比42%不足、売上は10月比3%増にとどまり、GPT-6.2 Astra の不振を原因に挙げた。IPO は2027年前半を見込むと Business Insider が伝えた。42% は他の報道では確認できていない。https://the-decoder.com/openai-reportedly-misses-nearly-all-november-targets-while-still-eyeing-a-2027-ipo/
- [動向] **Similarweb 11月の生成 AI トラフィックシェア** — OfficeChai が、Claude のシェアが13.2%（10月 11.5%）に上がり、ChatGPT は55.6%（同 55.7%）に下がったと報じた。差し引きで Gemini は約23.6%になる。Similarweb の発信元投稿は確認できておらず、一次の値としては扱えない。https://officechai.com/ai/claude-takes-share-from-both-chatgpt-and-gemini-in-generative-ai-traffic-in-november-2026-similarweb-data/
- [据え置き] **未決案件と新しい定点** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition、エージェント相互運用コンソーシアム、NSA の暗号研究制限に続報は無い。本日加えた定点（JDLA、国内導入事例、Vertex AI と Foundry の廃止ページ）にも採録対象の新着は無い。

## 直近の注目予定

- **12/14** Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止 ／ Claude Design の単体サイトが閉鎖 ／ Gemini 業務エージェントで OpenAI モデルの試験提供開始
- **12/15** **Gemini API の `gemini-4-argon` への要求が `gemini-4-carbon` に自動で回り始める** ／ OpenAI のセルフサービス fine-tuning ジョブの新規作成が停止 ／ アンマネージドの開発者環境の削除開始（MC1515303） ／ Frontier で Cowork のブラウザー利用が既定オン ／ Meta Muse Ember 1.1 が通常単価になる（$0 は 12/14 まで）
- **12月中旬** Copilot Code の GA 展開（Standard Release） ／ SharePoint の Site Builder の GA 展開開始 ／ Chat と Office のモデルの従量課金が GA
- **12/17** Claude Desktop が `chatTabEnabled` など4つの設定を受け付けなくなる ／ Claude projects が Team で既定オン（release notes 記載日） ／ Copilot Studio ワークフローのサービスプリンシパル認証が GA
- **12/18** Copilot から MAI-Code-1.1-Flash を廃止 ／ Gemini API の TTS preview 3種の最短の停止日
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Gemini 3.8 Flash・3.6 Flash の導入価格（$0.75／$3.75）が終了し、1/1 から $1.50／$7.50 ／ Copilot の Fable 5 系の ZDR 例外が終了 ／ App Builder エージェントと vibe.powerapps.com が退役 ／ ChatGPT Business の Fast mode の Standard 消費扱いが終了 ／ Claude Security の無償クレジット期間終了
- **2027-01-05** GitHub で新しく登録する GitHub Apps / OAuth apps は、期限つきのユーザートークンしか出せなくなる
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-08** Bedrock で Claude Opus 4.1 が EOL ／ Claude Sonnet 4.5 が一部リージョンで public extended access に入る
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了
- **2027-01-10 ごろ以降** Dispatch のデータを保存する手段が消えうる
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止 ／ 環境をまたぐコメントのインポート・エクスポート終了
- **2027-01-12** **Copilot の targeted organization model rules を GitHub が削除** ／ **Gemini 4 のキャッシュ書き込みが入力単価の1.25倍になる**
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15** **Viva の Copilot Agent Dashboard とエクスポートが終了** ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ Claude Code Review / Claude Ship の Enterprise クレジット請求期限
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** 全世界で Cowork のブラウザー利用が既定オン
- **2027-01-22** `claude-opus-4-5` が Claude API から退役
- **2027-01-27** Bedrock で Claude Sonnet 4.5 が残りのリージョンでも public extended access に入る
- **2027-01-30** ChatGPT Classic（旧デスクトップアプリ）が終了（二次報道）
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用を強制 ／ ChatGPT Sites の超過課金開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間終了
- **2027年2月中旬** Teams 会議の MeetingAI ポリシーが GA
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-23** Bedrock で Claude Opus 4.5 が public extended access に入る
- **2027-02-26** OpenAI `/v1/audio/translations` と `whisper-1` 系が停止
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に
- **2027-03-30** Bedrock で Llama 3〜4 系・DeepSeek-R1 と V3.1・Gemma 3 などが EOL
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始

## 改善メモ

- 01 は提案中の18件を、03 は8件を kit の指示で採用した（どちらも提案中は0件）。02 の継続提案は8件（最多 B-080、44回目）
- 障害の変化（01）: `aistudio.google.com`・`blog.github.com`・`docs.grok.com`・`orca.dev`・`darioamodei.com`・`api-docs.deepseek.com`・`dev.meta.ai`・`ai.meta.com`・`blog.cloudflare.com` は、許可ドメインの追加で本文を取得できるようになった（`curl` で確認。WebFetch は次回の実行で確かめる）
- 障害の変化（03）: `docs.aws.amazon.com`・`docs.cloud.google.com`・`www.jdla.org`・`prtimes.jp`・`enterprisezine.jp`・`www.hacktron.ai` も本文を取得できた。新規の障害は LINE WORKS（`line-works.com`）と Tom's Hardware（`www.tomshardware.com`）のゲートウェイ拒否
- ハイライトの入れ替え: 朝の版のハイライト2（Claude Code `2.1.346`）と3（LINE WORKS AiStudio の料金）はカテゴリ別まとめへ移した。期限のある3件（Gemini API・Viva・Copilot）を選定基準1で先に採ったため
- ソース間の重複: Gemini API の Argon 転送とキャッシュの料金変更は、01 が1件（[廃止+料金]）、03 が2件（[廃止+破壊的変更]・[料金+破壊的変更]）で採録した。1件に寄せて [廃止+料金] にした。Claude Code `2.1.346` と Compliance API のプロジェクト削除も 01・03 の両方にある
- 記録の訂正: 12/10 の本サマリーは Muse Ember 1.1 を「12/8・費用は約半分」と書いたが、一次は 12/7 付・Ember 1.0 から30%安い。12/12 の Gemini Transcribe 1 の「36%安」は一次で37%
- 要点の上限を 120字から200字に緩めた（kit 指示。01・02・03・05 のルールに反映）

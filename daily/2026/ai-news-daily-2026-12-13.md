# AI News Daily Summary — 2026-12-13

## 今日のハイライト

### 1. [廃止] Viva の Copilot Agent Dashboard は GA せず 2027-01-15 で終わる — エージェント利用の履歴は期日までにエクスポートしないと失われる

**要点**: Microsoft が、Copilot Analytics のエージェントダッシュボードを GA させず、プレビューのまま終了すると告げた。エクスポート機能と、Copilot Dashboard の Adoption タブにあるエージェント指標も同時に消える。後継は Agent 365 Dashboard になる。

**詳細**: MC1166852 / MC1288531（いずれも 12/11 更新）による。Roadmap 506749（Agent Dashboard）と 560538（エクスポート）は Cancelled になった。
- 終了するもの: Copilot Agent Dashboard、そのエクスポート（匿名化したユーザー・週単位の指標を最大6か月分）、Adoption タブのエージェント指標と入口
- 期日: **2027-01-15**。履歴を残すには、それまでにエクスポートする
- 移行先: Viva Insights の Agent 365 Dashboard と Agent 365 Business Analytics アプリ。Agent 365 のエクスポートは引き続き使える
- 対象: Copilot ライセンスを50以上割り当てたテナントで、Viva Insights を使うリーダー・代理人・導入担当・管理者

出典:
- https://mc.merill.net/message/MC1166852
- https://mc.merill.net/message/MC1288531

### 2. [破壊的変更+新機能] Claude Code `2.1.346` が npm の `latest` になり、サンドボックスと `claude -p` の終了コードが変わった — 版を固定していない環境では、今日の更新でスクリプトと監視の判定が変わる

**要点**: Anthropic の Claude Code `2.1.346`（12/11）で、サンドボックスが Claude Code 本体を読み取り専用にし、Linux では PATH 上の別の `bwrap` / `socat` を使わなくなった。`claude -p` の失敗時の終了コードと、OpenTelemetry の失敗ターンの扱いも変わる。

**詳細**:
- 版の位置: npm の `latest`・`next` とも `2.1.346`、`stable` は `2.1.332` のまま
- 非互換の変更:
  - Linux のサンドボックス（breaking と明記）: PATH の順序にかかわらずシステムの `bwrap` / `socat` を起動する。別のものは managed の `sandbox.bwrapPath` / `sandbox.socatPath` で指定する
  - macOS / Linux のサンドボックス: Claude Code 自身のプログラムを読み取り専用にした。Claude Code や Agent SDK を含むプロジェクトの `npm ci`・更新はサンドボックスの外で行う
  - `claude -p`（テキスト / JSON 出力）: スキルやカスタムコマンドがプロンプトを組めないとき、0 ではなく 1 で終わる
  - `claude mcp get`: `Authorization` などの秘密のヘッダーと環境変数を `[REDACTED]` で返す
  - OpenTelemetry: 失敗したターンのスパンが status error になり、`error.type`・リクエスト設定・ツール名が加わった
- 追加: `sandbox.allowNewRepositories`（macOS で clone・作成を許可）、`OTEL_LOG_SYSTEM_PROMPTS`（既定オフ）、LLM ゲートウェイ経由の `metadata.user_id` に `cc_entrypoint`（`CLAUDE_CODE_ATTRIBUTION_HEADER=0` で外せる）。auto mode は `PreToolUse` / `PermissionRequest` フックが実行するスクリプトへの編集も審査する
- 修正: 不具合修正は58件。組織の effort 上限が `CLAUDE_CODE_EFFORT_LEVEL` の `auto`・`unset`・数値指定で効かなかった問題、`claude -p`・Agent SDK・クラウドで10分超の `timeout` のコマンドが止まる問題を直した

出典:
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://code.claude.com/docs/en/changelog
- https://registry.npmjs.org/@anthropic-ai/claude-code

### 3. [料金] LINE WORKS AiStudio が1ユーザー課金から組織定額の3プランに切り替えた — 人数比例の試算が、トークン量と容量で選ぶ定額に変わる

**要点**: LINE WORKS が 12/11、AiStudio の料金を従来の1ユーザー月950円（年額契約）から、組織単位の3プランに改めた。費用は人数ではなく月間トークン量とストレージで決まるようになり、利用者が多い組織ほど試算が変わる。

**詳細**: 一次ページ（`line-works.com`）には届かず、告知の検索スニペットで確認した（03 industry）。
- チーム: 月9,800円（年額契約・税別）、1,000万トークン・10GB
- ビジネス: 月39,800円、5,000万トークン・30GB
- エンタープライズ: 月99,800円、1億5,000万トークン・50GB
- 月額契約は各プランとも約2割高く、プラン間の機能差は無い

出典:
- https://line-works.com/notice/157699/
- https://www.softbank.jp/business/service/cloud/lineworks/aistudio

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Code `2.1.346`**（ハイライト2参照）
- [新機能] **Compliance API のプロジェクト削除** — Anthropic が Compliance API で、新しいプロジェクト体験のプロジェクトとそのファイルを削除できるようにした（12/11）。削除するとそのリモートセッションも消え、続きの会話に影響するので、残すものは先にエクスポートする必要がある。https://platform.claude.com/docs/en/release-notes/overview
- [動向] **AECI 300 到達の試算** — Anthropic の Economics チームが、AI 研究の自動化を織り込んだモデルで、2028年末までに AECI が 300 に届く確率を試算した（12/10）。著者の見解で、Anthropic の公式見解ではないと断っている。https://www.anthropic.com/research/acceleration-in-ai-capabilities
  - 確率: 219 のシナリオで、計算の弾力性が一定なら約44%、上がるなら約94%。300 は現在のフロンティアより110ポイント以上高い
  - 速度: 予測される進歩は過去2年の約2倍で、AI が Anthropic の能力向上をすでに約2倍にしている可能性があると書いた
- [据え置き] **Anthropic の定点** — `anthropic.com/news`（12/10 Risk Report 更新）、`claude.com/changelog`（12/11 Dispatch 退役）、モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5、Active 16行）、Privacy Center（最終更新 12/10）は動いていない。

### OpenAI / ChatGPT / Codex

- [破壊的変更+新機能] **Codex CLI `0.177.3`** — OpenAI が 12/11、同梱のモデル一覧の既定を GPT-6.3 Astra に替え、Amazon Bedrock と Google Vertex AI 経由の Codex でも GPT-6.3 Astra を選べるようにした。モデルを指定していない Codex は更新すると GPT-6.3 Astra で動く。両プラットフォームでは Persistent の推論を、Vertex AI では Fast mode を出さない。pre-release は `0.178.0-alpha.4`（12/12）まで進んだ。https://github.com/openai/codex/releases
- [新機能] **Codex の Persistent Mode** — OpenAI が、GPT-6.3 Astra に目標を渡すと追加の指示なしで作業と確認を繰り返す Persistent Mode の使い方を公開した（The Decoder・12/12）。既定はオフで、デスクトップアプリの設定で有効にすると `/persistent`・`/goal` も使える。ある比較では Ultra Mode の7分に対して約25分かかり、トークン消費が大きく増えうる。サブスクの利用枠が 6.2 Astra の約3倍との報道（ITmedia・GIGAZINE）は、OpenAI ヘルプの利用枠ページに倍率の記載が無く未確認。https://the-decoder.com/openai-details-codexs-persistent-mode-for-keeping-gpt-6-3-astra-working-without-repeated-prompts/
- [新機能] **API changelog の追加2項** — OpenAI が 12/11 の API changelog に、医療向け設定とテキスト透かしの管理を加えた。https://developers.openai.com/api/docs/changelog
  - Healthcare model configurations: 対象の顧客は Responses API で GPT-6.3 Astra / GPT-6.1 Terra / GPT-6 Luna に使え、web search が医療情報源の専用インデックスを引く。対象の条件は書かれていない
  - テキストの透かし: 透かしを使える組織は Admin API キーで、どのモデルの出力に透かしを入れるかを組織・プロジェクト単位で読み書きできる（`v1/organization/text_watermarking`）
- [据え置き] **OpenAI の定点** — API の deprecations（先頭は 12/15 のセルフサービス fine-tuning）、Deployment Safety Hub（12/11 GPT-6.3 Astra）、misalignment reports（30件）は動いていない。ChatGPT release notes は WebSearch の要約で最上位 12/4 のまま。

### Microsoft / M365 Copilot / Copilot Studio / GitHub

- **Viva の Copilot Agent Dashboard 終了**（ハイライト1参照）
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
- [版更新] **Copilot CLI の pre-release** — GitHub が Copilot CLI の pre-release `v1.0.126-0`〜`v1.0.126-2`（12/11〜12/12）を出した。安定版は `v1.0.125` のまま。https://github.com/github/copilot-cli/releases
- [据え置き] **Microsoft の他の定点** — 非推奨一覧は改訂されたが節は107本のままで、環境をまたぐコメントの終了日 2027-01-11 は既報。Copilot Studio What's New、課金ページ、Release Notes（December 01）、各ブログと TC の board に新着は無い。`github.blog/changelog` は引き続き読めない（01 B-096）。

### Cursor / Orca / その他ツール

- [新機能] **Orca `v1.4.306`〜`v1.4.308`** — Stably AI が 12/11〜12/12 に、新しい Codex のモデルを手作業なしでピッカーに出すようにした。Codex のモデル一覧はピッカーを開いたときに15分ごとに更新する。MCP Apps を Claude と Codex のチャットの中で描画し、API キーでログインした場合は当日の支出を表示する。Windows ARM64 は `v1.4.305` に留まる。https://github.com/stablyai/orca/releases
- [据え置き] **Cursor・Devin・TypeSafe AI・Google** — Cursor の changelog（12/7）とフォーラム（11/30）、Devin（12/10）、TypeSafe AI、Gemini アプリの release notes（11/19）、`blog.google` の AI RSS（12/10）は動いていない。MCP blog・Obsidian・Apple Developer News・HF の登録 org にも新着は無い。

### AI 業界・市場動向

- [動向] **OpenAI の11月の社内目標未達** — The Decoder が WSJ を引いて、OpenAI が11月の社内目標をほぼすべて下回ったと報じた（12/12）。法人事業は目標比42%不足、売上は10月比3%増にとどまり、GPT-6.2 Astra の不振を原因に挙げた。IPO は2027年前半を見込むと Business Insider が伝えた。42% は他の報道では確認できていない。https://the-decoder.com/openai-reportedly-misses-nearly-all-november-targets-while-still-eyeing-a-2027-ipo/
- [動向] **Similarweb 11月の生成 AI トラフィックシェア** — OfficeChai が、Claude のシェアが13.2%（10月 11.5%）に上がり、ChatGPT は55.6%（同 55.7%）に下がったと報じた。差し引きで Gemini は約23.6%になる。Similarweb の発信元投稿は確認できておらず、一次の値としては扱えない。https://officechai.com/ai/claude-takes-share-from-both-chatgpt-and-gemini-in-generative-ai-traffic-in-november-2026-similarweb-data/
- [据え置き] **未決案件** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition、エージェント相互運用コンソーシアム、NSA の暗号研究制限に続報は無い。

## 直近の注目予定

- **12/14** Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止 ／ Claude Design の単体サイトが閉鎖 ／ Gemini 業務エージェントで OpenAI モデルの試験提供開始
- **12/15** OpenAI のセルフサービス fine-tuning ジョブの新規作成が停止 ／ アンマネージドの開発者環境の削除開始（MC1515303） ／ Frontier で Cowork のブラウザー利用が既定オン ／ Meta Muse Ember 1.1 の無料期間終了
- **12月中旬** Copilot Code の GA 展開（Standard Release） ／ SharePoint の Site Builder の GA 展開開始 ／ Chat と Office のモデルの従量課金が GA
- **12/17** Claude Desktop が `chatTabEnabled` など4つの設定を受け付けなくなる ／ Claude projects が Team で既定オン（release notes 記載日） ／ Copilot Studio ワークフローのサービスプリンシパル認証が GA
- **12/18** Copilot から MAI-Code-1.1-Flash を廃止
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Copilot の Fable 5 系の ZDR 例外が終了 ／ App Builder エージェントと vibe.powerapps.com が退役 ／ ChatGPT Business の Fast mode の Standard 消費扱いが終了 ／ Claude Security の無償クレジット期間終了
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了
- **2027-01-10 ごろ以降** Dispatch のデータを保存する手段が消えうる
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止 ／ 環境をまたぐコメントのインポート・エクスポート終了
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15** **Viva の Copilot Agent Dashboard とエクスポートが終了** ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ Claude Code Review / Claude Ship の Enterprise クレジット請求期限
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** 全世界で Cowork のブラウザー利用が既定オン
- **2027-01-22** `claude-opus-4-5` が Claude API から退役
- **2027-01-30** ChatGPT Classic（旧デスクトップアプリ）が終了（二次報道）
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用を強制 ／ ChatGPT Sites の超過課金開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間終了
- **2027年2月中旬** Teams 会議の MeetingAI ポリシーが GA
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-26** OpenAI `/v1/audio/translations` と `whisper-1` 系が停止
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始

## 改善メモ

- 新規の障害（03）: LINE WORKS（`line-works.com`）がゲートウェイ拒否。告知の検索スニペットで代替した
- 継続提案: 01 は B-088（40回目）が最多、02 は 8件（最多 B-080、44回目）、03 は 8件（最多 B-048、41回目）
- 見送り候補: 02 は B-083、03 は B-007 / B-023 / B-036
- ソース間の重複: Claude Code `2.1.346` を 01・03 が、Compliance API のプロジェクト削除を 01・03 が採録した。後者は 01 が [新機能]、03 が [破壊的変更] で割れたため、任意の削除機能の追加として [新機能] に寄せた
- 12/12 本サマリーで TestingCatalog の観測（未発表）として載せた ChatGPT の「Persistent」推論は、Codex の Persistent Mode として公開が確認された

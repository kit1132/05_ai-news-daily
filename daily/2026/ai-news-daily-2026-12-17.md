# AI News Daily Summary — 2026-12-17

## 今日のハイライト

### 1. [新機能+破壊的変更] Copilot の Grok が SpaceXSI のサブプロセッサー経由で Frontier の外へ広がり、設定は 2027-01-21 に既定オンになる — 1/21 までに選ばないテナントでは全利用者に Grok が許可される

**要点**: Microsoft が M365 管理センターに「SpaceXSI」のサブプロセッサー設定を出した（12/15〜）。今は既定で無効だが、2027-01-21 までに選ばないテナントでは「All users」で有効になる。独立処理者だった Grok は DPA と Product Terms の内側に移った。使わない組織は、期限までに「No users」を選んでおかないと全利用者に許可される。

**詳細**:
- 根拠: MC1595002（12/16 00:43Z）、TC 4582112（12/15）、Learn の `spacexsi-subprocessor`（`ms.date` 12/15）
- 提供面: Chat・Cowork・Word・Excel・PowerPoint・Copilot Studio
- 利用の条件: 設定を有効にするだけでは使えず、Copilot Credits の従量課金（UBB）の構成が要る。Cowork などで UBB を構成済みなら追加の設定は要らない
- 既定オンを避けるには: AI 管理者かグローバル管理者が Copilot > Settings > View all >「AI providers operating as Microsoft subprocessors」で「No users」を選ぶ
- 移行: 独立処理者の SpaceXSI 設定で Grok を使っていたテナントは、新しい設定を手動で有効にする。以前の割り当ては引き継がれない
- 対象外: GCC・GCC High・DoD とソブリンクラウドには設定が出ない。EU / EFTA で作成されたテナントは EU Data Boundary の約束つきで提供されるまで既定で無効。EU Data Boundary と国内処理の約束の外で、FedRAMP High の認可も無い

出典:
- https://mc.merill.net/message/MC1595002
- https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/available-today-mistral-large-4-and-more-grok-availability-in-microsoft-copilot/4582112
- https://learn.microsoft.com/en-us/copilot/implement/spacexsi-subprocessor

### 2. [破壊的変更+新機能] Claude Code `2.1.348` / `2.1.349` で、`git status` などが確認つきになり、サンドボックスはシェルの起動ファイルを読まず、`MEMORY.md` は「必ず従う指示」ではなくなった — 権限ルール・シェル設定・メモリに頼った手順は見直しが要る

**要点**: Anthropic が Claude Code `2.1.348`（12/15）と `2.1.349`（12/16）を出した（npm の `latest` / `next` は `2.1.349`、`stable` は `2.1.345`）。読み取り専用のつもりの git コマンドが確認を求め、サンドボックスではプロジェクトの alias と Claude Desktop の環境変数が読まれなくなった。厳守させたい規則は `MEMORY.md` ではなく `CLAUDE.md` に書く前提に変わった。

**詳細**:
- `2.1.349` の挙動の変更:
  - git: Claude の `git status` / `diff` / `log` は先に確認を求める。auto mode でリポジトリ内のフォルダだけを信頼している場合に限られ、トップのフォルダを信頼するか `--add-dir ~` で避ける
  - サンドボックス（macOS・Linux）: シェルの起動ファイルを空のフォルダで実行する。プロジェクトだけの alias と関数、Claude Desktop の変数は settings の `env` に書く
  - ネットワーク: 許可していないサイトへのコマンドはすぐ失敗し、ターンの後にカードで尋ねる（`Ctrl+X O` / `Ctrl+X Y`）
  - プラグイン: `extraKnownMarketplaces` がある場合、プロジェクトの `enabledPlugins` にある未インストールのプラグインを読まない
  - 同時に動くサブエージェントの既定の上限を 20 から 64（メモリ 4 GB 以下は 32）に上げた
- `2.1.348` の挙動の変更:
  - auto memory: `MEMORY.md` を厳密に従う指示として渡さなくなった
  - VS Code と `claude -p`: Claude プランの会話を Console の API キーで続ける手前で止まる（`/fork`、`--fork-session` / `--allow-account-switch`）
  - OpenTelemetry: サインイン時のコストとトークンのデータにサードパーティのプラグイン名と skill 名が入る（外すには `OTEL_LOG_TOOL_DETAILS=0`）
  - Self-hosted runner: 破壊的変更4件（`--nested-model-access` を `2.1.346` の動作に戻す、workspace trust の無い git 読み取り、自前の `git` ラッパーの要件など）
- 新機能: MCP サーバーのイベント購読（Pro / Max / Ultra の opt-in beta）、組み込みプラグイン Claude Platform、`UserPromptSubmit` フックへの `attachments`、`CLAUDE_CODE_WEB_SEARCH_MODEL`
- 修正: 蓋を閉じた MacBook が短いスリープ復帰のたびに同じ長い要求を送り直し、夜のうちに利用枠を使い切る不具合を直した
- 12/16 版では `2.1.348` は npm の `next` に出たことだけを載せていた

出典:
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://code.claude.com/docs/en/changelog
- https://registry.npmjs.org/@anthropic-ai/claude-code

### 3. [新機能+料金] Gemini API で Gemini Live 1 が正式提供になり、全二重の Live Duplex 1 は接続時間で課金される — 音声エージェントの費用がトークン数ではなく通話の長さで決まる

**要点**: Google が 12/16、リアルタイム音声・映像モデル `gemini-live-1` を無料枠・有料枠で正式提供にした。同時に出た `gemini-live-duplex-1`（`v1beta`）は、接続中は黙っていても1分 $0.09 かかる。音声エージェントの試算は「話した量のトークン」ではなく「接続している時間」で組み直す必要がある。

**詳細**:
- `gemini-live-1`（有料枠・100万トークンあたり）: 入力はテキスト $0.75・音声 $3.00（約 $0.005/分）・画像と動画 $1.00、出力はテキスト $4.50・音声 $12.00（約 $0.018/分）。キャッシュは暗黙キャッシュだけ（95%引き）。Live Interactions API（WebRTC・WebSocket）と `BidiGenerateContent` の両方で動く。既存の `gemini-4-live` に停止日の告知は無い
- `gemini-live-duplex-1`: 聞く・1fps のカメラや画面を見る・考える・話すを同時に行う。接続時間は音声 $0.09/分、音声と動画 $0.105/分で秒単位の課金。待機時間（$0.02/分）は「近日」。考える処理とツール呼び出しは別にトークン課金（入力 $1.50・出力 $7.50）
- 課金の条件: WebRTC は会話が無くても1回15秒の最低課金がある。WebSocket は最低課金なし。10分の音声通話は接続時間だけで $0.90。常時接続の用途は対象外で、AI Studio では有料の API キーが要る

出典:
- https://aistudio.google.com/docs/changelog
- https://aistudio.google.com/docs/pricing

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Code `2.1.348` / `2.1.349`**（ハイライト2参照）
- [新機能] **Claude for Outlook の GA と M365 アドインの管理** — Anthropic が Claude for Outlook を全有料プランで GA にし、Enterprise では Excel / Word / PowerPoint / Outlook の4アドインを Compliance API・OpenTelemetry・顧客管理キー・Purview の機密ラベルで管理できるようにした（12/16）。Outlook では未読メールの要約と返信の下書きができ、Word は修正履歴をまとめて承認・却下でき、PowerPoint は複数スライドを並行して作る。管理者が M365 管理センターから入れ、Bedrock・Vertex AI・Foundry 経由の組織は Enterprise Admin Console（beta）で管理する。https://claude.com/resources/articles/claude-for-microsoft-365-enterprise
- [新機能] **Claude Code の音声会話（beta）** — Anthropic が Claude Code の Web とデスクトップで、声で作業を頼み結果を声で聞ける音声会話を beta で出した（12/15・Pro / Max / Ultra / Team。Enterprise は対象外）。セッションで「Talk to Claude」を選び、クラウドとローカルのどちらのセッションでも使える。同じ 12/15 付で `/buddy` の復活（1/3 まで）と Max の Claude プロフィール（beta）も載った。https://claude.com/changelog/voice-conversations-in-claude-code
- [破壊的変更+新機能] **Claude Platform の OpenTelemetry エクスポート GA** — Anthropic が API tracing の OpenTelemetry エクスポートを GA にし、telemetry destinations API で `telemetry-destinations-2026-08-11` ヘッダーを不要にした（12/16）。Managed Agents の compaction のモデルとトークン使用量はモデル要求の span（`anthropic.model_request`）へ移ったので、compaction の span から読む集計クエリは直す必要がある。Compliance API の Activity Feed は送信先の記録をスキーム・ホスト・ポートだけにした。https://platform.claude.com/docs/en/release-notes/overview
- [新機能] **Sign in with Claude（beta）** — Anthropic が、開発者が自分のコネクタ・アプリ・Web サイトに Claude アカウントでのサインアップとサインインを付けられる「Sign in with Claude」を beta で出した（12/16）。Console でアクセス申請なしにアプリを作り、テストユーザー10人まで試して審査に出す。https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-with-claude
- [新機能] **Claude API の Rust SDK（public beta）** — Anthropic が Rust SDK を public beta で出した（12/16・`cargo add anthropic`）。Bedrock・Claude Platform on AWS・Google Cloud・Microsoft Foundry でも動くが、1.0 までは minor 版に破壊的変更が入りうる。https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/rust
- [新機能] **Claude Enterprise の MCP tunnels GA** — Anthropic が MCP tunnels を GA にし、受信のファイアウォールポートを開けずに社内ネットワークの MCP サーバーへつなげるようにした（12/16）。HIPAA 対応の組織では使えず、research preview のトンネルは自動では移らない。https://claude.com/changelog/mcp-tunnels-is-generally-available
- [新機能] **Claude Desktop（3P）の MCP ファイル転送** — Anthropic が Claude Desktop（3P）で、管理対象の HTTP 型 MCP サーバーとファイルをやり取りし、返ってきたファイルを保存できるようにした（12/16）。https://claude.com/changelog/desktop-3p-mcp-file-transfers
- [新機能] **API tracing の対象拡大** — Anthropic が 12/15 付で、API tracing の対象を Google Cloud 上の Claude（Anthropic managed）、OpenAI 互換の `POST /v1/chat/completions`、API から MCP サーバーへの要求にも広げた。Managed Agents の limited サンドボックスからの API 呼び出し制限は 12/16 既報。https://platform.claude.com/docs/en/release-notes/overview
- [動向] **社内エージェントは社員の約8倍** — Anthropic が、メインのコードベースへマージされる変更の90%超をエージェントが作り、エージェントは10月時点で約4万3000体（社員約5300人）になったと公表した。1人が同時に使うエージェントの中央値は8か月で3体から10体に増え、AI 研究開発の業務を Claude が主導する割合は2月の1%未満から8月に26%になった。https://www.anthropic.com/institute/scaling-agents
- [動向] **AI はまだ米国の失業率に表れていないとの分析** — The Decoder によると、Anthropic が米国の63業種を Claude の利用度で分け、露出の高い業種は 2022年末比で時間あたり生産性が **20%超**伸び、低い業種は3%だったと報告した。生産性の年間の伸びへの AI の寄与は 0.3〜1ポイントと見積もり、失業率と賃金にはまだ影響が見えないとした。https://the-decoder.com/ai-isnt-killing-us-jobs-yet-anthropic-says/
- [動向] **Model Hardware Standard と評価者の7原則** — Anthropic が、AI エージェントが操作できる物理デバイスを広げる Model Hardware Standard を Arm・HHMI Janelia と進めると公表した（12/16）。12/15 には、フロンティア AI 企業に独立した評価者を置く法律について7原則を出した。https://www.anthropic.com/news/model-hardware-standard-arm
- [観測] **Fable 5.2 から「Fable Next」への振り替え報告** — TestingCatalog が、Claude Code で Fable 5.2 を選んだ一部の利用者が未公開の「Fable Next」に回されているというテスターの報告を伝えた（12/16）。Anthropic の公式な説明は無い。https://www.testingcatalog.com/testers-say-anthropic-is-routing-fable-5-2-to-fable-next/
- [据え置き] **Anthropic の定点** — モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5）と Privacy Center（2026-12-10 18:04 UTC）は動いていない

### Microsoft 365 Copilot / Copilot Studio

- **Grok の SpaceXSI サブプロセッサー設定**（ハイライト1参照）
- [新機能] **Copilot Studio のエージェントトリガー GA** — Microsoft が、Microsoft Copilot ハーネスのエージェントを SharePoint の項目作成・メール受信・スケジュールなどのイベントで自律実行させるトリガーを 12/15 に GA にした（MC1595428）。管理者の操作は不要だが、権限・監視・使用コストの管理が要ると書いている。自律実行の利用分がクレジットで課金されることは、Learn の手順ページに書かれている。https://mc.merill.net/message/MC1595428 / https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-add-event-trigger
- [新機能] **M365 Copilot Release Notes の December 15 バッチ** — Microsoft が Release Notes に 12/2〜12/15 リリースの34項目を加えた（12/1 以来の更新）。主な項目は次のとおり。https://learn.microsoft.com/en-us/copilot/improve/release-notes
  - Outlook モバイル: 未読メールの要約から、フラグ・アーカイブ・削除・返信の下書きまで音声で操作できる
  - Researcher: レポートを PowerPoint・PDF・インフォグラフィック・Audio Overview へ書き出せる
  - M365 Copilot モバイルの Record: 対面の会話や音声メモを最大120分録音し、文字起こしと要約を作る
  - Copilot Studio のワークフロー: MCP 準拠のツールをワークフローの中から呼べる
  - 管理: Copilot アプリの組織ロゴ表示（Branded footer）、Copilot Dashboard の満足度指標、Agent Access Insights、Trello・Zendesk Tickets のコネクタ
- [新機能] **Plugin Registry が Word・Excel で GA** — Microsoft が、Copilot アプリと Cowork のプラグインを Word と Excel の中からも使えるようにした（TC 4582076・12/15）。IT が1回承認すれば各アプリで使え、PowerPoint は12月末までに展開を終える（MC1578590 は 12/4 既報）。https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/your-plugins-available-across-all-apps/4582076
- [仕様] **Copilot の Web 検索ポリシーの3択** — Microsoft の Learn が、管理者が「Allow web search in Copilot」で Web 検索を「両方で有効」「両方で無効」「Work モードだけ無効」から選べると明記した（`ms.date` 12/15）。3つ目を選ぶと、Researcher と Cowork でも Web 検索が無効になる。https://learn.microsoft.com/en-us/copilot/plan/manage-public-web-access
- [動向] **Agent 365 の Connected Platforms** — Microsoft が、Agent 365 の管理者が Salesforce Agentforce・Amazon AgentCore・Google Vertex AI・ServiceNow など11基盤のエージェントを M365 のレジストリに同期できるようにした（TC 4582058・12/16）。同期したエージェントには Microsoft Entra Agent ID が自動で付き、活動の監視はプレビューのまま。URL 未確認
- [予定] **Roadmap 12/16 バッチ** — Microsoft が Roadmap に14件を起票し、Copilot 関係は3件だった。Agent 365 FinOps（583100・April CY2027）は、エージェントの AI 価値とタスク完了率を費用と並べて見る Cost タブを加える。ほかは SharePoint の Prompt Gallery（583101）と Learning Agent（579904・December CY2026）。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=583100
- [観測] **Copilot Studio の Learn 改訂** — Learn が 12/16 に What's New・モデル表・ガイダンスハブを改訂した。What's New の November 節には Customer Conversation ハーネスの GA（11/19 既報の反映）が加わり、December 節はまだ無い。ガイダンスハブには Agent Change Tracker の記事と運用センターの参照アーキテクチャが加わった。課金表示・`cowork-admin-governance`・Partner Center 12月も改訂されたが、ライセンスの変更は無い。https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/whats-new

### GitHub Copilot

- [廃止] **Copilot のモデル5種の廃止実施と Kimi K3 の延期** — GitHub が、Claude Fable 5・Claude Haiku 4.5・Gemini 3.8 Flash・Gemini 4 Argon・Grok 4.6 を 12/14 付で Copilot の大半の機能から廃止したと告げた（12/15）。Kimi K3 は 12/18 に延び、Haiku 4.5 は個人の年額プランに残る。移行先（Fable 5.2 / Haiku 5.5 / Gemini 4 Hydrogen / Carbon / Grok 4.7）は Business / Enterprise で既定で有効になる。https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/
- [新機能] **Kimi K3.1 Pro の GA** — GitHub が Moonshot AI の Kimi K3.1 Pro を Copilot で GA にした（12/15・Pro / Pro+ / Max / Business / Enterprise の従量課金）。Business / Enterprise では既定でオフで、premium request の年額契約では使えない。利用量は Moonshot AI のトークン単価で GitHub AI Credits から引かれる。https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/
- [破壊的変更+新機能] **Copilot CLI `v1.0.128`** — GitHub が Copilot CLI `v1.0.128`（12/16）で Agent Plugins 1.1 に対応し、GPT-6.3 Astra では音声ファイルをプロンプトに添付できるようにした。Windows の PowerShell 7.6 以降では既定の名前付きパイプでデバッガをつなげなくなり、`RUNNER_LOG_LEVEL_*` の名前つき値は `RunnerLogLevel` に置き換わった。使用中のモデルが廃止されると使えるモデルへ切り替わる。https://github.com/github/copilot-cli/releases
- [新機能] **Copilot アプリの MCP Apps（public preview）** — GitHub が、MCP サーバーのツールが返すグラフ・ダッシュボード・フォームを Copilot アプリの会話やサイドパネルで操作できるようにした（12/16）。https://blog.github.com/changelog/2026-12-16-mcp-apps-in-ghcp-app-public-preview/
- [新機能] **リポジトリ AI スキャンの週次自動実行** — GitHub が、既定ブランチへの AI スキャンを毎週自動で走らせる設定を public preview で出した（12/16・Team と Enterprise Cloud）。スキャンごとに Code Security の AI クレジットと Actions の実行時間を使う。同日、code scanning のアラートを REST API で最大25件まとめて agentic autofix に渡せるようになった。https://blog.github.com/changelog/2026-12-16-code-scanning-automatic-triggers-for-full-repo-ai-scans-public-preview/
- [新機能] **on-demand secret scanning の VS Code Chat 対応** — GitHub が on-demand の secret scanning を VS Code の Chat に広げた（12/15）。https://blog.github.com/changelog/2026-12-15-on-demand-secret-scanning-expands-to-vs-code-chat/

### OpenAI / Codex

- [新機能] **Codex CLI `0.178.0`** — OpenAI が Codex CLI の安定版 `0.178.0`（12/15）を出し、条件を満たすアカウントでは新しいチャットの既定モデルを GPT-6.3 Astra にした。`/goal`・`/persistent` を加え、`/status` に月の支出を出して上限の70%と85%で警告する。pre-release は `0.180.0-alpha.2`（12/16）まで進んだ。https://github.com/openai/codex/releases
- [観測] **OpenAI の定点** — OpenAI の API changelog は 12/15 付でセルフサービス fine-tuning API の停止（予定どおり実施）と Admin API の Webhook 設定を載せた。deprecations は前日と同じで、GPT-6.2 Astra の廃止告知はまだ無い。https://developers.openai.com/api/docs/changelog

### Google / Gemini

- **Gemini Live 1 / Live Duplex 1**（ハイライト3参照）
- [新機能] **Workspace Business プランの Gemini agent** — Google が Workspace の Business プランに Gemini agent と新しい管理設定を入れ始めた（新規顧客は 12/11、既存顧客は 12/16 から管理者の opt-in、2027年1月まで）。既存アカウントはオフのままで super administrator が一度 opt-in し、サードパーティのモデルと前払いの従量クレジットは既定でオフ。開始時点では Vault・データリージョン・Takeout の対象外である。https://workspaceupdates.googleblog.com/2026/12/bringing-gemini-agent-and-new-admin-controls-to-Google-Workspace-Business-plans.html
- [新機能+破壊的変更] **Workspace の Antigravity アクセスが既定オン** — Google が Workspace の Business / Enterprise で Google Antigravity へのアクセスを既定でオンにした（12/15 から1〜3日で展開）。有料の利用は管理者が Team プランを買うか前払いクレジットを入れるまで発生しないが、利用者からのアップグレード申請は既定でオンで、組織部門やグループ単位で切れる。https://workspaceupdates.googleblog.com/2026/12/simplify-and-manage-google-antigravity-usage-for-Google-Workspace-accounts-and-explore-Google-AI-in-the-new-AI-discovery-hub.html
- [セキュリティ] **Gemini Titanium** — Google DeepMind がサイバー防御向けモデル Gemini Titanium を出し、承認された重要インフラ事業者・同盟国の政府・認定レッドチームに追加審査つきで提供すると発表した（12/16・入力 $6・出力 $30/100万トークン）。The Decoder によると、外部の研究者5組が48時間で100件超のゼロデイを見つけた。https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/
- [新機能] **Gemini Decision 2** — Google が Gemini API の Decisions API（`v1beta`）に `gemini-decision-2` を出した（12/15 付・後から追記）。テキスト・画像・動画・音声・PDF を評価して、出力トークン0で yes/no の確率と score を返し、入力は100万トークンあたり $0.10。Batch API は使えない。https://aistudio.google.com/docs/changelog
- [新機能] **Google Chat の AI エージェントのストリーミングとセッション** — Google が、開発者が Chat API で Agentic 機能を有効にしたエージェントに、回答のストリーミング表示とセッションを使えるようにした（12/16）。https://workspaceupdates.googleblog.com/2026/12/ai-agents-in-google-chat-now-support-message-streaming-and-sessions-for-an-improved-experience.html

### 開発ツール / その他エージェント

- [新機能] **Orca `v1.4.311` / `v1.4.312`** — Stably AI が Orca `v1.4.311`（12/15）で、利用上限に達した Codex のチャットを保存済みの別アカウントへ自動で移す Codex Auto-switch を加えた。`v1.4.312`（12/16）では Claude と Antigravity のチャットで `/usage` によりアカウントと残りの枠を見られるようにした。Windows ARM64 は `v1.4.308` のまま。https://github.com/stablyai/orca/releases
- [新機能] **Devin の red-team スキャン対象拡大** — Cognition が Devin の red-team スキャンの対象を、製品の LLM エージェントと Webhook のエンドポイントに広げた（12/15）。プロンプトインジェクション・権限の悪用・コストの暴走・Webhook の署名検証の欠落を調べる。https://docs.devin.ai/release-notes/overview
- [据え置き] **その他の定点** — Cursor（Grok Build）の changelog（12/7）とフォーラム（11/30）、xAI の release notes、Aqua Voice（12/15）、DeepSeek（12/14）、TypeSafe AI、Meta、MCP blog（11/24）、Obsidian、Simon Willison は動いていない。HF の登録 org（9 org）に新しいリポジトリは無い

### 業界・市場

- [動向] **NYT と Google の AI ライセンス契約** — The New York Times が 12/15、Google の AI 製品にライセンスしたコンテンツを出す契約を結んだと発表した。TheWrap によると複数年契約で、要約・抜粋の表示と基盤モデルの学習への利用を含み、金額は非公表。NYT の AI ライセンスは Amazon（2025年5月）に続く2件目で、OpenAI・Microsoft とは係争中である。https://www.nytco.com/press/the-new-york-times-and-google-expand-relationship-to-include-a-i-content-agreement/
- [据え置き] **未決案件と国内事例** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition などの未決6件に続報は無い。Similarweb 11月値は二次報道のみのままで、国内の導入事例と JDLA にも採録対象は無かった

## 直近の注目予定

- **12/17（本日）** Claude Desktop が `chatTabEnabled` など4つの設定を受け付けなくなる ／ Copilot Studio のワークフローのサービスプリンシパル認証が GA（MC1557509）／ Claude projects が Team の対象組織で既定オン（release notes の日付。記事は 12/9）
- **12/15〜12/21** M365 管理センターの Copilot 利用状況レポートが新しい「ライセンス済み」の数え方に切り替わる（MC1593018）
- **12/18** Copilot から MAI-Code-1.1-Flash と Kimi K3 を廃止 ／ Gemini API の TTS preview 3種（`gemini-2.5-flash-preview-tts` / `gemini-2.5-pro-preview-tts` / `gemini-3.1-flash-tts-preview`）が停止
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動で切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Gemini 3.8 Flash・3.6 Flash の導入価格が終了（1/1 から $1.50 / $7.50）／ Copilot の Fable 5 系の ZDR 例外が終了 ／ App Builder エージェントと vibe.powerapps.com が退役 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了 ／ Claude Security の無償クレジットの対象期間が終了
- **2027-01-01** Power Apps Premium の2プランが月 $2 値上げ（MC1592076）
- **2027-01-05** ChatGPT の読み上げの旧音声が終了 ／ GitHub の新規 Apps / OAuth apps は期限つきトークンのみ
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-08** Claude Science の単体アプリが Enterprise で終了 ／ Bedrock で Claude Opus 4.1 が EOL
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-12** Copilot の targeted organization model rules を削除 ／ Gemini 4 のキャッシュ書き込みが入力単価の1.25倍に
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ Copilot code review の既定 effort が Adaptive に
- **2027-01-15** Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ Copilot Dashboard の「ライセンス済み」の切り替え
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** **SpaceXSI のサブプロセッサー設定が未選択のテナントで「All users」に**（MC1595002）／ 全世界で Cowork のブラウザー利用が既定オン（MC1585902）
- **2027-01-22** `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027-02-10** OpenAI `gpt-image-2` が停止
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始

## 改善メモ

- 3ソースとも新規提案・障害の変化なし（02 は継続提案8件、最多 B-080 の48回目。見送り候補 B-083）
- ソース間の食い違い: Claude Code の npm の版で、01 は `latest` / `next` とも `2.1.349`（changelog あり）、03 は「12/16 に `2.1.349`・`2.1.350` が出たが changelog はまだ無い」と書いた。本サマリーは changelog を読んだ 01 を採った
- ソース間の食い違い: Gemini Titanium は、01 が `blog.google` の一次で確認し、03 は一次に届かず二次1系統とした。本サマリーは 01 の一次 URL を採った

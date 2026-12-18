# AI News Daily Summary — 2026-12-19

## 今日のハイライト

### 1. [破壊的変更] Claude Code の auto mode は 2027-02-16 からサーバー側の安全チェックが必須になる — 2.1.345 未満の版や要求を書き換えるゲートウェイの下では、auto mode と CI が分かりやすいエラーなしで止まりうる

**要点**: Anthropic が 12/18、auto mode の安全チェックを 2/16 にサーバー側へ一本化し、クライアント側のチェックを止めると告知した。Claude Code 2.1.345 未満、要求や応答を書き換えるプロキシ、古い Agent SDK のままだと auto mode が使えなくなる。`CLAUDE_CODE_AUTO_MODE_SERVER=0` でサーバー側チェックを外す運用は、2/16 以降できなくなる。

**詳細**:
- 製品: Claude Code 2.1.345 以降、Claude Desktop 19.9903.1 以降に上げる。npm の `stable` は 12/19 時点で `2.1.345`
- ゲートウェイ・プロキシ: 要求と応答を書き換えずに通し、Claude のモデルへ届ける必要がある
- スクリプト・CI: `claude -p` を使う環境も対象。Agent SDK は TypeScript 0.3.345 以降・Python 0.2.192 以降、GitHub Actions は `@v1` か v1.0.298 以降
- セルフホストランナー: 2.1.345 以降に上げ、`CLAUDE_CODE_AUTO_MODE_SERVER=0` を削除する。残すと操作がブロックされる

出典:
- https://claude.com/changelog/auto-mode-changes-february-16

### 2. [新機能+破壊的変更] Anthropic が Claude Sheets・Whiteboards・Motion と Claude Data の認定クエリを GA にし、Enterprise では 2027-01-06 に既定でオンにする — 設定を選んでいない組織では、管理者が何もしないと 1/6 に4機能が一斉に有効になる

**要点**: Anthropic が 12/17、表計算（Sheets）、共有ボード（Whiteboards）、アニメーション（Motion）、Claude Data の認定クエリとライブ共有を GA にした。Team では既定でオン。Enterprise では、設定を選んでいない対象組織で 2027-01-06 に既定でオンになるので、止めたい組織は 1/6 までに組織設定で明示的にオフにする必要がある。

**詳細**:
- Claude Sheets: Free を含む全プランに展開する。コネクタからタブに読み込んで再取得する Connected sheets、スライダーで試算する Dynamic sheets、ピボットテーブルとフィルタビューが加わり、Claude Data から Sheets のデータを読める
- Claude Whiteboards: 11月の beta から GA。Free〜Enterprise に展開し、Free はリンクや招待で共有できない
- Claude Motion: Team と Enterprise。図表や文字のアニメーションを Claude がコードとして書く
- Claude Data: 認定クエリは Enterprise の大半で 1/6 に既定オン。ライブ共有は Enterprise では既定オフのままで、beta 中にオンにした組織はオンのまま。ライブ共有では、データソースへの権限が無い社内の閲覧者も共有者の接続で結果を見る。設定は Organization settings > Artifacts
- 同日の関連:
  - Smart Reports MCP（beta・Enterprise・既定オフ）: 管理者がチャットで組織の Claude の使われ方を尋ね、CRM などのコネクタのデータと比べられる。Owner が Organization settings > Organization > Capabilities > Analytics でオンにする
  - 複数の Google アカウント（beta・Free / Pro / Max）: Gmail・Google Calendar・Google Drive のコネクタに2つ目以降のアカウントを足せる

出典:
- https://claude.com/changelog/claude-sheets-is-generally-available
- https://claude.com/changelog/claude-whiteboards-is-now-generally-available
- https://claude.com/changelog/claude-motion-is-now-generally-available
- https://claude.com/changelog/claude-data-certified-queries-live-sharing-ga
- https://claude.com/changelog/smart-reports-mcp
- https://claude.com/changelog/connect-multiple-google-accounts

### 3. [破壊的変更] Anthropic が Claude API・Console・claude.ai の TLS 証明書を P-384 鍵に替えた — TLS 1.2 で P-384 を扱えないクライアントや社内プロキシは接続できなくなる

**要点**: Anthropic が 12/18、Claude API・Claude Console・claude.ai の TLS 証明書を P-384 鍵に切り替えると告知した。多くのクライアントは変更不要だが、TLS 1.2 のまま P-384 に対応しないクライアントやプロキシは、TLS 1.3（推奨）か P-384 を有効にする必要がある。Claude API は将来 TLS 1.3 を必須にする（日付は未告知）。

**詳細**:
- 証明書のピン留め: 01 は「ピンの更新が要る」、03 は「ピン留めを外す必要がある」と書いた。どちらにしても、ピン留めしている環境は手を入れる必要がある
- 確かめ方: `https://code.claude.com/docs` が既に P-384 なので、同じ経路で接続を試せば確かめられる（03）。症状の切り分けはエラー文書の「TLS handshake errors」節にある
- 関連: Claude Code `2.1.352` の、プロキシや独自 CA の下で要求のパスが変わる件（12/18 既報・2027-01-05 に全有料プランへ拡大）と合わせ、社内プロキシの TLS とパスの両方を一度に確かめられる

出典:
- https://platform.claude.com/docs/en/release-notes/overview#p-384-tls-certificates
- https://platform.claude.com/docs/en/api/errors#tls-handshake-errors

## カテゴリ別まとめ

### Anthropic / Claude

- **auto mode のサーバー側チェック必須化**（ハイライト1参照）
- **Claude Sheets・Whiteboards・Motion・Claude Data の GA**（ハイライト2参照）
- **P-384 の TLS 証明書**（ハイライト3参照）
- [新機能] **Claude Enterprise のプロジェクトタグ GA** — Anthropic が 12/18、プロジェクト・チャット・セッションにコストコードや案件番号のタグを付け、費用をタグ別に設定画面か API で見られるようにした。対象の Enterprise 組織では自動でオンになるが、Owner がタグを作るまでは何も変わらない。タグ名と値は組織の全員に見える。12/18 既報の API 側のタグ別集計（beta）の製品版にあたる。https://claude.com/changelog/project-tags-is-now-generally-available
- [新機能] **ブラウザー操作の PIN・API キー入力フォーム** — Anthropic が 12/18、Cowork の内蔵ブラウザー・Claude in Chrome・クラウドブラウザーで、PIN や API キーをチャットに貼らずに専用フォームから入力できるようにした。Pro・Max・Ultra と対象の Team・Enterprise に展開する。Team では、2段階認証のコードを Claude が探して承認後に入力する機能も入った。https://claude.com/changelog/secure-form-pins-and-api-keys
- [版更新] **Claude Code `2.1.353`（next）** — Anthropic が npm の `next` タグに `2.1.353`（12/18）を出したが、changelog の最上位は `2.1.352` のままで中身は載っていない。`latest` は `2.1.352`、`stable` は `2.1.345` のまま（`2.1.352` の MCP 引数単位のルールとパス変更は 12/18 既報）。https://registry.npmjs.org/@anthropic-ai/claude-code
- [動向] **評価と AI 前提の開発工程の記事** — Anthropic が、新しいモデルの評価の進め方を6チームの例からまとめた記事と、AI 前提の開発工程（SDLC）の始め方の記事を公開した（12/17）。https://claude.com/resources/articles
- [据え置き] **Anthropic の定点** — モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5。03 によると md5 は変わったが新しい期限は無い）、Privacy Center（2026-12-10 18:04 UTC）、`www.anthropic.com/news`（最上位 12/17 Claude Conjectures）、`/research` は動いていない

### Microsoft 365 Copilot / Copilot Studio

- [新機能+料金] **GPT-6.3 Astra が M365 Copilot で選べる** — Microsoft が 12/17、対象の利用者が Cowork・Word・Excel・PowerPoint・Copilot Studio で GPT-6.3 Astra を選べるようにした。Astra の利用は席ライセンスではなく従量課金で、管理者は M365 管理センターで使える人と支出を統制する。Copilot Chat には Frontier 経由で展開する（GitHub Copilot での GA は 12/13 既報。M365 Copilot での提供は本日はじめて）
  - Copilot Studio: Microsoft Copilot ハーネスのモデル表に GA・Available since December 16, 2026 として加わり、提供中のモデルは20から21になった
  - Cowork: `cowork-models` の表にはまだ載っていない（告知済み・表未掲載）
  - 安全性: 審査にサイバー固有のリスク評価を含めた。地域と組織によって使えない場合がある
  - https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/available-today-openai-s-gpt-6-3-astra-in-microsoft-copilot/ba-p/4583376
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-model-availability
- [新機能+料金] **Work IQ の文書の構造化がパブリックプレビュー** — Microsoft が 12/17、表・画像・スキャンを含むファイルを見出しと表の構造を保ったテキストに変えて AI に渡す機能を、Copilot Studio のエージェントと Work IQ MCP サーバーでも使えるようにした（これまでは Copilot アプリだけ）。M365 Copilot のライセンスを持つ顧客には Copilot Credits で従量課金される。社内測定では遅延が約10%、ツール呼び出しが13%、ファイルのダウンロードが約79%減った。使うにはテナントで Work IQ を有効にする。https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/now-available-work-iq-context-enhancements-for-agents/ba-p/4583052
- [料金] **非営利団体向け M365 Copilot のプロモーション** — Microsoft が Partner Center 12月（12/17 付）で、対象の非営利団体が非営利の15%割引に商用プロモーションの15%・20%・30%のいずれかを重ねて使えるようにした（これまではどちらか一方）。プロモーションの提供は 2027-06-30 まで延長され、40% のプロモーションは 2026-12-31 に終わる。https://learn.microsoft.com/en-us/partner-center/announcements/2026-december
- [予定] **Researcher のレポートビューアーの退役が1月に延期** — Microsoft が、別画面のレポートビューアーと「Convert to」を外して会話の中で読む変更を、2027年1月に展開開始・1月末に完了へ延ばした（MC1584662・12/18 更新。12/10 既報。以前は12月中旬開始）。既定で有効になり、管理者の操作は要らない。https://mc.merill.net/message/MC1584662
- [廃止] **Clipchamp の AI 動画作成が Copilot Create から外れた** — Microsoft が、AI 動画作成（Create a video / Generate a video）を 11/19 から Clipchamp Home だけに置き、Copilot Create と Clipchamp Editor アプリから外したと書いた（MC1518034・12/18 更新）。管理ポリシー「Turn off Clipchamp AI video project creation」は既定で有効、つまり機能は無効で展開される。https://mc.merill.net/message/MC1518034
- [仕様] **Cowork の GCC で GPT 6.2 Sol が GPT-6.1 を置き換えた** — Microsoft が Cowork What's New（12/18 の版）で、GCC の利用者は Azure Government でホストされる GPT 6.2 Sol を使うと載せた。GCC では Anthropic のモデルは使えない。https://learn.microsoft.com/en-us/copilot/cowork/whats-new
- [予定] **XSLT 廃止で動かなくなる Power Apps の旧画面** — Microsoft が、代わりの新しい画面がまだ無い機能（ダッシュボードエディター・レポートビューアー・レポートウィザード）も含め、すべての代替を 2027年5月までに出すと書いた（MC1592704・12/18 に4回目の更新。12/16 既報）。それまでは XSLT を一時的に有効に戻す回避策を使う。https://mc.merill.net/message/MC1592704
- [観測] **Learn の再ビルド** — Microsoft が Frontier Tuning の概要（`copilot/manage/copilot-tuning-overview`）を改訂し、公開先に Cowork のプラグイン、作成手段に GitHub Copilot のプラグインと CLI を書いたが、前版との差分は特定できない。https://learn.microsoft.com/en-us/copilot/manage/copilot-tuning-overview
- [据え置き] **Copilot Studio と M365 の他の一次** — Copilot Studio の What's New・課金ページ・課金レート表・容量管理・ガイダンスハブ、Release Notes（December 15）、非推奨一覧、Released Versions、Purview は前日から変わっていない。Roadmap は 12/17 のバッチが最後で、各ブログと TC board に AI 関係の新着は無かった

### GitHub Copilot

- [新機能+破壊的変更] **Copilot CLI `v1.0.129`** — GitHub が Copilot CLI の安定版 `v1.0.129`（12/18・45項目）を出した。MCP のサンドボックスを有効にすると、組み込みの Computer Use が既定でオフになる（pre-release で 12/18 既報）
  - フォルダ許可の保存: `/add-dir <dir> --save` で保存し、`/list-dirs` で一覧、`/remove-dir` で取り消す
  - 設定ファイル: `settings.json` が壊れていると、非対話の実行はエラーで止まるようになった（従来は無視していた）
  - Assisted Permissions: 復元を確かめられないリモートのブランチやタグを消す前に確認を求め、曖昧な PowerShell コマンドを審査に回す
  - https://github.com/github/copilot-cli/releases/tag/v1.0.129
- [新機能] **GitHub Apps が Actions のワークフローを資格情報として信頼** — GitHub が 12/18、ワークフローの OIDC トークンを GitHub App のインストールトークンに交換できるようにした（パブリックプレビュー）。App の秘密鍵を Actions のシークレットに置いて回す運用が要らなくなる。`actions/create-github-app-token` v3.5.0 以降が要る。https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/
- [新機能] **GitHub Mobile の Copilot の単独ポリシー** — GitHub が、GitHub Mobile の Copilot を Copilot in the cloud とは別のエンタープライズポリシーで止められるようにした（12/18・GA）。子ポリシーとして親の値を引き継ぎ、オフにしたときだけ分かれる。https://blog.github.com/changelog/2026-12-18-standalone-policy-for-copilot-in-github-mobile-ga/
- [新機能] **AI Scan の暗号強度・耐量子移行アラート** — GitHub が code scanning の AI Scan で、弱い暗号と、耐量子暗号への移行で見直すべき従来型の暗号の使用箇所を警告するようにした（12/18・public preview。03 によると既定オン）。https://blog.github.com/changelog/2026-12-18-ai-scan-support-for-cryptographic-strength-and-pqc-migration-alerts-public-previ/
- [新機能] **GitHub MCP server の `list_code_quality_findings`** — GitHub が、エージェントがリポジトリの Code Quality の指摘を一覧して直せるツールを GitHub MCP server に加えた（12/17）。`code_quality` ツールセットを有効にする。https://blog.github.com/changelog/2026-12-17-list-github-code-quality-findings-with-the-github-mcp-server/
- [新機能] **usage metrics の Copilot アプリの版** — GitHub が、ユーザー別の Copilot usage metrics レポートに、その日に見えた Copilot アプリの最新版（`totals_by_copilot_app.last_known_app_version`）を加えた（12/17・GA）。過去分の埋め戻しは無い。https://blog.github.com/changelog/2026-12-17-copilot-app-versions-now-available-in-the-usage-metrics-api-ga/
- [観測] **usage metrics の二重計上の修正** — GitHub が、VS Code のエージェントの編集を二重に数えていた不具合を直した。12/11 分以降のレポートでは `chat_panel_agent_mode` の `loc_added_sum` などと `user_initiated_interaction_count` が下がるが、実際の利用量は変わっていない。https://blog.github.com/changelog/2026-12-17-corrected-vs-code-agent-counts-in-copilot-usage-metrics/
- [据え置き] **Kimi K3 と MAI-Code-1.1-Flash は予告どおり 12/18 に廃止** — GitHub が実施を告知した（12/18 既報）。新しく分かった移行先は Kimi K3.1 Pro と MAI Code 2 Flash で、Business・Enterprise では管理者がポリシーで移行先を有効にする必要がある。https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/

### OpenAI / ChatGPT / Codex

- [新機能+料金] **GPT-Live-1.2** — OpenAI が 12/18、聞く・話す・見るを同時に行う GPT-Live-1.2 を出し、ChatGPT と Codex の Plus / Pro / Business / Enterprise で既定の音声モデルにした。iOS と Android の ChatGPT Voice でカメラ映像と画面共有ができ、Free と Go は軽量版の GPT-Live-1.2 Quip になる
  - ChatGPT: 声が15種増えて計41種（11言語）。映像をオンにしても Plus / Pro / Business の利用枠の減りは速くならない
  - API（`v1/live/sessions`・`gpt-live-1.2`）: WebRTC で通話を切らずにカメラを共有でき、`session.speech_eagerness` で応答の早さを選べる
  - 料金（API・秒課金）: 音声のみ $0.05/分、音声と映像 $0.07/分、待機 $0.02/分。裏で呼ぶモデルとツールの料金は別
  - system card は Deployment Safety Hub に載った。`gpt-live-1` は 2027-06-01 に停止予定
  - https://community.openai.com/t/introducing-gpt-live-1-2-with-full-duplex-video/1439661
  - https://developers.openai.com/api/docs/pricing
  - https://deploymentsafety.openai.com/gpt-live-1-2
- [新機能] **Codex CLI `0.179.0`** — OpenAI が Codex CLI の安定版 `0.179.0`（12/17）で、`Ctrl+X` → `o` で両サイドバーを隠す操作、Cloud タスクのピン留め、`/mcp login` のサーバー名補完を加えた。サンドボックス内のコマンドをサンドボックス外で再試行するときは、別の承認が要るようになった。pre-release は `0.180.0-alpha.7`（12/18）まで進んだ。https://github.com/openai/codex/releases
- [新機能] **Apple Watch の ChatGPT で dot** — OpenAI が、Apple Watch 用の ChatGPT アプリで dot のメッセージを読み、返信し、音声通話を始められるようにした（12/17・Plus / Pro / Business。通常の ChatGPT の会話は使えない）。https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [据え置き] **OpenAI の定点** — ChatGPT & Codex changelog（12/15）、deprecations（モデル表27行・Feature 表2行とも停止日は前日と同じ）、misalignment reports（First posted の最新は 12/9）は動いていない

### Google / Gemini

- [新機能] **Gemini Helium が GA、GitHub Copilot でも選べる** — Google が 12/18、`gemini-4-hydrogen` の後継の `gemini-helium` を Gemini API の無料枠と有料枠で GA にし、GitHub も同日に Copilot の従量課金プランで選べるようにした
  - 仕様: 1M トークンのコンテキスト（1要求の既定は 64K）、思考レベル5段階（`minimal`〜`xhigh`、既定は `high`）
  - 料金（Gemini API・100万トークンあたり）: 入力 $1.50・出力 $7.50・キャッシュ $0.075 で Hydrogen と同じ。Batch と Flex は $0.75 / $3.75、Priority は $2.70 / $13.50。明示的なキャッシュは使えない
  - PDF は既定でページ画像だけを読む。本文テキストも要るときは `content_layers` に `page_text` を足す（そのぶんは課金される）。動画の処理モードに `AUTO` が加わった
  - GitHub Copilot: Pro・Pro+・Max・Business・Enterprise の従量課金で、提供元の表示単価で課金する。年額のプレミアムリクエスト制のプランは対象外で、Business・Enterprise は管理者がポリシーで有効にする
  - The Decoder によると、Artificial Analysis の指標は最高設定で 55 点で Claude Opus 5.5 と並び、1タスクの費用は約3分の1（$3.80 対 $11.99）。`gemini-4-hydrogen` の停止日は未定のまま
  - https://aistudio.google.com/docs/changelog
  - https://aistudio.google.com/docs/pricing
  - https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/
- [予定] **Gemini API の TTS preview 3種の停止が 2027-01-30 に延期** — Google が廃止ページで、`gemini-3.1-flash-tts-preview`・`gemini-2.5-flash-preview-tts`・`gemini-2.5-pro-preview-tts` の停止日を 12/18 から 1/30 に改めた。12/18 の本サマリーは「本日停止」と書いたが、12/18 には止まっていない。移行先は `gemini-3.8-flash-tts` か `gemini-3.8-flash-lite-tts` のまま。https://aistudio.google.com/docs/deprecations
- [予定] **Google 広告プラットフォームへの AI エージェントのアクセス禁止** — The Decoder によると、Google Ad Manager チームがポリシーを改め、2027年1月から自律ブラウザーや AI エージェントによるアカウント・キャンペーン・広告データの読み書きに明示的な許可を求める。Web 画面をエージェントで操作している運用は公式 API への移行が要る。開始日は1月としか示されていない。https://the-decoder.com/google-will-ban-ai-agents-from-accessing-its-ad-platforms-starting-in-january-2027/
- [新機能] **Google Vids のナレーションの声** — Google が Google Vids のナレーションに、Gemini の音声合成による地域別の声を186種足し、計216種（84言語・47地域）にした。https://workspaceupdates.googleblog.com/

### 開発ツール / その他エージェント

- [新機能] **Perplexity for Engineering** — The Decoder によると、Perplexity がコーディングエージェントを出した。エージェントは Perplexity のクラウドで動き、ツールは利用者の Mac や開発サーバーで実行する。Anthropic・OpenAI・Google・xAI とオープンウェイトのモデルを混ぜて使い、既存の `AGENTS.md` と `CLAUDE.md` を読み込む。Pro・Max・Enterprise Pro・Enterprise Max に含まれる。https://the-decoder.com/perplexity-wades-into-the-ai-coding-wars-with-model-agnostic-agents/
- [新機能] **Devin の MCP 要求ヘッダー** — Cognition が Devin で、MCP サーバーへの要求に Devin のセッション ID などのヘッダーを付ける設定を加えた（12/17・既定オフ）。管理者は1人のメンバーや IdP グループに複数の組織ロールを割り当てられ、Automations を GitLab のデプロイの webhook から起動できる。https://docs.devin.ai/release-notes/overview
- [新機能] **Orca `v1.4.314`** — Stably AI が Orca `v1.4.314`（12/18）で、エージェントの作業中に文脈の要約を先に作る背景圧縮を入れ、長い会話が止まらないようにした（Codex・Claude・Pi・OpenCode 2.3.1 以降）。大きなプロジェクトでワークスペースを作る時間とディスク使用量も減らした。https://github.com/stablyai/orca/releases
- [新機能] **Mistral 5 Flash と Nano のプレビュー** — The Decoder によると、Mistral が Mistral 5 Flash（総 4,220億・活性 240億）と Nano（総 950億・活性約 70億、H100 1枚で動く）をオープンウェイトでプレビュー公開した。Artificial Analysis の指標で Flash は 40 点で、中国外のオープンモデルで最高だった。パラメーター構成は 12/18 既報の NemoChonk preview（Flash 422B-A24B・Nano 95B-A7B）と一致する。https://the-decoder.com/mistral-5-flash-scores-40-on-the-intelligence-index-making-it-the-top-open-model-built-outside-china/
- [新機能] **MCP の Swift SDK が Tier 1** — MCP プロジェクトが、Swift の公式 SDK を Tier 1 に引き上げたと公表した（12/17）。公式 SDK の Tier 1 入りは Ruby（10/30）に続く。https://blog.modelcontextprotocol.io/
- [据え置き] **その他の定点** — Grok Build（旧 Cursor）の changelog（12/7）とフォーラム、xAI、Aqua Voice、DeepSeek（12/14）、TypeSafe、Meta、Hugging Face の対象9 org、Obsidian、Simon Willison、Apple Developer News（12/15）、Cloudflare は動いていない

### 業界・市場・規制

- [動向] **Microsoft が耐量子暗号への移行期限を 2027年末に前倒し** — The Decoder によると、Microsoft がセキュリティブログで、主要な製品とサービスを 2029年ではなく 2027年末までに耐量子・ハイブリッド暗号へ移すと表明した。AI が暗号の数学に新しい攻撃を見つけるリスクを理由に挙げ、詳しい予定は 2027年1月下旬に示す。https://the-decoder.com/microsoft-moves-up-its-quantum-safe-encryption-deadline-to-the-end-of-2027-citing-ai-risks/
- [動向] **英国議会が Anthropic に METR 報告書の開示を要求** — The Decoder によると、英国議会の委員長が 12/16 付の書簡で、黒塗りした METR 報告書を秘密保持のもとで未編集で閲覧させるよう求め、12/22 までの回答と 2027-02-02 の再証言を求めた。Anthropic は 12/4 と 12/11 に開示を断っている。https://the-decoder.com/uk-parliament-isnt-letting-anthropic-off-the-hook-over-that-redacted-metr-report/
- [動向] **国内の生成AI／AIエージェント市場は 2026年に 1,790億円** — 矢野経済研究所が、ユーザー企業の投資額ベースで 2026年の国内市場を 1,790億3,000万円と推計した。ZDNET Japan は 2027年に 2,000億円を超える見通しと報じた。一次（`www.yano.co.jp`）に届かず、数値は 47NEWS と ZDNET Japan の見出しの2系統で確かめた。https://www.yano.co.jp/market_reports/C68112400
- [動向] **富士通が社内の SAP 刷新で新規開発の期間を約50%短縮** — 富士通が 12/16、AI エージェントを使う「AI-Driven SAP Delivery」を 2027年1月から提供すると発表した。社内の OneERP+ では、設計からテストまでの新規開発時間が従来手法より約50%減り、顧客向けには各工程の期間を20〜40%縮める目標を置く。12/18 に見送った案件で、数値はクラウド Watch・IT Leaders・EnterpriseZine の3系統で一致した。https://global.fujitsu/ja-JP/pr/news/2026/12/16-01 / https://cloud.watch.impress.co.jp/docs/news/2165281.html
- [据え置き] **未決案件と国内事例** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition などの未決6件に続報は無い。Similarweb 11月値は二次報道のみのままで、JDLA とクラウド Watch に一次を確かめられる新しい定量事例は無かった

## 直近の注目予定

- **2026年11月中（予定日経過）** GitHub の cloud sandbox の課金開始（開始の一次は未確認）
- **12/9〜（展開中）** Claude の M365 コネクタの書き込みツールが順次オン（11/9 より前に追加した Team / Enterprise）
- **時期未定** Claude API が TLS 1.3 を必須にする（12/18 告知）
- **12/21** M365 管理センターの Copilot 利用状況レポートで「ライセンス済み」の数え方の切り替えが終わる（MC1593018）
- **12/22** 英国議会が Anthropic に求めた METR 報告書の開示の回答期限
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動で切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12月下旬** Copilot Workspaces のスキルとプラグインが Frontier で展開を終える（MC1596389）
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Gemini 3.8 Flash・3.6 Flash の導入価格が終了 ／ Copilot の Fable 5 系の ZDR 例外が終了（以後は EFS が必要） ／ App Builder エージェントと vibe.powerapps.com が退役 ／ 非営利向け M365 Copilot の 40% プロモーションが終了 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了 ／ ChatGPT Business の Fast mode の優遇期間が終了 ／ Claude Security の無償クレジットの対象期間が終了 ／ TypeSafe Jev の 50% 引きが終了 ／ MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01** Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・直販で買えなくなり、容量パックが月 $250 に ／ Power Apps Premium の2プランが月 $2 値上げ ／ Anthropic の新しい開示期限（高・重大度30日）が適用
- **2027-01-05** ChatGPT の読み上げの旧音声が終了 ／ GitHub の新規 Apps / OAuth apps は期限つきトークンのみ ／ Claude Code の全有料プランで、プロキシや独自 CA の下の一部の要求が `/v1/messages/` 配下へ
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止 ／ **Claude Enterprise で Sheets・Whiteboards・Motion・Claude Data の認定クエリが既定でオン**（設定を選んでいない対象組織）
- **2027-01-08** Claude Science の単体アプリが Enterprise で終了 ／ Bedrock で Claude Opus 4.1 が EOL、Claude Sonnet 4.5 が一部リージョンで public extended access に
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-12** Copilot の targeted organization model rules を削除 ／ Gemini 4 のキャッシュ書き込みが入力単価の1.25倍に
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ Copilot code review の既定 effort が Adaptive に
- **2027-01-15** Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ アンマネージドの開発者環境の削除が開始 ／ Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限
- **2027年1月** Researcher のレポートビューアーの退役が開始し、1月末に完了（MC1584662） ／ Google 広告プラットフォームで AI エージェントのアクセスに明示的な許可が必要に ／ 富士通の AI-Driven SAP Delivery の提供開始 ／ Anthropic が次のフロンティアモデルの事前学習を始める予定
- **2027年1月中旬** TypeSafe の `api.typesafe.ai` が EU と APAC でも処理を開始（1/16 以降）
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** SpaceXSI のサブプロセッサー設定が未選択のテナントで「All users」に（MC1595002） ／ 全世界で Cowork のブラウザー利用が既定オン（MC1585902）
- **2027-01-22** `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-25** Power Platform 版のスケジュール済みプロンプトが退役（MC1550533）
- **2027-01-27** Bedrock で Claude Sonnet 4.5 が残りのリージョンでも public extended access に
- **2027年1月下旬** Microsoft が耐量子暗号への移行の詳しい予定を示す
- **2027-01-30** **Gemini API の TTS preview 3種が停止**（12/18 から延期） ／ ChatGPT Classic（旧デスクトップアプリ）が終了（二次報道）
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ ChatGPT Sites のホスティングで月間枠超過分の課金開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027-02-02** Anthropic が英国議会で再証言
- **2027年2月** VS Code の Copilot から Local harness を削除
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間が終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-16** **Claude Code の auto mode がサーバー側の安全チェック必須に**（2.1.345 未満・書き換えるゲートウェイでは使えない）
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ Gems 廃止（Business / Enterprise・以降）
- **2027-03-08** Fable 5.2 ローンチ特典のリセットが失効
- **2027-03-15** Gemini API の `gemini-2.5-flash-image` の最短停止日
- **2027-03-30** MCP 仕様 `2027-03-30` 版のリリース予定 ／ Bedrock で Llama 3〜4 系・DeepSeek-R1 などが EOL
- **2027-03-31** Gemini API の `gemini-2.5-flash-native-audio-preview-12-2025` の最短停止日
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始
- **2027-05-07** Gemini API の `gemini-3.1-flash-lite` の最短停止日
- **2027-05-17** GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍に
- **2027年5月** Power Apps の XSLT 依存の旧画面の代替がすべて出そろう予定（MC1592704）
- **2027-06-01** OpenAI `gpt-live-1` / `gpt-realtime-2` が停止
- **2027-06-30** 非営利向け M365 Copilot のプロモーション提供期限 ／ CSP の Copilot Business 最大15%プロモーションが終了

## 改善メモ

- 01: 新規提案・障害の変化なし（継続提案1件 B-100）
- 02: 継続提案8件（最多 B-080 Cowork の Learn ページの恒久リダイレクト、50回目）。新規提案・障害の変化なし。見送り候補 B-083
- 03: 障害の変化として、矢野経済研究所（`www.yano.co.jp`）のゲートウェイ拒否を新規に台帳へ記録した。継続提案は0件
- 本サマリーの記録訂正: 12/18 版は Gemini API の TTS preview 3種を `[廃止]`「本日停止」としたが、廃止ページの停止日は 2027-01-30 に改められていた（03 で確認）。本日の項目と注目予定を 1/30 に直した
- ソース間の食い違い: P-384 の TLS 証明書を、01 は `[破壊的変更]`、03 は `[破壊的変更+予定]` とした。切り替えは告知時点で起きているため、本サマリーは `[破壊的変更]` を採った。証明書のピン留めは 01 が「更新」、03 が「外す」と書いており、ハイライト3に併記した
- ソース間の食い違い: GPT-Live-1.2 を、01 は `[新機能]`、03 は `[新機能+料金]` とした。新モデルの導入時の単価を伴うため、本サマリーは `[新機能+料金]` を採った

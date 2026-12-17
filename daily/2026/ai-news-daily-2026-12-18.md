# AI News Daily Summary — 2026-12-18

## 今日のハイライト

### 1. [廃止+料金] Copilot Credit・Agent・GitHub の事前購入プラン（P3）が 2027-01-01 から CSP・MCA-E・直販で買えなくなり、容量パックは月 $200 から $250 に上がる — EA 以外では「前払いで単価を下げる」買い方が無くなる

**要点**: Microsoft が Partner Center 12月のお知らせで、2027-01-01 以降は Microsoft Agent・Copilot Credit・GitHub の P3 を CSP・MCA-E・オンライン直販で新規購入も更新もできなくすると告げた。EA では買えるが、段階的なボリューム割引は無くなる。容量パック（25,000 クレジット）の定価はテナントあたり月 $200 から $250 になる。CSP 向けに勧める次の買い方は従量課金になった。

**詳細**:
- 根拠: Partner Center 12月「Upcoming changes to Microsoft AI purchasing options」（12/16 付）。対象は新規購入と更新だけで、既存の契約は契約条件のまま続く
- P3: 残高は期限まで使えるが、期限で失効する。移行を理由とする解約・交換はできない
- 容量パック: 教育機関・非営利向けの割引と CSP パートナーのマージンが無くなる。既存の EA で保護された価格は、その EA の期間が終わるまで続く
- 代替: 商用顧客には AI Flex Plan（今は MCA-E だけで提供）を案内する
- 同じ 1/1 から、CSP の M365 E3 の20%オファーが、1年15%のオファーに置き換わる。Copilot Business の最大15%プロモーションは 2027-06-30 まで使える
- 値上げは二次の eWEEK（12/14）が先に報じていたが、一次で確かめたのは本日がはじめて

出典:
- https://learn.microsoft.com/en-us/partner-center/announcements/2026-december
- https://www.eweek.com/news/copilot-studio-credit-pack-price-increase-2027/

### 2. [破壊的変更+新機能] Claude Code `2.1.352` で、独自の証明書や TLS 設定の下では一部の要求が `/v1/messages/` 配下のパスへ送られ、2027-01-05 以降は全有料プランに広がる — `/v1/messages` を完全一致で許可している社内プロキシでは要求が止まる

**要点**: Anthropic が Claude Code `2.1.352`（12/17）を出した（npm の `latest` / `next` とも `2.1.352`、`stable` は `2.1.345` のまま）。Pro / Max / Ultra でカスタム証明書や TLS 設定を使うセッションは、一部のモデル要求を `/v1/messages/` 配下へ送る。2027-01-05 以降は、プロキシや独自 CA の下にある全有料プランが同じになるので、パス単位の許可ルールは前方一致に直す必要がある。

**詳細**:
- 管理と権限:
  - `pluginRedirects`: 組織が、利用者のプラグインを自分たちのマーケットプレイスにある検証済みのコピーへ移せる管理設定。有効状態と秘密でない設定は引き継ぐ
  - MCP ツールの1つの引数に deny / ask ルールを書ける（例: `mcp__github__create_pull_request(repo:acme*)`）
  - auto mode は、安全チェックが危険と判定した再帰削除を、ask ルールがあってもブロックする
- 削除: 実験的な MCP の XAA サインイン（`CLAUDE_CODE_ENABLE_XAA`・`claude mcp xaa`・`--xaa` など）を外した。該当するサーバーは `/mcp` の通常の OAuth でサインインする
- Self-hosted runner: ログの文言が変わり（`NOT delivered` / `never acked` を含む `WARNING` 行を見る）、workspace trust のある `EnterWorktree` はセッション開始時に無かったサブモジュールやリポジトリを拒む
- 新機能: `/code-review --stack`、`/diff` のリポジトリ別タブ、macOS の `sandbox.network.allowLocalPorts`、Google Cloud（Anthropic managed）での `/fast`、`OTEL_LOG_TOOL_NAMES`
- 2.1.349 の退行（ホームフォルダが git リポジトリだと git コマンドが毎回確認を求める）を直した。`2.1.350` / `2.1.351`（12/16）は不具合修正のみ

出典:
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://registry.npmjs.org/@anthropic-ai/claude-code

### 3. [新機能] Anthropic が、Claude の上でサービスを作る企業が自社の顧客に Enterprise Frontier Safeguards（EFS）を出せるようにした（beta） — 最上位モデルのデータ保持ゼロが、直接契約の企業だけでなくパートナー経由の顧客にも届く

**要点**: Anthropic が 12/17、承認された企業が自社の顧客に EFS を提供できるようにした（public beta）。これまでの ZDR は企業自身の利用だけが対象だった。EFS では、安全性のデータを顧客か提供元のクラウドに置いたまま、複数の要求にまたがる悪用を自動で監視する。人によるレビューと学習への利用は無い。30日保持が必要だった Fable 5.2 などを、Claude を組み込んだ SaaS の利用者も ZDR で使えるようになる。

**詳細**:
- 対象の基盤: Claude Platform、Claude Platform on AWS、Amazon Bedrock、Claude on Google Cloud。Microsoft Foundry は近日
- 対象モデル: `claude-fable-5-2`・`claude-opus-5-5`・`claude-sonnet-5-5`・`claude-haiku-5-5` など14種
- 要件: 提供する企業と顧客の両方が適格であること。顧客ごとに User Profile（毎回の要求に付ける ID）を持たせ、Anthropic が顧客単位で制限できるようにする。保存先は保存する側の Amazon S3 か Google Cloud Storage で、費用はクラウド事業者が請求する
- 適格でない企業と顧客は、関心を登録するかアカウント担当に連絡する。それまでは既定のデータ保持のもとで最上位モデルを使う
- 関連: Copilot の Fable 5 系の ZDR 例外は 12/31 で終わり、以後は EFS が要る

出典:
- https://platform.claude.com/docs/en/release-notes/overview#enterprise-frontier-safeguards-for-your-customers
- https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards
- https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Code `2.1.352`**（ハイライト2参照）
- **Enterprise Frontier Safeguards for your customers**（ハイライト3参照）
- [新機能] **Claude Desktop の Quick write（beta）** — Anthropic が 12/17、Claude Desktop（macOS・Windows・Linux の X11）に、右の Command / Ctrl を押している間だけ話した言葉を整えてカーソル位置に打ち込む Quick write を出した。Free / Pro / Max / Ultra が対象で、Team / Enterprise はまだ使えない。デバイスポリシーのある端末では管理者が先にオンにする必要がある。同日、音声入力は 23 → 60 言語、音声モードは 15 → 50 言語に広がり、ライブ翻訳（beta）と作業を頼む音声モードも出た。https://claude.com/changelog/dictate-with-quick-write / https://claude.com/resources/articles/talk-instead-of-type
- [新機能] **Usage and Cost Analytics API のチャット・セッションのタグ集計** — Anthropic が、対象の Claude Enterprise 組織がコストコードなどのタグで、プロジェクトと、その外のチャット・セッションの利用量とコストを分けて集計できるようにした（12/16 付で後から足された項目・beta）。https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api/projects-and-project-tags/chat-and-session-tags
- [動向] **Claude Conjectures** — Anthropic が、Claude のエージェント群が公開ゲノミクスデータから見つけた生物学の仮説数百件の目録を公開し、検証する研究者に最大 $100M の助成を出すと発表した（12/17）。1件あたり現金 $120,000 とクレジット $100,000 で、学術・非営利機関の所属と Claude Enterprise か Team の利用が条件。審査は1月第1週に始まる。https://www.anthropic.com/conjectures
- [動向] **Model Hardware Standard のオープンソース化の準備** — Anthropic が 12/17、Arm と HHMI Janelia とともに MHS（研究プレビュー）を広げていると発表した（12/17 既報の続報）。AWS は Strands Agents に MHS 対応を加え、Universal Robots はロボットアームのプログラムに使い、Infineon はチップの対応を進めている。https://www.anthropic.com/news/model-hardware-standard-arm
- [据え置き] **Anthropic の定点** — モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5）、Privacy Center（2026-12-10 18:04 UTC）、`/research`（先頭 12/15）は動いていない

### Microsoft 365 Copilot / Copilot Studio

- **P3 の販売終了と容量パックの値上げ**（ハイライト1参照）
- [新機能+仕様] **Cowork の画像生成が ChatGPT Images 2.6 に** — Microsoft が Cowork の What's New（12/17）に、画像を ChatGPT Images 2.6 で作ると載せた。ホスト先は組織の OpenAI サブプロセッサー設定で決まり、許可していれば OpenAI が運営するサービス、許可していなければ Azure OpenAI になる。Responsible AI FAQ は、どちらを選んでも画像生成は日本の国内処理の約束の対象外だと明記した。生成した画像は会話と OneDrive の出力フォルダーに保存され、GCC は Azure Government でホストされる。https://learn.microsoft.com/en-us/copilot/cowork/whats-new / https://learn.microsoft.com/en-us/copilot/cowork/responsible-ai/cowork-responsible-ai-faq
- [予定] **Copilot Workspaces のスキルとプラグイン** — Microsoft が、M365 Copilot のライセンスを持つ利用者が Copilot Workspaces のチャットで `@` からスキルを実行し、組織が許可したプラグインを使えるようにすると告げた（MC1596389・12/16）。Frontier では12月下旬までに展開し、GA は 2027年1月中旬になる。自作のスキルは本人の OneDrive に置かれ、プラグインは M365 管理センターの既存の設定に従う。https://mc.merill.net/message/MC1596389
- [予定] **Work IQ MCP のメモリー公開が延期** — Microsoft が、許可されたエージェントが `/memory/me/coreMemories` から利用者のメモリーを読める機能の公開を延ばした（MC1539004・12/16 更新）。パブリックプレビューは12月中旬〜下旬、GA は 2027年1月上旬〜下旬になる。既定は有効で、止めるには M365 管理センターの Work IQ MCP のメモリー読み取りポリシーを無効にする。https://mc.merill.net/message/MC1539004
- [予定] **Edge の閲覧データで M365 Copilot を個人化** — Microsoft が、管理者が新しい Edge ポリシーを有効にすると、Entra ID でサインインした利用者が閲覧したページを M365 Copilot に探させられるようにすると Roadmap に載せた（583238・GA February CY2027）。既定はオフで、利用者が自分でオンにするまで閲覧データは共有されず、InPrivate とゲストは対象外になる。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=583238
- [予定] **Outlook モバイル・Mac の会議準備カード** — Microsoft が、M365 Copilot のライセンスを持つ利用者が iOS・Android・Mac の Outlook で会議の招待から関連コンテンツの要約を作れるようにすると告げた（MC1596388・展開は 2027年1月中旬から）。https://mc.merill.net/message/MC1596388
- [新機能] **拡張機能 What's New の December 2026 節** — Microsoft が、管理者が beta の `agentUsage` 関数で、Copilot パッケージ単位の利用者のアクティビティと利用者単位のエージェントのアクティビティを取得できるようにした（プレビュー・`ms.date` 12/16）。削除済みパッケージの復元は v1.0 の要求としても文書化された。https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/whats-new
- [観測] **Roadmap 12/17 バッチと Learn の再ビルド** — Microsoft が Roadmap に5件を起票し、Copilot 関係は 583238 だけだった（残りは Dynamics 365 の4件で、580466 は Finance and Operations のエンティティを Work IQ 経由で Copilot Chat・Cowork から読めるようにする）。Cowork の `cowork-models` と `cowork-admin-governance` が改訂されたが、モデル表（Auto と Mistral Large 4 を含む8モデル）の差分は特定できない。`targeted-release-retirement` は `microsoft-365/change-management/` 配下へ 301 で移った。https://learn.microsoft.com/en-us/copilot/cowork/cowork-models
- [据え置き] **Copilot Studio と M365 の他の一次** — Copilot Studio の What's New・モデル表・ガイダンスハブ・課金レート表・容量管理、Release Notes（December 15）、非推奨一覧、Released Versions、Purview は前日から変わっていない。TC の Agent 365 記事 4583016 は 12/17 既報の Connected Platforms の再説明だった

### GitHub Copilot

- [新機能] **Xcode の Copilot が GA** — GitHub が、Xcode 27.3 の組み込みのコーディングアシスタントで Copilot を GA にした（12/16・全 Copilot プラン）。設定は Xcode → Settings → Intelligence で、11/4 のプレビューからの GA。別の拡張機能「GitHub Copilot for Xcode」も引き続き使える。https://blog.github.com/changelog/2026-12-16-github-copilot-in-xcode-now-in-stable-ga/
- [新機能] **Copilot in the cloud への dotfiles 同期** — GitHub が、dotfiles リポジトリの `.copilot` フォルダから個人の skill・カスタムエージェント・カスタム指示を Copilot in the cloud に同期できるようにした（12/17・github.com と Enterprise Cloud。GHES は 3.25 で対応予定）。https://blog.github.com/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles/
- [破壊的変更] **GitHub CLI の新しいサインインが期限つきトークンに** — GitHub が、GitHub CLI 2.108 以降の `gh auth login`（ブラウザーのデバイスフロー）で短期の OAuth トークンを既定にした（12/16・GHES は 3.23 以降）。既存の認証情報は変わらないが、トークンを保存して使い回すスクリプトや拡張機能は、必要なときに取り直す形に直す必要がある。https://blog.github.com/changelog/2026-12-16-github-cli-expiring-tokens-by-default-for-new-logins-ga/
- [破壊的変更+新機能] **Copilot CLI `v1.0.129-0`〜`-2`** — GitHub が Copilot CLI の pre-release（12/16〜12/17）で、MCP のサンドボックスを有効にすると組み込みの Computer Use を既定でオフにした。サンドボックスの外で動かすには `sandbox.computerUseBypass`（管理設定でも指定できる）を使い、Linux と macOS ではサンドボックス内のプロセスがホストの SSH エージェントに届かなくなった。信頼したワークスペースでは `.copilot/skills/` と `.copilot/mcp-config.json` を読み込む。https://github.com/github/copilot-cli/releases
- [料金] **Code Quality の有効化に課金設定が必須** — GitHub が、Team と Enterprise Cloud のプライベート・内部リポジトリで、組織か Enterprise の課金設定が無いと Code Quality を有効にできないようにした（12/17）。既存の設定は変わらず、Free プランではプライベート・内部リポジトリの CodeQL スキャンを止める。https://blog.github.com/changelog/2026-12-17-billing-prerequisites-for-enabling-code-quality-ga/
- [新機能] **code scanning アラートの autofix 割り当て API** — GitHub が、code scanning のアラートを REST API でエージェント型の autofix に割り当てられるようにした（12/16。12/17 既報の続き）。https://blog.github.com/changelog/2026-12-16-assign-code-scanning-alerts-to-agentic-autofix-with-github-rest-api/
- [廃止] **Copilot の MAI-Code-1.1-Flash と Kimi K3 が本日で廃止** — GitHub が予告どおり、Copilot から MAI-Code-1.1-Flash と Kimi K3 を 12/18 に廃止する。MAI の移行先は最新の MAI Code Flash で、Kimi K3 の移行先は記載が無い。https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/

### OpenAI / ChatGPT / Codex

- [新機能] **ChatGPT Sheets** — OpenAI が 12/17、ChatGPT で表計算を共同編集できる ChatGPT Sheets を Pro・Business・Enterprise・Plus に順次提供すると告知した。Web とデスクトップでセルや数式を直接編集し、ChatGPT に同じシートを変更させられ、共有したシートはリアルタイムに編集してセル単位でコメントできる。モバイルは公開時点では閲覧のみ。https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [新機能] **Admin API の webhook endpoints** — OpenAI が Admin API に webhook endpoints を加え、組織の webhook イベントの種類の一覧、エンドポイントの作成、テスト送信ができるようにした（12/15 付）。テストはサーバーが HTTP 500 を返しても `success: true` になりうるので、`status_code` を見る。https://developers.openai.com/api/docs/changelog
- [新機能] **Plus でも dot にメールでタスク** — OpenAI が 12/15 付で、Plus でも dot に専用のメールアドレスを持たせてタスクを送れるようにした（Enterprise は preview で既定オフ）。Read Aloud の旧モデルが 2027-01-05 に終わる件は 12/16 既報。https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [観測] **OpenAI の定点** — Codex は pre-release `0.179.0-alpha.5.1`（12/17・本文なし）のみで、安定版は `0.178.0` のまま。deprecations は md5 が変わったが、モデル表27行の停止日は前日と同じで、Feature 表は前日記録の3行から2行に減った（残る2行の停止日は同じ）。GPT-6.2 Astra の廃止告知は無い。https://developers.openai.com/api/docs/deprecations

### Google / Gemini

- [廃止] **Gemini API の TTS preview 3種が本日停止** — Google の廃止ページは `gemini-2.5-flash-preview-tts`・`gemini-2.5-pro-preview-tts`・`gemini-3.1-flash-tts-preview` の停止日を 12/18 のまま載せており、延期の告知は無い。移行先は `gemini-3.8-flash-tts` か `gemini-3.8-flash-lite-tts`。https://aistudio.google.com/docs/deprecations
- [据え置き] **Gemini の定点** — Gemini API の changelog は 12/16 の3項目（`gemini-live-1` GA など・12/17 既報）のまま、料金ページは md5 が変わったが単価に変化は見つからなかった。Gemini アプリ（2026.12.15）は動いておらず、Workspace Updates の 12/17 の3本は AI エージェントの変更ではない。https://aistudio.google.com/docs/changelog

### 開発ツール / その他エージェント

- [新機能] **Meta の Muse Realtime Voice** — Meta が Meta Model API に音声対話モデル Muse Realtime Voice を出した（12/17）。会話は自分で受け持ち、難しい作業は自前のエージェントや Muse Ember に任せてその間も会話を続ける。料金は接続時間1分 $0.02（秒単位）と任せた作業の推論トークンで、11言語・200以上の声、1セッション最大60分。https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice
- [新機能] **Orca `v1.4.313`** — Stably AI が Orca `v1.4.313`（12/17）で、上限に達したときのアカウント切り替えをターミナルごとにし、あるモデルの上限が他のモデルに影響しないようにした。どの方法で入れたエージェント CLI も Orca から更新でき、設定画面を Agents / Connections / Workspace / App に組み替えた。https://github.com/stablyai/orca/releases
- [新機能] **Grok Build の Android アプリ** — Grok Build（旧 Cursor）が Android アプリを出し、常時動く Cloud Agents をスマートフォンから始めたり、動いているタスクを続けたりできるようにした（12/17・Google Play）。https://forum.cursor.com/t/grok-build-for-android/180955
- [破壊的変更+新機能] **Devin のセキュリティスキャン** — Cognition が Devin のセキュリティスキャンから対話型のレビューモードを外し、スキャンが途中で止まらず最後まで走るようにした（12/16）。v3 API の該当フィールドは非推奨で無視される。Enterprise の管理者は「Enforce for all organizations」でセッションの公開範囲を子組織に強制できる。https://docs.devin.ai/release-notes/overview
- [料金+新機能] **TypeSafe AI の Jev 1.16（LTS）** — TypeSafe AI が初の長期サポート版 `jev-1.16.0` を出し、退役の12か月前に告知して24か月の提供を保証するとした。2026年末まで 50% 引きで、米国のみの endpoint（`api.us.typesafe.ai`）はトークン単価 +10%。本体の `api.typesafe.ai` は 2027年1月中旬（1/16 より前ではない）から EU と APAC でも処理する。https://typesafe.ai/blog/jev-1-16
- [新機能] **Mistral AI の NemoChonk preview** — Mistral AI が NemoChonk の Nano（95B-A7B）と Flash（422B-A24B）を preview として Hugging Face に公開した（作成 12/16・`gated: false`・ライセンスは `other`）。https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview / https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- [据え置き] **その他の定点** — Cursor（Grok Build）の changelog（12/7）、xAI の release notes、Aqua Voice（12/15）、DeepSeek（12/14）、Cloudflare（12/16）、MCP blog（11/24）、Obsidian、Simon Willison、Apple Developer News（12/15）は動いていない

### 業界・市場・規制

- [動向] **JDLA の「AI利用規程（例）」** — JDLA が 12/17、従来の「生成AIの利用ガイドライン」2本を統合・改訂し、AI エージェントを含む社内規程のひな形を公開した。「通常ルール」では、組織が審査・承認した AI には個人情報・機密情報の入力を基本的に許容し、規制業種向けには入力を原則禁止する「厳格ルール」を残した。エージェント向けにはデータへのアクセス権限・操作権限・外部ツール連携・取り返しのつかない操作の監視を新たに規定し、EU AI 法を参考に禁止・事前承認のユースケースを示した。https://www.jdla.org/news/20261217001/
- [動向] **4州の司法長官が AI 企業10社を提訴** — ロードアイランド・ケンタッキー・ニューメキシコ・ニューハンプシャーの4州が 12/16、Alphabet・Anthropic・Google・OpenAI・Meta・SpaceX と Alibaba・DeepSeek・Moonshot AI・Z.ai を訴えた（GIGAZINE・TechCrunch）。公共妨害・過失・「異常に危険な活動」の既存の法理で、独立した第三者が安全性を検証するまで新しい高リスク AI の開発と公開を止めるよう求めている。https://techcrunch.com/2026/12/16/state-ags-say-they-dont-need-new-laws-to-rein-in-frontier-ai/
- [動向] **Google と FTC の10億ドルの和解** — Google が、13歳未満に Gemini を保護者の同意なく既定で有効にしていたとして FTC に提訴された件で、10億ドルを払って和解した（Reuters・GIGAZINE。COPPA の和解として過去最大）。学校向けアカウントでは AI 機能を既定でオフにしており、検索の AI モードも学校側で無効にできるようにする。https://gigazine.net/news/20261217-google-ftc-settlement-to-pay-1-billion-usd/ / https://blog.google/products-and-platforms/products/education/ai-products-controls/
- [据え置き] **未決案件と国内事例** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition などの未決6件に続報は無い。Similarweb 11月値は二次報道のみのままで、富士通の SAP 刷新の定量成果（開発期間 約50%削減）はクラウド Watch だけで一次を確かめられず採録を見送った

## 直近の注目予定

- **12/18（本日）** Copilot から MAI-Code-1.1-Flash と Kimi K3 を廃止 ／ Gemini API の TTS preview 3種が停止
- **12/9〜（展開中）** Claude の M365 コネクタの書き込みツールが順次オン（11/9 より前に追加した Team / Enterprise）
- **12/15〜12/21** M365 管理センターの Copilot 利用状況レポートが新しい「ライセンス済み」の数え方に切り替わる（MC1593018）
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動で切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12月下旬** Copilot Workspaces のスキルとプラグインが Frontier で展開を終える（MC1596389）／ Work IQ MCP のメモリー読み取りがパブリックプレビュー（MC1539004）
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Gemini 3.8 Flash・3.6 Flash の導入価格が終了（1/1 から $1.50 / $7.50）／ Copilot の Fable 5 系の ZDR 例外が終了（以後は EFS が必要）／ App Builder エージェントと vibe.powerapps.com が退役 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了 ／ Claude Security の無償クレジットの対象期間が終了 ／ TypeSafe Jev の 50% 引きが終了
- **2027-01-01** **Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・直販で買えなくなり、容量パックが月 $250 に** ／ Power Apps Premium の2プランが月 $2 値上げ（MC1592076）／ Anthropic の新しい開示期限（高・重大度30日）が適用
- **2027-01-04** Dynamics 365 のエージェントの新しいクレジット課金の第1段階が開始
- **2027-01-05** ChatGPT の読み上げの旧音声が終了 ／ GitHub の新規 Apps / OAuth apps は期限つきトークンのみ ／ **Claude Code の全有料プランで、プロキシや独自 CA の下の一部の要求が `/v1/messages/` 配下へ**
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-08** Claude Science の単体アプリが Enterprise で終了 ／ Bedrock で Claude Opus 4.1 が EOL
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止 ／ 環境をまたぐコメントのインポート・エクスポートが終了（MC1586949）
- **2027-01-12** Copilot の targeted organization model rules を削除 ／ Gemini 4 のキャッシュ書き込みが入力単価の1.25倍に
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ Copilot code review の既定 effort が Adaptive に
- **2027-01-15** Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ Copilot Dashboard の「ライセンス済み」の切り替え ／ Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限
- **2027年1月中旬** Copilot Workspaces のスキルとプラグインが GA ／ Outlook モバイル・Mac の会議準備カードの展開開始 ／ TypeSafe の `api.typesafe.ai` が EU と APAC でも処理を開始（1/16 以降）
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** **SpaceXSI のサブプロセッサー設定が未選択のテナントで「All users」に**（MC1595002）／ 全世界で Cowork のブラウザー利用が既定オン（MC1585902）
- **2027-01-22** `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027年1月下旬** Work IQ MCP のメモリー読み取りが GA（MC1539004）
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027-02-10** OpenAI `gpt-image-2` が停止
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始
- **2027-06-30** CSP の Copilot Business 最大15%プロモーションが終了

## 改善メモ

- 01・02: 新規提案・障害の変化なし（01 は継続提案1件 B-100、02 は継続提案8件・最多 B-080 の49回目、見送り候補 B-083）
- 03: 障害の変化として、富士通（`global.fujitsu`）のゲートウェイ拒否を新規に台帳へ記録した。継続提案は0件
- ソース間の食い違い: Gemini API の TTS preview 停止（12/18 当日）を、01 は `[予定]`、03 は `[廃止]` とした。発効当日は廃止とする更新タグの規定に従い、本サマリーは `[廃止]` を採った（GitHub Copilot の MAI-Code-1.1-Flash / Kimi K3 も同じ扱い）
- ソース間の食い違い: OpenAI deprecations を、01 は「動いていない」（据え置き）、03 は「md5 が変わったが新しい期限は無い」（観測）とした。Feature 表の行数が前日の3行から2行に減っている点は01の記述のとおりで、本サマリーは観測として1件に寄せた

# AI News Daily Summary — 2026-12-09

## 今日のハイライト

### 1. [破壊的変更+新機能] Claude Code `2.1.339`（`next`）が auto mode の組み込み安全チェックの終了を予告した — Anthropic に直結・ゲートウェイ経由で使う組織は、サーバー側チェックが無いまま auto mode を使うことになる

**要点**: Anthropic が npm の `next` に出した Claude Code `2.1.339` で、サーバー側チェックを受けない直結・ゲートウェイ経由のセッションに「auto mode の組み込み安全チェックが終わる」と警告を出し始めた。auto mode の安全性はクライアント内の分類器が担う、という前提が崩れ始めた。終了日は書かれていない。

**詳細**:
- 版の位置: `stable` `2.1.332`、`latest` `2.1.337`、`next` `2.1.339`。`2.1.338` は changelog に無い。industry は 12/7 リリースとしている
- auto mode: 安全チェックが動かないとき、拒否ではなく確認を求める場面を増やした。作業ディレクトリの外を初めて読むときの一度きりの確認は削除した（`permissions.blockReadsOutsideWorkingDirectories` の遮断は引き続き効く）。ツール入力を書き換える hook には、チェック終了後に挙動が変わるという警告が出る
- Remote Control: 既定でオンにする前に端末で確認するようになった。管理者は MDM か `managed-settings.json` の `remoteControlAtStartup` でオンにできる。オフにした環境で戻すには設定ファイルから `disableRemoteControl: true` を消す必要がある
- セルフホストランナー（破壊的変更）: `--trust-workspace false` と、Kubernetes の ConfigMap / Secret から読む設定の扱いが変わった。更新前に許可ルール・フォルダ・サンドボックスのホスト・モデルをホストの `settings.json` に書く必要がある
- 動作要件: 全プラットフォームのバイナリが事前コンパイルになり、`BUN_OPTIONS` の大半を無視する。Linux では `vm.overcommit_memory=2` や 7GB 未満の `ulimit -d` で起動しないことがある
- 追加と修正: Bedrock / Vertex / Foundry の `/model` に Haiku 5.5 を加えた。中断後の最初のメッセージが二重に使用量へ数えられる不具合と、休憩後の `/btw` が会話全体を再課金する不具合を直した。VS Code の新規インストールは新しい見た目で始まる（`claudeCode.newLook` で戻せる）

出典:
- https://code.claude.com/docs/en/changelog
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://registry.npmjs.org/@anthropic-ai/claude-code

### 2. [セキュリティ+仕様] Anthropic が暗号解読の研究を Usage Policy で禁じ、全顧客に遮断を入れた — 審査済みの Cyber Verification Program の参加者も例外にならない

**要点**: Anthropic が 12/8、広く使われている暗号を破る手法の開発と、その安全性を支える数学問題を解くことを Usage Policy で禁じ、Opus 5.5 / Fable 5.2 / Mythos 5.2 に遮断を入れた。これまでサイバー用途の遮断を外す手段だった CVP の参加者にも同じ遮断がかかる。

**詳細**:
- 対象の研究: 標準アルゴリズムへの攻撃、耐量子暗号への攻撃、安全な通信プロトコルを狙った暗号解読。遮断されたリクエストには「cryptanalysis」のカテゴリが表示される
- 制限しないもの: アプリへの暗号化の追加、暗号以外の量子アルゴリズム、暗号関連コードのバグ探し、古い暗号スイートや弱い乱数シードの修正
- 誤遮断: 新しい暗号の設計や数論・計算量理論の研究の一部が止まりうると認めている。影響は Opus のセッションの 0.006% 未満の見込み。Claude Code では `/feedback` で報告する
- 適用範囲: Claude / Claude Platform / Claude Code に 12/8 から全顧客で適用された。背景に 12/5 の OpenAI との共同声明（未公開モデルの試験中に暗号の弱点を見つけた件）がある

出典:
- https://claude.com/changelog/cyber-safeguards-cryptanalysis
- https://www.anthropic.com/news/joint-statement-cryptography

### 3. [料金+新機能] Anthropic が Slack の Claude Tag を Team / Enterprise で GA にした — チャンネルでの作業は利用量で課金され、Team は先にクレジットの購入が要る

**要点**: Anthropic が 12/8、Slack で @Claude をタグ付けするかチャンネルを見張らせて作業を任せる Claude Tag を一般提供した。席単位の追加料金は無く、チャンネルとグループ DM の作業は利用量課金になった。ZDR・顧客管理鍵・HIPAA 構成の組織では使えない。

**詳細**:
- 課金: チャンネル・グループ DM は利用量課金で支出上限の対象。接続済みアカウントとの 1 対 1 の DM はその人の席に付き、上限の対象外。Team プランは先に利用クレジットを買う必要がある
- 管理: Owner がワークスペースをペアリングし、支出上限を決めて有効にする。外部システムへのアクセスは最初は無く、管理者がコネクタごとに共有チャンネルを選ぶ。ゲストと Slack Connect のチャンネルは管理者が有効にするまでオフ。Enterprise は委任管理と Claude Tag API（ベータ）を使える
- 使えない組織: ZDR、顧客管理の暗号鍵、Claude Code と Cowork の HIPAA 構成。データレジデンシーと BAA にも対応しない
- 規模: 6月のベータ以降、週に2万以上の組織（100か国以上）が使っている。前日 12/7 には、Slack から GitHub リポジトリを読み取り専用で参照させる設定を管理者が使えるようにしている

出典:
- https://claude.com/resources/articles/claude-tag-generally-available-in-slack
- https://claude.com/changelog/claude-tag-in-slack-is-generally-available
- https://claude.com/changelog/claude-tag-read-only-github-access

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Code `2.1.339`**（ハイライト1参照）
- **暗号解読の遮断**（ハイライト2参照）
- **Claude Tag GA**（ハイライト3参照）
- [破壊的変更+新機能] **Claude の新しいプロジェクトが本日 Team で既定オン** — Anthropic が予告どおり 12/9、Owner・Primary Owner が Keep disabled を選んでいない対象の Team 組織で新しいプロジェクトを有効にした。延期・撤回の告知は無い。Enterprise は Owner が有効にするまでオフのまま
  - コーディネーターのチャットがスレッドを並列実行し、Chat タブ発は Cowork、Code タブ発は Claude Code として課金される。単価は同じだが利用枠の消費が速い
  - 二次の解説では、あとでオフにすると新版のプロジェクトは読み取り専用になり、スケジュールタスクも止まるとされる（一次未確認）
  - https://support.claude.com/en/articles/18672918
- [新機能] **Centralized Management の正式提供** — Anthropic が 12/8 にベータを終え、親組織に Claude Enterprise の組織が含まれていれば `admin.claude.com` で全組織に効く Admin API キーを作れるようにした
  - Admin API キー: claude.ai と Claude Console で新しく作るキーは1組織だけが対象になる。既存のキーの権限は変わらない
  - Compliance API: 1組織に限ったキーでも、サインイン・サインアウトと親組織のセキュリティ設定の変更を Activity Feed で読めるようになった（順次展開）。1ページが `limit` より少なく返ることがあるので、`has_more` が false になるまで読む必要がある
  - Workload Authorization Grant: Claude Managed Agents のエージェントが、API キーを保存せずに自分の ID で OAuth 保護の MCP サーバーを呼べる（非公開ベータ・申請制。Claude Tag では公開ベータ）。Anthropic・Defakto・Okta・OpenAI・Ping Identity が IETF にドラフトを出し、対応は IdP が Defakto、MCP サーバーが Datadog と PostHog
  - https://platform.claude.com/docs/en/release-notes/overview
  - https://claude.com/resources/articles/workload-authorization-grant
- [新機能] **Enterprise の Plugins ページと QuickBooks** — Anthropic が Enterprise プランに、Claude に足したものを一か所で扱う Plugins ページを入れた（12/7）。自社のプラグインが先頭に並ぶ。Intuit の QuickBooks プラグイン（取引の分類・口座の照合・請求書の管理）も 12/8 に使えるようになった
  - https://claude.com/changelog/plugins-page-on-enterprise-plans
  - https://claude.com/changelog/intuit-quickbooks-in-claude
- [観測] **Claude-drafted feedback のトークン消費の指摘** — GIGAZINE が 12/8、Claude Code `2.1.238` 以降で既定オンのバグ報告下書き機能が利用者のトークンを使っているという X と Hacker News の指摘を報じた。下書きは端末内に残り、送信は利用者が選び、`/config` でオフにできる。消費量と Anthropic の回答は記事に無く、約400セッションで発動しなかったという反論もある
  - https://gigazine.net/news/20261208-claude-code-bug-report/
- [動向] **社会科学者への Claude Code 配布実験** — Anthropic が、400人の社会科学者に無作為に Claude Code を渡した実験の結果を公表した（12/7・`/research`）。6か月後に始めた実証研究は対照群より14%多かったが、投稿・公開した論文は増えなかった
  - https://www.anthropic.com/research
- [据え置き] **Claude の一次** — Claude Code の `latest`（`2.1.337`）と `stable`（`2.1.332`）、`/news`（12/5 暗号の共同声明）、モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5、Active 16行）は動いていない

### OpenAI / ChatGPT / Codex

- [破壊的変更] **Java SDK 5.0** — OpenAI が Java SDK 5.0 を出し、退役した API を SDK から削除した。Responses API は単独のパッケージに分けた（12/6・API changelog）
  - https://developers.openai.com/api/docs/changelog
- [新機能] **Composer predictions のベータ終了** — OpenAI が ChatGPT Pro の Composer predictions のベータを終えた（12/4。release notes の一次は読めず、WebSearch の要約経由）
  - https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [版更新] **Codex `0.176.0-alpha.43`** — OpenAI の Codex は pre-release `0.176.0-alpha.43`（12/8）まで進んだ。安定版は `0.174.0` のまま
  - https://github.com/openai/codex/releases
- [据え置き] **OpenAI のその他の一次** — ChatGPT & Codex changelog（12/4）、deprecations（先頭は 12/15 の fine-tuning 作成停止）、Deployment Safety Hub（12/2）、misalignment reports（29件）、community Announcements（12/2）は動いていない。`openai.com/news` にも WebSearch で 12/8 の発表は見つからない

### Microsoft / M365 Copilot / Copilot Studio / GitHub

- [新機能] **Cowork の外部メール送信の統制** — 管理者が、Cowork が利用者の代わりに組織外へ送るメールを M365 管理センターの3択で統制できるようになる（MC1583195・12/7 22:57Z）。既定の Allow のままだと、定期タスクは初回の承認だけで外部へ送り続ける。Frontier は12月上旬に展開を終え、一般提供は12月中旬〜下旬
  - Allow（既定）: 送る前に利用者が確認する。定期タスクは一度の承認でそのタスクに限り以後も送れる
  - Require approval: 定期タスクの一括承認を無効にし、実行のたびに確認を求める
  - Restrict: 外部へ送らず Outlook の下書きに保存する。例外ドメインごとに Allow か Require approval を選べる
  - 判定: 外部はテナントの承認済みドメイン以外の宛先。宛先に1件でも禁止があればメール全体を止め、承認がタイムアウトしても送らずタスクを「Needs attention」にする
  - https://mc.merill.net/message/MC1583195
- [予定] **日本テナントの M365 データ保存先の選択** — 日本・インド・カナダ・英国の対象テナントが、12/16 から Exchange・SharePoint・OneDrive・Teams・Copilot・Copilot Chat の保存データを国内に置くか地域に置くかを選べるようになる（Partner Center 12月・`01612451`）。選択の発効は 2027-03-09 で、それまでデータは移らない。各テナントには既定値が設定済み
  - 設定場所: M365 管理センターの Settings > Org settings > Organization profile > Data location。変更は無償でいつでもできる
  - OFF のときの保存先: 日本とインドは香港を除くアジア太平洋、カナダと英国は EU Data Boundary の追加コミットメントなしの欧州
  - https://learn.microsoft.com/en-us/partner-center/announcements/2026-december
- [新機能] **Copilot CLI `v1.0.123`** — GitHub が Copilot CLI 安定版 `v1.0.123`（12/8）で、プログラムからのツール呼び出しを `/settings` でオプトインできるようにした（既定はオフ・再起動後に有効）
  - Assisted Permissions: 名指しされていないリモートホストでのコマンド実行とファイル転送は、読み取り専用でも承認を求める。秘密鍵の検索や資格情報ストアの読み取りも審査なしでは通さない
  - `copilot -p`: 失敗したツール呼び出しとエラーを出力に含めるようになった。出力を解析するスクリプトは確認が要る
  - https://github.com/github/copilot-cli/releases/tag/v1.0.123
- [新機能] **Agent Builder の Dataverse ナレッジ** — メーカーが、Agent Builder で宣言型エージェントを作るとき、Power Apps と Dynamics 365 のデータをナレッジとして選べるようになった（Roadmap 573289・12/8 に Launched）
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?id=573289
- [新機能] **Contact Center Intelligence の会話エージェントビルダー** — メーカーが、音声とチャットのオムニチャネル会話エージェントの作成から監視までを Contact Center Intelligence と Copilot Studio の両方から行えるようになる（Roadmap 575273・12/8 に Rolling out）
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?id=575273
- [予定] **Purview DLP の Foundry エージェント向け** — 管理者が、Microsoft Foundry で作ったエージェントのプロンプト・応答・ツール呼び出しに DLP ポリシーを掛けられるようになる（Roadmap 582698・12/8 新規）。プレビューは2027年3月、GA は2027年6月
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?id=582698
- [予定] **Copilot ダッシュボードの日次エクスポートの延期** — Microsoft が、利用者×日単位の匿名化エクスポートの GA を12月中旬から2027年1月末に延ばした（MC1222978・12/7 更新）。GA 版は Viva Insights ではなく新しい A365 business analytics アプリで提供する
  - https://mc.merill.net/message/MC1222978
- [予定] **Chat からのモード切り替え提案の延期** — Microsoft が、Deferred リングへの展開を12月中旬から2027年1月に延ばした（MC1536065・12/7 更新）。提案は Cowork を使える利用者にだけ出る
  - https://mc.merill.net/message/MC1536065
- [予定] **カスタム people コネクタの検証フィードバック** — 開発者が、2027年1月から取り込み時にデータ品質のエラーを早く具体的に受け取れるようになる（MC1583200）。管理者の対応は不要
  - https://mc.merill.net/message/MC1583200
- [据え置き] **Copilot Studio・M365 の一次と github.blog** — Copilot Studio What's New、モデル表3本、課金レート表、ガイダンスハブ、非推奨一覧（Test Studio は未掲載）、Released Versions（2026.6.3）、M365 Copilot Release Notes（December 01）、Cowork What's New、Purview は前日から変わっていない。`github.blog/changelog/label/copilot/` は引き続き `blog.github.com` に転送されて読めない
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new

### Cursor / xAI / その他エージェント

- [新機能] **Orca `v1.4.296`〜`v1.4.299`** — Stably AI が 12/7〜12/8 の版で、Claude Code の HTTP MCP サーバーのスキルを `/` から選べるようにした（Claude Code 2.1.248 以降が必要）
  - Codex: 圧縮された Codex セッションを読めるようにし、モデルの切り替えをチャット履歴に出す
  - Antigravity は返信の途中でもメッセージを送れ、Grok はコンテキストの使用量をその場で表示する。対応エージェントの追加と破壊的変更の記載は無い
  - https://github.com/stablyai/orca/releases
- [新機能] **Devin のワークスペース IDE** — Cognition が、Devin のワークスペース IDE で画像・PDF・動画・音声をそのまま開けるようにした（12/7）。Security の新規スキャンの最短間隔は「毎日」になり、毎時は選べなくなった
  - https://docs.devin.ai/release-notes/overview
- [予定] **Grok 4.8 の公開示唆日** — xAI の Grok 4.8 は、示唆された公開日の 12/9 を迎えた時点で未発表である（二次）。xAI の release notes は `docs.grok.com` に届かず確かめられない
  - https://www.testingcatalog.com/grok-4-8-teaser-hints-at-december-9-release-date/
- [据え置き] **Cursor・TypeSafe AI・MCP ほか** — Cursor（Grok Build）の changelog（12/7）とフォーラム（11/30）、TypeSafe AI、MCP blog（11/24）、Obsidian（12/2）、Apple Developer News（12/3）は動いていない。HF の登録 org の新規は音楽生成の `google/magenta-realtime-3` だけで対象外

### Google

- [新機能] **Nano Banana 3** — Google が画像モデル Nano Banana 3 を公開し、Google 検索の AI Mode と Lens で画像の生成と編集ができるようにした（12/8・順次・サインイン済みの18歳以上）
  - 機能: 画像を3〜6枚のレイヤーに分け、透過 PNG とレイヤー付き SVG を出力できる。1K・2K を生成して 4K・8K へ拡大できる（The Decoder）
  - 単価: Google Cloud の料金ページでは入力 $1.50・テキスト出力 $7.50・画像出力 $30（100万トークンあたり）で Nano Banana 2.1 と同じ。1枚あたり 1K $0.034・4K $0.113・8K $0.34 で、レイヤー分解は各レイヤーが1枚として課金される（industry。Master は Gemini API とアプリへの提供・料金の記載は無いとしている）
  - Workspace: Google Pics を Nano Banana 3 に上げ、レイヤー編集を足した（Rapid Release は 12/8、Scheduled Release は 12/15 から）
  - https://blog.google/products-and-platforms/products/search/nano-banana-3-search/
  - https://the-decoder.com/google-takes-aim-at-photoshop-with-its-new-nano-banana-3-image-model/
  - https://cloud.google.com/model-garden/pricing
- [新機能] **Meet の文字起こしの対応言語** — Google が Meet の「Take notes for me」・文字起こし・録画字幕の対応言語を8から25に広げた（12/8・最大15日の段階展開）
  - https://workspaceupdates.googleblog.com/
- [予定] **Antigravity の deepagent / review-agent** — TestingCatalog によると、Google が Antigravity で計画から検証までを担う「deepagent」とコード変更を監査する「review-agent」を実験している（12/8・二次・未発表）
  - https://www.testingcatalog.com/google-develops-deepagent-and-review-agent-for-antigravity/
- [据え置き] **Google のその他の一次** — Gemini アプリの release notes（11/19）は動いていない。Gemini API changelog は `aistudio.google.com` に届かず確かめられない

### AI 業界・市場動向

- [動向] **OpenRouter「State of AI 2026」** — OpenRouter が 11/30 までの自社経由の利用データをまとめた年次レポートを公開した。総トークンは1年で25倍（127兆→3.13千兆）、支出は約9倍になり、トークン単価の加重平均は84%下がった（100万トークンあたり $0.88→$0.14）
  - オープンウェイト: トークン比率は 31%（2025/12/1 週）から 78%（2026/11/23 週）に上がったが、支出の約3/4はクローズドモデルのまま。上位10社のうち7社が中国勢
  - フロンティア4社の支出シェア: Anthropic は 6月 68% から10月以降の週42〜54%へ下がった。OpenAI は期末 27%（1年前 12%）、Google は 11/23 週に 34%
  - コーディング支出: Anthropic は 1月 76% から 11/9 週 39% に下がり、9月下旬に OpenAI に一時抜かれた（28% 対 25%）
  - エージェント: 11月はエージェント用キーがトークンの79%、支出の54%を占めた（2025年12月は約19%）
  - https://openrouter.ai/state-of-ai/2026
- [据え置き] **未決案件と市場データ** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition、Nvidia・OpenAI・Microsoft のエージェント相互運用コンソーシアムの正式発表、NSA の暗号研究制限の正式決定に続報は無い。MM総研・IDC Japan の新しい公表も無く、Similarweb は10月分（Claude 11.5%）が最新のまま

## 直近の注目予定

- **2026年11月中（予定日経過）**: GitHub の cloud sandbox の課金開始（開始の一次は未確認）
- **12月上旬**: Word / Excel の Plugin Registry の GA 展開が完了（MC1578590）。Agent 365 のサードパーティエージェント監視がパブリックプレビュー（MC1480873）。Cowork でブランドキットの名指しが行き渡る（MC1579701）
- **12/9（本日）**: Claude の新しいプロジェクトが対象の Team 組織で既定オン（release notes 側は 12/17 表記）。EU / EFTA / UK の M365 Copilot で Claude モデルが既定で有効に（MC1546438）。Grok 4.8 の公開が示唆されている（二次・未発表）
- **12/10**: さくらインターネットの「シンプルAI」提供開始（予定）
- **12/11**: OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `o3` / `o3-pro` が停止（→ `gpt-6.2-sol` / `gpt-6.1-terra` / `gpt-6-luna`）。ChatGPT の Advanced / Standard 音声モードが退役（二次）
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止。Claude Design の単体サイトが閉鎖
- **12/15**: OpenAI のセルフサービス fine-tuning ジョブの新規作成が全組織で停止。アンマネージドの開発者環境の削除が開始（MC1515303）。Google Pics の Nano Banana 3 が Scheduled Release で展開開始
- **12/16**: 日本・インド・カナダ・英国の対象テナントで M365 のデータ保存先を選べるようになる（Partner Center 12月）
- **12月中旬**: M365 Copilot の Chat と Office のモデルの従量課金が GA（MC1557754）。eDiscovery で利用者所有の SharePoint Embedded コンテナーを選べるようになる（MC1470884）。Study and Learn の事前選択の展開が完了（MC1579695）。Cowork の外部メール統制の一般提供が開始（MC1583195・12月下旬に完了）
- **12月中（日付未公表）**: ChatGPT と Codex の利用枠が Plus・Pro・Business で1つの予算に統合（二次）
- **12/17**: Copilot Studio のワークフローのサービスプリンシパル認証が GA（MC1557509）
- **12/18**: Copilot から MAI-Code-1.1-Flash を廃止（→ 最新の MAI Code Flash）。Copilot Studio のワークフローの共同所有者への共有が GA（MC1575196）
- **12/23**: Codex の GPT-5.6 Sol / Terra のスレッドを自動で切り替え開始（→ GPT-6.2 Sol / GPT-6.1 Terra）。Copilot Studio の GPT Chat Latest (Oct 2026) が延長なしで退役
- **12月下旬**: SharePoint の Agent Access Heatmap の GA 展開が完了（MC1577171）
- **12/25〜12/31**: Search の旧 Connector Analytics が退役（MC1575960）
- **12/30**: Copilot code review の課金先の既定が組織に変わる（Business / Enterprise。維持するには Member を保存）
- **12/31**: Claude Security の無償クレジット（月 $25,000×2か月）の対象期間が終了。Copilot の Fable 5 系の ZDR 例外が終了（以後は EFS が必要）。MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01**: Anthropic の新しい開示期限（高・重大度30日）が、この日以降の報告に適用
- **2027-01-03**: Copilot デスクトップアプリのアプリ内ブラウズの既定オンに備える期限（MC1560922）
- **2027-01-05**: Dataverse のプラグイントレースログの3列の制限が段階適用開始（MC1577303）
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027年1月**: Anthropic が次のフロンティアモデルの事前学習を始める予定（二次）。Power BI の MCP サーバーエンドポイントが既定オン（MC1579699）。Purview DLP の Copilot Studio エージェント向けがプレビュー（Roadmap 582697）。Work IQ API の Copilot コネクタ対応が展開（MC1538999）。Chat からのモード切り替え提案が Deferred リングに展開（MC1536065）。カスタム people コネクタの検証フィードバックが開始（MC1583200）
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止（→ `gpt-6-luna`）
- **2027-01-15**: Copilot Studio の標準ハーネスで Claude Sonnet 4.6 が退役（延長あり）。Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限。アンマネージドの開発者環境が完全削除（MC1515303）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` / 旧 4o 系の音声・リアルタイムモデルが停止（→ `gpt-realtime-2.1` / `gpt-audio-1.5`）
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役（→ `claude-opus-5-5`）
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了（二次）
- **2027-01-31**: Power Platform 環境の保持ポリシーを設定する期限（MC1575771）。Purview の DSPM classic・DSPM for AI classic が退役（MC1481315）
- **2027年1月末**: Copilot ダッシュボードの日次エクスポートが GA（MC1222978）
- **2027-02-01**: OpenAI `gpt-5.5-cyber-preview` が停止。ChatGPT Sites の超過課金開始。Google Workspace で外部 AI エージェントの MCP 利用の強制が開始（REST の直接呼び出し不可）
- **2027-02-05**: Power Apps の Test Studio でテストを作成・編集できなくなる（MC1582700）
- **2027年2月**: VS Code の Copilot から Local harness を削除
- **2027-02-10**: Claude Meetings の成果物の無料期間が終了。OpenAI `gpt-image-2` が停止（→ `gpt-image-2.6-sunburst` / `-flare`）
- **2027-02-15**: Copilot Studio の Microsoft Copilot ハーネスで Claude Opus 4.8・Opus 5・Sonnet 4.6・Sonnet 5 が退役
- **2027-02-26**: OpenAI `whisper-1` ほか転写系と `/v1/audio/translations` が停止（→ `/v1/realtime/translations`）
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に。Gems 廃止（Business / Enterprise、以降）
- **2027-03-05**: Test Studio でテストを実行できなくなる（MC1582700）
- **2027-03-08**: Fable 5.2 ローンチ特典のリセットが失効
- **2027-03-09**: M365 のデータ保存先の選択が発効（Partner Center 12月）
- **2027年3月**: Agent 365 のサードパーティエージェント監視が GA（MC1480873）。Purview DLP の Foundry エージェント向けがプレビュー（Roadmap 582698）
- **2027-03-30**: MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31**: プラグイントレースログの列制限が全面適用（MC1577303）。Copilot in 30 の試用オファーと M365 E7 AI Activation Offer が終了
- **2027 春**: Siri AI 対応アプリの App Store 提出受付が開始
- **2027-04-01**: OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止。Google Workspace API の Scaled 枠の課金開始
- **2027-04-02**: Power Apps の Test Studio が提供終了（MC1582700）
- **2027-05-17**: GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍に
- **2027-06-01**: OpenAI `gpt-realtime-2` / `gpt-live-1` が停止。キャンバスアプリのモダンテーブルコントロールが使えなくなる（MC1575863）
- **2027年6月**: Purview DLP の Copilot Studio エージェント向け（Roadmap 582697）と Foundry エージェント向け（Roadmap 582698）が GA
- **2027年上半期**: Anthropic と OpenAI が自社システムの耐量子暗号への移行を終える目標（重要システムはそれより前）

## 改善メモ

- 新規提案・障害の変化: 3ソースとも無し
- 継続提案の最多: Master B-088（Gemini API changelog の URL 差し替え、36回目）、Copilot B-080（Cowork の Learn ページの恒久リダイレクト、40回目。B-086 に Message Center の新着の実例を追加）、industry B-048（Gemini 一次 URL、37回目）。industry は B-007 / B-023 / B-024 / B-036 を見送り候補に挙げた
- ソース間の差: Nano Banana 3 の API 単価を、industry は Google Cloud の料金ページで確認したとし、Master は「Gemini API とアプリへの提供と料金の記載は無い」とした。参照先が違う（Cloud Model Garden と Gemini API）ため両論併記した
- ソース間の差: Claude の新しいプロジェクトの既定オンを、industry は「12/9 に予定どおり到来」としてハイライトにし、Master は注目予定で「12/9 または 12/17」のまま扱った。本サマリーは既報の期日の発効当日としてカテゴリに置いた
- ソース間の差: Claude Code `2.1.339` の公開日を industry は 12/7 とし、Master は日付を書いていない。Java SDK 5.0 は Master が `[破壊的変更]` で採録し、industry は「任意の更新」として見送った

# AI News Daily Summary — 2026-12-02

## 今日のハイライト

### 1. [破壊的変更+新機能] Anthropic が新しい Claude projects を Team / Enterprise で beta 提供し、Team では 12/9 から既定でオンになる — 止めたい Team 組織は 12/9 までに Owner が「Keep disabled」を選ぶ必要がある

**要点**: Anthropic が 11/30、1つの会話（coordinator）から Claude が作業をスレッドに分けて並列に進める新しい projects を Team / Enterprise に出した。Team の対象組織は 12/9 から既定オン、Enterprise は Owner がオンにするまでオフ。プロジェクトは「チャットを束ねるフォルダ」から「作業を分配する起点」に変わる。

**詳細**:
- 仕組み: 各プロジェクトの coordinator チャットから、Claude が依頼ごとにスレッドを作って並列に進める。クラウドのスレッドはプロジェクトのメモリーを使い、ノート PC を閉じても動き続ける。Chat タブと Code タブの両方から開け、他のメンバーとは共有されない
- 既存のプロジェクト: classic projects と呼び名が変わり、今までどおり使える。アップグレードは任意で作成者だけができ、共有プロジェクトなど一部はアップグレードできない。アップグレードすると元のプロジェクトはアーカイブされる
- 使えない組織: HIPAA-ready 構成、ZDR（Claude Code を含む）、顧客管理の暗号鍵、一部のカスタムデータ保持、Amazon Bedrock などサードパーティ経由の利用
- 課金: 1つのチャットより早くプランの上限を使う。Chat タブで作ったものは Cowork、Code タブで作ったものは Claude Code として計上され、価格は変わらない。Enterprise ではプロジェクトタグ（beta）を付けられる
- 管理 API: Enterprise Analytics API に `GET /v1/organizations/analytics/projects` が加わった（従来の project 利用量エンドポイントは classic だけを数える）。Compliance API は新しいプロジェクトを `is_coordinated: true`・ID 接頭辞 `chan_` で返し、リモートセッション一覧に `project_ids[]` フィルターが加わった

出典:
- https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise
- https://support.claude.com/en/articles/12138966-release-notes
- https://platform.claude.com/docs/en/release-notes/overview#analytics-api-new-projects-experience
- https://platform.claude.com/docs/en/release-notes/overview#compliance-api-new-projects-experience

### 2. [破壊的変更] GitHub が公開リポジトリの `pull_request_target` を本日から既定でブロックする — 外部 PR を起点にしたワークフローは、許可ポリシーを置かない限り本日から失敗する

**要点**: 12/2 に GitHub の既定ポリシーが「評価」から「強制」に切り替わり、延期の告知は無い。公開リポジトリで `pull_request_target` を使う CI は、許可ポリシーを明示しなければ実行されず、失敗扱いの run だけが残る。

**詳細**: `docs.github.com` の「Securely using pull_request_target」（本日朝取得）は、12/2 に既定ポリシーを強制すると記載したままで、撤回・延期の記載は無い。
- 対象: Actions のイベントポリシーを置いていない公開リポジトリ。プライベート・内部リポジトリは対象外。changelog の告知（11/2）では GitHub Free・Team・Enterprise Cloud が対象で、Enterprise Server は含まない
- 挙動: ブロックされた run はエラー注記つきの失敗 run になり、ワークフローは実行されない
- 回避: 既定のまま受け入れるか、`pull_request_target` を明示的に許可するイベントポリシーを作る。ワークフローファイル単位でも許可できる（Socket の解説）
- 経緯: 強制開始は当初 11/2 の予定で、12/2 に延ばされていた

出典:
- https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target
- https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2

### 3. [破壊的変更] OpenAI が、セルフサービスの fine-tuning ジョブを新しく作れなくなる日を 2027-01-06 から 12/15 に前倒ししたと一次で確定した — 残る学習ジョブは 13日以内に投入しないと作れなくなる

**要点**: OpenAI の deprecations ページで、セルフサービスの fine-tuning ジョブ作成を止める日が 2027-01-06 から 12/15 に3週間早まった。12/15 以降はどの組織も新しいジョブを作れない。作成済みの fine-tuned モデルの推論は、元のベースモデルが退役するまで使える。

**詳細**:
- 段階: 5/7 に fine-tuning を一度も実行したことのない組織、7/2 に過去60日に fine-tuned モデルで推論していない組織が作成できなくなっていた。12/15 で全組織が対象になる
- 表の扱い: 「Feature and endpoint deprecations」表の先頭行が `Dec 15, 2026 | Self-serve fine-tuning job creation | Restricted access` に変わった。Notice date は当初の 5/7 のままで、前倒しした日付はページに書かれていない
- API changelog（最上位 11/24）にも Deprecation history にも載っていない。12-01 の本サマリーでは industry（12/15）と Master（2027-01-06）が割れて「要確認」としていたが、本日 Master が一次で 12/15 を確認し、両ソースが一致した

出典:
- https://developers.openai.com/api/docs/deprecations

## カテゴリ別まとめ

### Anthropic / Claude

- **新しい Claude projects の Team / Enterprise 提供**（ハイライト1参照）
- [廃止] **Claude Sonnet 4.5 と Opus 4.8 fast mode の退役** — Anthropic が 11/30 に Claude Sonnet 4.5（`claude-sonnet-4-5-20250929`・`claude-sonnet-4-5`）を Claude API から退役させ、同日に Claude Opus 4.8 の fast mode も削除した。どちらも呼ぶとエラーになる
  - Sonnet 4.5: 移行先は `claude-sonnet-5-5`。モデル退役ページの表は Retired に変わった（12-01 時点の Deprecated 表記との食い違いは解消）。Amazon Bedrock（`bedrock-runtime`）では deprecated のまま使える。Active は16件のまま
  - Opus 4.8 fast mode: `claude-opus-4-8` に `speed: "fast"` を付けるとエラーになる。使い続けるなら `speed` を外すか、`claude-opus-5-5` に移る。Managed Agents では `speed: "fast"` を外した model オブジェクトで各エージェントを更新する
  - https://platform.claude.com/docs/en/release-notes/overview#claude-sonnet-4-5-retirement
  - https://platform.claude.com/docs/en/release-notes/overview#fast-mode-claude-opus-4-8-removal
- [破壊的変更+新機能] **Claude Code 2.1.333** — Anthropic が 11/30 に出した版で、`--allowedTools` と `--tools` にツールを複数の値で並べる書き方の一部が起動エラーになった。`--allowedTools "Read,Edit,Write"` のように1つの値にまとめる必要がある（industry 記載）。npm の `stable` は `2.1.330`、`next` は `2.1.334` に進んだ
  - `/code-review`: リポジトリの既定ブランチにあるルートの `REVIEW.md` に従うようになった
  - SDK セッション: ホストが終了し実行中のサブエージェントもなければ、バックグラウンドのコマンド・監視・wakeup を終わらせる。`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` で従来の挙動に戻せる
  - 圧縮: アップロードしたファイル・保存済みのツール結果を圧縮後に再添付しなくなった。Gateway の支出上限の 429 に `spend_limit_reached` が付き、ワークフローは実行中のエージェントを1つだけ止められる
  - https://code.claude.com/docs/en/changelog
- [新機能] **Reflect の月次まとめ** — Anthropic が、設定の Reflect ページの月次まとめに Claude と過ごした時間の推定を加えた（11/22 以降の日が対象、12/1）
  - https://support.claude.com/en/articles/12138966-release-notes
- [据え置き] **Anthropic の一次** — `/news`（11/20）、`/research`（11/25）、Privacy Center は動いていない

### AWS re:Invent / Amazon Bedrock

- [新機能] **Claude Managed Agents for Amazon Bedrock** — Anthropic と AWS が 12/1、Claude Managed Agents を Bedrock でプレビュー（Anthropic 側の表記は beta）として提供し始めた。AWS が運用し、ツールとコードは利用者の AWS アカウント内で動き、アクセスは IAM、監査は CloudTrail・CloudWatch で行う。AWS によると北米・南米・欧州・アジア太平洋の 14 リージョンで、追加料金は無くモデルと AWS リソースの利用分だけを払う。Anthropic の release notes は3文だけで、リージョン・料金・機能差を書いていない
  - https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
  - https://platform.claude.com/docs/en/release-notes/overview#claude-managed-agents-for-amazon-bedrock
- [新機能] **OpenAI Daybreak on Bedrock** — AWS が 12/1、対象の顧客に Daybreak Red（GPT-6 Cyber）と Daybreak Blue（GPT-6 Sol・GPT-6 Luna）を Bedrock で提供した。GPT-6 Cyber は ExploitGym で 48.5%（GPT-5.6 Cyber の 32.1% から相対 51% 向上）
  - https://aws.amazon.com/about-aws/whats-new/2026/12/openai-daybreak-red-6-cyber-blue-6-sol-luna-on-amazon-bedrock/
- [新機能] **Amazon Ergo** — AWS がソフトウェア開発とエージェント向けのオープンウェイトモデルを公開した。Bedrock は US とグローバルのクロスリージョン推論で提供し、SageMaker AI でファインチューニングできる。データ保持ゼロで、AWS は出力の知的財産を補償する。単価は一次に記載が無く、二次報道では入力 $1・出力 $3（100万トークンあたり）、1.1兆パラメータ（稼働 550億）の MoE とされる
  - https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/
- [新機能] **AI cost governance と Bedrock Gateway** — AWS が、Bedrock・AWS Quick・Kiro の AI 支出をアカウント・モデル・IAM プリンシパル別に数分遅れで表示する機能を無料で GA にした。日・週・月の予算で警告を出せ、上限での新規支出の遮断は Bedrock のアカウント単位でだけ使える。Bedrock Gateway とスマートルーティング（招待制プレビュー）は、Okta・Entra ID と連携してユーザー・グループ別のモデル許可と金額上限を設け、AWS は推論コストが 40〜50% 下がったという初期結果を示した
  - https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/
  - https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
- [料金] **Bedrock AgentCore の評価単価** — AWS が 12/1、AgentCore の組み込み評価器を 10分の1、カスタム評価器を 3分の1 に値下げした。費用はセッション・トレース単位で、推論・計算・メモリ・ゲートウェイ・ツールに分けて表示する（プレビュー・米国 3 リージョン）
  - https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/
- [動向] **AWS Quick Docs / Sheets / Slides** — TestingCatalog によると、AWS が AI エージェントと共同編集する Quick Docs / Sheets / Slides と、Kiro への引き継ぎ、音声モードを発表した。提供時期と対象地域は要約に書かれていない（二次）
  - https://www.testingcatalog.com/aws-unveils-quick-docs-sheets-and-slides-built-for-ai-agents/

### OpenAI / Codex / ChatGPT

- **セルフサービス fine-tuning の 12/15 前倒し**（ハイライト3参照）
- [新機能] **Codex Cloud のブラウザ・デスクトップ操作** — OpenAI が 12/1 に X で、Codex がクラウドの仮想マシン上で Web アプリを作って試し、バグを再現できるようになったと発表した（The Decoder 経由）。ノート PC を閉じても作業は続き、利用者は進行を見るか、非公開のプレビューリンクで試すか、SSH で入れる。Plus・Pro・Business はリポジトリなしの標準環境を Web とデスクトップアプリから始められる。料金の記載は無い
  - https://the-decoder.com/codex-gains-browser-and-desktop-control-letting-it-build-and-test-web-apps-autonomously/
- [版更新] **Codex pre-release** — OpenAI が Codex の pre-release を `0.174.0-alpha.15` まで刻み、`0.173.0-alpha.4.1` も出した。安定版は `0.172.0` のままで、各リリースの本文は空である
  - https://github.com/openai/codex/releases
- [据え置き] **OpenAI の一次** — API changelog（11/24）、community Announcements（11/20）、ChatGPT & Codex changelog（11/24）、Deployment Safety Hub（11/23）、misalignment reports（29件）は動いていない

### GitHub Copilot / GitHub

- **`pull_request_target` の既定ブロック**（ハイライト2参照）
- [新機能] **Copilot CLI `v1.0.118`** — GitHub が安定版を出し、トランスクリプトの既定をツール呼び出しを1行に畳む簡潔表示に変えた。Ctrl+O で表示を切り替え、`/settings timelineExpansion` で既定を選べる
  - `COPILOT_ALLOW_PROCESS_SPAWN=0`: シェルや Git を含む子プロセスの起動を止める
  - pre-release `v1.0.118-3`: Assisted Permissions が、変更のない Git 管理ファイルの削除と、既定以外のブランチへの force でない push を確認なしで通せるようになった
  - 削除フラグ・JSON 出力形状の変更は、表示された本文には無い（本文は途中で切れている）
  - https://github.com/github/copilot-cli/releases
- [観測] **GitHub changelog の移設** — `github.blog/changelog/` が 301 で `blog.github.com/changelog/` に移り、転送先はこの環境のネットワークで拒否された（Master・industry とも）。WebSearch では 11/25 の code review 課金の告知より新しい Copilot changelog は見つからない

### Microsoft 365 Copilot / Teams / ライセンス

- [料金] **Teams Interpreter の逐次通訳が Copilot Credits の従量課金に** — Microsoft が TC の11月の月次記事（11/30）で、逐次通訳は支出ポリシーを構成したうえで開催者に Copilot Credits で課金すると明記した。同時通訳は従来どおり月20時間がライセンスに含まれ、同じ Interpreter でもモードで課金方式が分かれる
  - 開催者: Microsoft Copilot (Premium) ライセンスに加え、支出ポリシーで Copilot Credits の従量課金が有効になっている必要がある。参加者は Copilot ライセンスが無くても通訳音声を聞ける
  - 範囲: 会議のみ（通話は対象外）、Teams デスクトップの開催者だけが有効にでき、参加者は最大50人
  - 管理: `Set-CsTeamsMeetingPolicy -AIInterpreter` は両モードに効くが、オンにしても逐次通訳のライセンスと支出ポリシーの前提は満たされない
  - https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/what-s-new-in-microsoft-copilot-november-2026/ba-p/4576395
  - https://learn.microsoft.com/en-us/microsoftteams/interpreter-agent-teams
- [料金] **M365 Copilot EDU SKU の再ローンチと12月価格表の誤り** — Microsoft が Partner Center の12月ページ（12/1）で、教職員向け `AAW-94115`・学生向け `AAW-94116` を前提ライセンス無しで再ローンチしたと告知した。12月の価格表は NET 18 USD という誤った価格を載せており、1/1 までに修正される
  - VL の新規顧客（12/1〜12/31）: 11月の価格表と SKU で取引する。既存顧客は既存 SKU のまま
  - CSP: 新規・既存とも12月の価格表と SKU を使う
  - https://learn.microsoft.com/en-us/partner-center/announcements/2026-december
- [新機能] **TC 11月の月次記事の未掲載分** — Microsoft が Cowork・PowerPoint・SharePoint・Teams の Copilot 機能を追加した（TC 11/30）
  - Cowork の Auto: 複雑な依頼を複数のモデルのサブエージェントに分けて並行で走らせ、推論の effort も自動で変える（Frontier）
  - Cowork の先回り提案と GCC 提供: Work IQ が次に任せるタスクを入力欄の下に提案する（Frontier）。GCC では11月に GA の展開が始まり、GCC High は12月の予定
  - PowerPoint・SharePoint: PowerPoint の Copilot がメール・会議・Teams チャット・人をソースに選べるようになり、SharePoint の Copilot は AI 入力ウィジェットと HTML フォームの回答に対応した
  - Intelligent Call Delegation: Teams の着信に AI が応答して用件を聞き、Bookings で折り返しの予定を入れる機能がパブリックプレビューに入った（従量課金の対象一覧に掲載）
  - https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/what-s-new-in-microsoft-copilot-november-2026/ba-p/4576395
- [予定] **管理者主導の Copilot オンボーディング** — Microsoft が、Learning Agent を使ったオンボーディングを12月に Frontier、1月に全世界へ展開すると TC（11/30）に書いた。11/18 の既報（MC1486291）の「11月下旬に Frontier 展開完了」から1か月ずれた
- [予定] **Message Center 12/1 分と Roadmap 11/30 バッチの Copilot 関連** — Microsoft が Copilot 関連の通知4件と Roadmap 3件を出した。管理者の対応はいずれも不要である
  - MC1574663 Facilitator のフォローアップモード: Teams 会議のチャットで毎回タグ付けせずに会話できる（12月中旬〜1月下旬）
  - MC1574669 Copilot デスクトップアプリの内蔵ブラウザー: 新しいタブからサイトや検索へ直接移動できる（12月中旬〜1月上旬）
  - MC1574667 iPhone / iPad の Word: 最新の Copilot 機能を使い続けるには 2.114.26100837 以上が要る
  - Roadmap 581736 / 581795 / 582254: Copilot Dashboard のプロンプト分類が13カテゴリ・41サブカテゴリに、回答コピー時の出典付与（既定オン）、Teams 会議の秘密度ラベルの録画・Loop・Copilot 回答への継承（1月）
  - https://mc.merill.net/message/MC1574663
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=&searchterms=581736
- [据え置き] **M365 Copilot の Learn 一次** — Release Notes（先頭 November 17）、Cowork の What's New とモデル表、Purview What's New に改訂は無い。追跡中の Learn ページ31本はいずれも前日から改訂されていない

### Copilot Studio / Power Platform

- [予定] **Power Automate for desktop の AI 機能3件** — Microsoft が Roadmap（11/30）で、デスクトップフローの AI 機能3件を2027年1月にプレビューに入れると予告した
  - 581787 AI による作成支援: フローの誤り・設計上の問題の説明を受け、言葉で手順を追加・変更できる（GA April CY2027）
  - 581788 AI によるテスト: フローの作成・変更に合わせてテストケースを自動で作る。当初は米国リージョンのみ（GA May CY2027）
  - 581789 コンピュータービジョン: 見た目で UI 要素を見つけ、リモートデスクトップ・Citrix の画面も自動化できる（GA March CY2027）
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=&searchterms=581787
- [予定] **Power Platform プロンプトのモデル退役（本日）** — Microsoft が既報の MC1536101 どおり、Power Platform のプロンプトで使える Anthropic・Grok・旧 GPT 系のモデルを本日退役させる。告知の内容に変更は無い
  - https://mc.merill.net/message/MC1536101
- [据え置き] **Copilot Studio と Power Platform の一次** — What's New、課金レート表、PPAC の容量管理、ガイダンスハブ、非推奨一覧、Released Versions（2026.6.3）は前日のままで、各ブログにも新着は無い
- [動向] **Teams の AI チームメイト開発セッション** — Microsoft の Teams Agent Platform チームが、チャネルやグループチャットに参加するエージェントを作るライブセッションを12月に3回開くと M365 Developer Blog（11/30）で告知した
  - https://devblogs.microsoft.com/microsoft365dev/build-an-ai-teammate-in-teams-dev-camp-and-guidance-sessions/
- [動向] **Qiita の Copilot Studio 社内展開記事** — 実務者が、Copilot Studio のエージェントを社内展開するまでに承認で1か月かかった経緯と詰まった箇所を整理した記事を投稿した（12/1）
  - https://qiita.com/Sidejob/items/2ccfcc22b9a22d4c51f7

### 開発ツール・エージェント

- [新機能] **Orca `v1.4.285`** — Stably AI が Orca のデスクトップ版を出し、Orca の中から MCP サーバーを直接追加できるようにした（12/1）。Codex と共有するサーバーは再起動後も残り、Rust 製の `orca-sidecar` を全プラットフォームでファイル監視の既定にした
  - https://github.com/stablyai/orca/releases
- [版更新] **Devin 11/30 版** — Cognition が、公開リポジトリへの Devin Review を利用者自身のアカウントのモデルポリシーと利用計上で動かすようにした。Bot の設定画面と一覧の作り直しが中心
  - https://docs.devin.ai/release-notes/overview
- [観測] **xAI の一次** — xAI の release notes は引き続き 301 で `docs.grok.com` に転送されて読めず、WebSearch でも 11月の grok-build-0.1 の終了より新しい項目は見つからない。記録上の最新モデルは grok-4.7 のまま
- [据え置き] **Cursor（Grok Build）と TypeSafe AI** — Cursor の changelog（11/6）とフォーラム（11/30 の改称告知）、TypeSafe AI（`sitemap.xml` の9件）は動いていない

### Google / オープンウェイト

- [新機能] **`google/cellgemma-e4b`** — Google が Hugging Face で、Gemma 4 E4B を単一細胞の遺伝子発現と摂動の予測に合わせて調整した生物学向けモデルを公開した。`private: false`・`gated: false`、Apache-2.0、safetensors の合計は約77億パラメーター。リポジトリの作成日は 9/27 で、12-02 に初めて公開を確認した
  - https://huggingface.co/google/cellgemma-e4b
- [予定] **Nvidia Nemotron 4** — The Decoder（12/1）によると、Nvidia が GTC Washington で、2027年初頭に Super、続いて Ultra・Lightning を出すと予告し、Mistral・Perplexity・Cognition などが学習データを出す。判断専用の Nemotron 3.5 Decision（約85億パラメータ）は12月中旬にも公開する
  - https://the-decoder.com/nvidia-teams-up-with-ai-labs-and-cybersecurity-firms-to-build-its-next-generation-of-open-ai-models/
- [観測] **Gemini API changelog** — Gemini API changelog は転送先 `aistudio.google.com` に届かないままで、WebSearch でも 10/27 より新しい項目は見つからない
- [据え置き] **Google・MCP の一次** — Gemini アプリ（11/19）、Workspace Updates（11/27）、MCP blog（11/24）は動いていない。`blog.google` に 11/30 付の Antigravity の記事が加わったが、製品の変更を伴う告知ではない

### 市場・企業

- [動向] **OpenAI の $200億調達が難航** — The Decoder（12/1）が Financial Times を引いて、OpenAI が当初の評価額 $1.4兆超・$300億から、評価額 $1.25兆・最大 $200億に引き下げ、締切も延ばしたと報じた。直近四半期の損失は株式報酬込みで約 $135億（同期の Anthropic は約 $5.67億）。売上は2026年の $350億から2027年に $1,050億を見込み、週間利用者は12億人、有料は約1億人
  - https://the-decoder.com/openai-struggles-to-close-20-billion-funding-round-as-investors-balk-at-its-valuation-and-13-5-billion-loss/
- [動向] **OpenRouter で Google の日次支出が Anthropic を初めて上回った** — GIGAZINE（12/1）によると、OpenRouter が X で、11/30 の1日あたりの支出額で Google が Anthropic を2026年で初めて上回ったと報告した。金額とシェアは示しておらず、The New Stack は「1日だけ」と報じた
  - https://gigazine.net/news/20261201-google-overtook-anthropic/
- [据え置き] **未決案件と市場データ** — Nvidia × Inception、Nvidia × Reflection AI に続報は無い。MM総研・IDC Japan の新しい公表も無く、Similarweb は10月分（Claude 11.5%）が最新

## 直近の注目予定

- **12/2（本日）**: GitHub が公開リポジトリの `pull_request_target` を既定でブロック。Power Platform のプロンプトから Anthropic・Grok・旧 GPT 系のモデルが退役（MC1536101）。OpenClaw のイベントで Google のサブスクリプションの他社エージェント対応が発表される可能性（二次）
- **12/3**: Copilot Studio の Agent ノードからのファイル生成が GA（MC1561859）
- **12/7**: Cursor（Grok Build）の `@Cursor` を `@Build` に切り替え（Slack・GitHub・Linear・Jira）
- **12/8**: GitHub が過去1年に活動の無いリポジトリの Dependabot アラートを停止、Actions のホステッドランナーで ARM32 のサポート終了。Dataverse のエージェントユーザーが GA、M365 Copilot in Power BI が既定オン（MC1560996・MC1546429）
- **12/9**: Claude projects が Team の対象組織で既定オン（止めるには Owner が Keep disabled）。EU / EFTA / UK の M365 Copilot で Claude モデルが既定で有効に（MC1546438）
- **12/10**: さくらインターネットの「シンプルAI」提供開始（予定）
- **12/11**: OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `o3` / `o3-pro` が停止。ChatGPT の Advanced / Standard 音声モードが退役（二次）
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止。claude.ai/design の単体サイトが閉鎖
- **12/15**: OpenAI のセルフサービス fine-tuning ジョブの新規作成が全組織で停止。アンマネージドの開発者環境の削除が開始（MC1515303）
- **12月中旬**: M365 Copilot の Chat と Office のモデルの従量課金が GA（MC1557754）。Facilitator フォローアップモード・デスクトップアプリ内蔵ブラウザーの展開開始。Nemotron 3.5 Decision の公開（二次）
- **12月中（日付未公表）**: ChatGPT と Codex の利用枠が Plus・Pro・Business で1つの予算に統合（二次）
- **12/17**: Copilot Studio のワークフローのサービスプリンシパル認証が GA（MC1557509）
- **12/18**: Copilot から MAI-Code-1.1-Flash を廃止
- **12/30**: Copilot code review の課金先の既定が組織に変わる（Business / Enterprise）
- **12/31**: Claude Security の無償クレジットの対象期間が終了。Copilot の Fable 5 系の ZDR 例外が終了。M365 Copilot EDU の VL 新規が11月の価格表で取引できる期限。MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01**: Anthropic の新しい開示期限（高・重大度30日）が適用開始
- **2027-01-03**: Copilot デスクトップアプリのアプリ内ブラウズの既定オンに備える期限（MC1560922）
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027年1月**: Power Automate for desktop の AI 機能3件がプレビュー。管理者主導の Copilot オンボーディングが全世界に展開
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15**: Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限。アンマネージドの開発者環境が完全削除（MC1515303）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` / 旧 4o 系の音声・リアルタイムモデルが停止
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了（二次）
- **2027-01-31**: テナント App Catalog への app-only 書き込みに `SharePointTenantSettings.ReadWrite.All` が必須
- **2027-02-01**: OpenAI `gpt-5.5-cyber-preview` が停止。ChatGPT Sites の超過課金開始。Google Workspace で外部 AI エージェントの MCP 利用の強制が開始
- **2027年2月**: VS Code の Copilot から Local harness を削除
- **2027-02-10**: Claude Meetings の成果物の無料期間が終了。OpenAI `gpt-image-2` が停止
- **2027-02-15**: Copilot Studio の Claude Opus 4.8・Opus 5・Sonnet 4.6・Sonnet 5 が退役
- **2027-02-26**: OpenAI `whisper-1` ほか転写系と `/v1/audio/translations` が停止
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に。Gems 廃止（Business / Enterprise、以降）
- **2027-03-08**: Fable 5.2 ローンチ特典のリセットが失効
- **2027-03-30**: MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31**: Copilot in 30 の試用オファーと M365 E7 AI Activation Offer が終了
- **2027-04-01**: OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止。Google Workspace API の Scaled 枠の課金開始
- **2027-05-17**: GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍に
- **2027-09-15**: Dataverse for Teams 環境の削除が開始（MC1515294）

## 改善メモ

- 障害の変化: `blog.github.com`（`github.blog/changelog/` の 301 転送先）がゲートウェイ拒否で新規（Master・industry とも）。Master が B-096 として URL 差し替えと許可ドメイン追加を起票した。許可ドメイン追加は1回の依頼で両ソースが解消する
- 継続提案の最多: Master B-088（Gemini API changelog の URL 差し替え、29回目）、Copilot B-080（Cowork の Learn URL の移設、34回目）、industry B-048（Gemini 一次 URL、30回目）
- ソース間の差の解消: 12-01 に「要確認」とした OpenAI の fine-tuning 作成停止日は、Master が deprecations ページで 12/15 を確認し industry と一致した。Claude Sonnet 4.5 の退役表記も、Master がモデル退役ページで Retired を確認し一致した
- ソース間の差: Claude Code 2.1.333 の `--allowedTools` の起動エラー化を industry だけが記載し、Master は記載していない。本サマリーは industry の記載を採り、タグを `[破壊的変更+新機能]` とした
- ソース間の差: Claude Managed Agents on Bedrock を Master は `[新機能]`、industry は re:Invent の他の発表とまとめて `[料金+新機能]` とした。本サマリーは発表ごとに項目を分け、Managed Agents は `[新機能]` とした

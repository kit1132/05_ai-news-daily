# AI News Daily Summary — 2026-12-03

## 今日のハイライト

### 1. [破壊的変更+予定] Power Platform の環境に非アクティブ削除が入る — 1/31 までに除外を設定しないと、2/1 からサンドボックスの削除が始まる

**要点**: 使われていない Power Platform 環境が自動で削除されるようになる。サンドボックスは 2027-02-01 から、既定180日の非アクティブで対象になる。管理された環境も対象で、残したい環境は 1/31 までに除外か閾値の延長を設定しておく必要がある。

**詳細**: MC1575771（12/1 公開）の告知。12/15 から始まるアンマネージド開発者環境の削除（MC1515303）とは別の仕組みである。
- 既定の閾値: サンドボックス180日、本番270日。どちらも最大365日まで延ばせる
- 除外: 個別の環境を除外すれば、使っていなくても削除されない。環境グループ単位の除外ルールは数週間内に出る
- 削除の時期: サンドボックスは 2027-02-01 から。本番は早くても同日以降で、時期は別途告知する
- 活動の判定: アプリ・フロー・エージェント・作成者・管理者の操作で期間がリセットされる。自動処理も活動に数えられることがある
- 準備: PPAC の Manage > Environments の Last activity 列と、Environment retention policies を確認する。削除前に作成者と管理者へ通知が届く

出典:
- https://mc.merill.net/message/MC1575771

### 2. [破壊的変更+新機能] Anthropic が Claude Code 2.1.334 で、1M モデルの自動圧縮を約 400K で走る既定にした — 長いセッションで残る文脈が、更新だけで半分以下になる

**要点**: 12/1 公開の 2.1.334 で、現行の 1M コンテキストモデルの多くで自動圧縮のしきい値が約 400K に下がった。`-p` と SDK の実行も対象で、`/autocompact` と `/config` の新しい行で大きさを戻せる。npm の `stable` は `2.1.331`、`latest` / `next` は `2.1.334`。

**詳細**: changelog（`code.claude.com`）の記載は次のとおり。
- 自動圧縮: 段階的に展開中。サードパーティのプロバイダー利用時とテレメトリ無効時はすでに有効
- `/code-review`: ルートだけでなく、変更ファイルより上のフォルダーにある `REVIEW.md` にも従うようになった
- thinking を切れないモデル: thinking オフの指定で失敗していたリクエストを、指定を外して再送するようになった。その分は出力トークンが増えうる
- `modelPricing`: `cacheWrite5m` / `cacheWrite1h` と Haiku 5.5 の `longPrompt` を追加した。Gateway の `pricing.overrides` にも `cache_write_5m` / `cache_write_1h` / `long_prompt` が入り、旧キーも使える
- Gateway: `claude gateway --config <file> --check config` で起動せずに設定を検査できる
- Grep: 一部のセッションで除外ファイルが減り、隠れていたファイルが出ることがある。管理された `PostToolUse` フックは、書き換えを使えないツールで Claude にエラーを返す
- Claude Code on the web: Team・Enterprise の Owner が、紐づけられる GitHub の組織・個人アカウントを制限できる（既定オフ）。スケジュールタスクに「1回だけ」と cron 指定が加わった
- 旧 Claude in Slack アプリ: Claude Tag に接続していないワークスペースでの応答を終え、通知に置き換えた（Pro・Max も対象）

出典:
- https://code.claude.com/docs/en/changelog

### 3. [新機能+動向] AWS AI Factories で Claude と OpenAI のモデルを顧客のデータセンター内で推論できるようになった — 最上位のクローズドモデルはクラウドに出すしかない、という前提が AWS 経由では崩れた

**要点**: AWS が 12/2、顧客のデータセンターに置く AWS 運用の基盤（AI Factories）で Anthropic と OpenAI のモデルを Bedrock API のまま動かせると発表し、Anthropic も同日に提供開始を告知した。入出力は顧客のデータセンターの外に出ない。データ所在の規制でクラウドを使えなかった案件にも最上位モデルを提案できる。

**詳細**:
- 対象モデル（Anthropic 側）: Claude Opus / Sonnet / Haiku。Fable は地域によって使えるかが異なる。新モデルは AWS リージョンで出た時点で AI Factory にも入る。AWS 側の告知はモデル名・提供段階・料金を書いていない
- 構成: 顧客が場所・電力・冷却を用意し、AWS が機器を構築・運用する。Nitro System により AWS のオペレーターは Trainium と NVIDIA GPU にアクセスできない。運用者の国籍とセキュリティクリアランスは顧客と AWS で取り決める
- 提供条件: 承認された地域に限り、Anthropic のアカウントチーム経由で申し込む。料金とハードウェア構成は書かれていない
- Enterprise Frontier Safeguards（EFS）: AWS 顧客向けに public beta を始め、AI Factories でも使えるようにする。顧客の S3 バケットを接続すれば入出力は AWS の境界内に留まる。**Managed Agents のセッションは EFS の対象外**
- 同日の関連発表: AWS と OpenAI が、顧客のコードを顧客の AWS アカウント内で本番化まで支援する Forward Deployed Engineering を始め、対象顧客に最大 **$2,500万**の AWS クレジットを出す（Publickey、re:Invent の基調講演）

出典:
- https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/
- https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories
- https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws
- https://www.publickey1.jp/blog/26/awsopenaifdeforward_deployed_engineering.html

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Code 2.1.334**（ハイライト2参照）
- **AWS AI Factories での Claude 提供**（ハイライト3参照）
- [料金+新機能] **Claude Managed Agents for Amazon Bedrock** — Anthropic が 12/2 に public preview の構成と課金を公表し、Managed Agents 自体には追加料金がかからないことを明らかにした。モデル利用は Bedrock の既存単価、ツール実行に使う AWS リソースはそれぞれの単価で AWS アカウントに請求される
  - 実行環境: ツールは顧客の AWS アカウント内の AgentCore Runtime のサンドボックス（セッションごとに1コンテナ）で動く。S3 のファイルをマウントでき、MCP ツールと社内システムには AgentCore Gateway が顧客の IAM ロールで接続する
  - データ: プロンプト・出力・メモリー・セッション履歴は AWS 内に留まり、保存時の暗号化・IAM ポリシー・CloudTrail の監査が付く
  - 書かれていないこと: 対応リージョン、使えるモデル、Claude Platform 版との機能差。Claude Platform on AWS 版は新機能が即日入ると書いており、Bedrock 版は遅れる可能性がある
  - https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock
- [新機能] **Apple Watch の Claude** — Anthropic が 12/1、Apple Watch から Claude と音声で会話できるようにした。Free から Enterprise まで全プランが対象で、Enterprise では既定オフ。Claude for Intune と一部の組織では使えない
  - https://support.claude.com/en/articles/12138966-release-notes
- [動向] **AI 利用とウェルビーイングの調査** — Anthropic が 12/2、Claude 利用者2,000人を対象にした調査を `/research` に公開した
  - https://www.anthropic.com/research/wellbeing-ai-use
- [据え置き] **退役一覧・ニュース・Privacy Center** — モデル退役ページ（Active 16件、最上位 2026-11-23 の Claude Opus 4.5）、`/news`（11/20）、Privacy Center はいずれも動いていない

### AWS re:Invent / Amazon

- [新機能] **Amazon Ergo のオープンウェイト** — Amazon が 1.1T パラメーターのコーディングエージェント向けモデル Ergo の重みを Hugging Face（`Amazon-FMR/Ergo`）で公開した。`private: false`・`gated: false`、safetensors 65ファイル、ライセンスは独自の `amazon-ergo-open-weight-license`。Bedrock では入力 $1 / 出力 $3（100万トークンあたり）・毎秒400トークン超と報じられている（二次）
  - https://huggingface.co/Amazon-FMR/Ergo
  - https://www.testingcatalog.com/amazon-releases-ergo-open-weights-model-for-coding-agents/
- [新機能] **Trainium3SR** — Amazon が推論専用システムを限定プレビューで公開した（GIGAZINE・12/2）。prefill を Trainium3、decode を新開発の SRAM チップに分け、Ergo との組み合わせで出力が最大毎秒 2,200 トークン（通常の約5倍）になる。料金の記載は無い
  - https://gigazine.net/news/20261202-amazon-trainium-3sr/
- [新機能] **Continuum for agents** — AWS が、AWS・Azure・Google Cloud のエージェントを自動で洗い出し、モデル・ツール・ID と権限を調べて必要以上の権限を報告するサービスを招待制プレビューで発表した（Publickey・12/3）。AWS 上のエージェントは Agent Registry に自動登録される
  - https://www.publickey1.jp/blog/26/aiawsazuregoogle_cloudaiaws_continuum_for_agents.html
- [新機能] **AWS Ops Agent のコード変更リスク分析** — AWS が 12/2 に一般提供にした。同日に FinOps が AWS Organization 全体に対応し、ネットワーク運用向けがプレビューで加わった
  - https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/

### OpenAI / Codex / ChatGPT

- [新機能] **ChatGPT の dots が Plus と欧州へ** — OpenAI が 12/2、専用のクラウド PC とブラウザで継続的に作業するエージェント dots を Plus に広げ、EEA・英国・スイスなどでも提供し始めた。Plus 向けは主に GPT-6.2 Sol で動く
  - system card: Preparedness の分類は生物・化学が High、サイバーが Critical。サンドボックス外の危険なコマンドを止める auto-review と、送信・購入の前に承認を求める確認ポリシーを置く。業務タスクで重大な不適切行動が出たのは 0.41% のロールアウト
  - サインイン: ChatGPT Password Manager・接続した 1Password・端末のパスワード管理から、保存済みのログイン情報で対応サイトに入れる。パスワードはモデルに渡らない。米国の対象 Plus・Pro は ChatGPT Wallet で決済できる
  - モバイルアプリ: Plus / Pro / Business 向けに、よく使う機能をタブバーに固定できる新しい画面が出た
  - https://community.openai.com/t/dots-are-going-global-available-in-plus-pro-business-and-enterprise-worldwide/1424021
  - https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus
  - https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [新機能] **Codex CLI 0.173.0** — OpenAI が 12/2 に出した安定版で、管理者が `requirements.toml` か MDM の `features.daemon_updates = false` でデーモンの更新を止められるようになった
  - フック: 同期のコマンドフックと MCP ツールフックが `onFailure` に `block` を設定でき、PreToolUse の検査が失敗するとツールを実行しない
  - MCP: 接続の共有が既定になり、最初のリクエストに initialize を要求する古いローカルサーバーにも対応した。pre-release は `0.175.0-alpha.10` まで進んだ
  - https://github.com/openai/codex/releases
- [新機能] **ChatGPT のイベント検索とギフトカード** — TestingCatalog によると、OpenAI が米国の ChatGPT でライブイベントと映画の上映時間の検索、デジタルギフトカードを提供し始めた（二次・一次未確認）
  - https://www.testingcatalog.com/chatgpt-adds-live-event-search-movie-showtimes-and-gift-cards/
- [据え置き] **API changelog・deprecations・misalignment reports** — API changelog（11/24）、deprecations（先頭は 12/15 の fine-tuning 作成停止）、misalignment reports（11/18）は動いていない。廃止告知の撤回・延期も無い

### GitHub Copilot / GitHub

- [版更新] **Copilot CLI v1.0.119** — GitHub が 12/2 に出した安定版で、ツール設定に「Change session directory」が加わり、OSC 7577 対応端末でローカルセッションを自動再開できるようになった。Assisted Permissions は、企業の明示的な `permissions.ask` ルールに当たる操作を自動承認しなくなった
  - https://github.com/github/copilot-cli/releases
- [観測] **Copilot changelog に届かない** — `github.blog/changelog/label/copilot/` は引き続き 301 で `blog.github.com` に転送されて読めず、WebSearch でも 11/25 より新しい項目は見つからない

### Microsoft 365 Copilot / ライセンス / ガバナンス

- [料金] **M365 なしで Copilot を購入** — Microsoft が、12/1 から Microsoft 365 のサブスクリプションが無い組織も Copilot を購入できるようにした。M365 の契約が Copilot 導入の前提ではなくなった
  - 含まれるもの: OpenAI と Anthropic のモデル、Word / Excel / PowerPoint の Copilot、Chat、Cowork、Code、Autopilot。Google Workspace 向けに Drive・Sheets・Calendar などのプラグインが載る
  - M365 保有者だけのもの: Work IQ、Outlook・Teams・OneNote・SharePoint の Copilot
  - 価格・SKU・対象国は記事に無い。同等品質で Claude より84%・ChatGPT より63%安いという主張は Microsoft の引用値である
  - https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/expanding-the-availability-of-copilot/ba-p/4578077
- [新機能] **Cowork のローカルブラウザーの統制** — 管理者が、Cowork が Edge を操作できる利用者をユーザー・グループ単位で指定し、操作できるサイトを Edge 158 以降の許可・ブロックリストで制限できるようになった。テナント単位のオン・オフに2つの絞り込みが加わった
  - 管理センター: Copilot > Cowork > Settings > Browser use で、All users か Specific users and groups を選ぶ
  - Edge のポリシー: `CopilotCoworkToolActionsEnabled`（Edge 152 以降）と `CopilotBrowserUseAllowList` / `CopilotBrowserUseBlockList`（Edge 158 以降）
  - ⚠️ 許可リストを「構成済み・0件」にすると、すべてのサイトでブラウザー操作が止まる。管理センターでリストを保存すると既存の構成が上書きされる
  - https://learn.microsoft.com/en-us/copilot/cowork/cowork-manage-local-browser
- [新機能] **Release Notes の December 01 バッチ** — Microsoft が7項目を追加し、Copilot 本体に関係するのは4項目だった
  - Planner: Basic プランでも Planner Agent のチャットが使える
  - フェデレーテッド Copilot コネクタ: Copilot Chat から外部サービスの作成・更新・削除ができる。操作ごとに利用者の確認が要り、管理者は書き込み可能なコネクタを無効にできる
  - Cowork の Customer Service プラグインと、Teams の Copilot のチャット中心の画面
  - https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes
- [廃止] **Copilot ライセンスのウェルカムメール** — 管理者は、2027年1月上旬から Copilot ライセンスを割り当てるときにウェルカムメールを止められなくなる（MC1575964）。利用者には最大2通の案内メールが届く
  - https://mc.merill.net/message/MC1575964
- [廃止] **Search の旧 Connector Analytics** — Microsoft が M365 管理センターの旧 Connector Analytics を 12/25 から退役させ、12/31 に使えなくする（MC1575960）。必要なデータは期限前にエクスポートする
  - https://mc.merill.net/message/MC1575960
- [廃止] **Purview の DSPM classic と DSPM for AI classic** — Purview は 2027年1月末までに両 classic 体験を退役させ、現行の DSPM に統合する（MC1481315・12/1 更新）
  - https://mc.merill.net/message/MC1481315
- [新機能] **AI が書いた文章の来歴表示** — Office が、AI が生成・変更したテキストの来歴を示す機能を展開しており、12月中に終える（MC1575972）
  - https://mc.merill.net/message/MC1575972
- [予定] **音声会話の言語設定と Roadmap 12/1 バッチ** — 利用者は、Copilot の音声会話で使う言語を選べるようになる（MC1575962・12月展開）。Roadmap には Chat の回答を PowerPoint・Excel・PDF へ書き出す機能（582253・GA December）と Copilot Workspaces の整理機能（GA January 2027）が載った
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=&searchterms=582253
- [据え置き] **Agent 365 の Ignite 記事** — 11/17 の記事が 12/2 付で更新され RSS の先頭に戻ったが、既報の日程に変わりはない

### Copilot Studio / Power Platform

- **Power Platform 環境の非アクティブ削除**（ハイライト1参照）
- [新機能] **ワークフローの Agent ノード** — 作成者は、Copilot Studio のワークフローにエージェントのノードを置き、推論・ツール呼び出し・応答を1ステップで実行させられる。本日 12/3 が Agent ノードからのファイル生成の GA 日である（MC1561859）
  - https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes
- [予定] **ワークフローの共同所有者への共有** — 作成者は、ワークフローを共同所有者と共有して一緒に編集・実行できるようになり、12/18 までに GA になる（MC1575196）
  - https://mc.merill.net/message/MC1575196
- [廃止] **Power Apps のモダンテーブルコントロール** — キャンバスアプリのモダンテーブルコントロールは 2027-06-01 に使えなくなる（MC1575863）。作成者は Data Grid コントロールへ置き換えて再公開する
  - https://mc.merill.net/message/MC1575863
- [新機能] **PPAC の Monitor メトリックのエクスポート** — テナント管理者は、Monitor の日次メトリックを Power Platform API か PAC CLI で OpenTelemetry（OTLP JSON）形式で書き出せるようになった（パブリックプレビュー）。30日の保持期間を超えて履歴を残せる
  - https://mc.merill.net/message/MC1575232
- [予定] **Power Automate for desktop の Invoke LLM の拡張** — 作成者は、デスクトップフローから Foundry や OpenAI 互換エンドポイントの任意のモデルを呼べるようになる。2027年1月にプレビュー、3月に GA の予定である
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=&searchterms=582057
- [据え置き] **Copilot Studio と Power Platform の一次** — What's New、課金レート表、モデル表、非推奨一覧、Released Versions、各ブログはいずれも前日のままである

### 開発ツール・エージェント

- [新機能] **Orca v1.4.287** — Stably AI が 12/2、Antigravity の利用量メーター（既定オフ）と、アプリとエージェント CLI の更新を Off / Check / Install から選ぶ設定を加えた。チームの更新ポリシーで必須にした更新は設定に関係なく入る
  - https://github.com/stablyai/orca/releases
- [仕様] **Antigravity の規約改定** — GIGAZINE（12/2）によると、Google が 12/1 に、規約違反で止めるのは Antigravity だけで Google アカウント全体ではないと明記した。外部ツールからは ACP か `agy -p` のヘッドレスモードを使い、ハーネスの改変・内部 API の利用・複数アカウントの枠の合算は禁止する
  - https://gigazine.net/news/20261202-google-antigravity-terms/
- [版更新] **Devin 12/1 版** — Cognition が、セッションのスラッシュメニューに Skill を短い名前とフォルダーで表示するようにした
  - https://docs.devin.ai/release-notes/overview
- [観測] **xAI の release notes に届かない** — 引き続き 301 で `docs.grok.com` に転送されて読めず、WebSearch でも新しい項目は見つからない
- [据え置き] **Cursor と TypeSafe AI** — Cursor（Grok Build）の changelog（11/6）とフォーラム（11/30）、TypeSafe AI の `sitemap.xml`（9件）は動いていない

### Google / オープンウェイト / その他

- [新機能] **Gemini 4 Live と Gemini 4 Live Translate** — Google が 12/2 に音声モデルを公開した（The Decoder 経由）。Gemini 4 Live は最初の応答まで 0.39秒で、Gemini アプリ、Google AI Studio、Gemini Live API で使える。料金は Live が音声入力 $3・出力 $12、Live Translate が $3.50・$21（100万トークンあたり）で前世代と同額と報じられている。一次の料金ページには届かなかった
  - https://the-decoder.com/google-launches-real-time-audio-models-gemini-4-live-and-gemini-4-live-translate/
  - https://www.testingcatalog.com/gemini-4-live-spotted-in-google-cloud-billing-catalog/
- [観測] **Gemini API changelog に届かない** — 転送先 `aistudio.google.com` に届かないままで、WebSearch でも 10/27 より新しい項目は見つからない
- [据え置き] **定点の一次** — Gemini アプリ（11/19）、Workspace Updates（11/27）、`blog.google` の AI RSS（11/30）、MCP blog（11/24）、Hugging Face の登録8 org、Apple Developer News（11/18）は動いていない。Obsidian 1.16.0（Early access）に AI 関連の変更は無い

### 市場・企業

- [据え置き] **Nvidia の提携と国内調査** — Nvidia × Inception、Nvidia × Reflection AI に続報は無く、MM総研・IDC Japan の新しい公表も無い。Similarweb の生成 AI トラフィックシェアは 10月分（Claude 11.5%）が最新である

## 直近の注目予定

- **12/3（本日）**: Copilot Studio の Agent ノードからのファイル生成が GA（MC1561859）
- **12月上旬**: Teams のチャネル単位の Copilot がパブリックプレビュー（MC1562277）
- **12/7**: Cursor（Grok Build）の `@Cursor` を `@Build` に切り替え（Slack・GitHub・Linear・Jira）
- **12/8**: GitHub が過去1年に活動の無いリポジトリの Dependabot アラートを停止、Actions のホステッドランナーで ARM32 のサポート終了。Dataverse のエージェントユーザーが GA、M365 Copilot in Power BI が既定オン（MC1560996・MC1546429）
- **12/9**: Claude projects が Team の対象組織で既定オン（止めるには Owner が Keep disabled）。EU / EFTA / UK の M365 Copilot で Claude モデルが既定で有効に（MC1546438）
- **12/10**: さくらインターネットの「シンプルAI」提供開始（予定）
- **12/11**: OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `o3` / `o3-pro` が停止。ChatGPT の Advanced / Standard 音声モードが退役（二次）
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止。claude.ai/design の単体サイトが閉鎖
- **12/15**: OpenAI のセルフサービス fine-tuning ジョブの新規作成が全組織で停止。アンマネージドの開発者環境の削除が開始（MC1515303）
- **12月中旬**: M365 Copilot の Chat と Office のモデルの従量課金が GA（MC1557754）。Viva Insights の GitHub Copilot 指標の既定オン（MC1523085）
- **12月中（日付未公表）**: ChatGPT と Codex の利用枠が Plus・Pro・Business で1つの予算に統合（二次）
- **12/17**: Copilot Studio のワークフローのサービスプリンシパル認証が GA（MC1557509）
- **12/18**: Copilot から MAI-Code-1.1-Flash を廃止。Copilot Studio のワークフローの共同所有者への共有が GA（MC1575196）
- **12/25〜12/31**: Search の旧 Connector Analytics が退役（MC1575960）
- **12/30**: Copilot code review の課金先の既定が組織に変わる（Business / Enterprise）
- **12/31**: Claude Security の無償クレジットの対象期間が終了。Copilot の Fable 5 系の ZDR 例外が終了。M365 Copilot EDU の VL 新規が11月の価格表で取引できる期限。MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01**: Anthropic の新しい開示期限（高・重大度30日）が適用開始
- **2027-01-03**: Copilot デスクトップアプリのアプリ内ブラウズの既定オンに備える期限（MC1560922）
- **2027年1月上旬**: Copilot ライセンス割り当て時のウェルカムメールを止める選択肢が無くなる（MC1575964）
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027年1月**: Power Automate for desktop の AI 機能と Invoke LLM の拡張がプレビュー。管理者主導の Copilot オンボーディングが全世界に展開
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15**: Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限。アンマネージドの開発者環境が完全削除（MC1515303）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` / 旧 4o 系の音声・リアルタイムモデルが停止
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了（二次）
- **2027-01-31**: Power Platform 環境の保持ポリシー（閾値・除外）を設定する期限（MC1575771）。Purview の DSPM classic・DSPM for AI classic が退役（MC1481315）。テナント App Catalog への app-only 書き込みに `SharePointTenantSettings.ReadWrite.All` が必須
- **2027-02-01**: 非アクティブなサンドボックス環境の削除が開始（MC1575771）。OpenAI `gpt-5.5-cyber-preview` が停止。ChatGPT Sites の超過課金開始。Google Workspace で外部 AI エージェントの MCP 利用の強制が開始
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
- **2027-06-01**: キャンバスアプリのモダンテーブルコントロールが使えなくなる（MC1575863）
- **2027-09-15**: Dataverse for Teams 環境の削除が開始（MC1515294）

## 改善メモ

- 本サマリーは本番ルーチン（07:00 JST）が未生成だったため、ローカルのセーフティネットが 08:40 JST ごろに3ソースを raw から読んで生成した
- 新規提案: Master B-097（Hugging Face の対象 org に `Amazon-FMR` を加える）、Copilot B-086（Message Center の rss.xml にキャッシュ回避のクエリを付ける）
- 継続提案の最多: Master B-088（Gemini API changelog の URL 差し替え、30回目）、Copilot B-080（Cowork の Learn URL の移設、35回目）、industry B-048（Gemini 一次 URL、31回目）。障害の変化は3ソースとも無い
- ソース間の差: Claude Code 2.1.334 の自動圧縮のしきい値変更（約 400K）を industry だけが記載し、Master は記載していない。本サマリーは industry の記載を採り、タグを `[破壊的変更+新機能]` とした
- ソース間の差: dots の提供範囲を Master は「Plus / Pro / Business / Enterprise の全地域」、industry は「対応地域の Plus と、EEA・英国・スイスの Pro」と書いている。本サマリーは両者に共通する「Plus に拡大・欧州でも提供」にとどめた
- ソース間の差: Gemini 4 Live を Master は「課金カタログに載った未発表モデル」（`[予定]`）、industry は「12/2 に公開」（`[新機能]`）とした。本サマリーは industry の記載を採った（どちらも二次経由）
- ソース間の差: AWS AI Factories を Master は `[新機能]`、industry は `[新機能+動向]` とした。本サマリーは AWS と OpenAI の FDE 発表を含めたため industry のタグを採った

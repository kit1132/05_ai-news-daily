# AI News Daily Summary — 2026-12-08

## 今日のハイライト

### 1. [廃止] Power Apps の Test Studio が 2027-04-02 に提供終了する — キャンバスアプリの自動テストは、Studio 内蔵から外部の Playwright へ移す前提になった

**要点**: Microsoft が Message Center で Test Studio の提供終了を告げた。最初の期限は2か月後の 2/5 で、この日からテストを作成・編集できなくなる。示された移行先は Playwright ベースのテストだけで、Test Engine も 2026年4月に非推奨になっている。

**詳細**: MC1582700（12/7 14:20Z・タグ Retirement）による。Power Platform の非推奨一覧（`important-changes-coming`）にはまだ載っていない。
- 2027-02-05: テストを作成・編集できなくなる。実行と、テスト YAML のダウンロードはまだできる
- 2027-03-05: テストを実行できなくなる。テスト YAML のダウンロードだけができる
- 2027-04-02: 機能が使えなくなる
- 移行先: Learn の Power Platform Playwright samples は、キャンバス・モデル駆動・カスタムページ・AI 生成アプリを同じ API で起動でき、Test Engine からの移行ガイドもある

- https://mc.merill.net/message/MC1582700
- https://learn.microsoft.com/en-us/power-platform/developer/playwright-samples/overview

### 2. [破壊的変更+新機能] Cursor（Grok Build）が共有の場で動くクラウドエージェントをチームのサービスアカウントで走らせるようにした — 個人のシークレットやスキルに頼るワークフローはそのままでは動かなくなった

**要点**: Cursor（Grok Build）が 12/7、Slack・Teams・Linear・GitHub・Jira で `@Build` から始めたクラウドエージェントを、作成者ではなくチーム所有のサービスアカウントで動かすようにした。同じチームの人が途中から指示を足せる一方、個人のシークレット・ファイル・スキルは読み込まなくなった。

**詳細**:
- 認証と課金: エージェントは「いま指示している人」として動く。その人の認証を使い、承認の確認をその人にだけ送り、PR とコミットをその人の名前で作り、利用料もその人に請求する
- 参加の条件: 同じ Cursor チームに属し、対象リポジトリへのアクセス権を持つ人だけが閲覧・指示できる。Cloud Agents 設定の Team Followups がオンである必要がある
- 移行が要るもの: 個人のシークレット・ファイル・スキルに依存する処理は、チームまたは環境の設定へ移す
- 個人アカウントのまま動く場合: 個人のセルフホスト機・個人の環境で起動したとき、Cloud Agent の利用を個人に限っているチームのとき。Automation と API のサービスアカウントは従来どおり

- https://cursor.com/changelog/multiplayer-slack

### 3. [破壊的変更+新機能] GitHub が Copilot CLI `v1.0.122` で、組織が allow-all モードを許せる条件をサンドボックス強制ありに絞った — 組織ポリシーで allow-all を開けていても、サンドボックスなしでは使えなくなった

**要点**: GitHub が 12/7 公開の Copilot CLI 安定版 `v1.0.122` で、組織ポリシーが allow-all モードを許可できるのを「サンドボックスの強制が必須になっている場合」に限った。外部ツールは別に認可が要る。12/4 の pre-release（12-06 既報）の変更が安定版チャンネルに載った。

**詳細**:
- MCP: 設定に `workspaceIndependent: true` を書いたローカル MCP サーバーは、ワークスペースをまたいでツールを速く使える
- `/limits`: 設定した AI クレジットの上限が `/restart` のあとも残る
- 認証: Entra のサインインが期限前に拒否されたとき、次のリクエストで自動更新する。`gh auth token` が遅れてもすぐには失敗せず再試行する
- OpenTelemetry: ファイル出力の上限を `COPILOT_OTEL_FILE_EXPORTER_MAX_BYTES` で指定でき、サイズでローテーションする
- CLI フラグの削除や JSON 出力の形の変更は記載に無い。本文は WebFetch の要約で読んだ（Master）

- https://github.com/github/copilot-cli/releases/tag/v1.0.122

## カテゴリ別まとめ

### Anthropic / Claude

- [予定] **claude.ai の Sonnet 4.6 は本日外れる（再告知）** — Anthropic が本日 12/8、claude.ai の Free / Pro / Max / Ultra のモデル選択から Claude Sonnet 4.6 を外す（→ Sonnet 5.5）。API の `claude-sonnet-4-6` は Active のままで、暫定退役日は 2027-02-17 以降である
  - https://claude.com/changelog
- [予定] **Claude Enterprise の「Auto」モデル選択** — TestingCatalog によると、Anthropic が新しいチャットの最初のメッセージを読んで Opus 5.5 / Sonnet 5.5 / Haiku 5.5 と effort を自動で選ぶ「Auto」を、一部の Enterprise 組織に限った非公開ベータで試している（12/7・二次）
  - 管理者が Organization settings → Models で組織全体かカスタムロール単位でオンにする。オンにすると、ロールのモデルと effort の権限設定を上書きして3モデルとも使えるようにする。Efficient mode のロールは対象外
  - 統合版 Claude だけで動き、Cowork・Claude Code では動かない。ルーターの追加料金は無く、選ばれたモデルの通常料金がかかる
  - 一次の「Manage model access」記事（今週更新）に Auto の記述は無い
  - https://www.testingcatalog.com/anthropic-tests-auto-router-for-claude-enterprise-in-private-beta/
- [据え置き] **Claude Code と Claude の一次** — Claude Code の changelog（`2.1.337`）と npm（`stable` `2.1.332`、`latest` / `next` `2.1.337`）、API release notes（12/4）、`claude.com/changelog`（12/4）、`/news`（12/5）、`/research`（12/4）、モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5）は前日から動いていない。`claude.com/resources/articles` の 12/7 の記事は FDE の手順解説で、新機能の告知は無い
- [観測] **退役ページの Active 行数の訂正** — Master が、12-07 の記録でモデル退役ページの Active を「18行」と書いたのは誤りで、数え直すと16行だったと訂正した。本サマリーも 12-07 に「Active 18行」と転記していたので、同様に16行へ改める

### OpenAI / ChatGPT / Codex

- [予定] **Codex の未発表モデルへの振り分け** — TestingCatalog によると、Codex で GPT-6.2 Astra を選んだ一部の利用者が未発表のモデルに回されているとテスターが報告している（12/7・二次・OpenAI は未確認）。テスターは同じ作業が30〜50%速く終わるとし、「GPT-6.3 Astra」はコミュニティの推測で公式名ではない
  - https://www.testingcatalog.com/openai-routes-some-codex-users-to-gpt-6-3-astra/
- [版更新] **Codex `0.176.0-alpha.35`** — OpenAI の Codex は pre-release `0.176.0-alpha.35`（12/7）まで進んだ。安定版は `0.174.0` のまま
  - https://github.com/openai/codex/releases
- [据え置き] **OpenAI のその他の一次** — API changelog（12/4 Admin API）、ChatGPT & Codex changelog（12/4）、deprecations（先頭は 12/15 の fine-tuning 作成停止）、Deployment Safety Hub（12/2）、misalignment reports（29件）、community Announcements（12/2）は動いていない。ChatGPT release notes も 12/3 の Tax Checkup より新しい項目が見つからない

### Microsoft / Copilot Studio / M365 / GitHub

- **Copilot CLI `v1.0.122`**（ハイライト3参照）
- [廃止+破壊的変更] **GitHub の休眠リポジトリの Dependabot 停止と ARM32 終了が本日発効** — GitHub が本日 12/8、過去1年に活動（push・リポジトリ作成・アラート有効化）の無いリポジトリで Dependabot アラートを止め、既存アラートをアーカイブする。延期・撤回の告知は無い。同日に Actions のホステッドランナー（Linux・Windows）で ARM32 ジョブのサポートも終わる（Node 24 が非対応のため）
  - 止まったアラートは削除されず、push すると再開する。強制セキュリティ設定の対象・Enterprise ポリシーでアラート設定を固定した組織・GHES は対象外
  - https://github.blog/changelog/2026-11-10-dependabot-alerts-will-pause-on-inactive-repositories
- [新機能] **Link to Fabric の監視ダッシュボード** — 管理者が、Dataverse の Link to Fabric の同期状態を1画面で確かめられるようになった（Power Platform Blog・12/7・パブリックプレビュー）。対象は低遅延同期の接続だけで、Power Apps の Link data ページから開く
  - 見られるもの: テーブルごとの正常・遅延・失敗、Fabric ショートカットの可用性、自然に解消するエラーと対処が要るエラーの区別、7日分の日次スナップショット
  - レコード数はその時点の推定値で、差があっても同期の不具合とは限らない。プログラムからの取得は今後の予定
  - https://www.microsoft.com/en-us/power-platform/blog/2026/12/07/announcing-the-public-preview-of-the-link-to-fabric-monitoring-dashboard/
- [観測] **Roadmap の資格情報統制2件が Cancelled** — Roadmap が 12/7、Copilot Studio の 566997（作成者の資格情報の使用をブロック・GA 期日 August CY2026）と 566873（資格情報の過剰共有を検出して安全な共有を強制）を「記載が正確でなくなった」として取り下げた。同じ趣旨の統制は Learn の `configure-sharing-agents-embedded-maker-credentials`（11/4・既報）に既に載っている
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?id=566997
- [観測] **Cowork のモデル表の改訂** — Microsoft が `cowork-models` を 12/7 に改訂したが、ピッカーは Auto と6モデル（GPT 6.2 Sol・GPT 6.2 Astra・Claude Opus 5.5・Claude Sonnet 5.5・Claude Fable 5.2・Grok 4.7）のままで変わっていない。Auto の選び方と Auto adjust effort の説明が今回加わったのかは、前回の本文が無く特定できない
  - https://learn.microsoft.com/en-us/copilot/cowork/cowork-models
- [据え置き] **Copilot Studio・M365 の一次と github.blog** — Copilot Studio What's New、モデル表3本、課金レート表、ガイダンスハブ、非推奨一覧、M365 Copilot Release Notes（December 01）、Cowork What's New、Purview、Partner Center 12月は前日から変わっていない。Roadmap の RSS に 12/4 23:55Z より新しい起票は無い。`github.blog/changelog` は `blog.github.com` への転送で読めないままである

### Cursor / xAI / その他エージェント

- **Cursor のチームサービスアカウント化**（ハイライト2参照）
- [新機能] **Orca `v1.4.293`〜`v1.4.295`** — Stably AI が 12/6〜12/7 の版で、利用上限に達した Claude / Codex のアカウントで使えるリセットをステータスバーやアカウントカードから実行できるようにした
  - Antigravity: チャットごとに独立した ACP で動かすようにし、既存のチャットは自動で移される
  - Codex: 再接続時に大きすぎるリプレイを捨て、ダッシュで始まるプロンプトの不具合を直した
  - 対応エージェントの追加と破壊的変更の記載は無い
  - https://github.com/stablyai/orca/releases
- [予定] **Grok 4.8 の公開示唆（明日）** — xAI の Grok 4.8 は 12/9 の公開が示唆されたまま（二次・未発表）である。xAI の release notes は `docs.grok.com` に届かず確かめられない
- [据え置き] **Cursor フォーラム・Devin・TypeSafe AI・MCP ほか** — Cursor のフォーラム（11/30）、Devin（12/4）、TypeSafe AI、MCP blog（11/24）、Obsidian（12/2）、Apple Developer News（12/3）は動いていない。HF の登録8 org と `Amazon-FMR` に新しいリポジトリは無い

### Google

- [新機能] **Sheets canvas の28言語対応** — Google が、Gemini でシートのデータから対話型のミニアプリを作る Sheets canvas を、英語に加えて28言語で使えるようにした（12/7 の Workspace Updates。12/2 から段階展開・最大15日）。対象は Business / Enterprise の Standard と Plus、Google AI Pro / Ultra、Google AI Pro for Education、AI Expanded Access である
  - https://workspaceupdates.googleblog.com/
- [据え置き] **Google のその他の一次** — Gemini アプリの release notes（11/19）と `blog.google` の AI RSS（12/3）は動いていない。Gemini API changelog は `aistudio.google.com` に届かず確かめられない

### AI 業界・市場動向

- [動向] **Nvidia・OpenAI・Microsoft がエージェント相互運用のコンソーシアムを結成へ** — Bloomberg が 12/7 に報じ、Reuters が転電した。Notion も加わり、3社は他社に参加を呼びかける書簡を出した。書簡は、会話履歴・メモリー・パーソナライズはエージェントやプラットフォームの内部に留めてよいとしている。名称や仕様は一次で確認できていない
  - https://www.investing.com/news/stock-market-news/nvidia-openai-microsoft-to-form-consortium-to-make-ai-agents-interoperable-bloomberg-news-reports-5071503
- [動向] **NSA が AI による暗号研究の制限を検討** — Reuters が 12/6 に独自で報じた。NSA が検討しているのは AI 企業の社員のセキュリティ審査と、重要な研究成果の政府による事前審査である。NYT（12/3）は、NSA が OpenAI と Anthropic に暗号研究の一時停止を求めたと報じていた（12-06 既報の続報）
  - https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/
- [動向] **ChatGPT の有料利用者が1億人を超えた** — Business Insider が 12/2 に報じた。個人向けと法人向けの合計で、週間利用者は12億人とされる。2月の公表値（個人向け 5,000万人）とは集計基準が違うため伸び率の引用には向かず、一次では確認できていない
  - https://fourweekmba.com/ai-chatgpt-tops-100m-paying-subscribers-double-februarys-50m/
- [動向] **米企業の11月の削減計画の28%が AI を理由にした** — The Decoder が 12/7、Challenger, Gray & Christmas の11月レポートを報じた。AI を理由にした削減計画は 20,992人（10月 1,265人）で、総数 75,321人の28%にあたる。最大の理由は市況・経済（25,107人・33%）のままである
  - https://the-decoder.com/more-us-companies-are-blaming-ai-for-layoffs-though-economic-conditions-remain-the-top-driver/
- [据え置き] **未決案件と市場データ** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition に続報は無い。MM総研・IDC Japan の新しい公表も無く、Similarweb は 10月分（Claude 11.5%）が最新のまま

## 直近の注目予定

- **12月上旬**: Word / Excel の Plugin Registry の GA 展開が完了（MC1578590）。Agent 365 のサードパーティエージェント監視がパブリックプレビュー（MC1480873）。Cowork でブランドキットの名指しが行き渡る（MC1579701）
- **12/8（本日）**: claude.ai の Free / Pro / Max / Ultra のモデル選択から Claude Sonnet 4.6 が外れる（→ Sonnet 5.5）。GitHub が休眠リポジトリの Dependabot アラートを停止、Actions のホステッドランナーで ARM32 のサポート終了。Dataverse のエージェントユーザーが GA、M365 Copilot in Power BI が既定オン（MC1560996・MC1546429）
- **12/9**: EU / EFTA / UK の M365 Copilot で Claude モデルが既定で有効に（MC1546438）。Grok 4.8 の公開が示唆されている（二次・未発表）
- **12/9 または 12/17**: Claude projects が Team の対象組織で既定オン（記事は 12/9、release notes は 12/17。止めるには Owner が Keep disabled）
- **12/10**: さくらインターネットの「シンプルAI」提供開始（予定）
- **12/11**: OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `o3` / `o3-pro` が停止。ChatGPT の Advanced / Standard 音声モードが退役（二次）
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止。claude.ai/design の単体サイトが閉鎖
- **12/15**: OpenAI のセルフサービス fine-tuning ジョブの新規作成が全組織で停止。アンマネージドの開発者環境の削除が開始（MC1515303）
- **12月中旬**: M365 Copilot の Chat と Office のモデルの従量課金が GA（MC1557754）。eDiscovery で利用者所有の SharePoint Embedded コンテナーを選べるようになる（MC1470884）。Study and Learn の事前選択の展開が完了（MC1579695）
- **12月中（日付未公表）**: ChatGPT と Codex の利用枠が Plus・Pro・Business で1つの予算に統合（二次）
- **12/17**: Copilot Studio のワークフローのサービスプリンシパル認証が GA（MC1557509）
- **12/18**: Copilot から MAI-Code-1.1-Flash を廃止。Copilot Studio のワークフローの共同所有者への共有が GA（MC1575196）
- **12/23**: Codex の GPT-5.6 Sol / Terra のスレッドを自動で切り替え開始。Copilot Studio の GPT Chat Latest (Oct 2026) が延長なしで退役
- **12月下旬**: SharePoint の Agent Access Heatmap の GA 展開が完了（MC1577171）
- **12/25〜12/31**: Search の旧 Connector Analytics が退役（MC1575960）
- **12/30**: Copilot code review の課金先の既定が組織に変わる（Business / Enterprise）
- **12/31**: Claude Security の無償クレジットの対象期間が終了。Copilot の Fable 5 系の ZDR 例外が終了。MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01**: Anthropic の新しい開示期限（高・重大度30日）が適用開始
- **2027-01-03**: Copilot デスクトップアプリのアプリ内ブラウズの既定オンに備える期限（MC1560922）
- **2027-01-05**: Dataverse のプラグイントレースログの3列の制限が段階適用開始（MC1577303）
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027年1月**: Anthropic が次のフロンティアモデルの事前学習を始める予定（二次）。Power BI の MCP サーバーエンドポイントが既定オン（MC1579699）。Purview DLP の Copilot Studio エージェント向けがプレビュー（Roadmap 582697）。Work IQ API の Copilot コネクタ対応が展開（MC1538999）
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15**: Copilot Studio の標準ハーネスで Claude Sonnet 4.6 が退役（延長あり）。Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限。アンマネージドの開発者環境が完全削除（MC1515303）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` / 旧 4o 系の音声・リアルタイムモデルが停止
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了（二次）
- **2027-01-31**: Power Platform 環境の保持ポリシーを設定する期限（MC1575771）。Purview の DSPM classic・DSPM for AI classic が退役（MC1481315）
- **2027-02-01**: OpenAI `gpt-5.5-cyber-preview` が停止。ChatGPT Sites の超過課金開始。Google Workspace で外部 AI エージェントの MCP 利用の強制が開始
- **2027-02-05**: Power Apps の Test Studio でテストを作成・編集できなくなる（MC1582700）
- **2027年2月**: VS Code の Copilot から Local harness を削除
- **2027-02-10**: Claude Meetings の成果物の無料期間が終了。OpenAI `gpt-image-2` が停止
- **2027-02-15**: Copilot Studio の Microsoft Copilot ハーネスで Claude Opus 4.8・Opus 5・Sonnet 4.6・Sonnet 5 が退役
- **2027-02-26**: OpenAI `whisper-1` ほか転写系と `/v1/audio/translations` が停止
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に。Gems 廃止（Business / Enterprise、以降）
- **2027-03-05**: Test Studio でテストを実行できなくなる（MC1582700）
- **2027-03-08**: Fable 5.2 ローンチ特典のリセットが失効
- **2027年3月**: Agent 365 のサードパーティエージェント監視が GA（MC1480873）
- **2027-03-30**: MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31**: プラグイントレースログの列制限が全面適用（MC1577303）。Copilot in 30 の試用オファーと M365 E7 AI Activation Offer が終了
- **2027-04-01**: OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止。Google Workspace API の Scaled 枠の課金開始
- **2027-04-02**: Power Apps の Test Studio が提供終了（MC1582700）
- **2027-05-17**: GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍に
- **2027-06-01**: OpenAI `gpt-realtime-2` / `gpt-live-1` が停止。キャンバスアプリのモダンテーブルコントロールが使えなくなる（MC1575863）
- **2027年6月**: Purview DLP の Copilot Studio エージェント向けが GA（Roadmap 582697）
- **2027年上半期**: Anthropic と OpenAI が自社システムの耐量子暗号への移行を終える目標（重要システムはそれより前）

## 改善メモ

- 新規提案・障害の変化: 3ソースとも無し
- 継続提案の最多: Master B-088（Gemini API changelog の URL 差し替え、35回目）、Copilot B-080（Cowork の Learn ページの恒久リダイレクト、39回目）、industry B-048（Gemini 一次 URL、36回目）
- 記録訂正: 12-07 の本サマリーで「モデル退役ページ（Active 18行）」と書いたのは、Master の 12-07 の誤記をそのまま転記したもの。正しくは16行
- ソース間の差: GitHub の Dependabot 停止・ARM32 終了の発効を industry は本日のハイライト1にしたが、注目予定で既報の期日のため、本サマリーは発効当日の `[廃止+破壊的変更]` としてカテゴリに置いた
- ソース間の差: Cursor・Copilot CLI・Test Studio はいずれも1ソースのみが扱っており、重複・矛盾は無い

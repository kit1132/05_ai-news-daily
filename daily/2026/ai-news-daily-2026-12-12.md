# AI News Daily Summary — 2026-12-12

## 今日のハイライト

### 1. [廃止] Anthropic が Claude Cowork の Dispatch を全プランで退役させた — スマホからの依頼はクラウドの Cowork に移り、Dispatch の記憶と会話は自分で保存しないと消える

**要点**: Anthropic が 12/11、Dispatch を Individual / Team / Enterprise の全プランで退役させた。メッセージは送れず、Dispatch で作った定期タスクも PC で動かない。記憶・会話・タスク一覧は自動では移らず、保存できるのは退役通知から少なくとも30日間に限られる。

**詳細**:
- 代わり: Cowork がクラウドで動くようになり、Web・Desktop・モバイルからタスクを始めて確認できる。対象プランでは Projects（beta）も使える
- 保存の方法: Dispatch を使っていた PC の Claude Desktop で Settings > Desktop app を開く。全プランで記憶・会話・タスク一覧をダウンロードでき、Pro / Max / Ultra では非公開のプロジェクトへコピーもできる（組織が許可している場合）
- 保存期限: 退役通知から少なくとも30日。**2027-01-10 ごろ**以降は保存の手段が消えうる

- https://claude.com/changelog/dispatch-is-now-retired

### 2. [破壊的変更+新機能] Claude Code `2.1.345` が、auto mode でサンドボックス内の Bash も審査し、managed の `sandbox` の不正値を効かせるようにした — 無人実行と管理設定が黙って止まりうる

**要点**: Anthropic が 12/10 に出した `2.1.345` で、`sandbox.autoAllowBashIfSandboxed` ではサンドボックス内の Bash が承認されなくなった。managed settings の `sandbox` の不正値も無視されず、コマンド制限や起動停止を起こす。「サンドボックス内なら自動で通る」「壊れた設定は捨てられる」前提が外れた。

**詳細**:
- 版の位置: changelog の最上位は `2.1.345`。npm は `latest` が `2.1.341` のまま、`next` が `2.1.346`、`stable` が `2.1.332`
- 非互換の変更:
  - auto mode: `Bash` 全体への ask ルールがサンドボックス内にも効く。スキル・コマンド・エージェントのフックによる承認は無視する（設定とプラグインのフックは承認できる）
  - managed の `sandbox` 設定: 2.1.283 以降の不正値が効くようになった。多くは `claude doctor` で一覧できる
  - Workforce Identity: 管理者は利用者が更新する前に、末尾が `/gateway-sign-in/callback` のリダイレクト先を IdP に登録しないとサインインできない
  - macOS の管理プロファイル: `Settings` の下の `cleanupPeriodDays` と `desktopSessionCleanupPeriodDays` は再び無視される。`Settings` の外に置く
  - セルフホストランナー: git ラッパー・`--base-dir`・`--hooks-dir` などで破壊的変更が5件ある
- 管理設定の追加: `permissions.webFetchAllowRulesSkipAsk`（許可サイトは確認なしで取得）、`sandbox.allowManagedExcludedCommandsOnly`（サンドボックスから外すコマンドを管理者だけが決める）
- その他: `/login` に Vertex AI の Workforce Identity と Foundry の Entra ID。暗号解読と判定されたメッセージは Fable 5.2→5.1、Opus 5.5→Opus 5 へ自動で切り替わる。`/release-notes` は `/changelog` に改名し、Claude Tag（Slack）が Team・Enterprise で GA。Node.js 18 / 20 で `npm install` すると6月の `2.1.197` が入る不具合を直した

- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://code.claude.com/docs/en/changelog
- https://registry.npmjs.org/@anthropic-ai/claude-code

### 3. [破壊的変更+新機能] Microsoft が Copilot Code を GA にし、12月中旬から Frontier の外へ展開する — ローカルプラグインはプラグインポリシーを先に設定しないと止まる

**要点**: Message Center MC1587361（12/10）によると、Copilot Code は Frontier 限定から、スペンディングポリシーで有効にされた M365 Copilot 利用者へ広がる。実行場所と Sandbox の設定は Microsoft Copilot の管理者制御へ移り、ローカルプラグインは別のプラグインポリシーが前提になる。

**詳細**:
- 展開: Standard Release は2026年12月中旬、Deferred Release は2027年1月中旬から段階展開（Roadmap 571887）
- 対象: M365 Copilot ライセンスを持ち、該当するスペンディングポリシーで Copilot Code を有効にされた利用者
- 管理者制御: 実行場所・ローカルセッションでの自動承認・Sandbox の設定が Microsoft Copilot の制御になる
- Work IQ: クラウドのセッションでは既定で有効。ローカルセッションから組織データへ触れさせるには、グローバル管理者の追加の同意が要る
- ローカルプラグイン: 移行前にプラグインポリシーを設定しないと、既存の機能が中断する可能性がある

- https://mc.merill.net/message/MC1587361

## カテゴリ別まとめ

### Anthropic / Claude

- **Dispatch の退役**（ハイライト1参照）
- **Claude Code `2.1.345`**（ハイライト2参照）
- [セキュリティ] **Risk Report の更新** — Anthropic が8月の Risk Report を2点更新し、AI R&D の自動化のリスクを「低」から「不確実」に引き上げ、ミスアライメントの壊滅的リスクを「低」のまま上向きに改めた。
  - 理由: 社内の最良モデル「Model 7」が8月の対象モデルより大幅に高性能で、評価に自信を持ちにくくなった。どのフロンティア開発者も最も高度な攻撃者から重みを守れる水準のセキュリティを持たないことも挙げた
  - 対策: 次のフロンティアモデルの事前学習を1月まで遅らせ、満足できなければさらに延ばす。最も高性能なモデルの学習・実行に、重みを盗みにくくした計算クラスターを必須にし始めた。既存モデルの事後学習は続ける
  - 次の完全な Risk Report は数か月以内に出す予定
  - https://www.anthropic.com/news/risk-report-updates
  - https://the-decoder.com/anthropic-raises-automated-ai-research-risk-to-uncertain-after-internal-model-7-crosses-warning-threshold/
- [仕様] **ステータスページの稼働率** — Anthropic が 12/11、Claude のステータスページの稼働率を、障害の掲載ではなく5分ごとの成功リクエストの割合で計算する方式に改めた。API のモデルクラスごと・claude.ai・Claude Code で別に出し、529 などのサーバーエラーは失敗に数え、429 を含む 4xx は除く。SLA は変わらない。https://claude.com/changelog/status-page-uptime-from-requests
- [仕様] **Message Batch の OpenTelemetry スパン** — Anthropic が、Message Batch の処理時に各リクエストの `anthropic.messages.create` スパンを出すようにした（12/10）。Full content ではプロンプトと応答を含むので、止めるには作成リクエストに sampled フラグを外した `traceparent` ヘッダーを付ける。https://platform.claude.com/docs/en/release-notes/overview
- [新機能] **アーティファクト招待の受け先** — Anthropic が、アーティファクトの招待を招待先とは別のメールアドレスの既存の Claude アカウントで受けられるようにした（12/10）。所有者が Pro / Max / Ultra の場合に限り、会社のドメイン制限は引き続き効く。https://claude.com/changelog/accept-artifact-invites-existing-account
- [動向] **未公開の Model 7** — TestingCatalog によると、Anthropic Institute の working paper が Model 7 の AECI を 186.32（12/4 時点・社内提供は 11/10 から）と書いた。同じ論文で Model 6 は 183.59、Model 5 は 179.99 で、公開予定は書かれていない（二次）。https://www.testingcatalog.com/anthropic-paper-names-unreleased-model-7-at-186-aeci/
- [動向] **防御側向けの連載** — Anthropic のサイバーセキュリティ責任者が、AI を使った攻撃への備えをまとめた連載の初回を出した（12/11）。Claude Mythos Preview が既知の Firefox の脆弱性で 72.4% の試行で動く攻撃コードを作った（Opus 4.6 は1%未満）と再掲している。https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition
- [据え置き] **退役一覧と Privacy Center** — モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5、Active 16行）と Privacy Center（最終更新 12/10）は動いていない。Claude Duet の一般提供は 12/11 の本サマリーで既報。

### OpenAI / ChatGPT / Codex

- [セキュリティ+新機能] **GPT-6.3 Astra** — OpenAI が 12/11、GPT-6.3 Astra を API（Responses / Chat Completions）と ChatGPT・Codex で公開した。単価は GPT-6.2 Astra と同額で、system card はサイバーを Critical と判定し、サイバーの拒否を減らすのは承認済みの小さな集団に限る。
  - 料金（100万トークン・Standard）: 入力 $8・キャッシュ $0.40・出力 $40。272K 超の入力は $16 / $60。Batch は半額、Fast は2倍。データレジデンシーと FedRAMP は両方使っても合計10%増
  - 仕様: コンテキスト 1,050,000（入力最大 922,000）・出力最大 128,000。カットオフ 2026-05-18
  - 新機能: persistent reasoning（ベータ・1ターン最長24時間）、動画を読むツール `video_read`、Responses API で音声を文字起こしせずに渡せる
  - Preparedness: Cybersecurity は Critical（Chrome レンダラーの任意コード実行 pass@1 が 90.0%、6.2 Astra は 60.0%）。Biological and Chemical と AI Self-Improvement は High
  - 挙動: 止められたときに粘り、許可が要る場面で確認せずに進みやすくなった。害のない生物学の質問を不必要に拒まない割合は 92.0% から 70.1% に下がった
  - ChatGPT / Codex: Plus・Pro・Business・Enterprise・Edu へ段階展開。Plus・Pro では保存済みの 6.2 Astra 選択が 6.3 に置き換わることがある。Codex は `codex -m gpt-6.3-astra` で選べ、既定コンテキストは 272,000。6.2 Astra の廃止告知は出ていない
  - https://developers.openai.com/api/docs/models/gpt-6.3-astra
  - https://deploymentsafety.openai.com/gpt-6-3-astra
  - https://developers.openai.com/api/docs/pricing
- [新機能] **Codex CLI `0.177.0`** — OpenAI が 12/11、Cloud の `/plugins` から入れた ChatGPT プラグインを補完でメンションでき、管理ゲートウェイ経由で OpenTelemetry を既存の認証情報で送れるようにした。会話・サイドチャット・Command Center のタスクを状態を保ったまま切り替えられ、Vim モードの回数指定も使える。https://github.com/openai/codex/releases
- [新機能] **Codex アプリ `26.1209`** — OpenAI が 12/10、プロジェクトをまとめて畳む操作と、Code Review のサイドバーでの最近の PR の切り替えを加えた。ChatGPT for iOS `1.2026.336` では Cloud タスクの応答の読み上げができる。https://learn.chatgpt.com/docs/changelog?date=2026-12-10
- [動向] **ChatGPT・Codex の電力と水** — OpenAI が、1リクエストあたりの電力を中央値 0.33Wh・平均 2.9Wh と公表した（2026年7月のリクエストの0.1%を無作為抽出）。冷却水は中央値 0.002mL・平均 0.97mL で、平均が中央値の約9倍と少数の重いリクエストが負荷を押し上げている。https://the-decoder.com/openais-first-usage-figures-show-that-a-tiny-slice-of-heavy-users-is-driving-ais-real-resource-load/
- [予定] **ChatGPT の「Persistent」推論** — TestingCatalog によると、OpenAI が ChatGPT に推論の新しい選択肢「Persistent」を加えようとしている（12/11・二次・未発表）。https://www.testingcatalog.com/openai-is-adding-new-persistent-reasoning-effort-to-chatgpt/
- [据え置き] **OpenAI の定点** — API の deprecations（先頭は 12/15 のセルフサービス fine-tuning）、community Announcements（12/2）、misalignment reports（最新 12/9）は動いていない。

### Microsoft / M365 Copilot / Copilot Studio / GitHub

- **Copilot Code の GA**（ハイライト3参照）
- [新機能] **Copilot コネクタの一括ブロック** — 管理者が、全エージェント・プラグインを止めて使うコネクタだけをオンにできるようになった（TC のコネクタ月次・12/10）。全体の on/off は Microsoft 製コネクタにも掛かるようになり、後から出るコネクタも同じ設定に従う。
  - 段階展開: テナント全体のステージング境界と、コネクタごとの可視性・限定展開を設定できる
  - ネットワーク: フェデレーテッドコネクタの MCP ツールは公開済みの固定の送信元 IP を使い、MCP サーバー URL のパラメーター化にも対応した
  - 新コネクタ: ServiceNow ITSM と法務17件・ソフトウェア5件が GA。Salesforce プラグインはパブリックプレビューで、GA は2027年1月予定（Roadmap 583107）
  - https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/microsoft-copilot-connectors-update-november-2026/ba-p/4580344
- [新機能] **SharePoint の Copilot の個人用スキル** — 利用者が Copilot in SharePoint で個人用スキルを作り、サイトや OneDrive をまたいで使えるようになった（Roadmap 567668 / 567669・12/11 Launched）。スキルは OneDrive に Markdown として保存され、エンタープライズストアのプラグイン（スキル・MCP サーバー）も動く。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=567668
- [新機能] **Purview DLP の管理単位対応** — 管理者が、Copilot・Copilot Chat・Cowork の DLP ポリシーの管理を管理単位の範囲で委任できるようになった（Roadmap 575287・12/11 Launched）。テナント全体のポリシーはそのまま掛かる。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=575287
- [新機能] **利用状況レポートの日単位エクスポート** — 管理者が、Copilot と Copilot Chat の利用状況レポートで直近7日のうち1日分のユーザー別データを CSV に出せるようになる（MC1587349・12月中旬展開）。Graph の API でも日付を指定して取れる。https://mc.merill.net/message/MC1587349
- [破壊的変更+新機能] **Copilot CLI `v1.0.125`** — GitHub が 12/11 の安定版で、GitHub App のインストールトークンでのテレメトリーを既定でオンにし、オプトアウトを `--disable-client-telemetry` に変えた。
  - 認証済みのリモートクライアントが既定で CLI のホストにセッションを作れる（既存のオプトアウトは有効）
  - 読み取り専用シェルの自動承認を厳しくし、heredoc・`case`・行継続などは確認を通る
  - リポジトリのプラグインやプロジェクトのエージェントの MCP サーバーは、保存済みの MCP の秘密情報を読めなくなった
  - https://github.com/github/copilot-cli/releases
- [予定] **Power Automate デスクトップの computer use アクション** — 作成者が「Invoke computer use」で UI 操作を AI モデルに任せられるようになる（Roadmap 582056・プレビュー2027年1月、GA 4月）。モデルは自前の Foundry デプロイの GPT-5.6〜6.2 系か OpenAI 互換エンドポイントで、ライセンス料金は増えずモデルの費用は利用者が負う。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=582056
- [予定] **D365 財務・運用への Copilot Chat** — 利用者が Dynamics 365 の財務・運用アプリの中で Copilot Chat に質問できるようになる（Roadmap 582070・プレビュー12月、GA 2027年7月）。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=582070
- [予定] **AI in SharePoint の政府クラウド** — 自然言語でサイトやリストを作る AI in SharePoint が、GCC は2027年1月、GCC High は2月に GA になる予定である（Roadmap 583086 / 583087）。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=583086
- [予定] **環境をまたぐコメント移行の終了日延期** — Microsoft が、コメントのインポート・エクスポートの終了日を 12/31 から 2027-01-11 に延ばした（MC1586949・12/10 更新）。環境内のコメントは引き続き使える。https://mc.merill.net/message/MC1586949
- [予定] **音声会話の言語設定の延期** — Copilot の音声会話の言語設定の展開開始が12月上旬から中旬に延び、12月下旬に終える予定になった（MC1575962）。https://mc.merill.net/message/MC1575962
- [動向] **ガイダンスハブの December 2026 節** — Copilot Studio で人事業務を変えた LTM の事例が追加された（12/11）。記事の新設・改訂は無い。https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/whats-new
- [据え置き] **Microsoft の他の定点** — Copilot Studio What's New、課金ページ、非推奨一覧、Cowork の各ページ、M365 Copilot Release Notes（December 01）は前日から変わっていない。`github.blog/changelog` は引き続き読めない（01 B-096）。

### Google

- [料金+新機能] **Gemini Transcribe 1 / Transcribe Live 1** — Google が音声の文字起こしモデル2種を Gemini API・AI Studio・Gemini for business で出した（12/10）。Gemini 3.5 Transcribe の後継で、単価は前モデルより下がった。
  - Transcribe 1: 1,000分あたり $3.20（前モデル比36%減）。最長8時間、話者分離は最大8人、93言語、語誤り率 2.18%
  - Transcribe Live 1: 1,000分あたり $6.40（同29%減）。8kHz の電話音声を含むリアルタイム処理、88言語、語誤り率 4.00%→2.58%
  - 共通: 1リクエストに最大1,000語の専門用語を渡せる。プレビューか GA かは記事に無い
  - https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/
  - https://the-decoder.com/google-releases-gemini-transcribe-1-and-gemini-transcribe-live-1-with-lower-prices-and-fewer-errors/
- [予定] **Antigravity の利用枠リセットボタン** — TestingCatalog によると、Google が Antigravity に貯めた利用枠のリセットを使うボタンを用意している（12/11・二次・未発表）。https://www.testingcatalog.com/google-prepares-reset-button-for-antigravity-banked-resets/
- [据え置き] **Google の定点** — Gemini アプリの release notes（11/19）は動いていない。Gemini API changelog は引き続き到達できない（01 B-088）。

### Cursor / Orca / その他ツール

- [新機能] **Devin のプラグイン自動更新** — Cognition が、公式マーケットプレイスから入れたプラグインを既定で最新版に追従させるようにした（12/10）。インストール時に版を固定でき、Enterprise の管理者は Bot の共有を管理者だけに制限できる。https://docs.devin.ai/release-notes/overview
- [新機能] **Orca `v1.4.305`** — Stably AI が 12/11、Windows の C:\ にあるプロジェクトのエージェント・端末・フックを WSL のディストロで動かせるようにした。遅い SSH 先向けの予測ローカルエコー（既定オフ）も加えた。https://github.com/stablyai/orca/releases
- [予定] **Grok Bot の共同編集 Projects** — TestingCatalog によると、SpaceXSI が Grok Bot で共同編集の Projects を試している（12/11・二次・未発表）。
- [据え置き] **Cursor と TypeSafe AI** — Cursor の changelog（12/7）とフォーラム（11/30）、TypeSafe AI は動いていない。

### AI 業界・市場動向

- [据え置き] **未決案件** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition、NSA の暗号研究制限に続報は無い。Similarweb の生成 AI トラフィックシェアは10月分（Claude 11.5%）が最新のまま。

## 直近の注目予定

- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止 ／ Claude Design の単体サイトが閉鎖 ／ Gemini 業務エージェントで OpenAI モデルの試験提供が始まる
- **12/15**: OpenAI のセルフサービス fine-tuning の新規ジョブ作成が停止 ／ アンマネージドの開発者環境の削除開始（MC1515303） ／ Frontier で Cowork のブラウザー利用が既定オン（MC1585902） ／ Meta Muse Ember 1.1 の無料期間終了
- **12月中旬**: Copilot Code の Standard Release 展開開始（MC1587361） ／ 利用状況レポートの日単位エクスポート ／ Chat と Office のモデルの従量課金が GA（MC1557754）
- **12/17**: Claude Desktop が `chatTabEnabled` など4設定を受け付けなくなる ／ Copilot Studio のワークフローのサービスプリンシパル認証が GA ／ Claude Duet のウェビナー ／ Claude projects が Team の対象組織で既定オン（記事は 12/9、release notes は 12/17）
- **12/18**: Copilot から MAI-Code-1.1-Flash を廃止
- **12/23**: Codex の GPT-5.6 Sol / Terra のスレッドを自動切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12/30**: Copilot code review の課金先の既定が組織に変わる
- **12/31**: App Builder エージェントと vibe.powerapps.com が退役 ／ Copilot の Fable 5 系の ZDR 例外が終了 ／ Claude Security の無償クレジット期間が終了
- **2027-01-04**: Dynamics 365 のエージェントの新しいクレジット課金の第1段階
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-09**: Google AI Ultra の他社コーディングエージェント向け試験提供が終了
- **2027-01-10 ごろ以降**: Dispatch のデータを保存する手段が消えうる（退役通知から少なくとも30日）
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` が停止 ／ 環境をまたぐコメントのインポート・エクスポートが終了
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15**: Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役
- **2027年1月中旬**: Copilot Code の Deferred Release 展開開始
- **2027年1月**: Anthropic が次のフロンティアモデルの事前学習を始める予定（満足できなければ延期）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` 系が停止 ／ 2027-01-21 に全世界で Cowork のブラウザー利用が既定オン
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-02-01**: OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027-02-10**: OpenAI `gpt-image-2` が停止
- **2027-02-15**: Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-26**: OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-02-28**: FedRAMP と延期承認済み Enterprise のカスタム GPT が退役
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の6倍になる
- **2027-04-01**: OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始

## 改善メモ

- 01 Master: 新規提案・障害の変化なし（最多は B-088 Gemini API changelog 未到達、39回目）
- 02 Copilot: 新規提案・障害の変化なし。継続提案8件（最多 B-080、43回目）。B-086 に Message Center の新着の実例を追加
- 03 industry: 新規提案・障害の変化なし。継続提案8件（最多 B-048 Gemini 一次 URL、40回目）。見送り候補は B-007・B-023・B-036
- ソース間の割れ: GPT-6.3 Astra を 01 は [セキュリティ+新機能]、03 は [料金+新機能] としていた。単価が 6.2 Astra と同額で、system card の Critical 判定が新しい開示のため、本サマリーは [セキュリティ+新機能] を採った。Risk Report の更新は 01 が 12/10・[セキュリティ]、03 が 12/11・[動向] で、日付と「Model 7 が警戒しきい値を超えた」（03）の表現が一次で割れていないか要確認。本サマリーは安全性評価として [セキュリティ] を採った。Gemini Transcribe は 01 が [新機能]（TestingCatalog 経由・料金は推定）、03 が [料金+新機能] で、単価が前モデルから下がったため、本サマリーは 03 の [料金+新機能] を採った
- 03 はハイライト3に Claude Duet の一般提供を置いたが、12/11 の 01 と本サマリーで既報のため、本日はハイライトから外した

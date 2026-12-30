# AI News Daily Summary — 2026-12-31

## 今日のハイライト

### 1. [廃止] Google のコーディングエージェント「Jules」が本日で終わる — コードは GitHub に残るが、設定と作業履歴は自動では引き継がれない

**要点**: Google が、GitHub のリポジトリを預けて作業させる AI「Jules」を 12/31 に終了する。10/29 に予告され、11/11 からは閲覧だけになっていた。Google のコーディングエージェントは Antigravity に一本化され、Jules を前提にした自動化は動かなくなる。

**詳細**: 本サマリーでは初めて載せる（二次のみ。公式の変更履歴 `jules.google/docs/changelog` は一次未読）。
- 残るもの: コード、ブランチ、プルリクエスト。いずれも GitHub 側にある
- 書き出しの対象: アカウントの設定、環境変数、定期実行、接続したリポジトリ、記憶、セットアップスクリプト、過去のセッション。公式の CLI（`@google/jules`）を使う
- 自動の引き継ぎ: Antigravity へ記憶を移すという記載は無い
- 分かっていないこと: 閲覧だけの期間や終了後に書き出せるか。二次情報でも説明が割れている

- https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to
- https://machineherald.io/article/2026-12/20-google-will-shut-down-jules-its-ai-coding-agent-on-december-31-as-it-consolidates-around-antigravity/

### 2. [破壊的変更] Mac 版 Office は、古い更新ツールのままだと2月から更新が止まる — 1/31 までに Microsoft AutoUpdate を 4.87 以降にする必要がある

**要点**: Microsoft AutoUpdate 4.86 以前を使う Mac では、2027-02-01 以降、Office などのアプリがセキュリティ修正を含む更新を受け取れなくなる。更新で届く Copilot の新機能も入らない。放っておいても更新され続ける、という前提が2月に切れる。

**詳細**: 根拠は MC1610553（12/30 01:47Z）。
- 期限: 2027-01-31 までに 4.87 以降を入れる。過ぎた場合も、AutoUpdate を入れ直せば更新は再開する
- 原因: Apple が、インストーラーの署名に使う証明書の発行元を終了する
- 対象外: Mac App Store だけで更新しているアプリと、iPhone・iPad のアプリ

- https://mc.merill.net/message/MC1610553

### 3. [セキュリティ] Vite の開発サーバーの穴から、Claude Code や Codex のログイン情報が盗まれている — 更新しても、入り込まれた後の裏口は消えない

**要点**: Web 開発ツール Vite の CVE-2026-140097（CVSS 9.1）を突く攻撃が、12月に相次いで報告された。開発サーバーをネットワークに公開していると、認証なしで PC 上のコードを実行される。手元の開発環境を一時的に見せるだけの操作が、AI ツールの乗っ取りにつながる。

**詳細**: 欠陥と修正版は公式の告知（11/10）、12月の攻撃は検索結果の抜粋による（攻撃の報告は一次未読）。
- 当たる条件: `--host` か `server.host` で公開した開発サーバー。Vite で作った本番サイトは対象外
- 修正版: 8.3.7、8.2.5、8.1.7、7.3.8、6.4.6 と `vite-plus` 1.5.1。4系と5系に修正版は無い
- 盗まれるもの: Lupovis の報告では、Claude Code・Codex・Antigravity・Gemini CLI のログイン情報
- 残る影響: 裏口を仕込まれたサーバーは、Vite を更新しても元に戻らない
- 公的な警告: 米 CISA が 12/11 に、悪用が確認された脆弱性の一覧へ加えた

- https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7
- https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html
- https://csoonline.com/article/4260355/hackers-exploit-vite-flaw-to-steal-claude-code-codex-and-antigravity-credentials.html

### 4. [仕様] Copilot Studio の認定試験 AB-620 から「トピックの構成」が消えた — 配点の半分以上は、スキルやワークフローを含む「計画と構成」になった

**要点**: Copilot Studio の開発者向け試験 AB-620 の範囲が 12/18 に大きく変わった。トピックの構成、社内ナレッジへの接続、Azure との統合の3項目が外れ、スキルの作成や、エージェントの指示とメモリの設定が加わった。トピック中心で作った教材は、今の範囲と合わない。

**詳細**: 根拠は Learn の学習ガイド（12/22 23:32Z 更新）。合格点は700点である。
- 今の配点: 計画と構成が50〜55%、統合と拡張が20〜25%、テストと管理が25〜30%。統合と拡張だけが下がった
- 加わった項目: スキルの作成とアップロード、エージェントの指示・安全性・メモリ・モデルの設定
- 変わった項目: 「エージェントフローの作成と監視」が「ワークフローの作成と構成」になった。Foundry IQ と Fabric IQ への接続も範囲に入っている
- 残る前提知識: 受験者像には、トピックの基本的な設定経験が引き続き書かれている
- 日本語版: 試験は英語版が先に変わり、翻訳版は約8週間後が目安とされる。学習ガイドの日本語版は、すでに新しい範囲を載せている

- https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-620
- https://learn.microsoft.com/ja-jp/credentials/certifications/resources/study-guides/ab-620

### 5. [新機能] Power Pages のクライアント API が GA した — 画面の HTML が変わっても、スクリプトが止まりにくくなる

**要点**: Power Pages の独自スクリプトから、フォームや一覧を名前で操作できる公式の API（`$pages`）が GA になった。これまでは HTML 上の位置で項目を探す書き方が多く、構造が変わるとエラーも出さずに動かなくなることがあった。ページから Copilot Studio のエージェントに文脈を渡すこともできる。

**詳細**: 根拠は Power Platform ブログ（12/30 06:25Z）。
- 書き換えが要る箇所: プレビューで使っていた `Microsoft.Dynamic365.Portal.onPagesClientApiReady` は非推奨になり、将来のリリースで削除される。新しい名前は `Microsoft.PowerPages.onPagesClientApiReady`
- フォームと一覧: 独自の入力チェックとエラー文を加えられる。新しい形式の一覧では、行や列の見た目も変えられる
- データの操作: Dataverse のファイルと画像の送受信、関連レコードの紐付けに対応する
- 処理の呼び出し: `$pages.ajax` でサーバーロジックとクラウドフローを呼べる。CSRF トークンは自動で付く
- 権限: 変わるのはブラウザー側の表示だけで、データの保護は引き続きテーブルのアクセス許可で行う

- https://www.microsoft.com/en-us/power-platform/blog/power-pages/customize-power-pages-with-client-api-generally-available/
- https://learn.microsoft.com/en-us/power-pages/configure/client-api/

## カテゴリ別まとめ

### Anthropic / Claude

- [セキュリティ] **Anthropic への侵入の試み** — Anthropic が自社システムへの侵入の試みを見つけて防いだと、Reuters が 12/30 に関係者の話として報じた。手口は Google の件（12/30 既報）と似ているという（二次のみ。Anthropic の公式発表は見つかっていない）
  - 影響が無かったとされるもの: ソースコード、顧客と従業員のデータ、モデル、モデルの重み
  - 分かっていないこと: Google への侵入者と同一かどうか。Reuters も確認できていない
  - https://live.euronext.com/en/financial-news/exclusive-anthropic-saw-unsuccessful-hacking-attempts-around-same-time-google-ai
- [仕様] **Claude Opus 5.6 をデータ保持ゼロで使える条件** — Anthropic のヘルプが、データ保持ゼロの対象企業でも Opus 5.6 の用途を限ると説明している
  - 使える用途: 社内での利用と、利用者が Claude に直接指示を出せない製品。資格の確認と条件への同意が要る
  - それ以外の企業: 30日保持を受け入れて 5.6 を使うか、データ保持ゼロのまま Opus 5.5 以前を使う
  - 別の道: 保持データを自社のクラウドに置く「Enterprise Frontier Safeguards」（公開ベータ）。Microsoft Foundry は未対応で、医療情報の契約（BAA）の対象外である
  - https://support.claude.com/en/articles/15425695-covered-models
  - https://the-decoder.com/anthropic-limits-zero-data-retention-for-businesses-using-claude-opus-5-6/
- [セキュリティ] **Claude が書いた暗号の研究ノートの検証** — Symbolic Software が、Anthropic の公開した222件を調べ、「証明済み」の表示が実際の安全を保証していなかったと指摘した（GIGAZINE の記事による。一次未読）
  - 例: 処理時間から秘密が漏れないと証明されたコードが、Apple M2 と AMD Zen 5 の実機では漏れた
  - 原因: 証明の対象が理想化したモデルで、実際のコードや CPU と食い違っていた
  - https://gigazine.net/news/20261230-anthropic-crypto-dump/
  - https://symbolic.software/blog/2026-12-23-anthropic-crypto-dump/
- [据え置き] **Anthropic の定点** — Claude Code（`2.1.358`。npm の `stable` は `2.1.352`）、Claude Platform のリリースノート（12/22）、モデル退役一覧、料金、`/news`（12/21）、`/research`（12/23）、Claude の changelog（12/22）は動いていない
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
  - https://platform.claude.com/docs/en/release-notes/overview

### OpenAI / Codex / ChatGPT

- [料金] **ChatGPT と Codex の利用枠の再リセット** — OpenAI の Thibault Sottiaux 氏が 12/30 10:37 JST ごろに利用枠をリセットし、「しばらくは最後」と X に書いたと、複数の記事が伝えた（12/30 既報の続き。二次のみ。記事の本文と投稿は未読）
  - 対象: 投稿は、プランも上限の種類も示していないという。自分の枠が戻ったかは、使用状況の画面でしか分からない
  - 回数: 何回目かの数え方は、記事によって割れている
  - https://www.notebookcheck.net/ChatGPT-limits-reset-again-OpenAI-calls-it-the-last-for-now.1490896.0.html （URL 未確認）
  - https://gpt-resets.com/ （URL 未確認）
- [据え置き] **OpenAI の定点** — Codex CLI（安定版 `0.180.0`、pre-release `0.181.0-alpha.34`）、ニュース（12/23）、ChatGPT のリリースノート（12/23）、API changelog（12/21）、deprecations（モデル表27行・Feature 表2行）、料金は動いていない
  - https://developers.openai.com/api/docs/deprecations

### Copilot Studio / Power Platform / Microsoft

- **Mac 版 Office の更新停止**（ハイライト2参照）
- **AB-620 の範囲変更**（ハイライト4参照）
- **Power Pages のクライアント API の GA**（ハイライト5参照）
- [廃止] **App Builder と Vibe の退役** — App Builder エージェントと vibe.powerapps.com が本日 12/31 に退役し、未移行のアプリは以後開けなくなる（MC1505609・既報）
  - 自動移行: アプリの「Migrate app」から Copilot Cowork へ移す。Copilot のライセンスと Copilot Credits が要る
  - 手動移行: ソースコードをダウンロードしておき、Cowork か Copilot Studio のアプリ機能で作り直す
  - https://mc.merill.net/message/MC1505609
  - https://learn.microsoft.com/en-us/copilot/manage/app-builder-migration
- [新機能] **Power Apps の画面生成で使う GitHub のモデル** — モデル駆動型アプリの生成ページを作るとき、GitHub アカウントをつなぐと追加の AI モデルを選べる（プレビュー）。使った分は GitHub に課金され、プロンプトとアプリの情報も GitHub に送られて保存される
  - 適用される条件: 接続したアカウントに応じて、GitHub のプライバシーステートメントか、組織向けのデータ保護契約（DPA）が適用される
  - 地域: ブラウザーでの生成は米国・英国・オーストラリア・シンガポールの環境に限られ、日本は入っていない。日本の環境では、GitHub Copilot CLI などのコード生成ツールで作る方法が使える
  - 時期: GA の予定は、11月から2027年2月に延びている（Roadmap 576285）。Roadmap は GitHub 接続で使える地域が広がるとしているが、Learn の地域一覧は4か国のままである
  - https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/generative-pages
  - https://www.microsoft.com/microsoft-365/roadmap?id=576285
- [予定] **SharePoint のナレッジベースの日程と課金** — Frontier プレビュー中の SharePoint Knowledge Base が、2027年2月から3月にパブリックプレビュー、5月に GA になる（MC1610559・12/30 01:52Z）
  - 権限の扱い: 元の文書の権限と秘密度ラベルは引き継がれず、取り込んだ内容はナレッジベースを開ける全員に見える。元の文書を消しても、そこから作った記述は残る
  - 費用: 閲覧と手作業での編集には、ライセンスも Copilot Credits も要らない。質問は Copilot のライセンスだけで使え、エージェントによる作成・更新にはライセンスと従量課金の両方が要る
  - 手作業の編集: プレビューの制限として、AI による更新が人の編集を元に戻すことがある
  - 一次の食い違い: 定期更新は、MC が「Cowork か Autopilot で可能」、Learn が「自動更新も定期更新も無い」としている
  - https://mc.merill.net/message/MC1610559
  - https://learn.microsoft.com/en-us/sharepoint/sharepoint-knowledge-base
- [仕様] **Frontier Tuning の始め方** — 自社の業務に合わせてスキルやモデルを調整する Frontier Tuning の、CLI の導入手順とサンプルの作り方が Learn に載っている。モデルの調整には学習用サンプルが最低11件要り、評価用は別に用意する（Learn・12/30 00:45Z 更新、初掲載）
  - 環境: Windows、macOS、Linux、WSL に、管理者権限なしで入る。Python 3.10 以降が要り、無ければ導入時に用意される
  - サンプルの用意: Microsoft 365 での仕事の傾向から、スキルごとに最大5件の候補が出る。元のサンプルからの自動生成は、既定で500件まで
  - 提供の範囲: CLI のページは Frontier に参加するテナントを条件とし、サンプルのページは「プライベートプレビュー」と書いている
  - https://learn.microsoft.com/en-us/copilot/manage/copilot-tuning-set-up-cli
  - https://learn.microsoft.com/en-us/copilot/manage/copilot-tuning-samples
- [予定] **認定試験 AB-100 と AB-410 の改訂** — エージェントの設計者向け試験 AB-100 の範囲が 2027-01-11 に変わる。変更は4項目で、いずれも「軽微」とされ、大分類の配点は変わらない。Power Apps と Power Automate の構築者向けの AB-410 は、12/18 に軽微な改訂を済ませている
  - https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100
  - https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-410
- [予定] **政府クラウドへの展開** — イベントや予定でエージェントを動かすトリガーが、2027年2月に GCC High で GA になる（Roadmap 583883）。モデル駆動型アプリの行の要約は、2027年1月に GCC と GCC High で GA になる（576279）
  - https://www.microsoft.com/microsoft-365/roadmap?id=583883
  - https://www.microsoft.com/microsoft-365/roadmap?id=576279
- [観測] **Copilot の管理者向け Learn の一括更新** — Copilot の管理者向け8ページが 12/30 00:45Z に同じコミットで更新されたが、前の版の控えが無く、変更点は特定できていない。Frontier Tuning の2ページのほか、Workforce Insights エージェントと従量課金の管理のページが含まれる
  - https://learn.microsoft.com/en-us/copilot/manage/configure-workforce-insights-agent
- [据え置き] **Microsoft の定点** — Release Notes（December 15）と、課金・モデル・Cowork などの控えのある Learn の20ページは動いていない。Copilot・Copilot Studio・Agent 365・SharePoint・CMR のブログにも新着は無く、Partner Center の1月ページは未公開
  - https://learn.microsoft.com/en-us/copilot/improve/release-notes

### GitHub

- [仕様] **Copilot CLI `v1.0.130-16`〜`-18`** — GitHub が試験版で、Autopilot をセッションの AI クレジットの上限に達した時点で止めるようにした（12/29〜30）。以前は、そのあとも次のターンを試していた。安定版は `v1.0.129` のまま
  - 会話の圧縮: 空きがほとんど増えないときに、自動の圧縮を毎ターン繰り返す不具合が直った
  - Copilot Fusion: レビュー中に、作業フォルダーの外を読む許可を求めて止まることが無くなった
  - 許可の確認: セッションを切り替えたとき、前のセッションの確認が出なくなった
  - https://github.com/github/copilot-cli/releases/tag/v1.0.130-16
  - https://github.com/github/copilot-cli/releases/tag/v1.0.130-17
  - https://github.com/github/copilot-cli/releases/tag/v1.0.130-18
- [据え置き] **Copilot の changelog** — 12/24 の JetBrains 版の更新が最新で、動いていない
  - https://blog.github.com/changelog/?label=copilot

### Google

- **Jules の終了**（ハイライト1参照）
- [料金] **Gemini API の Flash 系の値上げ** — Google が設けた導入価格が本日 12/31 で終わり、1/1 から単価が2倍になる。3.8 Flash と 3.6 Flash は注目予定で既報で、音声とロボット向けも同じ日に上がると分かった。料金ページに時刻とタイムゾーンの記載は無い（以下は Standard の100万トークンあたり）
  - `gemini-3.8-flash` と Gemini 3.6 Flash: 入力 $0.75 → $1.50、出力 $3.75 → $7.50、キャッシュ $0.075 → $0.15
  - `gemini-3.8-flash-tts`: 入力（文字）$0.50 → $1.00、出力（音声）$9.00 → $18.00
  - `gemini-3.8-flash-lite-tts`: 入力（文字）$0.50 → $1.00、出力（音声）$6.00 → $12.00
  - Gemini Robotics ER 2 Preview: 入力 $1.00 → $2.00、出力 $5.00 → $10.00
  - https://aistudio.google.com/docs/pricing
- [セキュリティ] **Gemini のコード流出の続報** — Alphabet が、Gemini 4 の2モデルのコード流出を重大な事案（material）として米当局に届け出ていたことが分かった（12/30 既報の続き。届け出と Financial Times の記事は一次未読）
  - 重み: 盗まれたかどうかを、Google は明らかにしていない
  - 再現の難しさ: 盗まれたコードだけでモデルを作り直すのは難しいと、事情を知る人物が Financial Times に話した
  - 捜査: FBI が調べていると同紙が報じた。FBI は、捜査の有無を認めも否定もしていないという
  - https://the-decoder.com/alphabet-calls-the-gemini-code-theft-material-but-wont-say-whether-model-weights-were-stolen-too/
  - https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000091/goog-20261224.htm （URL 未確認）
- [新機能] **ウェブ版 Antigravity の会話の分岐** — Google が、クラウドで動く Remote Agents のウェブ版で、実行中の会話を分岐できるようにした（12/29）。「Fork in New Sandbox」を押すと、途中のコードとファイルを引き継いだ別の環境ができ、元の会話を止めずに別の方法を試せる
  - MCP Apps: MCP プラグインのダッシュボードやプレビューを、チャットと横のパネルで操作できる
  - 対象: 個人の Google アカウントのウェブ版。Workspace と Enterprise に届いたのは、デスクトップ版のファイル表示だけ
  - 出典の状態: TestingCatalog が X の公式投稿を引用して伝えた（投稿は一次未読）。公式の changelog と文書には、分岐の説明がまだ見当たらない
  - https://www.testingcatalog.com/google-adds-remote-forking-and-plugin-sync-to-antigravity/
  - https://antigravity.google/docs/remote-agents/
- [据え置き] **Google の定点** — Gemini API の changelog（12/22）、Gemini アプリのリリースノート（2026.12.15）、Workspace Updates（12/18）、DeepMind のブログ（12/27）、Antigravity の changelog（App `v2.43.1`・CLI `v1.5.30`・拡張 `v1.6.2`）は動いていない
  - https://aistudio.google.com/docs/changelog

### 開発ツール / 他社モデル

- **Vite の欠陥を突く認証情報の窃取**（ハイライト3参照）
- [セキュリティ] **ByteDance の MCP サーバーの修正版** — AI エージェントに PC を操作させる ByteDance の MCP サーバー群で、CVE-2026-81735（CVSS 10.0）の修正版が 12/30 に npm へ出た。HTTP モードで起動すると、認証なしで外からコマンドを実行できた。悪用の試みは観測されている（VulnCheck・一次未読）
  - 修正版: `mcp-http-server` 1.2.5 と、`@agent-infra/mcp-server-commands`・`mcp-server-filesystem`・`mcp-server-browser` の 1.2.30。「npm に修正版は無い」とする解説は古い
  - 残る危険: 待ち受け先の既定が `127.0.0.1` に変わっただけで、認証は無い。`--host 0.0.0.0` を付けると、今も外に開く
  - 対象外: 標準入出力（stdio）で使う場合
  - 保守: 公開元のリポジトリは 11/9 に保守を終えている
  - https://registry.npmjs.org/mcp-http-server
  - https://github.com/bytedance/UI-TARS-desktop/pull/1918
  - https://phoenix.security/ui-tars-rce-cve-2026-81735/
- [新機能] **Orca `v1.4.328`** — Stably AI が 12/30、標準で対応していないエージェントも Orca に足せるようにした。公式の ACP レジストリから入れるか、自作の ACP・CLI エージェントを登録すると、チャット・ターミナル・ボット・履歴で使える
  - 追加の場所: Settings → Agents
  - 利用上限: アカウントの自動切り替えをオンにしていると、上限に達したチャットが次に使えるアカウントへ移る
  - 終了の操作: Esc を2回押すと、実行中のターンが止まる。Settings → Chat & voice でオフにできる
  - 修正: Codex のモデルを変えても、effort の設定が残る
  - https://github.com/stablyai/orca/releases/tag/v1.4.328
- [新機能] **Orca の Android 版 `v0.0.88`・`v0.0.89`** — Stably AI が、下のバーから作業場所の一覧（Workspaces）を開ける pre-release を出した（12/30）。Activity と Usage は More に移った
  - モデルの更新: 新しい Claude Code や Codex が要るモデルを選ぶと、スマートフォンから更新できる。パソコン側の Orca が `v1.4.328` より新しいと届く
  - https://github.com/stablyai/orca/releases/tag/android-v0.0.89
  - https://github.com/stablyai/orca/releases/tag/android-v0.0.88
- [動向] **Claude の回答による Grok の訓練** — SpaceX の技術者らが1年以上にわたり、Anthropic の規約に反して Claude の回答を Grok の訓練に使っていたと、New York Times が 12/30 に報じた（二次のみ。同紙の記事は一次未読で、The Decoder の記事などによる）
  - 手口: 接続を止められたあとも、個人アカウントや外部の事業者を経由して使い続けたという
  - 結末: Anthropic の抗議を受けて訓練計画が中止された。Tesla と一部の技術者は数日で使えるようになったが、Grok の担当者は外されたまま。Anthropic は、SpaceX の使い方を監査できるようになった
  - 説明の食い違い: Musk 氏は、利用を止めたのは自分で、理由はデータの扱いをめぐる対立だとしている
  - https://the-decoder.com/elon-musks-spacexsi-reportedly-trained-grok-on-claudes-answers/
  - https://seekingalpha.com/news/4687701-musk-says-he-not-anthropic-cut-off-spacex-tesla-access-to-ai-models
  - https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html （URL 未確認）
- [据え置き] **その他の定点** — Grok Build（旧 Cursor）の changelog（12/7）とフォーラム（12/17）、xAI のリリースノート、Devin（12/23）、Aqua Voice（12/22）、TypeSafe、DeepSeek（12/25）、Meta、MCP blog（12/17）、Hugging Face の対象9 org、Obsidian（12/22）、Apple Developer News（12/23）、Cloudflare のブログと製品 changelog（12/23）は動いていない
  - https://docs.grok.com/developers/release-notes

### 規制・市場

- [動向] **OpenRouter の年次報告** — OpenRouter が、2025年12月〜2026年11月に扱った3,130兆トークンを分析した。エージェント用の API キーが送る割合は、1年で19%から79%に増えた（公開は12月上旬）
  - 支出: 1月上旬から11月下旬までに単価は84%下がったが、有料トークンが52倍になり、支出は8.4倍に増えた
  - 単価が下がった理由: キャッシュの利用が33ポイント、オープンウェイトへの移行が28ポイント、入力の多い使い方が16ポイント。安い新モデルの寄与は3ポイントにとどまる
  - オープンウェイト: 11/23 の週にトークンの78%を占めた。支出では、非公開モデルがなお4分の3近くを占める
  - 引用時の注意: OpenRouter を通った分だけの集計で、市場全体ではない
  - https://openrouter.ai/state-of-ai/2026
- [動向] **米5州の知事による AI 規制の枠組み** — ニュージャージー・ペンシルベニア・デラウェア・バージニア・メリーランドの民主党知事が、最先端 AI の規制で足並みをそろえる枠組みを 12/30 の Washington Post に寄稿した（一次未読）。各州の政策の下敷きで、法的な義務はまだ無い
  - 企業に求めること: 損害の賠償、独立した評価者による安全試験、差し迫った危険の即時開示、内部告発者の保護
  - 政府の権限: 暴走したシステムの停止を企業に命じる手続きを設ける
  - https://www.washingtonpost.com/opinions/2026/12/30/five-democratic-governors-rein-ai-before-its-too-late/
  - https://www.washingtonexaminer.com/policy/technology/4847681/five-democratic-governors-framework-ai-development/
- [動向] **AI からの電話に関する韓国政府の指針** — 韓国政府が、AI エージェントからの電話を職員の判断で切ってよいとする緊急指針を出した。電話を代行するアプリ「Pickle」の週間利用者は、10月下旬の約50倍の約117万人に増えた（二次のみ。指針は一次未読）
  - 切ってよい場合: 繰り返しかける、長時間占有する、暴言を吐く、AI だと名乗らない。本人確認が要る用件は、本人がかける
  - 来年の予定: AI エージェントの法的な地位と、行動の責任を誰が負うかを扱う
  - https://the-decoder.com/when-ai-agents-call-south-korea-says-its-ok-to-hang-up/
- [動向] **米 TRACE 法案への反対運動** — 団体 OSAI Defense が、公開モデルの入手に登録を求める法案で改良版まで規制されると訴えている（法案は 12/28 既報。条文は一次未読）
  - 新しく分かった点: 入手時に氏名と確認済みの電話番号などを登録し、個人の公開者には身分証が要る。違反した配布サイトの罰金は1件につき最大5万ドルである
  - 対象: 中国企業などが開発し、規模の基準を超えるか、商務長官が指定したモデル
  - 審議: 下院エネルギー・商業委員会に付託された段階で、成立していない
  - https://gigazine.net/news/20261230-trace-act-open-ai-models/
  - https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/pdf/BILLS-119hr11301ih.pdf
- [据え置き] **対中チップ規制法 S.6088** — 成立はまだ確認できない。1/1 に大統領の署名なしで成立する見込みは変わらない（12/29 既報の続き。二次のみ）
  - https://www.live5news.com/2026/12/27/trump-says-he-wont-sign-chips-export-control-bill-it-can-become-law-without-him/
- [据え置き] **未決の買収案件と国内の導入事例** — Nvidia × Reflection AI、SpaceX × Cognition、Nvidia × Inception に、12月下旬の新しい報道は見つかっていない。国内の導入事例にも、効果を確かめられる新着は無い

## 直近の注目予定

- **12/31（本日）** Google の Jules が終了（二次のみ） ／ Copilot の Fable 5 系の ZDR 例外が終了 ／ Gemini 3.8 Flash・3.6 Flash の導入価格が終了（1/1 から $1.50／$7.50。3.8 Flash TTS 系と Robotics ER 2 も2倍） ／ App Builder エージェントと vibe.powerapps.com が退役（MC1505609） ／ 非営利向け M365 Copilot の 40% プロモーション終了 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了（太平洋時間 23:59） ／ ChatGPT Business の Fast mode を Standard 速度の消費で使える期間が終了 ／ Claude Security の無償クレジット期間が終了 ／ TypeSafe Jev の50%引きが終了 ／ MCP の File Uploads 拡張を安定版にする目標 ／ 公式サイトの Microsoft 365 Copilot Business の年払い割引（月 ¥2,698 相当）が終了（CSP の最大15%プロモーションは 2027-06-30 まで）
- **2027-01-01** 米ニューヨーク州の RAISE Act が発効し、対象の AI 開発企業の登録期限に（二次のみ） ／ 米イリノイ州の SB 315 が発効（二次のみ） ／ Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・オンライン直販で購入不可、容量パックが月 $200 から $250 に ／ Power Apps Premium の2プランが月 $2 値上げ（MC1592076） ／ 米コロラド州の自動意思決定技術法（SB 26-189）が発効（施行規則は 1/14） ／ 対中チップ規制法 S.6088 が、大統領の署名なしで成立する見込み（1/1 ごろ。二次のみ） ／ Anthropic の新しい開示期限（高・重大度30日）が、この日以降の報告に適用
- **2027年1月** モデル駆動型アプリの行の要約が GCC と GCC High で GA（Roadmap 576279） ／ Power Automate のデスクトップフローの再生と外部ログ連携が GA（Roadmap 582582・582583） ／ SharePoint の AI ワークフローが上旬から展開（MC1603746） ／ Purview DLP の Cowork プロンプト内ファイル検査のプレビューが中旬に開始（MC1606436） ／ Teams Workflows の AI 機能が中旬から順次 GA ／ 法務プラグインの展開完了と Learning Agent の個人向け学習の GA（中旬） ／ Teams の Event Highlights が下旬に展開（MC1605704） ／ Targeted release が退役 ／ Researcher のレポートビューアーの退役開始（MC1584662） ／ Anthropic が次のフロンティアモデルの事前学習を始める予定（さらに延期の可能性あり） ／ Google の広告管理ツールで、許可の無い AI エージェントの利用が禁止（二次のみ。日付は不明） ／ Workspace の Business プランへの Gemini agent の展開が完了
- **2027-01-03 03:00 JST**（1/2 10:00 PT） ChatGPT の Skydive を Plus・Business Standard で週1時間試せる期間が終了
- **2027-01-04 09:00 JST** Claude の対象有料プランで利用上限を最大2倍にする期間が終了
- **2027-01-04 以降** Claude Code on the web から DSA・旧来の Diffie-Hellman だけのサーバーへの接続が終了
- **2027-01-05** Claude Enterprise で Opus 5.6・Sonnet 5.6 の利用可否と既定のモデルが自動で更新（事前に「Opt out」したモデルを除く） ／ Claude Code の advisor が既定でオフに（サブスクリプションと Console） ／ ChatGPT の Read Aloud の旧モデルが終了 ／ GitHub で新規登録する GitHub Apps / OAuth apps は期限つきのユーザートークンのみに ／ 以降、プロキシや独自 CA の下で Claude Code の一部の要求が `/v1/messages/` 配下へ送られる
- **2027-01-05 の終わり** 「12 Days of Astra」の応募締め切り（タイムゾーンの記載なし）
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止 ／ Claude Enterprise で Sheets・Whiteboards・Motion・Claude Data の認定クエリが既定でオン（設定未選択の組織） ／ Claude Code のネイティブインストールが、配信チャネルの巻き戻しで版を下げなくなる
- **2027-01-08** Bedrock の Claude Sonnet 4.5 が、東京・大阪を含む商用リージョンで延長利用の期間に入る（値上げの見込み） ／ Bedrock の Claude Opus 4.1 が退役 ／ Claude Science の単体アプリが Enterprise で終了
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了（延長の可能性あり）
- **2027-01-10 ごろ以降** Dispatch のデータ（記憶・会話・タスク一覧）を保存する手段が消えうる（退役通知から少なくとも30日は残る）
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止 ／ 認定試験 AB-100 の範囲が変更（英語版）
- **2027-01-12** Copilot の targeted organization model rules を GitHub が削除 ／ Gemini 4 のキャッシュ書き込みが入力単価の1.25倍に
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ Copilot code review の既定の effort が Adaptive に
- **2027-01-15** Gemini API の `base_environment` が削除（→ `environment` か Agent templates） ／ Claude Enterprise でウェブ検索が既定でオン ／ ChatGPT デスクトップ・Codex CLI・Codex IDE 拡張の Intel Mac サポート終了 ／ アンマネージドの開発者環境の削除開始 ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役（延長あり）
- **2027年1月中旬（1/16 以降）** TypeSafe の `api.typesafe.ai` が EU と APAC でも処理を開始（米国だけで処理するなら `api.us.typesafe.ai`）
- **2027-01-19** CSP Program Guide に「Circumvention of Pricing and Terms」が加わる ／ Claude Enterprise でブラウザ作業中の確認コード取得が既定でオン
- **2027-01-20** Claude Code の advisor が AWS Marketplace 課金の Enterprise・Claude Platform on AWS・Google Cloud（Anthropic 管理）でもオフに ／ OpenAI `gpt-realtime` / `gpt-audio` / `gpt-4o-realtime` 系が停止
- **2027-01-21** MCP サーバーのスキルが Claude の Team / Enterprise で既定でオン ／ SpaceXSI のサブプロセッサー設定が未選択のテナントで「All users」に（MC1595002） ／ 全世界で Cowork のブラウザー利用が既定オン（MC1585902）
- **2027-01-22** `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-25** Power Platform 版のスケジュール済みプロンプトが退役（MC1550533）
- **2027-01-27** Bedrock の Claude Sonnet 4.5 が、米政府向けの2リージョンでも延長利用の期間に入る
- **2027-01-29** Copilot Studio の音声エージェントの読み方の指定が GA（MC1609301）
- **2027-01-30** Salesforce プラグイン（Copilotforce）の GA 目標日（MC1603749） ／ Gemini API の TTS preview 3種が停止 ／ ChatGPT Classic（旧デスクトップアプリ）が終了（二次のみ）
- **2027-01-31** Mac の Microsoft AutoUpdate を 4.87 以降にする期限（MC1610553） ／ Microsoft Perception の試用枠の申し込み終了
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ ChatGPT Sites のホスティングで月間枠の超過分の課金が開始 ／ CMR のアプリ起動に Power Apps Premium の自動割り当て（MC1598761） ／ Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027年2月** SharePoint Knowledge Base のパブリックプレビュー開始（MC1610559） ／ Power Apps の生成ページの GitHub 接続が GA（Roadmap 576285） ／ エージェントのトリガーが GCC High で GA（Roadmap 583883） ／ VS Code の Copilot から Local harness を削除 ／ Power Automate for desktop の MCP サーバーがプレビュー（Roadmap 582581）
- **2027-02-09** 主要 AI 企業のトップ5人が米下院の公聴会で証言
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間が終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-16** Claude Code の auto mode がサーバー側の安全チェック必須に（2.1.345 未満と、要求を書き換えるゲートウェイでは使えない）
- **2027-02-23** Bedrock の Claude Opus 4.5 が延長利用の期間に入る（値上げの見込み）
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ 以降、Gemini の Gems が業務・企業向けでも廃止（教育向けは6月）
- **2027-03-08** Fable 5.2 ローンチ特典のリセット（Max / Ultra / premium 席）が失効
- **2027年3月上旬** Purview DLP の Cowork プロンプト内ファイル検査が GA（MC1606436）
- **2027年3月** Purview DLP の Foundry エージェント向けがプレビュー（Roadmap 582698） ／ Power Automate for desktop の MCP サーバーが GA（Roadmap 582581）
- **2027-03-30** Bedrock の Llama 3〜4 系・DeepSeek-R1 と V3.1・Gemma 3・Qwen3 Coder・GLM 4.7 などが停止 ／ MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace の AI エージェント向け利用枠で、標準枠を超えた分の課金が開始
- **2027-04-08** Bedrock の Claude Sonnet 4.5 が商用リージョンで停止（米政府向けは 4/27）
- **2027-05-01** Office 365 A1 のパートナー経由の販売が終了（MC1609347）
- **2027年5月** SharePoint Knowledge Base が GA（MC1610559）
- **2027-05-17** GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終了し、単価が倍に
- **2027-05-23** Bedrock の Claude Opus 4.5 が停止
- **2027-06-01** OpenAI `gpt-live-1` / `gpt-realtime-2` が停止
- **2028-01-01** Office 365 A1 が退役（MC1609347）
- **時期未定** xAI の Grok 4.8 の一般公開（ベータ版は社内と一部の提携先だけ。二次のみ） ／ Claude API が TLS 1.3 を必須に（12/18 告知） ／ Google が生成 AI の禁止用途ポリシーに、暗号を弱める利用の禁止を明記（12/27 予告）

## 改善メモ

- ソース間の差: ChatGPT と Codex の 12/30 の利用枠リセットは、01 が複数の記事をもとにハイライトにし、03 は実施を確かめられる情報が無いとして見送った。両方とも一次を読めていないため、二次のみと明記してカテゴリ別まとめに置いた
- ソース間の差: SpaceX の Claude の利用停止は、01 が SpaceX 側で止めたとし、03 は止めたのがどちらか説明が食い違うとしている。両論を併記した。New York Times の URL は 01 だけが「URL 未確認」としており、その注記を残した
- ソース間の差: Google の Jules の終了は 03 だけが載せた。01 は Antigravity の changelog を見ているが、Jules は登録ソースに無い
- 選び方の差: 選定基準の期限・前提・利用中ツールに当たる5件を優先した。各ソースがハイライトにした Orca、Antigravity の分岐、Copilot CLI、OpenRouter の報告、SharePoint のナレッジベース、Power Apps の GitHub 接続、Frontier Tuning、ByteDance の MCP サーバー、Anthropic への侵入の試み、Grok の訓練は、カテゴリ別まとめに置いた
- 選び方の差: Mac 版 Office の更新停止は 02 がカテゴリ項目としていたが、期限があるためハイライトに上げた
- タグの差: Copilot CLI の試験版は 01 が [仕様]、03 が [版更新] だった。上限に達したときの動きが変わるので [仕様] にした。Gemini API の値上げは 01 が [料金]、03 が [予定] だった。音声とロボット向けの単価が新しく分かったので [料金] にした
- 注目予定の補充: Jules（12/31）、AB-100（1/11）、Microsoft AutoUpdate（1/31）、SharePoint Knowledge Base（2月・5月）、Power Apps の生成ページ（2月）、政府クラウド（1月・2月）、Fable 5.2 の特典（3/8）、Bedrock の旧モデルと MCP 仕様（3/30）を加えた
- 01: 新規提案1件（B-105 注目スケジュールの引き直し元に Gemini API の料金ページと退役ページを足す）。継続提案1件（B-104 OpenAI Blog と ChatGPT Release Notes の取得方法を一次へ戻す、7回目）
- 02: 新規提案1件（B-093 認定試験の学習ガイドを週1回確認で登録する）。継続提案2件（最多: B-091 Claude のサブプロセッサーのページの登録、7回目）
- 03: 提案なし。`jules.google`・`phoenix.security`・`labs.cloudsecurityalliance.org`・`www.korea.kr`・`www.washingtonpost.com`・`symbolic.software` など（いずれもゲートウェイ拒否）を台帳に新規記録

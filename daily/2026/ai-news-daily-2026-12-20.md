# AI News Daily Summary — 2026-12-20

## 今日のハイライト

### 1. [破壊的変更] Claude Code `2.1.353` が latest になり、`ANTHROPIC_AUTH_TOKEN` とカスタム `ANTHROPIC_BASE_URL` の構成では `x-api-key` を送らなくなった — 社内ゲートウェイがこのヘッダーで認証していると 401 になる

**要点**: Anthropic が Claude Code `2.1.353`（137項目）を出し、npm の `latest` にした。`ANTHROPIC_AUTH_TOKEN` とカスタム `ANTHROPIC_BASE_URL` を組み合わせた環境では、`x-api-key` が自動で付かなくなった。プロキシが 401 を返すなら、`ANTHROPIC_API_KEY`・`apiKeyHelper`・カスタムヘッダーのどれかで設定し直す必要がある。ユーザー設定の一部がプロジェクトの `.claude/settings.json` より優先されるようにもなった。

**詳細**:
- 版: npm の `latest` は `2.1.353`、`stable` は 12/19 に `2.1.345` から `2.1.352` へ上がった（12/19 版では `next` に出ただけで中身は未掲載だった）
- 設定の優先順位: ユーザー設定の `disableAllHooks`・`disableSkillShellExecution`・`"skipWebFetchPreflight": false` が、プロジェクトの `.claude/settings.json` に勝つ（`settings.local.json` には負ける）
- `mcp_tool` フック: サーバーの接続が切れると、守っている操作を止める場合がある。通したいときは `"onFailure": "continue"` を書く
- 期限:
  - Claude Code on the web: DSA か旧来の Diffie-Hellman しか使えないサーバーへの接続が 2027-01-04 以降に終わる
  - ネイティブインストール: 2027-01-06 から、配信チャネルが `2.1.353` より前に戻っても今の版に留まる
  - Bedrock の Claude Opus 4.1 は 2027-01-08 に退役するので、起動時に警告を出す
- 機能: MCP サーバーが配るスキルが GA（ハイライト2）。auto mode は設定の拒否ルール（`permissions.deny`・`autoMode.soft_deny`・`autoMode.hard_deny`）をどのプロバイダーでも Claude に見せる。`claude -p --output-format json` に `earlier_results` が加わった
- 修正: 2.1.352 の退行で、管理設定の `sandbox` に不正な値を置くと macOS で全サイトを塞いでいた問題を直した。`-prune` と `-delete` を併用する `find` は拒否する
- Code Review: コンパイラや型チェッカーが拾う誤りは指摘しなくなり、費用 CSV に PR ごとの行が出る

出典:
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://code.claude.com/docs/en/changelog
- https://registry.npmjs.org/@anthropic-ai/claude-code

### 2. [新機能+破壊的変更] Claude Enterprise で、ウェブ検索（1/15）、確認コードの取得（1/19）、MCP サーバーのスキル（1/21）が順に既定でオンになる — 設定を保存していない組織では、1月の3週間で3つの機能が順に有効になる

**要点**: Anthropic が 12/18、MCP サーバーがツールと一緒に配る「スキル」（作業手順の指示）を GA にし、Team / Enterprise の既定を順に変えると告知した。設定を保存していない既存の Enterprise 組織で、ウェブ検索は 1/15、ブラウザ作業中に接続アプリから2段階認証のコードを探す機能は 1/19 にオンになる。MCP のスキルは 1/21 に Team / Enterprise で既定オンになる。止めたい組織は各期日までに設定を保存する必要があり、MCP サーバーの審査対象が配られる指示文にも広がる。

**詳細**:
- ウェブ検索: 新しい Enterprise 組織では既に既定オン。1/15 に設定未保存の既存組織でもオンになり、チャットを使えるカスタムロールにも加わる。検索結果は利用量に数える。HIPAA・CMEK・K-12 の組織は対象外。止めるには Organization settings > Capabilities で Keep disabled を保存する
- 確認コード: Cowork の内蔵ブラウザ、Claude in Chrome、クラウドブラウザでの作業中に、Claude が接続アプリからコードを探し、利用者の OK を得て入力する。Claude は見つけたコードを読める。Team では 12/18 に GA・既定オン（管理者が止められる）
- MCP のスキル: Pro / Max / Ultra は設定なしで有効。Team / Enterprise は今は既定オフで、1/21 に対象メンバーで既定オン。止めるには2つの設定を変える（詳細はリンク先の Docs）
- 1/6 の Sheets・Whiteboards・Motion・Claude Data の既定オン（既報）に続く既定変更になる

出典:
- https://claude.com/changelog/web-search-on-by-default
- https://claude.com/changelog/claude-finds-verification-codes
- https://claude.com/changelog/skills-from-mcp-servers-are-generally-available

### 3. [料金+予定] Copilot Managed Runtime のアプリ起動に、2027-02-01 から Power Apps Premium の自動割り当てが掛かる — 自動割り当てを有効にしたテナントでは、Copilot Credits ではなくライセンスの在庫が減る

**要点**: Microsoft が MC1598761 で、Power Apps Premium の自動割り当て（auto-claim）を有効にしているテナントでは、2027-02-01 から、ライセンスを持たない利用者が Copilot Managed Runtime（CMR）のアプリを起動すると Premium ライセンスが自動で割り当てられると告知した。これまで CMR のアプリ起動は Copilot Credits で賄う前提だったが、支出ポリシーの対象外の利用者はライセンスの在庫から引かれる。

**詳細**:
- 根拠: MC1598761（12/18 20:27Z・New feature）と Roadmap 583236（12/18 起票・GA February CY2027・`In development`）
- 対象: M365 管理センターで自動割り当てを有効にした環境だけ。無効か未構成なら何も変わらない。アプリを作る操作には掛からず、起動だけが対象
- CMR の支出ポリシーの対象者: これまでどおり Copilot Credits を消費する。代わりに空きライセンスを割り当てる設定がリリース時に加わる
- 展開: 2/1 から数週間で全世界に GA。空きライセンスは Billing > Licenses > Auto-claim policy で確かめる
- 1/1 の Power Apps Premium 2プランの月 $2 値上げ（既報）と重なる

出典:
- https://mc.merill.net/message/MC1598761
- https://www.microsoft.com/microsoft-365/roadmap?id=583236

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Code `2.1.353`**（ハイライト1参照）
- **MCP サーバーのスキルと Enterprise の既定変更**（ハイライト2参照）
- [予定] **次の Opus での LLM 事前学習研究のブロック** — Anthropic が 12/18、次の Opus モデルから LLM の事前学習研究への利用をブロックすると発表した。ブロックは利用者に見える形で行い、かかった作業は旧モデルで続けられる。Fable 5.2 以降は LLM 研究開発の能力が伸びにくいよう学習も変えており、目標はこの分野の能力を Opus 5.5 から大きく超えさせないことだという。LLM 以外の機械学習は対象外だが誤検知はありうると認め、6月の安全策が知らせずに応答を弱めていたことを誤りだったと説明した。次の Opus の名前と公開日は示していない
  - https://www.anthropic.com/news/expanding-safeguards-ai-research
- [破壊的変更] **Plugins API の Git 同期更新** — Anthropic が、組織所有のプラグインを Git 同期で更新したとき、内容スキャンが終わるまでメンバーには前の版を配るようにした（12/18・組織ごとに順次）。最新版が配信中だと仮定するコードは直す必要がある
  - https://platform.claude.com/docs/en/release-notes/overview#plugins-api-synced-updates-wait-for-scan
- [新機能] **MCP connector のツール画像** — Anthropic が Messages API の MCP connector で、リモート MCP サーバーのツールが返した画像を Claude に渡すようにした（12/18・beta）。これまでは「画像が返った」という1行しか届いていなかった。使うには MCP 用の beta ヘッダーを `mcp-client-2026-11-21` だけにする
  - https://platform.claude.com/docs/en/release-notes/overview#mcp-tool-images-beta
- [新機能] **self-hosted Agent Proxy** — Anthropic が、自己ホストのランナーで動く Claude Code セッションと社内サービスの間に置き、許可した要求に資格情報を足すプロキシ（Linux）を beta で出した（12/18・Team / Enterprise。Claude Tag の設定が要る）。要求の詳細（Cookie や API キーを含みうる）は Anthropic に届き、通信をプロキシに限るネットワークルールが無いとセッションは他のホストへ直接つなげる
  - https://claude.com/changelog/proxy-for-self-hosted-claude-code
- [新機能] **接続アプリとのファイル送受信** — Anthropic が、作ったファイルを接続アプリへ送る機能と、接続アプリのファイルを保存する機能を GA にした（12/18）。Pro / Max / Ultra ではオン、Team / Enterprise はオーナーがオンにするまでオフのまま。Claude Code on the web は対象外
  - https://claude.com/changelog/files-now-work-with-connectors
- [新機能] **クラウドブラウザのログイン保存** — Anthropic が、クラウドブラウザでログイン情報を保存し、次回から Claude が代わりにサインインできるようにした（12/18・beta・米国の Pro / Max / Ultra）。パスワード欄は Claude から隠し、既定ではパスキーで鍵をかけて毎回承認する。Always allow にしたログインは Anthropic が暗号鍵を持つ
  - https://claude.com/changelog/saved-logins-for-browser-tasks
- [新機能] **音声モードからの作業依頼** — Anthropic が、音声モードの会話を続けながら文書・スライド・表の作成を頼めるようにした（12/11 付・beta・Pro / Max / Ultra / Team。iOS・Android・Desktop・Web・CarPlay）。タスクは利用枠に数える
  - https://claude.com/changelog/request-work-in-voice-mode
- [新機能] **Claude for Government の利用量ビュー** — Anthropic が、Organization Owner がメンバー・製品・モデル別の利用量と推定費用を見て CSV で落とせるようにした（12/17 付・beta）。同じ数字は Analytics API（beta）でも取れる
  - https://claude.com/changelog/government-usage-and-spend-views
- [新機能] **Your library** — Anthropic が、サイドバーの Artifacts を Your library に替え、チャットと成果物を一か所にまとめた（12/14 付・Free / Pro / Max / Ultra の Web と Desktop）。Personal Finance（米国 beta）には残高を隠すプライバシーモードが入った
  - https://claude.com/changelog/your-library
- [観測] **Privacy Center の保持実務ページ** — Covered Models の保持実務の最終更新日が 2026-12-18 23:50 UTC に動いた（前回 12-10）。本文には EFS の public beta と、EFS を使う組織には記事の残りが当てはまらない旨が入っているが、前回の本文が残っていないため変わった箇所は特定できない
  - https://privacy.claude.com/en/articles/15425996-data-retention-practices-for-covered-models

### OpenAI / ChatGPT / Codex

- [廃止] **Intel Mac サポートの終了（2027-01-15）** — OpenAI が ChatGPT のリリースノートで、ChatGPT デスクトップアプリ、Codex CLI（`codex exec` を含む）、Codex IDE 拡張の Intel Mac での公式サポートを 1/15 に終えると告知した（12/18）。インストール済みのアプリは止まらないが、更新とサポートの対象から外れる。Apple シリコンの Mac で Intel 版を動かしている場合は、ネイティブ版に入れ直せる
  - https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [仕様] **Usage Policies の暗号攻撃の禁止** — OpenAI が Usage Policies を改め、実在のシステムを守る暗号への攻撃を開発・改良する用途を禁じた（2026-12-17 発効）。システムが実際に破られていなくても、攻撃を直接かつ実質的に進める数学的研究を含む。前回の改定は 11/20 発効
  - https://openai.com/policies/usage-policies/
- [新機能] **Skydive の Windows 対応** — OpenAI が、ChatGPT にライブ映像でコンピューターを操作させる Skydive を Windows のデスクトップアプリにも広げた（The Decoder の 12/19 更新。Skydive 自体は 12/15 既報）。Plus と Business Standard は Windows・macOS で 1/2 まで週1時間まで無料で試せる
  - https://the-decoder.com/openai-launches-skydive-to-let-chatgpt-control-computers-via-live-video/
- [版更新] **Codex CLI** — OpenAI の Codex CLI は安定版 `0.179.0`（12/17）のままで、pre-release は `0.180.0-alpha.8`（12/18）まで進んだ
  - https://github.com/openai/codex/releases

### Microsoft / GitHub / Copilot Studio

- **CMR のアプリ起動と Power Apps Premium の自動割り当て**（ハイライト3参照）
- [予定] **Copilot デスクトップアプリと Edge の同期の延期** — Microsoft が MC1562269 を 12/18 に更新し、Copilot デスクトップアプリ（Windows・Mac）と Edge のあいだでパスワード・個人情報・設定・閲覧履歴を任意で同期する機能の展開を、2027年1月中旬開始・2月末完了に延ばした（以前は12月中旬〜12月末。12/2 既報）。支払い情報は同期しない
  - https://mc.merill.net/message/MC1562269
- [予定] **Edge の Copilot のタブ別会話** — Microsoft が Roadmap 583361 で、Edge の Copilot でタブごとに会話を分ける機能を起票した（GA January CY2027）。12/18 バッチは4件で、Copilot 関係は 583236（ハイライト3）とこの2件だった
  - https://www.microsoft.com/microsoft-365/roadmap?id=583361
- [観測] **Targeted release の退役ページの改訂** — Microsoft が Targeted release の退役ページを 12/19 00:42Z に改訂した（`ms.date` 12/18）。本文は、Targeted release を2027年1月に退役させ、利用者を Standard release か Deferred release に移すと書いているが、前版の本文が保存されていないため変更点は特定できない
  - https://learn.microsoft.com/en-us/microsoft-365/change-management/targeted-release-retirement
- [観測] **Microsoft Foundry のモデル退役ページ** — 03 が 12/16 更新の本文をはじめて読み、Azure の `gpt-4o`（2024-08-06）・`gpt-4o-mini` はデプロイの退役が 2027-10-01、`gpt-4.1` 系と `o4-mini` は 2027年10月中旬（`gpt-4.1-nano` は 2028-04-13）だと確かめた。OpenAI API の GPT-4o・GPT-4.1 の削除日（2027-01-14）とは別の日付である
  - https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements
- [据え置き] **Copilot Studio / M365 Copilot / Copilot CLI の一次** — Copilot Studio の What's New・モデル表・課金ページ、M365 Copilot Release Notes（December 15）、Cowork の What's New、非推奨一覧は前日から変わっていない。Copilot CLI は安定版 `v1.0.129`（12/18）のままで、Kimi K3 / MAI-Code-1.1-Flash の削除と Gemini Helium の GA は 12/19 既報
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new

### Google

- [新機能] **Workspace Studio のフロー拡張** — Google が Workspace Studio のフローに、ステップごとの承認、Gmail のカスタムラベルでの起動、Webhook のヘッダー指定を加えた（12/18）
  - https://workspaceupdates.googleblog.com/
- [観測] **Gemini API の定点** — 03 によると、Gemini API の廃止ページと料金ページは md5 が変わったが、停止日と単価に変化は無かった（Gemini 3.8 Flash の導入価格は 12/31 まで）。TTS preview 3種の停止日 2027-01-30 は 12/19 既報
  - https://aistudio.google.com/docs/deprecations

### オープンウェイト / その他エージェント

- [新機能] **Meta Muse Glimmer 1.5（30B）の重み公開** — Meta がエージェント作業とコーディング向けの密なモデル Muse Glimmer 1.5（30B・Apache 2.0）の重みを Hugging Face で公開した。`meta-models/Muse-Glimmer-1.5-30B` は public・gated なしで、同じ org に INT4・NVFP4・GGUF・ExecuTorch 版と assistant 版の計8リポジトリがある。コンテキストは 1M トークン超、入力はテキスト・画像・動画
  - https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- [新機能] **Orca `v1.4.315`** — Stably AI が Orca `v1.4.315`（12/19）を出し、ボットとグループチャットをサイドバーのフォルダにまとめられるようにした。動画を止めたフレームにメモを描いてエージェントへ送れ、作業中でもキューのメッセージをまとめて送れる
  - https://github.com/stablyai/orca/releases

### 業界・市場動向

- [動向] **Cognition による Zellic と V12 の買収** — Devin を作る Cognition が 12/16、セキュリティ監査会社 Zellic と、同社から分かれた自律型セキュリティエージェント V12 の買収を発表した（条件は非公表）。V12 の機能は Devin Security と Devin Red Teaming に使う。Corridor に続き約2カ月で2件目のセキュリティ企業の買収になる
  - https://cognition.com/blog/zellic-joining-cognition
  - https://www.govconwire.com/articles/cognition-to-acquire-zellic-v12-security-research-devin
- [据え置き] **未決案件と市場データの定点** — 03 は、EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition など未決6件に続報が無いと確認した。Similarweb 11月値（ChatGPT 55.6%・Gemini 23.6%・Claude 13.2%）は二次報道のままである

## 直近の注目予定

- **2026年11月中（予定日経過）** GitHub の cloud sandbox の課金開始（開始の一次は未確認）
- **12/9〜（展開中）** Claude の M365 コネクタの書き込みツールが順次オン（11/9 より前に追加した Team / Enterprise）
- **時期未定** Claude API が TLS 1.3 を必須にする（12/18 告知） ／ Anthropic が次の Opus から LLM 事前学習研究への利用をブロック
- **12/21** M365 管理センターの Copilot 利用状況レポートで「ライセンス済み」の数え方の切り替えが終わる（MC1593018）
- **12/22** 英国議会が Anthropic に求めた METR 報告書の開示の回答期限
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動で切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12月下旬** Copilot Workspaces のスキルとプラグインが Frontier で展開を終える（MC1596389）
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Gemini 3.8 Flash・3.6 Flash の導入価格が終了 ／ Copilot の Fable 5 系の ZDR 例外が終了（以後は EFS が必要） ／ App Builder エージェントと vibe.powerapps.com が退役 ／ 非営利向け M365 Copilot の 40% プロモーションが終了 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了 ／ ChatGPT Business の Fast mode の優遇期間が終了 ／ Claude Security の無償クレジットの対象期間が終了 ／ TypeSafe Jev の 50% 引きが終了 ／ MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01** Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・直販で買えなくなり、容量パックが月 $250 に ／ Power Apps Premium の2プランが月 $2 値上げ ／ Anthropic の新しい開示期限（高・重大度30日）が適用
- **2027-01-02** OpenAI Skydive の Plus / Business Standard 向け無料試用が終了
- **2027-01-04 以降** **Claude Code on the web から DSA・旧来の Diffie-Hellman だけのサーバーへの接続が終了**
- **2027-01-05** ChatGPT の読み上げの旧音声が終了 ／ GitHub の新規 Apps / OAuth apps は期限つきトークンのみ ／ Claude Code の全有料プランで、プロキシや独自 CA の下の一部の要求が `/v1/messages/` 配下へ
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止 ／ **Claude Enterprise で Sheets・Whiteboards・Motion・Claude Data の認定クエリが既定でオン** ／ Claude Code のネイティブインストールが、チャネルが `2.1.353` より前に戻っても今の版に留まる
- **2027-01-08** Claude Science の単体アプリが Enterprise で終了 ／ Bedrock で Claude Opus 4.1 が EOL、Claude Sonnet 4.5 が一部リージョンで public extended access に
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-12** Copilot の targeted organization model rules を削除 ／ Gemini 4 のキャッシュ書き込みが入力単価の1.25倍に
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ Copilot code review の既定 effort が Adaptive に
- **2027-01-15** **Claude Enterprise でウェブ検索が既定でオン**（設定未保存の既存組織） ／ **ChatGPT デスクトップ・Codex CLI・Codex IDE 拡張の Intel Mac サポート終了** ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ アンマネージドの開発者環境の削除が開始 ／ Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限
- **2027年1月** Microsoft 365 の Targeted release が退役 ／ Researcher のレポートビューアーの退役が開始し、1月末に完了（MC1584662） ／ Google 広告プラットフォームで AI エージェントのアクセスに明示的な許可が必要に ／ 富士通の AI-Driven SAP Delivery の提供開始 ／ Anthropic が次のフロンティアモデルの事前学習を始める予定
- **2027年1月中旬** TypeSafe の `api.typesafe.ai` が EU と APAC でも処理を開始（1/16 以降） ／ Copilot デスクトップアプリと Edge の同期の展開開始（2月末完了。MC1562269）
- **2027-01-19** **Claude Enterprise でブラウザ作業中の確認コード取得が既定でオン**
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** **MCP サーバーのスキルが Claude の Team / Enterprise で既定でオン** ／ SpaceXSI のサブプロセッサー設定が未選択のテナントで「All users」に（MC1595002） ／ 全世界で Cowork のブラウザー利用が既定オン（MC1585902）
- **2027-01-22** `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-25** Power Platform 版のスケジュール済みプロンプトが退役（MC1550533）
- **2027-01-27** Bedrock で Claude Sonnet 4.5 が残りのリージョンでも public extended access に
- **2027年1月下旬** Microsoft が耐量子暗号への移行の詳しい予定を示す
- **2027-01-30** Gemini API の TTS preview 3種が停止 ／ ChatGPT Classic（旧デスクトップアプリ）が終了（二次報道）
- **2027-02-01** **CMR のアプリ起動に Power Apps Premium の自動割り当てが掛かり始める**（MC1598761） ／ OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ ChatGPT Sites のホスティングで月間枠超過分の課金開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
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
- 02: 継続提案8件（最多 B-080 Cowork の Learn ページの恒久リダイレクト、51回目）。新規提案・障害の変化なし。見送り候補 B-083
- 03: 障害の変化として、Cognition（`cognition.com`）のゲートウェイ拒否を新規に台帳へ記録した。継続提案は0件
- ソース間の食い違い: Claude Code `2.1.353` を、01 は `[破壊的変更]`、03 は `[破壊的変更+新機能]` とした。主旨は認証ヘッダーの変更なので、本サマリーは `[破壊的変更]` を採った
- ソース間の食い違い: MCP サーバーのスキルを、01 は Enterprise の既定変更3件とまとめて `[破壊的変更]`、03 は `[新機能+破壊的変更]` とした。GA と将来の既定オンが同居し、既存の設定は壊れない型なので、本サマリーは `[新機能+破壊的変更]` を採った
- ソース間の食い違い: Plugins API の同期更新と MCP connector の画像を、03 は1項目（`[破壊的変更+新機能]`）、01 は2項目に分けた。1項目に2つのリリースを同居させない規定に従い、01 の分け方とタグを採った

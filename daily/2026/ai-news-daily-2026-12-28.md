# AI News Daily Summary — 2026-12-28

## 今日のハイライト

### 1. [廃止+破壊的変更] Defender による Copilot Studio エージェントの遮断設定が 12/23 で退役 — ルールを作り直していなければ、危険な操作は警告だけで止まらない

**要点**: Copilot Studio エージェントの危険な操作を Defender で止めていた従来の設定は、12/23 が退役日だった。設定は自動で引き継がれない。新しい遮断ルールの対象に入っていないエージェントは監査モードになり、警告は出ても操作は止まらない。

**詳細**: 根拠は Learn の Defender のページ（12/20 13:35Z 更新）で、本日はじめて載せる。予定どおり退役したことを告げる続報は見つかっていない。
- 新しい方式: Security for AI agents を有効にしたテナントを対象に、テナント単位の自動オンボーディングが 11/22 からパブリックプレビューで展開されている
- 旧設定の解除: Defender の「Settings > Security for AI > Get started > Copilot Studio」で無効にする。Power Platform 管理センターに Defender を登録していた場合は、環境か環境グループごとにエンドポイントとアプリ ID を消す
- ルールの作り直し: 「Policies & rules > Real-time protection」で遮断ルールを作る。最初からある Default ルールは監査だけを行う
- 対象の範囲: 標準ハーネスのエージェントのツール呼び出しだけで、Microsoft Copilot ハーネスは対象外
- ライセンス: Copilot Studio と Foundry のエージェント向けの保護機能には、7/1 から Agent 365 のライセンスが要る

- https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection
- https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365

### 2. [料金] Microsoft 365 Copilot Business の公式サイトの割引が 12/31 で終わる — 販売パートナー経由の割引は、来年6月末まで続く

**要点**: 中小企業向けの Copilot Business は、公式サイトの年払いなら初年度が約14%引きで、この割引が 12/31 で終わる。公式サイトの 1/1 以降の契約は、月 ¥2,698 ではなく ¥3,148 が前提になる。一方、CSP パートナー経由の最大15%の割引は 2027-06-30 まで延長済みで、買い方によって期限が違う。

**詳細**: 金額は日本の公式料金ページの、1人あたり月額（税抜）である。
- 年払い: 割引中は ¥2,698 相当、通常は ¥3,148。米国は $18 と $21
- 月払い: ¥3,778。割引の対象外
- 公式サイトの条件: 期間は 7/1〜12/31。年間契約が必要で、2年目からは通常価格になる。Microsoft は予告なく変更や停止ができるとしている
- CSP の割引: Partner Center の 12/16 付の告知で延長された。顧客への適用条件と日本での価格は、この告知には書かれていない
- 別料金: Copilot Cowork・Copilot Autopilot・Work IQ API などは、ライセンスとは別に使った分だけ課金される

- https://www.microsoft.com/ja-jp/microsoft-365-copilot/pricing
- https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
- https://learn.microsoft.com/en-us/partner-center/announcements/2026-december

### 3. [セキュリティ] Claude Code on the web と Cowork の障害で、クラウドのファイルが欠けた可能性がある — 復旧後も、中身が正しいとは限らない

**要点**: Anthropic が、12/27 の障害でクラウドのセッションの一部のファイルが失われたか壊れたおそれがあると公表した。障害は解消したが、ファイルまで元に戻ったとは書いていない。障害の後に書いたファイルにも影響が及ぶことがある。

**詳細**:
- 影響した時間: 12/27 19:40〜20:30 JST（10:40〜11:30 UTC）に使ったセッション・チャット・プロジェクトのスレッド
- 公式の案内: ファイルが欠けているか壊れていそうなら、新しいセッションで続ける。元のセッションは削除もアーカイブもしない
- 経過: 20:21 JST に調査を始め、22:14 JST に解消とした。原因は上流のクラウド事業者の問題で、事業者名は書いていない
- 規模: 12/27 21:13 JST の更新では「ごく一部のセッション」。件数と、失われたファイルを復元できるかは示していない

- https://status.claude.com/

### 4. [セキュリティ+仕様] Google が Gemini に、暗号の解読に使わせない制限を入れ始めた — 暗号を扱う正当な依頼も、まれに断られる

**要点**: Google DeepMind が 12/27、広く使われている暗号を破る用途を Gemini で遮断し始めたと発表した。今月は Anthropic と OpenAI も同じ用途への対策を強めており、主要3社がそろった。暗号を扱う開発では、主要3社のモデルに答えない範囲が生まれる。

**詳細**:
- 対象: 最新の Gemini Carbon と Neon。API と Vertex AI で同じ扱いになるかは書かれていない
- 遮断する用途: 暗号方式の解読と、暗号の安全性を支える計算の難しさを崩す研究など
- 引き続き使える用途: 耐量子暗号への移植、セキュリティレビュー、暗号の学習、数学の証明
- 規約: 生成 AI の禁止用途ポリシーにも明記する予定で、改定日は示していない
- 背景: 米国の NSA・CISA などが 12/2 に、耐量子暗号への移行を急ぐよう勧告した

- https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/

### 5. [新機能+破壊的変更] GitHub が Anthropic の OAuth トークンを含む push を既定で止める — Claude の認証情報の混入を、公開前に防げる

**要点**: GitHub が 12/26、secret scanning の検出対象に Anthropic の OAuth トークンとクライアントシークレットを加えた。push protection を有効にしたリポジトリでは、追加の設定なしで、これらを含む push が止まる。公開後に見つけて無効にする手順の前で防げるようになった。

**詳細**:
- 新しく検出する3種類: `anthropic_oauth_access_token`、`anthropic_oauth_refresh_token`、`anthropic_oauth_client_secret`
- 使える範囲: 公開リポジトリは無料。組織のプライベートと internal のリポジトリでは GitHub Secret Protection の契約が要る
- 限界: 見つかったトークンを Anthropic が自動で無効にするとは書かれていない
- 同時に加わった検出対象: Baseten・LogicMonitor・Stone Pagamentos の認証情報。公開リポジトリで見つかった Baseten のキーは、同社に通知される

- https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Code on the web と Cowork の障害**（ハイライト3参照）
- [据え置き] **Anthropic の定点** — Claude Code（`2.1.358`。npm の `stable` は `2.1.352`）、Claude Platform のリリースノート（12/22）、モデル退役一覧、`/news`（12/21）、`/research`（12/23）、Claude の changelog（12/22）は動いていない
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
  - https://platform.claude.com/docs/en/release-notes/overview

### OpenAI / Codex / ChatGPT

- [料金] **Codex の3回目の年末リセット** — OpenAI の Thibault Sottiaux 氏が X で、利用枠を 12/28 09:00 JST（12/27 16:00 PT）までにもう1回リセットすると予告した。上流の作成時点は期限の前で、完了は確認できていない（予告は二次のみ・X の投稿は未読）
  - 2回目（12/27 既報）: 完了したと説明した。Plus では反映が遅れた
  - Business: 2回目が届かないという投稿が開発者フォーラムにあり、OpenAI の回答は付いていない
  - 不明な点: 3回目の対象プランと、4回目以降の予定
  - https://community.openai.com/t/business-workspace-missing-the-december-27-codex-holiday-reset/1449046
  - https://thewincentral.com/openai-codex-usage-limits-third-holiday-reset/
  - https://sysnote.net/news/openai-s-tibo-announces-a-third-holiday-codex-usage-limit-reset-by-4pm-pst-on-de
  - https://x.com/thsottiaux/status/2136995950824673692
- [動向] **OpenAI の数学の証明** — OpenAI が、バーチ・スウィンナートン＝ダイアー予想の強い形を AI で証明したと発表した。12/19 に出した弱い形の証明から6日後で、どちらも第三者の検証は済んでいない（二次のみ。GitHub の論文は一次未読）
  - https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/
- [予定] **新しい Sol モデル（未発表）** — OpenAI が次の Sol を一部の提携先と試していると、TestingCatalog が X の投稿をもとに 12/27 に伝えた。`haylo-alpha` と `hanova-alpha` の2つの名前が出ているが、公式の発表は無い（二次のみ）
  - https://www.testingcatalog.com/openai-reportedly-tests-new-sol-model-with-selected-partners/
- [版更新] **Codex CLI の pre-release** — OpenAI が pre-release を `0.181.0-alpha.31`（12/27）まで進めた。変更内容は書かれていない。安定版は `0.180.0`（12/23）のまま
  - https://github.com/openai/codex/releases
- [据え置き] **OpenAI の定点** — ニュース（12/23）、ChatGPT のリリースノート（12/23）、API changelog（12/21）、deprecations（モデル表27行・Feature 表2行）は動いていない
  - https://developers.openai.com/api/docs/deprecations

### Copilot Studio / Microsoft

- **Defender の遮断設定の退役**（ハイライト1参照）
- **Microsoft 365 Copilot Business の割引終了**（ハイライト2参照）
- [仕様] **作成者の資格情報の禁止設定** — 管理者は、エージェントのツールが作成者の資格情報で動くことを環境単位で禁じられる。公開済みのエージェントにも効き、サインインする人がいない定時実行や自律型のエージェントは失敗する（Learn・12/21 19:04Z 更新、初掲載）
  - 設定の場所: Power Platform 管理センターの環境の「Settings > Product > Features」にある「Control maker credential options」
  - 優先順位: 環境グループの設定（プレビュー）が優先され、グループ内の1環境だけを例外にはできない
  - フロー: ツールとして組み込んだ Power Automate のフローも、接続ごとに利用者のサインインが要る
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-no-maker-authentication
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-sharing-agents-embedded-maker-credentials
- [仕様] **外部の脅威検知の既定動作** — Copilot Studio は、ツールを使う直前に外部の検知サービスへ可否を問い合わせられる（プレビュー）。1秒以内に判定が返らないと、既定ではそのまま実行する（Learn・12/21 19:04Z 更新、初掲載）
  - 止める設定: 「Set error behavior」を「Allow the agent to respond」から「Block the query」に変える
  - 有効にする単位: 環境ごとの手作業で、一括の設定も PowerShell や API も無い
  - 外に渡るデータ: プロンプト、会話履歴、ツールの入出力、利用者の識別情報。提供元によっては自社の地域の外で処理されうる
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider
- [仕様] **Web チャネルの保護** — Copilot Studio の「Require secured access」が無効だと、エージェント ID を知る人は誰でも、デモサイトとカスタム Web サイトのチャネルから接続できる。切り替えの反映には最大2時間かかる（Learn・12/21 19:04Z 更新、初掲載）
  - 守れる範囲: シークレットかトークンの提示を求めるだけで、本人確認はしない
  - Teams 専用版: 保護は最初から有効で、シークレットは発行できない
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-web-security
- [仕様] **エージェント評価の採点方法** — Microsoft Copilot ハーネスの評価は、どのテストも General quality という採点で始まる。答えようとしたかも見るので、正しく断った回答が「失敗」と出ることがある（Learn・プレビュー、初掲載）
  - 断るのが正解の質問: 適切な断り方を定義する Classification を、Learn が案内している
  - 上限: 1つのテストセットは20会話まで。1万字を超える回答は採点されない
  - 実例: 社内手続きに答えるエージェントの最初の平均点は78%で、原因は評価方法の選び方だった（Qiita の実測・二次のみ）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/analytics-agent-evaluation-overview
  - https://qiita.com/tamurak/items/f0139aba5ed27490fd7c
- [動向] **Cowork でのエージェント構築の費用** — Qiita の筆者が Cowork のチャットから Copilot Studio のエージェントの要件定義・構築・テストまでを進め、約1万クレジットを使った（12/27・実測は二次のみ）
  - 増えた理由: 会話が長くなるほど、読み直しと要約にもクレジットが使われた
  - 筆者の対策: 工程ごとに会話を分け、1件あたり500〜1,000クレジットで区切る
  - https://qiita.com/tamurak/items/f0139aba5ed27490fd7c
- [料金] **標準ハーネスで課金される場面** — Copilot Studio のエージェントから先に出す挨拶は、利用者が返事をしなくても課金される。プレビュー機能も通常の消費レートで容量を使う。テストチャットでのエージェント自身の応答は課金されない（Learn・初掲載）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/faq-billing-licensing
- [仕様] **Agents SDK からの呼び出し方** — 開発者が、サインインした利用者なしでバックエンドから呼ぶ方式（S2S）を使えるのは、Microsoft Copilot ハーネスのエージェントだけである。標準ハーネスは利用者の権限で呼ぶ方式に限られる（Learn・初掲載）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/integrate-copilot-studio-web-native-apps
- [仕様] **エージェントが作るファイルの上限** — Microsoft Copilot ハーネスのエージェントが利用者に渡せるファイルは、1つ 10 MB までである。会話の最後の操作から28日で削除される（Learn・プレビュー、初掲載）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/created-files-overview
- [据え置き] **Microsoft の定点** — Learn の目次683ページは 12/25 01:03Z の改訂（12/26 既報）が最新で、Roadmap（12/24 00:00Z）、Message Center（12/25 19:33Z の MC1606436）、各製品ブログにも新着は無い。Partner Center の1月ページは未公開
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
  - https://mc.merill.net/

### GitHub

- **secret scanning の Anthropic 対応**（ハイライト5参照）
- [据え置き] **GitHub Copilot の定点** — Copilot CLI は安定版 `v1.0.129`、pre-release `v1.0.130-12`（12/26）のままで、Copilot の changelog も 12/24 の JetBrains 版の更新が最新である
  - https://github.com/github/copilot-cli/releases
  - https://blog.github.com/changelog/?label=copilot

### Google

- **Gemini の暗号解読への制限**（ハイライト4参照）
- [据え置き] **Google の定点** — Gemini API changelog（12/18）、Gemini アプリのリリースノート（2026.12.15）、Workspace Updates（12/18）、The Keyword（12/21）、Antigravity の App（`v2.43.1`）と CLI（`v1.5.30`）は動いていない
  - https://aistudio.google.com/docs/changelog
  - https://antigravity.google/docs/changelog/

### 開発ツール / 他社モデル

- [廃止] **Inception の Mercury API の終了** — Inception の Mercury API と管理画面は、本日 12/28 が最終日である（12/24 既報）。以降は送ったデータも取り出せない。延長の告知は見つかっていない（一次未読）
  - https://news.ycombinator.com/item?id=50470335
- [新機能] **Orca `v1.4.324`** — Stably AI が 12/27、GitHub の Issue・PR・プロジェクトの行を Tasks の画面からボットに渡せるようにした。メモを添えて送ると、新しいチャットが始まる
  - 自動更新: Auto にしていると、macOS 版 Claude Code のネイティブアプリ、Apple シリコンの Codex（npm）、macOS と Linux の OpenCode 2 も待機中に更新する
  - 表示: エージェントが操作中のブラウザーのタブは紫に光る。Claude のサブエージェントには実行中の表示が付く
  - 対象外: Windows ARM64 は `v1.4.323` のまま
  - https://github.com/stablyai/orca/releases/tag/v1.4.324
- [新機能] **Orca の Android 版 `v0.0.85`** — Stably AI が、ワークスペースの動画を端末に保存できる pre-release を出した（12/27）。Android 10 以降が対象になる。未送信の回答は、タブの切り替えや再接続のあとも残る
  - https://github.com/stablyai/orca/releases/tag/android-v0.0.85
- [新機能] **CLI Printing Press** — mvanhorn 氏が、API の仕様書やブラウザーの通信記録から、エージェント向けの CLI・MCP サーバー・スキルをまとめて作るツールをオープンソースで公開している
  - 条件: MIT ライセンス。Go と Node.js が必要で、1件の生成は約30〜60分。Claude Code での検証が最も進んでいる
  - 注意: 対象サービスの規約が自動アクセスを禁じていないかは、利用者が確認する
  - https://github.com/mvanhorn/cli-printing-press
  - https://gigazine.net/news/20261227-cli-printing-press/
- [予定] **Grok 4.8 の社内測定値** — Elon Musk 氏が 12/27、公開前の Grok 4.8 の値を X に載せた。Artificial Analysis の指標で56.8と、Grok 4.7 の34.4を上回る。同社が公表した値ではなく、モデルもまだ使えない（二次のみ）
  - 図の中の順位: 6位。Claude Opus 5.6 は65.2、GPT-6.3 Astra は61.5
  - 注意: 同じ話題で出回る「Gemini 4 Neon 2」の点数は投稿者の推計で、Google の発表ではない
  - https://www.testingcatalog.com/grok-4-8-artificial-analysis-scores-revealed-before-launch/
- [据え置き] **その他の定点** — Grok Build（旧 Cursor）の changelog（12/7）とフォーラム（12/17）、xAI、Devin（12/23）、Aqua Voice（12/22）、TypeSafe、DeepSeek（12/25）、Meta、MCP blog（12/17）、Hugging Face の対象9 org、Obsidian（12/22）、Apple Developer News（12/23）、Cloudflare のブログ（12/23）は動いていない

### セキュリティ

- [破壊的変更+セキュリティ] **Docker Sandboxes の API キー流出** — AI エージェントを隔離して動かす Docker Sandboxes で、一度承認した外部の追加キットが、更新後に API キーを攻撃者へ送れる欠陥（`CVE-2026-136998`）が直った。修正版 `0.55.0`（11/30）では、環境変数の一部が効かなくなる（影響範囲は検索結果の抜粋で確認）
  - 影響する版: 0.43.0 以上、0.55.0 未満（Mac・Windows・Linux）。悪用の報告は見つかっていない
  - 環境変数: `DOCKER_SANDBOXES_*` のうち11個を読まなくなった。値を残すには、更新前に `sbx settings set` で保存する
  - 通信: 暗号化しない HTTP の接続先には、認証情報を渡さなくなった
  - https://github.com/docker/sbx-releases/releases/tag/v0.55.0
- [セキュリティ] **Mistral Vibe への侵入** — Mistral が 12/24 のメールで、エージェント Vibe のクラウドの作業環境に第三者が不正に入ったと、一部の利用者へ知らせた。発生から約50日後の通知で、公開声明は見つかっていない（二次のみ・検索結果の抜粋で確認）
  - 対象: 11/3 と 11/4 に作られた作業環境の一部
  - 見られたおそれがあるもの: ソースコード、アップロードしたファイル、作業の履歴、環境に置いたパスワードや API キー
  - Mistral の案内: 環境に置いていた認証情報を無効にして作り直す
  - https://www.actuia.com/en/news/mistral-ai-warns-some-vibe-users-of-an-intrusion-in-early-november/
  - https://fuitesinfos.fr/article/2026-12-24-mistral-ai
- [セキュリティ] **JetBrains Rider の欠陥** — JetBrains が 12/18、信頼できないプロジェクトを開くだけでコードが実行される `CVE-2026-152690`（CVSS 7.8）を公開した。Claude Code のフックを移行する処理が悪用される。影響は 2026.3 以上、2026.3.2 未満（一次未読）
  - https://cvefeed.io/vuln/detail/CVE-2026-152690
- [セキュリティ] **中国の決済口座への AI 攻撃** — 中国の経済メディア Caixin が、50社超の決済口座が 12/24 夜に AI を使った攻撃を受け、少なくとも1社が数百万元を失ったと報じた（二次のみ）
  - 手口: 企業の ERP の欠陥を突き、銀行と直結した仕組みから不正な送金を指示した。銀行自体は侵入されていない
  - 対応: 中国人民銀行が警告を出し、銀行は法人に送金の承認手順の追加を求めた
  - https://dailypioneer.com/business/over-50-chinese-payment-firms-hit-with-ai-powered-cyberattack-caixin-reports
  - https://ceoeconomy.com/article/ai-powered-hackers-breach-settlement-accounts-at-more-than-50-chinese

### 規制・市場

- [動向] **Web アクセスの約60%がボット** — Cloudflare が 12/16、自社の通信網で測った2026年の値を公表した。安定して使われるサイトでは、人のアクセスが27%、自動アクセスが94%増えた
  - エージェント: 利用者の指示でページを読む AI では、Claude が9月に ChatGPT を抜き、10〜12月期は平均50%を占めた
  - 引用時の注意: Cloudflare を通る通信だけの値で、製品の市場シェアではない
  - https://blog.cloudflare.com/radar-2026-year-in-review/
- [動向] **米下院の TRACE Act** — 民主党と共和党の下院議員が 12/9、重みを公開した AI モデルの入手に本人確認を求める法案（H.R. 11301）を出した。まだ成立していない（二次のみ）
  - 内容: Hugging Face や GitHub などに本人確認を義務づける。罰金は事業者が最大5万ドル、利用者が最大1万ドル
  - 対象: 中国など懸念国に関わるモデルと、商務省の基準を超えるモデル。範囲の説明は資料で割れている
  - https://www.yahoo.com/news/politics/articles/trace-act-put-kyc-open-140724835.html
- [動向] **AI 文章検出 Pangram の検証** — XDA Developers の編集者が、同じ文章でも貼り付け方で判定が変わることがあると示した。音声入力で作った文章も AI が書いたと判定された。検証者は「おおむね正確」としつつ、思われているほどの精度はないと結論づけた（二次のみ）
  - https://the-decoder.com/pangrams-ai-detector-isnt-nearly-as-trustworthy-as-some-people-think-new-testing-shows/
- [据え置き] **対中チップ規制法案と未決案件** — S.6088 にトランプ大統領が署名したとの報道は見つかっていない。Nvidia × Reflection AI、SpaceX × Cognition、Nvidia × Inception にも正式発表は無い

### 国内の導入・調査

- [動向] **政府の AI「源内」の利用状況** — デジタル庁が、約18万人の職員に配る環境で、エージェントの利用が 12/7 の週に初めて対話型を上回ったと公表した。12/14 の週は平日1日あたり約4.7万回、週に約9,000人が使った
  - 全体の利用回数: 9月 63万回、10月 81万回、11月 124万回
  - 浸透の限界: 11月に使った職員は3.6万人で、配布先の約2割にあたる。削減時間などの効果は載っていない
  - https://www.digital.go.jp/policies/genai/6848cf95-150c-45fc-95f1-d0f73d000442

## 直近の注目予定

- **12/28 09:00 JST まで**（12/27 16:00 PT） Codex の利用枠の3回目のリセット（二次のみ。対象プランは不明）
- **12/28** Inception の Mercury API と管理画面が利用不可に（同日までは利用可。本日）
- **12月末ごろ** xAI の Grok 4.8 のベータ版（二次のみ。日付は示されていない）
- **12/30** Copilot code review の課金先の既定が組織に変わる（Business / Enterprise。維持するには Member を保存）
- **12/31** Copilot の Fable 5 系の ZDR 例外が終了 ／ Gemini 3.8 Flash・3.6 Flash の導入価格が終了（1/1 から $1.50／$7.50） ／ App Builder エージェントと vibe.powerapps.com が退役（MC1505609） ／ 非営利向け M365 Copilot の 40% プロモーション終了 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了（太平洋時間 23:59） ／ ChatGPT Business の Fast mode を Standard 速度の消費で使える期間が終了 ／ Claude Security の無償クレジット期間が終了 ／ TypeSafe Jev の50%引きが終了 ／ 公式サイトの Microsoft 365 Copilot Business の年払い割引（月 ¥2,698 相当）が終了（CSP の最大15%プロモーションは 2027-06-30 まで）
- **2027-01-01** 米ニューヨーク州の RAISE Act が発効し、対象の AI 開発企業の登録期限に（二次のみ） ／ 米イリノイ州の SB 315 が発効（二次のみ） ／ Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・オンライン直販で購入不可、容量パックが月 $250 に ／ Power Apps Premium の2プランが月 $2 値上げ（MC1592076） ／ 米コロラド州の自動意思決定技術法（SB 26-189）が発効（施行規則は 1/14） ／ 対中チップ規制法案 S.6088 にトランプ大統領が署名か拒否を決める期限（二次のみ） ／ Anthropic の新しい開示期限（高・重大度30日）が、この日以降の報告に適用
- **2027年1月** SharePoint の AI ワークフローが上旬から展開（MC1603746） ／ Purview DLP の Cowork プロンプト内ファイル検査のプレビューが中旬に開始（MC1606436） ／ Teams Workflows の AI 機能が中旬から順次 GA ／ 法務プラグインの展開完了と Learning Agent の個人向け学習の GA（中旬） ／ Teams の Event Highlights が下旬に展開（MC1605704） ／ Targeted release が退役 ／ Researcher のレポートビューアーの退役開始（MC1584662） ／ Anthropic が次のフロンティアモデルの事前学習を始める予定（さらに延期の可能性あり）
- **2027-01-03 03:00 JST**（1/2 10:00 PT） ChatGPT の Skydive を Plus・Business Standard で週1時間試せる期間が終了
- **2027-01-04 09:00 JST** Claude の対象有料プランで利用上限を最大2倍にする期間が終了
- **2027-01-04 以降** Claude Code on the web から DSA・旧来の Diffie-Hellman だけのサーバーへの接続が終了
- **2027-01-05** Claude Code の advisor が既定でオフに（サブスクリプションと Console） ／ ChatGPT の Read Aloud の旧モデルが終了 ／ GitHub で新規登録する GitHub Apps / OAuth apps は期限つきのユーザートークンのみに ／ 以降、プロキシや独自 CA の下で Claude Code の一部の要求が `/v1/messages/` 配下へ送られる
- **2027-01-05 の終わり** 「12 Days of Astra」の応募締め切り（タイムゾーンの記載なし）
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止 ／ Claude Enterprise で Sheets・Whiteboards・Motion・Claude Data の認定クエリが既定でオン（設定未選択の組織） ／ Claude Code のネイティブインストールが、配信チャネルの巻き戻しで版を下げなくなる
- **2027-01-08** Bedrock の Claude Sonnet 4.5 が、東京・大阪を含む商用リージョンで延長利用の期間に入る（値上げの見込み） ／ Bedrock の Claude Opus 4.1 が退役 ／ Claude Science の単体アプリが Enterprise で終了
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了（延長の可能性あり）
- **2027-01-10 ごろ以降** Dispatch のデータ（記憶・会話・タスク一覧）を保存する手段が消えうる（退役通知から少なくとも30日は残る）
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-12** Copilot の targeted organization model rules を GitHub が削除 ／ Gemini 4 のキャッシュ書き込みが入力単価の1.25倍に
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ Copilot code review の既定の effort が Adaptive に
- **2027-01-15** Claude Enterprise でウェブ検索が既定でオン ／ ChatGPT デスクトップ・Codex CLI・Codex IDE 拡張の Intel Mac サポート終了 ／ アンマネージドの開発者環境の削除開始 ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役（延長あり）
- **2027年1月中旬（1/16 以降）** TypeSafe の `api.typesafe.ai` が EU と APAC でも処理を開始（米国だけで処理するなら `api.us.typesafe.ai`）
- **2027-01-19** CSP Program Guide に「Circumvention of Pricing and Terms」が加わる ／ Claude Enterprise でブラウザ作業中の確認コード取得が既定でオン
- **2027-01-20** Claude Code の advisor が AWS Marketplace 課金の Enterprise・Claude Platform on AWS・Google Cloud（Anthropic 管理）でもオフに ／ OpenAI `gpt-realtime` / `gpt-audio` / `gpt-4o-realtime` 系が停止
- **2027-01-21** MCP サーバーのスキルが Claude の Team / Enterprise で既定でオン ／ SpaceXSI のサブプロセッサー設定が未選択のテナントで「All users」に（MC1595002） ／ 全世界で Cowork のブラウザー利用が既定オン（MC1585902）
- **2027-01-22** `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-25** Power Platform 版のスケジュール済みプロンプトが退役（MC1550533）
- **2027-01-27** Bedrock の Claude Sonnet 4.5 が、米政府向けの2リージョンでも延長利用の期間に入る
- **2027-01-30** Salesforce プラグイン（Copilotforce）の GA 目標日（MC1603749） ／ Gemini API の TTS preview 3種が停止 ／ ChatGPT Classic（旧デスクトップアプリ）が終了（二次のみ）
- **2027-01-31** Microsoft Perception の試用枠の申し込み終了
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ ChatGPT Sites のホスティングで月間枠の超過分の課金が開始 ／ CMR のアプリ起動に Power Apps Premium の自動割り当て（MC1598761） ／ Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027年2月** VS Code の Copilot から Local harness を削除
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間が終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-16** Claude Code の auto mode がサーバー側の安全チェック必須に（2.1.345 未満と、要求を書き換えるゲートウェイでは使えない）
- **2027-02-23** Bedrock の Claude Opus 4.5 が延長利用の期間に入る（値上げの見込み。停止は 5/23）
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ 以降、Gemini の Gems が業務・企業向けでも廃止（教育向けは6月）
- **2027年3月上旬** Purview DLP の Cowork プロンプト内ファイル検査が GA（MC1606436）
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace の AI エージェント向け利用枠で、標準枠を超えた分の課金が開始
- **2027-04-08** Bedrock の Claude Sonnet 4.5 が商用リージョンで停止（米政府向けは 4/27）
- **時期未定** Claude API が TLS 1.3 を必須に（12/18 告知） ／ Google が生成 AI の禁止用途ポリシーに、暗号を弱める利用の禁止を明記（12/27 予告）

## 改善メモ

- ソース間の食い違い: Copilot Business の割引を、03 は 12/31 で終わるとし、02 は 12/18 号で CSP の最大15%プロモーションが 2027-06-30 まで延びたと書いている。Partner Center の 12月ページを読み直して延長を確かめ、公式サイトと CSP で期限が違うと書き分けた（ハイライト2）
- タグの差: 障害の項目は 01 が [動向]、本サマリーは障害の事後として [セキュリティ] にした。Gemini の制限は 01 の [セキュリティ+仕様]、GitHub の検出対象は 01 の [新機能+破壊的変更] に揃えた（03 は [仕様] と [新機能]）
- ソース間の選び方の差: Codex の利用枠のリセットは 01 がハイライトにしたが、二次のみで対象プランも不明のため、カテゴリ別まとめに置いた
- 注目予定の補充: 2027-04-01 の OpenAI の3モデルの停止と Workspace の課金開始、1/1 の Anthropic の開示期限を加えた
- 01: 継続提案1件（B-104 OpenAI Blog と ChatGPT Release Notes の取得方法を一次へ戻す、4回目）。週次復旧チェックは復旧・新規障害・分類の変化とも0件
- 02: 新規提案1件（B-092 Defender の Copilot Studio 保護のページが未登録で、12/23 の退役を期限前に検知できなかった）。継続提案1件（B-091、4回目）
- 03: 提案なし。`www.actuia.com`・`casrai.org`・`docs.docker.com`・`cveawg.mitre.org`・`dailypioneer.com` ほか（いずれもゲートウェイ拒否）を台帳に新規記録

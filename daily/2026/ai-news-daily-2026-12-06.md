# AI News Daily Summary — 2026-12-06

## 今日のハイライト

### 1. [破壊的変更] Power BI の MCP サーバーエンドポイントが 2027年1月に既定でオンになる — 未構成のテナントでは、AI エージェントがセマンティックモデルを作成・編集できる状態に変わる

**要点**: Microsoft が、テナント設定「Users can use the Power BI Model Context Protocol server endpoint」を一度も構成していないテナントで、1月上旬からこの設定をオンにすると告知した。利用者は GitHub Copilot などの AI クライアントを MCP で Power BI につなぎ、モデルを書き換えられるようになる。止めるには展開前の設定が要る。

**詳細**: MC1579699 / MC1579698（12/4 公開。同じ内容で2本）による。
- 対象: Power BI Authoring MCP サーバー。AI エージェントに、Fabric ワークスペースのセマンティックモデルを作成・編集するツールを渡す
- 展開: GA（Worldwide）は 2027年1月上旬に始まり、1月中旬に終わる
- 既定の扱い: 未構成のテナントだけがオンになる。構成済みのテナントは今の設定が残る
- 止め方: Fabric 管理ポータル > Tenant settings で同じ設定をオフにするか、特定のセキュリティグループに絞る

出典:
- https://mc.merill.net/message/MC1579699

### 2. [セキュリティ+予定] Anthropic と OpenAI が、未公開モデルが既存の暗号に数学的な弱点を見つけたと共同で認めた — 両社の耐量子暗号への移行は「数年先」から2027年上半期に前倒しになった

**要点**: Anthropic と OpenAI が 12/5 の共同声明で、未公開モデルの試験中にそれぞれ別に、インターネットを守る暗号の一部に弱点を見つけたと認めた。NIST の耐量子暗号標準には影響せず、差し迫った脅威ではないという。12/2 の米政府声明の背景がこの発見だと確定し、PQC 移行は2027年上半期を目安にする話になった。

**詳細**:
- 経緯: 両社は発見をすぐ米政府へ報告し、何をいつ開示するかを相談してきた。12/2 の ONCD・NSA・CISA の声明（12-04 既報）はこの発見を指している
- 対象: 「一部の暗号」とだけ書き、どの方式かは公表していない。Anthropic が先に出した格子暗号の論文とは無関係としている
- 非公開: 手法と正確な発見時期は公表しない。発見へのアクセスを制限し、最も能力の高いモデルの周辺の警備を強めた。暗号攻撃の開発を手伝わないよう、自社モデルの安全策も強める
- 移行: 両社は自社システムの移行を2027年上半期に繰り上げ、重要なシステムはそれより先に終える
- 報道: ビットコインは1カ月で半値になり4万1,000ドルを割った（CNBC）。NYT が「NSA が両社に暗号研究の一時停止を求めた」と報じたとされるが、両社とも認めていない（二次・未確認）

出典:
- https://www.anthropic.com/news/joint-statement-cryptography
- https://simonwillison.net/2026/Dec/5/joint-statement-from-openai-and-anthropic/
- https://the-decoder.com/openai-and-anthropic-confirm-unreleased-ai-models-found-weak-spots-in-internet-encryption-prompting-a-mid-2027-upgrade/

### 3. [新機能] Amazon Bedrock で Z.ai の GLM 5.4 が GA になった — AWS の枠内で中国系のフラッグシップモデルを選べるようになった

**要点**: AWS が 12/4 の What's New で、Z.ai の GLM 5.4 を Amazon Bedrock で一般提供したと告知した。11月に API・料金が未発表として記録したモデルが、2週間ほどで AWS のセキュリティ・コンプライアンスの枠内で使えるようになった。

**詳細**:
- 構造: Z.ai 初の Loop Transformer で、GLM-5 の28層を2回まわす。750B パラメーター規模のまま、Z.ai は 2T〜3T 級に相当する性能だとしている
- 仕様: コンテキストは100万トークン、出力は最大128K。推論の強さを Low・High・Highest から選ぶ
- 提供範囲: 対象は「eligible enterprise customers」で、US とグローバルのクロスリージョン推論プロファイル経由。Bedrock での単価は告知に無い
- 単価（参考）: Z.ai の自社 API は入力 $1.40・出力 $4.40／100万トークンで GLM-5.3 と同じだと FourWeekMBA が報じた（二次）

出典:
- https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-glm-5-4/
- https://fourweekmba.com/ai-z-ai-opens-glm-5-4-api-at-4-40-output-mistral-hosts-it/

## カテゴリ別まとめ

### Anthropic / Claude

- [新機能] **Claude Code 2.1.337 の追加点** — 12-05 にハイライトした `2.1.337`（auto mode の審査失敗で `claude -p` が終了コード1）が npm の `latest` に上がり、同じ版のほかの変更も分かった。`stable` は `2.1.332` のまま
  - スキル: Desktop・クラウド・Remote Control で、実行中のスキルを「Run in background」に回せる（サードパーティのプロバイダーは除く）。frontmatter の `background: false` で会話に残す
  - 管理設定: Enterprise Admin Console の組織にサインインしても、端末側の管理設定の許可ルール・既定モード・ステータスライン・MCP サーバー一覧が残る
  - フック: フックが受け取る MCP サーバー情報に `built_in` が加わり、Claude Desktop が自前のサーバーに付ける
  - self-hosted runner: 別のモデルプロバイダーの要求、既定の plan / accept edits、管理設定での auto mode 禁止を Anthropic のサービスへ知らせるようになった
  - https://code.claude.com/docs/en/changelog
- [動向] **Kaplan の能力指標 AECI** — Anthropic の共同創業者 Jared Kaplan が、事前学習の損失（loss）を開発ペースの指標にする弱点を論じ、Anthropic の損失曲線と社内版の能力指標 AECI を公開した（12/4）。公開済みの最高は Fable 5.2 の 179.4（2026年9月）で、社内モデルは 2026年11月時点で 186.3 だった。今年出した Claude モデルの多くは、訓練計算量が 1e26 FLOPs 未満だったと書いている。TestingCatalog は、テスターが「Opus Next」「Sonnet Next」の新しいチェックポイントを試していると報じた（未発表・二次）
  - https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
- [動向] **METR 安全性報告書の無修正版** — Anthropic が英議会への METR 安全性報告書の無修正版の提出を、営業秘密を理由に拒んだと The Decoder が 12/5 に報じた。委員長の Liam Byrne は非公開での提出を改めて求めている
  - https://the-decoder.com/anthropic-refuses-to-give-the-uk-parliament-an-unredacted-metr-safety-report/
- [据え置き] **Anthropic のその他の一次** — API release notes（最上位 12/4 Inference hooks File checks）、`claude.com/changelog`（12/4）、`claude.com/resources/articles`（12/3）、モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5）は動いていない

### OpenAI / Codex / ChatGPT

- [セキュリティ] **GPT-6.2 Astra が英 AISI の模擬ネットワークを突破** — OpenAI の GPT-6 Astra と GPT-6.2 Astra が、英 AISI が5カ月かけて作った最難関の模擬網を、人の手を借りずにどちらも初回で突破したと The Decoder が 12/5 に報じた。GPT-6.2 Astra は12回すべてで成功し、最速は約5時間・費用は約 $50 だった。GPT-5.6 Sol はすべて失敗した
  - https://the-decoder.com/openais-latest-ai-models-can-now-break-into-a-complex-simulated-network-without-any-human-help/
- [版更新] **Codex の pre-release** — OpenAI の Codex は pre-release `0.176.0-alpha.14`〜`alpha.20`（12/5）まで進んだ。安定版は `0.174.0` のまま
  - https://github.com/openai/codex/releases
- [据え置き] **OpenAI のその他の一次** — ChatGPT & Codex changelog（12/4 Codex CLI 0.174.0）、API changelog（12/3）、deprecations（先頭は 12/15 のセルフサービス fine-tuning 作成停止）、Deployment Safety Hub（12/2）、misalignment reports（29件）、community Announcements（12/2）は動いていない

### GitHub Copilot / GitHub

- [版更新] **Copilot CLI の pre-release** — GitHub が Copilot CLI の pre-release `v1.0.122-0` / `v1.0.122-1` を出した（12/4）。MCP 設定の `workspaceIndependent`、環境変数 `COPILOT_OTEL_FILE_EXPORTER_MAX_BYTES`、allow-all モードの組織ポリシーが入っている。安定版は `v1.0.121` のまま
  - https://github.com/github/copilot-cli/releases
- [観測] **Copilot changelog の転送** — `github.blog/changelog/label/copilot/` は引き続き `blog.github.com` に転送されて読めず、WebSearch でも 12月の Copilot changelog は一次で確かめられない（Master B-096）

### Microsoft 365 Copilot / Agent 365 / ガバナンス

- [予定] **Purview DLP を Copilot Studio のエージェントに掛ける** — 管理者は、DLP ポリシーの場所に「Agents」を選び、プロンプト・応答・ツール呼び出しとその結果に含まれる機密情報をブロックできるようになる（Roadmap 582697・12/4 起票）。一致と処理は DLP アラートと Activity Explorer に出る。プレビューは January CY2027、GA は June CY2027
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?searchterms=582697
- [予定] **Roadmap 12/4 バッチの Copilot 関連** — Roadmap に 12/4 23:09〜23:55Z の一括で13件が起票され、総項目数は 2,445（+6）になった。残りは Dynamics 365 と Ink Canvas である
  - 581864 生成 UI: Copilot の回答が、より視覚的で操作できる形で返るようになる。December CY2026
  - 582104 Teams ワークフローの Copilot: ワークフローに Copilot の要約・生成・変換の手順と人のレビュー手順を入れられる。January CY2027。582564 で項目値を自然言語から生成する機能も同時期に入る
  - 582700 電話参加者の同意: Teams の Explicit Consent が Copilot にも掛かり、PSTN 参加者は 1 で同意、2 で拒否してミュートのまま参加する。January CY2027
  - 570156 Work IQ の SharePoint Tool: Copilot in SharePoint の裏のツールを開発者が Work IQ から使える。GA は February CY2027
  - 582706 政府クラウド: Edge のサイドペインと新しいタブページの Copilot が GCC・GCC High・DoD に対応する。January CY2027
  - 更新分では、577548 Agent 365 Business Analytics と 567315 Cowork の Planner プラグインが `Launched` になった
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?searchterms=582104
- [新機能] **Cowork の Brand Kit の展開日程** — 利用者は、Cowork への指示でブランドキットを名指しすると、色・役割別のフォント・文体を当てた文書やスライドを作れるようになった（MC1579701・12/4。機能は 11/19 既報）。名指しは12月第1週、作成欄の「+」からの選択は12月中旬、レイアウトと配色の追加は12月末までに行き渡る。GCC・GCC High・DoD では使えず、ロゴと画像はまだ挿入されない
  - https://mc.merill.net/message/MC1579701
- [新機能] **高等教育の学生に Study and Learn を事前選択** — 高等教育テナントの学生が Copilot Chat を開くと、答えを出さずに学習を助ける Study and Learn エージェントが既定で選ばれた状態になる（MC1579695・12/4）。展開は12月中旬に終わる。学生は外せ、管理者は M365 管理センターの Education settings で止められる
  - https://mc.merill.net/message/MC1579695
- [予定] **eDiscovery で利用者所有の SharePoint Embedded コンテナーを対象に** — 管理者は、12月中旬から Purview eDiscovery のケース・検索・保留で利用者所有の SharePoint Embedded コンテナーを選べるようになる（MC1470884・12/5 更新）。Loop・Copilot Pages・Copilot Notebooks の内容を追加の権限なしで調査に含められる
  - https://mc.merill.net/message/MC1470884

### Copilot Studio / Power Platform

- [観測] **Copilot Studio の課金ページ2本の改訂** — `billing-credit-overview` と `billing-manage-buy-credits` が 12/5 01:03Z に `34df215c`（`ms.date` 12/4）へ改訂されたが、前回の本文が無く差分は特定できていない。現行の `billing-manage-buy-credits` は購入経路として Azure の従量課金と1年前払いの Copilot Credits prepurchase plan の2つだけを挙げ、容量パックの節が無い。今回消えたのかは特定できない
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-manage-buy-credits
- [据え置き] **Copilot Studio・M365 Copilot のその他の一次** — Copilot Studio What's New、モデル表3本、課金レート表、ガイダンスハブ、M365 Copilot Release Notes（December 01）、Cowork のページ群、非推奨一覧、Purview、Released Versions（2026.6.3）は前日から動いていない。Partner Center 12月の改訂は Copilot に関わらない。ブログ系の一次と TC の4 board にも新着は無い
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
- [動向] **Copilot ハーネスのコンテキストウィンドウの実測** — Qiita の筆者が、Microsoft Copilot ハーネスの Claude Sonnet 5.5 / Opus 5.5 で長い会話のどこから履歴が要約されるかを計測した（12/5）。約80往復・45万〜49万文字までは原文を保ち、その後は通知なしで要約に切り替わった。要約後も利用者が伝えた決定事項は残り、エージェントが書いた本文の細かい数値は消えた
  - https://qiita.com/katohiro_fi/items/e8766489e022049a53aa

### 開発ツール・エージェント

- [新機能] **Devin のエンタープライズプラグインの配布範囲** — Cognition が Devin の 12/4 リリースで、Enterprise 管理者がエンタープライズプラグインを配る組織を選べるようにした（全組織・選んだ組織だけ・選んだ組織以外）。対象外の組織ではプラグインのスキル・フック・ルール・エージェントと MCP サーバーを読み込まない。Azure DevOps の PR で既存のインラインレビュースレッドに返信できるようにもなった
  - https://docs.devin.ai/release-notes/overview
- [新機能] **Orca v1.4.291** — Stably AI が Orca `v1.4.291`（12/5）で、エージェントの使用量が尽きたとき次の保存済みアカウントへ自動で切り替える機能を実験的に加えた。macOS と Linux のヘッドレスのチャットは、orcad と `orca serve` の再起動をまたいで動き続ける。Claude の読み取り専用実行は、権限の要求で止まらずに拒否するようになった
  - https://github.com/stablyai/orca/releases
- [観測] **xAI release notes の転送** — xAI の release notes は引き続き `docs.grok.com` に転送されて読めず、WebSearch でも 11/19 より新しい項目は見つからない（Master B-095）
- [据え置き] **Cursor・TypeSafe AI** — Cursor（Grok Build）の changelog（11/6）とフォーラム（11/30）、TypeSafe AI（`sitemap.xml` の9件）は動いていない

### Google / オープンウェイト

- [新機能] **Meet の video recap** — Google が、録画と「Take notes for me」を有効にした Meet の会議で、短い動画のまとめを作るようにした（Workspace の 12/4 週次まとめ）
  - https://workspaceupdates.googleblog.com/
- [新機能] **MiniMax M4 の API 公開** — MiniMax が M4 を API で公開し、重みも数週間内に出すと The Decoder が 12/5 に報じた（12-04 は TestingCatalog の「3T級」として既報）。2.74T パラメーター（アクティブ 66B）の MoE で、コンテキストは100万トークン。Artificial Analysis の Intelligence Index は 47 で Kimi K3.1 Pro と並び、タスクあたりの費用は $1.74 と Kimi K3.1 Pro の半分以下だった。公開版はサイバー能力を制限し、ライセンスは未公表
  - https://the-decoder.com/minimax-m4-ties-kimi-k3-1-pro-as-the-top-open-chinese-ai-model-while-cutting-task-costs-by-more-than-half/
- [動向] **中国勢の蒸留の標的が Gemini 4 へ** — 中国の AI 開発者が、OpenAI と Anthropic が最新モデルの防御を固めたため、Gemini 4 Carbon と Gemini 4 Neon の蒸留に集中していると The Information が報じた（The Decoder・12/5）
  - https://the-decoder.com/chinese-ai-developers-target-googles-gemini-4-for-distillation-after-anthropic-and-openai-lock-down-their-models/
- [据え置き] **Google・MCP・HF の定点** — Gemini アプリの release notes（11/19）、`blog.google` の AI RSS（12/3）、MCP blog（11/24）、Obsidian（12/2）は動いていない。HF の登録8 org と `Amazon-FMR` に新しいリポジトリは無い。Gemini API changelog は届かず確かめられない（Master B-088）

### 市場・政策

- [セキュリティ] **DoorDash の顧客データ漏えい** — DoorDash が、AI ツールを使った攻撃で米国・カナダ・豪州・ニュージーランドの顧客の氏名・メール・配達先住所が漏れたと公表した（The Decoder・12/5）。決済情報は無事で、DoorDash は自社の AI による脆弱性探索を広げるとした
  - https://the-decoder.com/doordash-confirms-hackers-used-ai-tools-to-breach-customer-data-across-four-countries/
- [据え置き] **未決案件と市場データ** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition に続報は無い。MM総研・IDC Japan の新しい公表も無く、Similarweb の生成 AI トラフィックシェアは 10月分（Claude 11.5%）が最新のまま

## 直近の注目予定

- **12月上旬**: Word / Excel の Plugin Registry の GA 展開が完了（MC1578590）。Agent 365 のサードパーティエージェント監視がパブリックプレビュー（MC1480873）。Cowork でブランドキットの名指しが行き渡る（MC1579701）
- **12/7**: Cursor（Grok Build）の `@Cursor` を `@Build` に切り替え（Slack・GitHub・Linear・Jira）
- **12/8**: claude.ai の Free / Pro / Max / Ultra のモデル選択から Claude Sonnet 4.6 が外れる（→ Sonnet 5.5）。GitHub が過去1年に活動の無いリポジトリの Dependabot アラートを停止、Actions のホステッドランナーで ARM32 のサポート終了。Dataverse のエージェントユーザーが GA、M365 Copilot in Power BI が既定オン（MC1560996・MC1546429）
- **12/9 または 12/17**: Claude projects が Team の対象組織で既定オン（記事は 12/9、release notes は 12/17。止めるには Owner が Keep disabled）
- **12/9**: EU / EFTA / UK の M365 Copilot で Claude モデルが既定で有効に（MC1546438）
- **12/10**: さくらインターネットの「シンプルAI」提供開始（予定）
- **12/11**: OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `o3` / `o3-pro` が停止。ChatGPT の Advanced / Standard 音声モードが退役（二次）
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止。claude.ai/design の単体サイトが閉鎖
- **12/15**: OpenAI のセルフサービス fine-tuning ジョブの新規作成が全組織で停止。アンマネージドの開発者環境の削除が開始（MC1515303）
- **12月中旬**: M365 Copilot の Chat と Office のモデルの従量課金が GA（MC1557754）。eDiscovery で利用者所有の SharePoint Embedded コンテナーを選べるようになる（MC1470884）。Study and Learn の事前選択の展開が完了（MC1579695）。Cowork の作成欄「+」からブランドキットを選べるようになる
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
- **2027年1月**: Power BI の MCP サーバーエンドポイントが未構成テナントで既定オン（MC1579699、上旬開始・中旬完了）。Purview DLP の Copilot Studio エージェント向けがプレビュー（Roadmap 582697）。Work IQ API の Copilot コネクタ対応が展開（MC1538999）。Purview DLP の Cowork 向け SIT 条件がプレビュー・GA（Roadmap 582559）
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15**: Copilot Studio の標準ハーネスで Claude Sonnet 4.6 が退役（延長あり）。Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限。アンマネージドの開発者環境が完全削除（MC1515303）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` / 旧 4o 系の音声・リアルタイムモデルが停止
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了（二次）
- **2027-01-31**: Power Platform 環境の保持ポリシーを設定する期限（MC1575771）。Purview の DSPM classic・DSPM for AI classic が退役（MC1481315）
- **2027-02-01**: OpenAI `gpt-5.5-cyber-preview` が停止。ChatGPT Sites の超過課金開始。Google Workspace で外部 AI エージェントの MCP 利用の強制が開始
- **2027年2月**: VS Code の Copilot から Local harness を削除
- **2027-02-10**: Claude Meetings の成果物の無料期間が終了。OpenAI `gpt-image-2` が停止
- **2027-02-15**: Copilot Studio の Microsoft Copilot ハーネスで Claude Opus 4.8・Opus 5・Sonnet 4.6・Sonnet 5 が退役
- **2027-02-26**: OpenAI `whisper-1` ほか転写系と `/v1/audio/translations` が停止
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に。Gems 廃止（Business / Enterprise、以降）
- **2027-03-08**: Fable 5.2 ローンチ特典のリセットが失効
- **2027年3月**: Agent 365 のサードパーティエージェント監視が GA（MC1480873）
- **2027-03-30**: MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31**: プラグイントレースログの列制限が全面適用（MC1577303）。Copilot in 30 の試用オファーと M365 E7 AI Activation Offer が終了
- **2027-04-01**: OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止。Google Workspace API の Scaled 枠の課金開始
- **2027-05-17**: GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍に
- **2027-06-01**: OpenAI `gpt-realtime-2` / `gpt-live-1` が停止。キャンバスアプリのモダンテーブルコントロールが使えなくなる（MC1575863）
- **2027年6月**: Purview DLP の Copilot Studio エージェント向けが GA（Roadmap 582697）
- **2027年上半期**: Anthropic と OpenAI が自社システムの耐量子暗号への移行を終える目標（重要システムはそれより前）

## 改善メモ

- 3ソースとも新規提案・障害の変化なし。Copilot は B-085 に Copilot Studio 課金ページ2本の改訂（差分を特定できない実例）を追加した
- 継続提案の最多: Master B-088（Gemini API changelog の URL 差し替え、33回目）、Copilot B-080（Cowork の Learn ページの恒久リダイレクト、37回目）、industry B-048（Gemini 一次 URL、34回目）。industry は見送り候補に B-007・B-023・B-024・B-036 を挙げている
- ソース間の差: 暗号の共同声明を Master は `[セキュリティ]`、industry は `[セキュリティ+予定]` とした。本サマリーは2027年上半期の移行目標を含むため `[セキュリティ+予定]` を採った
- ソース間の差: Claude Code 2.1.337 を Master は本日のハイライト2にしたが、本サマリーは 12-05 にハイライト済みのため、続報（npm `latest` への昇格と未掲載の変更点）だけをカテゴリに置いた
- ソース間の差: 事前学習の損失曲線を Master は Anthropic の研究記事として載せ、industry は「Anthropic と OpenAI の損失曲線の公開」として見送った。industry が言う OpenAI 側の公開は Master に無く、本サマリーでは確認できていない
- ソース間の差: industry の「今後の期限」には引き続き 12/8 の claude.ai Sonnet 4.6 と Copilot Studio の Sonnet 4.6 退役（2027-01-15・02-15）が無い。Power BI の MCP 既定オン（2027年1月）も Copilot にしか無い

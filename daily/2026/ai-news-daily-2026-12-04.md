# AI News Daily Summary — 2026-12-04

## 今日のハイライト

### 1. [廃止] OpenAI が Codex のモデル選択から GPT-5.6 Sol / Terra を外し、12/23 から既存スレッドも自動で切り替える — 5.6 系を前提にした Codex の作業は12月中に終わる

**要点**: OpenAI が 12/2、Codex のモデル選択から GPT-5.6 Sol と GPT-5.6 Terra を大半の利用者について外した。既存スレッドは当面使えるが、12/23 以降は次のメッセージ送信時に後継モデルへ切り替わる。5.6 系での出力の再現や比較は 12/22 までしかできない。

**詳細**:
- 切り替え先: GPT-5.6 Sol → GPT-6.2 Sol、GPT-5.6 Terra → GPT-6.1 Terra
- 対象外: Model Release Notes に例外があり、Daybreak Blue と UAE の推論レジデンシーを使うワークスペースが挙がっている（プラン別の範囲は書かれていない）
- 現在の Codex のモデル一覧: GPT-6.2 Astra / GPT-6.2 Sol / GPT-6 Astra / GPT-6.1 Sol / GPT-6.1 Terra / GPT-6 Luna
- API の deprecations ページに GPT-5.6 系の停止告知は無く、今回は Codex 側だけの変更である

- https://learn.chatgpt.com/docs/changelog
- https://learn.chatgpt.com/docs/models

### 2. [廃止+仕様] Copilot Studio の GPT Chat Latest が月ごとの版になり、10月版は 12/23 に延長なしで退役する — 「常に最新の1モデル」という前提が版の切り替えに変わった

**要点**: Copilot Studio の標準ハーネスの既定モデルが GPT Chat Latest (Nov 2026) になり、(Oct 2026) は 12/23 に退役する。延長は無い。エイリアスを使うエージェントは自動で移るが、10月版を指定したエージェントは 12/23 までに11月版で動作を確かめる必要がある。

**詳細**: `authoring-select-agent-model` が 12/3 01:02Z に `09b226e9`（`ms.date` 12/2）へ改訂された。
- 版の表記: OpenAI は番号つきの新モデルを出す代わりに GPT Chat Latest を継続更新しており、モデルピッカーは名前の後ろに月を表示する
- 既定: GPT Chat Latest (Nov 2026)（全13地域で Default。日本など9地域は cross-geo）
- 退役表: GPT Chat Latest (Oct 2026) → 置き換え先 (Nov 2026)、退役 **12/23**、延長（最大30日）は「No」
- 自動移行: エイリアスを使うエージェントと、モデルを編集できないマネージドソリューションのエージェントは、退役時にエイリアスの現行モデルか環境の既定モデルへ移る。再公開は不要
- 同じ表に GPT-6 Luna（Quick response / Think deeper）が標準ハーネスの GA として載り、「移行期間を長く、予測しやすく取りたいエージェント向け」と案内されている
- ⚠️ 11/19 掲載時の表は、GPT Chat Latest のメジャー版更新を30日以上前に告知すると書いていた。今回の退役は表への掲載から20日しかない

- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-select-agent-model

### 3. [破壊的変更] Dataverse のプラグイントレースログの3列が、2027-01-05 から管理者以外には空で返る — トレースログを読めれば中身まで読めるという前提が変わった

**要点**: System Administrator と System Customizer 以外のユーザーは、プラグイントレースログの Message Block・Configuration・Secure Configuration を読めなくなる。管理者ロールを持たない開発者やサポート担当は、1/5 までに新しい特権をロールへ足さないと調査に要る列が空になる。

**詳細**: MC1577303（12/3 公開）の告知。
- 対象列: Message Block、Configuration、Secure Configuration（プラグインの構成値など機微な情報を含みうるため）
- 読めるユーザー: System Administrator / System Customizer のロール保持者と、新しい特権 `prvViewPluginTraceLogSecureContent` を含むロールの保持者
- 時期: 2027-01-05 から地域ごとに段階適用し、2027-03-31 までに全面適用する
- それ以外のユーザーもレコード自体は開けるが、3列は空になる

- https://mc.merill.net/message/MC1577303

## カテゴリ別まとめ

### Anthropic / Claude

- [破壊的変更+新機能] **Claude Code 2.1.335** — Anthropic が 12/3 に出した版で、Enterprise Admin Console で管理する組織が「Allow local MCP servers」をオフにしていると、許可リストに無いローカル MCP サーバーを起動しなくなった。これまで動いていたローカル MCP が更新後に止まりうる
  - 追加: `claude mcp add --web` でリモート MCP をターミナルから claude.ai のコネクターとして登録できる（有料プラン）。ターン中断時の `Interrupt` フックイベント、古いモデル向けハーネスのコードを探して diff を示す `/claude-api harness-audit`、Linux の `/desktop`、`/access`
  - 組織向け: Windows の管理設定 `disableWindowsBashCommandSplit`、`claude plugin list --json` の `requiredByOrganization`、ゲートウェイの IdP サインインを SSH やディスプレイの無い Linux で完了できる。`forceLoginOrgUUID` が大文字の ID で自組織を拒む不具合も直った
  - computer use: 承認は2時間使わないと切れ（クリップボードとシステムショートカットは30分）、承認から24時間で必ず切れる。macOS では拒否される操作が増えた
  - self-hosted runner: `--git-ssh-rewrite ssh.bitbucket.org` が bitbucket.org にも掛かる。利用者の CLI より先に runner を更新しないと https でクローンされる
  - クラウドセッション: リポジトリの `.claude/skills` のプラグインと mod を読み込む。プラグインフォルダーの外を `../` で参照するフックは失敗する
  - npm は `stable` `2.1.332`、`latest` `2.1.335`、`next` `2.1.336`。不具合修正は76件
  - https://code.claude.com/docs/en/changelog
- [新機能] **Claude Platform の Terraform プロバイダー** — Anthropic が 12/3 にベータで公開し、ワークスペース・サービスアカウント・Workload Identity Federation と、Managed Agents のエージェント・環境・vault・スキルをコードで管理できるようにした。Google Cloud・AWS 上の Claude と Bedrock 上の Managed Agents では管理できる範囲が狭い。ソースアドレスは `anthropics/anthropic`
  - https://platform.claude.com/docs/en/release-notes/overview
- [観測] **Claude projects の Team 既定オンの開始日** — Anthropic の一次どうしが食い違っている。11/30 の記事は12月9日、サポートの release notes は12月17日と書き、どちらにも日付を改めた記載は無い
  - https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise
  - https://support.claude.com/en/articles/12138966-release-notes
- [動向] **インドの応用 AI ラボ** — Reuters によると、Anthropic が 2027年初頭にインドで少人数の応用 AI ラボを開き、中央・州政府や非営利団体と組んで既存モデルを公共分野に使う。販売ではなく政府との協働が目的だという（12/3）
  - https://www.thestar.com.my/tech/tech-news/2026/12/03/anthropic-to-launch-applied-frontier-ai-lab-in-india-in-early-2027
- [動向] **Claude Code の時間削減調査** — Anthropic が、IDC の4社調査で Claude Code の開発者1人あたりの時間削減が平均46.7%（週40時間中約18.7時間）だったとする記事を出した（12/3）
  - https://claude.com/resources/articles/understanding-the-business-value-of-claude-code
- [据え置き] **API release notes・退役一覧・research** — Anthropic の API release notes（最上位 12/1）、モデル退役ページ（Active 16件・最上位 2026-11-23 Claude Opus 4.5）、`/research`（12/2）、support の release notes（12/1）は動いていない

### OpenAI / Codex / ChatGPT

- [廃止] **`gpt-realtime-2` と `gpt-live-1` の削除** — OpenAI が 12/1 付で、両モデルを 2027年6月1日に API から削除すると廃止ページに載せた。後継は `gpt-realtime-2.1` と `gpt-live-1.1`（11/19 公開）で、音声モデルの廃止が旧 4o 系だけでなく現行世代にも及んだ
  - https://developers.openai.com/api/docs/deprecations
- [新機能] **API のヘルスアラート** — OpenAI が 12/3、エラー率・プロンプトキャッシュのヒット率・レート制限の使用率・サービスティアのあふれを監視し、メールか webhook で通知できるようにした。ルールはダッシュボードか、組織・プロジェクトの Admin API で管理する
  - https://developers.openai.com/api/docs/changelog
- [新機能] **ChatGPTforce** — Salesforce と OpenAI が 12/2、Salesforce の CRM 操作を ChatGPT と dots から使えるようにすると発表した。OpenAI はベータ、Salesforce は「提供中」と書いており、対象プランと料金は公表されていない
  - https://www.cmswire.com/customer-experience/salesforce-openai-launch-chatgptforce-integration/
- [版更新] **Codex CLI** — OpenAI の安定版は `0.173.0`（12/2）のままで、pre-release は `0.175.0-alpha.24` まで進んだ（12/3）。alpha の本文は版番号だけである
  - https://github.com/openai/codex/releases
- [据え置き] **deprecations の Feature 表・safety 系** — deprecations の Feature and endpoint 表の先頭（12/15 のセルフサービス fine-tuning 作成停止）、Deployment Safety Hub、misalignment reports（29件）、community Announcements は動いていない

### GitHub Copilot / GitHub

- [破壊的変更] **Copilot CLI v1.0.120** — GitHub が 12/3 に出した安定版で、従来形式のトランスクリプトに戻す選択肢を削除した。`CONCISE_TRANSCRIPT=false` を設定していても簡潔表示になる
  - 戻ったフラグ: `--remote` / `--no-remote` / `--remote-export` / `--no-remote-export` が復活した。非対話で `--remote` を使うと stderr に警告が出る
  - 追加: 信頼済みの Node.js モジュールを拡張より先に読み込む `--extension-preload`、`--blind` と `--model` の併用でモデル名を隠す
  - ポリシー: レート制限でポリシーを更新できないときも、直近のレジストリポリシーで許可された MCP サーバーは使える
  - https://github.com/github/copilot-cli/releases
- [観測] **Copilot changelog に届かない** — `github.blog/changelog/label/copilot/` は引き続き 301 で `blog.github.com` に転送されて読めず、WebSearch でも 11/25 より新しい項目は見つからない

### Microsoft 365 Copilot / SharePoint / ガバナンス

- [新機能+予定] **SharePoint のエージェント統制** — SharePoint 管理者は、サイト単位でエージェントのアクセスを可視化して止められるようになる。エージェント統制が Agent 365 の全体ビューだけではなくなった（SharePoint ブログ 12/3・MC1577171）
  - Agent Access Heatmap: 秘密度ラベル・部署・エージェント基盤ごとにアクセスを可視化し、Restricted Site Access と Restricted Content Discovery をその場で適用できる。GA は12月上旬〜下旬で、M365 E7 か Agent 365 のライセンスが必要
  - サイト単位のアプリ・エージェント制限（GA）: `Set-SPOSiteRestrictedAppAccessControlList` で、指定したアプリやエージェントブループリントを重要サイトや特定の OneDrive から拒否できる
  - エージェントの共有先制限（パブリックプレビュー・12月）: Agent 365 でテンプレート登録時に「Restrict collaboration by agentic users」を有効にすると、エージェントユーザーはマネージャーとしか共有できない
  - SharePoint Admin Agent の各スキルが GA、管理者向け Governance Hub は12月に GA。Agent rewind（エージェントの誤操作で削除・ロックされたリソースを指定時点に戻す）はプライベートプレビュー
  - https://techcommunity.microsoft.com/t5/microsoft-sharepoint-blog/microsoft-365-copilot-and-ai-agent-readiness-and-resiliency-with/ba-p/4573034
  - https://mc.merill.net/message/MC1577171
- [新機能] **SharePoint のアクセス拒否レポートの拡張** — SharePoint 管理者は、非管理デバイス・情報バリア・IP・認証コンテキストなどのポリシーで拒否された操作も、Actions Blocked by Policy レポートで確かめられるようになる（MC1577145）。パブリックプレビューは12月上旬、GA は 2027年1月中旬〜2月中旬
  - https://mc.merill.net/message/MC1577145
- [予定] **Teams モバイルの Facilitator で対面の会話を記録** — M365 Copilot のライセンスを持つ利用者は、Teams モバイルから対面の会話を書き起こし、話者を区別したメモ・要約・フォローアップを作れるようになる。12月中旬に全世界へ展開される（MC1577158）
  - https://mc.merill.net/message/MC1577158
- [予定] **Roadmap 12/2 バッチ** — Microsoft が新規13件・更新15件を起票したが、新規はほぼ Dynamics 365 と Teams・Edge で、Copilot 関連は更新分だけだった。Word の Legal プラグイン（571885・GA January CY2027）と GCC の Facilitator（577401・Rolling out）が該当する
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=&searchterms=571885

### Copilot Studio / Power Platform

- [予定] **Purview のレコード管理と Power Automate の連携** — Microsoft が GCC・GCC High・DoD での GA を、2027年2月下旬開始・5月中旬完了へ延ばした（従来は1月。MC1385583・12/2 更新）。保持期間が切れたアイテムに対し、管理者が選んだフローでラベルの付け替えや削除を実行できる機能である
  - https://mc.merill.net/message/MC1385583
- [据え置き] **Copilot Studio と Power Platform の一次** — What's New、課金レート表、ハーネス概要、PPAC の容量管理、ガイダンスハブ、Microsoft Copilot ハーネスのモデル表、非推奨一覧、Released Versions（2026.6.3）はいずれも前日から動いていない。各ブログの先頭も前日のままである
- [動向] **Copilot Chat のスキルとエージェントの使い分け** — Qiita の筆者が、Copilot Chat で SKILL.md や ZIP のアップロードでスキルを使い始め、宣言型エージェントとの役割分担を整理した（12/3）
  - https://qiita.com/Takashi_Masumori/items/fe06fe3d29959baf4480

### 開発ツール・エージェント

- [破壊的変更+新機能] **Devin 12/2 版** — Cognition が、組織・エンタープライズのプラグインをファイル一覧からアップロード・置き換える v3 API（beta）を追加し、CI からプラグインを公開できるようにした
  - Devin Review: Autoapprover のルールごとに Shadow mode を設定でき、承認せずに判定コメントだけを残せる
  - 送信 webhook: リダイレクトを追わなくなり、3xx は恒久的な配信失敗として扱う。webhook の URL は最終的な転送先を指す必要がある
  - v3 の一覧 API と Findings API: `total` は最初のページでだけ返る
  - https://docs.devin.ai/release-notes/overview
- [観測] **xAI の release notes に届かない** — 引き続き 301 で `docs.grok.com` に転送されて読めず、WebSearch でも 11/19 より新しい項目は見つからない
- [据え置き] **Cursor・Orca・TypeSafe AI** — Cursor（Grok Build）の changelog（11/6）とフォーラム（11/30）、Orca（`v1.4.287`）、TypeSafe AI（`sitemap.xml` の9件）は動いていない

### Google / オープンウェイト

- [新機能] **Gemini API の会話途中のシステム指示・ツール更新** — Google が 12/3、Interactions API（`v1beta`）で会話の途中にシステム指示と関数ツールを変えても、プロンプトキャッシュを保てる機能を public preview で追加した
  - 書き方: `user_input` の直前に `system_input` ステップを置き、`content` と `added_tools` / `removed_tools` を入れる
  - 対象: Gemini 4 の全モデル。関数ツールだけで、MCP サーバーのツールは対象外
  - 料金: 追加料金は無く、`system_input` のトークンは通常の入力単価、それより前のターンはキャッシュ単価のまま
  - https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/
- [新機能] **Meet の AI ナレーション付き動画まとめ** — Google が 12/3、Meet の録画と「Take notes for me」を使った会議の動画まとめを Google Vids で作るようにした。英語のみで、管理者による制御は2027年初めまで無い
  - https://workspaceupdates.googleblog.com/
- [新機能] **MedGemma 2** — Google が医療向けのオープンウェイトモデル `medgemma-2-26B-A4B-it`（約258億パラメーター）と `medgemma-2-E4B-it`（約80億）を Hugging Face で公開した。どちらも `private: false`・`gated: auto`（利用条件への同意で自動承認）で、ライセンスは `other`
  - https://huggingface.co/google/medgemma-2-26B-A4B-it
- [据え置き] **Gemini 4 Live（既報）** — 12/3 掲載の Gemini 4 Live / Live Translate について、TestingCatalog が単価（Live は音声入力 $3・出力 $12）と Antigravity の音声モードでの提供を報じたが、モデル ID は依然として確かめられていない
  - https://www.testingcatalog.com/google-launches-gemini-4-live-and-gemini-4-live-translate/
- [観測] **Amazon Ergo の派生リポジトリ** — Hugging Face の一覧 API で見ると、Amazon の `Amazon-FMR` に本体のほか `Ergo-bf16`・`Ergo-mxfp8`（11/27）と `Ergo-dspark`（11/30）が公開されている
  - https://huggingface.co/Amazon-FMR
- [予定] **MiniMax M4** — TestingCatalog によると、MiniMax が3T級の M4 を API と有料の MiniMax Code で提供し始めた。コンテキストは100万トークンで、重みは後日公開とされる（二次）
  - https://www.testingcatalog.com/minimax-rolls-out-3t-parameter-m4-model-on-apis-and-code/
- [動向] **DeepSeek のオープンウェイト公開条件** — DeepSeek が 12/3、フロンティア水準のモデルは内部で安全余裕を文書化できなければ重みを公開しないとする方針を出した。現行モデルが該当するとは言っておらず、V4 系は引き続き入手できる
  - https://qz.com/deepseek-open-source-limits-safety-policy-120326
- [据え置き] **定点の一次** — Gemini アプリ（11/19）、MCP blog（11/24）、Obsidian（12/2 1.16.0 Early access）、Simon Willison（12/1）、Apple Developer News（11/18）、HF の他の登録 org は動いていない

### 市場・政策

- [セキュリティ+動向] **耐量子暗号への早期移行** — NSA・CISA・ONCD が 12/2、最新の AI システムが暗号の基盤となる数学の問題を解けるとの報告を米国企業から受け、耐量子暗号（PQC）への早期移行を求める共同声明を出した。差し迫った広範な脅威は無いとしている
  - 支持: Anthropic・Amazon・Apple・Cloudflare・Google・Meta・Microsoft・OpenAI・Oracle が 12/2 に支持声明を出した。具体的な期限や自社製品の変更は書かれていない
  - Anthropic は、審査中で未展開の署名方式 HAWK に理論上の弱点を見つけたが、本番システムへの影響は無いと説明した
  - https://the-decoder.com/nsa-cisa-and-oncd-warn-of-ai-risks-to-current-encryption-systems/
  - https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
- [動向] **Cognition が評価額 $780億で調達** — Bloomberg によると、Cognition が $30億超を調達し、評価額は5月の $260億から約3倍になった（12/3）。年換算売上は9月の $9億から $14億超に増えたと同社は説明している
  - https://www.bloomberg.com/news/articles/2026-12-03/ai-coding-startup-cognition-valued-at-78-billion-in-new-round
- [据え置き] **Nvidia の提携と国内調査** — Nvidia × Inception、Nvidia × Reflection AI に続報は無く、MM総研・IDC Japan の新しい公表も無い。Similarweb の生成 AI トラフィックシェアは 10月分（Claude 11.5%）が最新である

## 直近の注目予定

- **12月上旬**: Teams のチャネル単位の Copilot がパブリックプレビュー（MC1562277）。SharePoint のアクセス拒否レポートの拡張がパブリックプレビュー（MC1577145）
- **12/7**: Cursor（Grok Build）の `@Cursor` を `@Build` に切り替え（Slack・GitHub・Linear・Jira）
- **12/8**: GitHub が過去1年に活動の無いリポジトリの Dependabot アラートを停止、Actions のホステッドランナーで ARM32 のサポート終了。Dataverse のエージェントユーザーが GA、M365 Copilot in Power BI が既定オン（MC1560996・MC1546429）
- **12/9 または 12/17**: Claude projects が Team の対象組織で既定オン（記事は 12/9、release notes は 12/17。止めるには Owner が Keep disabled）
- **12/9**: EU / EFTA / UK の M365 Copilot で Claude モデルが既定で有効に（MC1546438）
- **12/10**: さくらインターネットの「シンプルAI」提供開始（予定）
- **12/11**: OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `o3` / `o3-pro` が停止。ChatGPT の Advanced / Standard 音声モードが退役（二次）
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止。claude.ai/design の単体サイトが閉鎖
- **12/15**: OpenAI のセルフサービス fine-tuning ジョブの新規作成が全組織で停止。アンマネージドの開発者環境の削除が開始（MC1515303）
- **12月中旬**: M365 Copilot の Chat と Office のモデルの従量課金が GA（MC1557754）。Teams モバイルの Facilitator による対面の記録が展開（MC1577158）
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
- **2027年1月上旬**: Copilot ライセンス割り当て時のウェルカムメールを止める選択肢が無くなる（MC1575964）
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15**: Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限。アンマネージドの開発者環境が完全削除（MC1515303）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` / 旧 4o 系の音声・リアルタイムモデルが停止
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了（二次）
- **2027-01-31**: Power Platform 環境の保持ポリシー（閾値・除外）を設定する期限（MC1575771）。Purview の DSPM classic・DSPM for AI classic が退役（MC1481315）
- **2027-02-01**: 非アクティブなサンドボックス環境の削除が開始（MC1575771）。OpenAI `gpt-5.5-cyber-preview` が停止。ChatGPT Sites の超過課金開始。Google Workspace で外部 AI エージェントの MCP 利用の強制が開始
- **2027年2月**: VS Code の Copilot から Local harness を削除
- **2027-02-10**: Claude Meetings の成果物の無料期間が終了。OpenAI `gpt-image-2` が停止
- **2027-02-15**: Copilot Studio の Claude Opus 4.8・Opus 5・Sonnet 4.6・Sonnet 5 が退役
- **2027-02-26**: OpenAI `whisper-1` ほか転写系と `/v1/audio/translations` が停止
- **2027年2月下旬〜5月中旬**: Purview のレコード管理と Power Automate の連携が GCC・GCC High・DoD で GA（MC1385583）
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に。Gems 廃止（Business / Enterprise、以降）
- **2027-03-08**: Fable 5.2 ローンチ特典のリセットが失効
- **2027-03-30**: MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31**: プラグイントレースログの列制限が全面適用（MC1577303）。Copilot in 30 の試用オファーと M365 E7 AI Activation Offer が終了
- **2027-04-01**: OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止。Google Workspace API の Scaled 枠の課金開始
- **2027-05-17**: GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍に
- **2027-06-01**: OpenAI `gpt-realtime-2` / `gpt-live-1` が停止（→ `gpt-realtime-2.1` / `gpt-live-1.1`）。キャンバスアプリのモダンテーブルコントロールが使えなくなる（MC1575863）
- **2027-09-15**: Dataverse for Teams 環境の削除が開始（MC1515294）

## 改善メモ

- 新規提案・障害の変化は3ソースとも無い
- 継続提案の最多: Master B-088（Gemini API changelog の URL 差し替え、31回目）、Copilot B-080（Cowork の Learn URL の移設、35回目）、industry B-048（Gemini 一次 URL、32回目）。industry は見送り候補に B-007・B-023・B-024・B-036 を挙げている
- ソース間の差: Claude Code 2.1.335 を Master と industry の両方がハイライトにした。本サマリーは期限つきの3件（12/23・12/23・1/5）をハイライトに採り、Claude Code はカテゴリへ置いた（タグは両ソース共通の `[破壊的変更+新機能]`）
- ソース間の差: 耐量子暗号の共同声明を Master は `[動向]`（企業の支持声明）、industry は `[セキュリティ]`（米政府3機関の声明と HAWK の弱点）とした。本サマリーは industry の記載をベースに `[セキュリティ+動向]` とした
- ソース間の差: Devin 12/2 版を Master は `[新機能]` とした。本サマリーは webhook がリダイレクトを追わなくなる既存挙動の変更を含むため `[破壊的変更+新機能]` とした
- ソース間の差: Gemini 4 Live を Master は本日の新規として載せたが、本サマリーでは 12/3 に既報のため `[据え置き]` とした
- `gpt-realtime-2` / `gpt-live-1` の廃止告知（12/1 付）は industry が本日の行単位の突き合わせで初めて検知し、Master の deprecations 定点（「動いていない」）は検知していない。Master の deprecations 確認がモデル表の新規行を見落としている可能性がある

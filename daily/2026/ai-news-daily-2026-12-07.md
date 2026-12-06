# AI News Daily Summary — 2026-12-07

## 今日のハイライト

### 1. [予定+動向] Anthropic が次のフロンティアモデルの事前学習を11月から1月へ少なくとも6週間遅らせた — 次の Claude の時期は、Anthropic が安全策に満足するかどうかで決まるようになった

**要点**: Anthropic の CEO Dario Amodei が 11/30 の論考で、次のフロンティアモデルの事前学習を1月へ遅らせたと書いた。1月時点で安全策に満足できなければさらに延ばす。次の Claude の時期は、計算資源ではなく安全策の進み具合で決まるようになった。

**詳細**: 論考「We Must Pace the Frontier, Part 2」（11/30）による。一次の `darioamodei.com` には Master の環境から届かず、内容は複数の二次記事の一致で取った（一次未到達）。Master は1週間取りこぼしていた。
- 理由: モデルの重みを守るセキュリティと、アライメントの質を上げる時間を取るため。安全上の事故が起きたからではないと書いている
- 14日の待機: 最先端を押し上げたモデルは、最初の14日間、将来のモデルの能力を上げる研究に使わない（安全性・アライメントの研究は除く）。期間は延ばす可能性がある
- 法制化の提案: リスク評価、試験と監査、外部評価者の常駐、再帰的自己改善への速度制限、フロンティアの歩調合わせの5原則を挙げた。法律上の待機期間は当初60〜90日とする案を示している
- 社内の手当て: 外部評価者の受け入れを始め、100人以上の技術者を安全・セキュリティの仕事へ移した。既存の製品と小規模な研究は続ける（いずれも二次）
- 関連: 12/4 の Kaplan の能力指標 AECI の記事（12-06 既報）、TestingCatalog の「Opus Next / Sonnet Next」報道（12/5・未発表）とあわせて読む

出典:
- https://darioamodei.com/post/we-must-pace-the-frontier-part-2 （一次・未到達）
- https://www.unite.ai/anthropic-to-test-14-day-wait-before-new-models-help-improve-future-ai/
- https://www.developersdigest.tech/blog/anthropic-delays-next-model-pace-the-frontier-part-2
- https://lesswrong.com/posts/bvqZHuGPcPM9cqRAs/on-dario-s-second-pacing-the-frontier-essay

### 2. [新機能] Copilot Studio の Microsoft Copilot ハーネスで computer use がプレビューになった — このハーネスでは、管理者がサイトを許可するまでエージェントは1サイトも開けない

**要点**: Microsoft Copilot ハーネスのエージェントが、クラウドの Edge ブラウザーで Web サイトを操作できるようになった（preview・地域順に展開中）。標準ハーネスと違い、許可サイトを明示的に選ぶまで1サイトも開けず、開けるのも HTTPS の公開サイトに限られる。

**詳細**: Learn の `agents-experience/computer-use-overview`（12/5 01:03Z `70014721`・`ms.date` 12/4）による。月曜の週次突合で見つかった。同じコミットで標準ハーネス側の `computer-use` / `faqs-computer-use` も改訂された。
- 前提: モデルが Claude Opus 5.5 か GPT-6.1 Sol であること。作成者は Build タブの「Computer use」でオンにし、ツールの追加や専用の指示は要らない
- 管理者の設定: PPAC の Copilot > Settings の「Computer use」は両ハーネス共通の環境単位の設定で、標準ハーネスでは GA、Copilot ハーネスでは preview。「Manage website access」で All websites か、許可サイトの列挙を選ぶ
- 許可の書き方: ドメイン単位で照合し、`contoso.com` はサブドメインを含まない。`*.contoso.com` は親ドメインを含まないので、両方を並べる
- 固定の制約: HTTPS のみで、HTTP への転送と IP アドレス指定も止まる。イントラネット・オンプレミスのアプリには許可しても届かない。SmartScreen は常時オン
- データと費用: 操作ごとのスクリーンショットを最大28日保存する。会話ごとに新しいブラウザーが立ち上がり Cookie は残らない。長いタスクほど Copilot Credits を多く消費する

出典:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/computer-use-overview

### 3. [新機能] Stably AI が Orca `v1.4.292` で、複数のリポジトリを1つのプロジェクトとして扱えるようにし、Gemini CLI を対応エージェントに戻した — リポジトリごとにプロジェクトを分ける前提が要らなくなった

**要点**: Stably AI が 12/6 公開の Orca `v1.4.292` で、フォルダーに入った複数のリポジトリを1つのプロジェクトにまとめ、リポジトリごとの worktree と合算したソース管理画面で扱えるようにした。どのエージェントでもチャットを分岐・巻き戻しできるようになった。

**詳細**:
- Claude Code: 使っていない Claude のチャットを、プロンプトキャッシュが切れる前に圧縮する。Claude の記録から取り込んだチャットにも圧縮の区切りを出す
- Gemini CLI: ターミナル・チャット・ボットのエージェントとして戻った。Gemini Code Assist Standard / Enterprise、Vertex AI、有料 API キーの利用者が対象
- 追加エージェント: MiniMax CLI（MiniMax Code）で MiniMax M4、Qoder CLI CN を構造化チャットのエージェントとして登録した
- 巻き戻し: チャットと一緒にワークスペースのファイルも巻き戻せる
- WSL: WSL ホストが既定でオンになり、起動時に WSL のディストリビューションへつなぐ。アカウント自動切り替え（12-06 既報）は Beta に上がった
- Codex に関する変更はリリース本文に無い

出典:
- https://github.com/stablyai/orca/releases

## カテゴリ別まとめ

### Anthropic / Claude

- [予定] **claude.ai の Sonnet 4.6 は明日外れる（残り1日）** — Anthropic が 12/8 に、claude.ai の Free / Pro / Max / Ultra のモデル選択から Claude Sonnet 4.6 を外す（→ Sonnet 5.5）。API の `claude-sonnet-4-6` は Active のままで、暫定退役日は 2027-02-17 以降である
  - https://claude.com/changelog
- [予定] **Claude projects の Team 既定オン（再告知）** — Anthropic が新設計のプロジェクトを、対象の Team 組織で既定オンにする。industry は 11/30 の記事に沿って 12/9 とし、Owner が「Keep disabled」を選ばない限り止まらないと書いた。release notes の 12/17 との食い違い（12-04 既報）は解けていない
  - 並列のスレッドはプランの利用枠を単一チャットより速く使う。Chat タブで作れば Cowork、Code タブで作れば Claude Code として課金される
  - 対象外: HIPAA 対応構成、データ保持ゼロ、顧客管理の暗号鍵、Amazon Bedrock など第三者経由の利用
  - https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise
- [据え置き] **Claude Code と Claude の一次** — Claude Code の changelog（`2.1.337`）と npm（`stable` `2.1.332`、`latest` / `next` `2.1.337`）、API release notes（12/4）、`claude.com/changelog`（12/4）、`/news`（12/5）、`/research`（12/4）、モデル退役ページ（Active 18行）は前日から動いていない

### OpenAI / ChatGPT / Codex

- [新機能] **Admin API の組織設定エンドポイント** — OpenAI が 12/4、管理者が組織の表示名と説明、プロジェクトが使えるサービスティア、プロジェクト API キーとサービスアカウント API キーの作成可否を API で読み書きできるようにした。Master と industry が同じ内容で載せた
  - 対象: `v1/organization`・`v1/organization/service_tier_settings`・`v1/organization/api_key_settings`。Admin API キーが要る
  - 経路: Admin API、OpenAI CLI、対応 SDK、OpenAI の Terraform provider から設定できる
  - https://developers.openai.com/api/docs/changelog
- [新機能] **ChatGPT の Tax Checkup** — OpenAI が米国の ChatGPT で、いくつかの質問に答えると納付額か還付額の概算と、確かめるべき控除を示す機能を出し始めた（12/3 の release notes・二次）。Free / Go / Plus / Pro で Finances をオンにした利用者が対象で、申告や支払いはしない
  - https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [版更新] **Codex `0.176.0-alpha.26`** — OpenAI の Codex は pre-release `0.176.0-alpha.26`（12/6）まで進んだ。安定版は `0.174.0` のまま
  - https://github.com/openai/codex/releases
- [据え置き] **OpenAI のその他の一次** — ChatGPT & Codex changelog（12/4）、deprecations（先頭は 12/15 の fine-tuning 作成停止）、Deployment Safety Hub（12/2）、misalignment reports（29件）、community Announcements（12/2）は動いていない

### Microsoft / Copilot Studio / M365

- [仕様] **Frontier Tuning の管理者ガイド** — Microsoft が、Frontier Tuning（旧 Copilot Tuning）のチューニング環境と、そこから公開されたエージェント・スキルを管理者が統制する手順を Learn に載せた（`copilot-tuning-admin-guide`・12/3 `253f02ab`）。同じコミットで Tuning の11ページが改名された
  - Agent 365: M365 管理センターの Agents > Registry で Platform フィルターに「Frontier Tuning」を選ぶと、チューニング環境から公開されたエージェントだけを絞り込める
  - SharePoint Embedded: チューニング環境ごとにコンテナーが1つでき、サンプルプロンプト・スキル定義・評価基準・学習データが保存される。推論時のプロンプトは書き戻さない限り保存されない
  - 支出の止め方: 作成者に割り当てた Work IQ の支出ポリシーを外すと、その作成者が公開したエージェントとツールが全利用者で止まる
  - https://learn.microsoft.com/en-us/copilot/manage/copilot-tuning-admin-guide
- [観測] **従量課金の対象サービス一覧の改訂** — Microsoft が Copilot Credits の従量課金の対象一覧（18サービス）を 12/3 に改訂したが、Copilot Agents with Work IQ と Sales Development agent が今回加わったのかは前回の本文が無く特定できない
  - https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits
- [新機能] **Intelligent Terminal `v0.3.33`** — Microsoft が 12/2 の版で、AI エージェントが作業状態を端末に知らせる OSC 7501 に対応し、ACP 対応の任意のエージェント CLI をサイドバーとセッション管理で使えるようにした
  - OSC 7501: 対応ツールが自分の状態をサイドバーへ送る。SSH 越しのプログラムからも届く
  - カスタムエージェント: ポリシーが許せば専用の端末プロファイルを持てる（例: Pi・Qwen・Kimi）。再開時のフラグを設定でき、選んだセッション ID を付けて再開する
  - https://devblogs.microsoft.com/commandline/intelligent-terminal-v0-3-33-quality-improvements-across-agents-sidebar-and-sessions/
- [据え置き] **Copilot Studio・M365 の一次と GitHub Copilot CLI** — Copilot Studio What's New、モデル表3本、課金レート表、M365 Copilot Release Notes（December 01）、Cowork、非推奨一覧、Purview、Partner Center 12月は前日から変わっていない。Message Center の先頭は MC1470884、Roadmap は 12/4 23:55Z のまま。Copilot CLI も `v1.0.121` / `v1.0.122-1` のままである
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
- [動向] **SharePoint リストから作る Power Apps の自動生成アプリ** — Qiita の筆者が、米国リージョンの環境で SharePoint リストから生成されるキャンバスアプリが、Microsoft Lists に似た一覧画面と新規・編集の別画面の構成に変わったことを確かめた（12/6）。詳細表示の画面は無く、Learn の `app-from-sharepoint` にはまだ説明が無い
  - https://qiita.com/yamad365/items/f20d862eef395f05ff6d

### Cursor / xAI / その他エージェント

- [予定] **Grok 4.8 の公開示唆** — TestingCatalog によると、xAI が Grok 4.8 の予告を出し、12/9 の公開を示唆している（12/6・二次・未発表）。xAI の release notes には届かず確かめられない
  - https://www.testingcatalog.com/
- [予定] **Cursor の `@Build` 切り替え（本日）** — Cursor（Grok Build）が本日 12/7、Slack・GitHub・Linear・Jira などの `@Cursor` を `@Build` に切り替える予定日を迎えた
  - https://forum.cursor.com/c/announcements/11
- [据え置き] **Cursor・Devin・Google・MCP ほか** — Cursor の changelog（11/6）とフォーラム（11/30）、Devin（12/4）、TypeSafe AI、Workspace Updates（12/4）、Gemini アプリ（11/19）、`blog.google`（12/3）、MCP blog（11/24）、Obsidian、Apple Developer News は動いていない。HF の登録 org にも新しいリポジトリは無い

### AI 業界・市場動向

- [動向] **米国で生成 AI に払っている人は 2.9%** — Harvard Business School の Mark Egan らが、Fiserv の決済データ 1,140億件（2021年初〜2026年4月）から算出した（10月公表、Fortune が 12/6 に報道）。主要4社の1年後の継続率は 20〜45% で、Netflix・Spotify の約70%を下回り、有料利用者は年収 $20万超の層に偏る。一次には届かず、数値はスニペットで確認した
  - https://library.hbs.edu/working-knowledge/gen-ai-has-many-fans-but-few-consumers-pay-for-it
- [動向] **OpenRouter で Google の支出が Anthropic を上回った** — OpenRouter が、11/30 の支出で Google 製モデルが Anthropic を抜き、総支出でも首位になったと X に投稿した。2026年に入って初めてである（TLDR AI 12/1号経由）
  - https://x.com/OpenRouter/status/2127441848339988867
- [動向] **Discovery Loop が $12億のシードを調達** — Jeff Dean 氏の新会社 Discovery Loop が、Radical Ventures と Khosla Ventures の主導で $12億を調達したと TechCrunch が 12/2 に報じた。AI に研究の実験を回させる会社で、版管理やクラスタースケジューラーを自前で作ったという
  - https://techcrunch.com/2026/12/02/jeff-deans-new-startup-discovery-loop-raises-whopping-1-2b-seed/
- [据え置き] **耐量子暗号の9社共同声明と未決案件** — industry が載せた 12/2 の9社共同声明は 12-04 既報で、続報は無い。EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition にも続報は無く、Similarweb は 10月分（Claude 11.5%）が最新のまま
  - https://www.anthropic.com/news/joint-statement-post-quantum-cryptography

## 直近の注目予定

- **12月上旬**: Word / Excel の Plugin Registry の GA 展開が完了（MC1578590）。Agent 365 のサードパーティエージェント監視がパブリックプレビュー（MC1480873）。Cowork でブランドキットの名指しが行き渡る（MC1579701）
- **12/7（本日）**: Cursor（Grok Build）の `@Cursor` を `@Build` に切り替え（Slack・GitHub・Linear・Jira）
- **12/8**: claude.ai の Free / Pro / Max / Ultra のモデル選択から Claude Sonnet 4.6 が外れる（→ Sonnet 5.5）。GitHub が過去1年に活動の無いリポジトリの Dependabot アラートを停止、Actions のホステッドランナーで ARM32 のサポート終了。Dataverse のエージェントユーザーが GA、M365 Copilot in Power BI が既定オン（MC1560996・MC1546429）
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
- **2027年1月**: Anthropic が次のフロンティアモデルの事前学習を始める予定（安全策に満足できなければさらに延期・二次）。Power BI の MCP サーバーエンドポイントが未構成テナントで既定オン（MC1579699）。Purview DLP の Copilot Studio エージェント向けがプレビュー（Roadmap 582697）。Work IQ API の Copilot コネクタ対応が展開（MC1538999）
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

- 新規提案: Master B-099（`darioamodei.com` の論考を Anthropic Blog / News 項の副 URL と検索キーワードに加える）
- 継続提案の最多: Master B-088（Gemini API changelog の URL 差し替え、34回目）、Copilot B-080（Cowork の Learn ページの恒久リダイレクト、38回目）、industry B-048（Gemini 一次 URL、35回目）
- 障害の変化: Master で `darioamodei.com`、industry で `library.hbs.edu` がゲートウェイ拒否（いずれも新規）。Master の週次復旧チェックでは復旧 0件
- ソース間の差: Claude projects の Team 既定オンを industry は本日のハイライト1（`[破壊的変更+新機能]`）にしたが、12-04 に既報で続報が無いため、本サマリーは `[予定]` の再告知としてカテゴリに置いた。開始日も industry は 12/9 のみを書き、release notes の 12/17 との食い違いに触れていない
- ソース間の差: 耐量子暗号の9社共同声明（12/2）を industry は新規の `[セキュリティ+動向]` として載せたが、12-04 に既報のため `[据え置き]` に寄せた

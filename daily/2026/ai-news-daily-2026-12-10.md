# AI News Daily Summary — 2026-12-10

## 今日のハイライト

### 1. [破壊的変更+セキュリティ] Anthropic が Claude の Microsoft 365 コネクタで、既定オフだった書き込みツールを 12/9 から順次オンにし始めた — 管理者が止めていなければ、Claude が M365 に書き込めるようになる

**要点**: 11/9 より前に M365 コネクタを追加した Team / Enterprise では、ブロックされていない書き込みツールが「Always ask」で順次オンになる。これまで書き込みは明示的に有効化しない限り動かなかったが、何もしなければ使える状態に変わる。

**詳細**:
- 対象: 11/9 より前にコネクタを追加した、条件を満たす Team / Enterprise の組織。既定オフで、管理者がブロックしていないツールだけ
- 保存済みの設定は残る: ブロックしたツールやコネクタは Blocked のまま
- 確認なしの実行: ツールを「Always allow」にしている場合や「Automatically approve」モード、一部の予定タスクでは、Claude が誰にも聞かずに書き込める
- 設定を保存するとすぐ効く: ブロックを外したツールがオンになり、メンバーが以前選んだ Always allow も効く
- 止めたいツールは、展開が届く前に管理画面でブロックしておく必要がある

出典:
- https://claude.com/changelog/microsoft-365-write-tools-turning-on

### 2. [料金+破壊的変更] Microsoft が Sales Development Agent と Service Agent を Copilot Credits の課金対象にした — 2027-02-05 までにスペンディングポリシーを作らないと、既存のエージェントも止まる

**要点**: Frontier で無償で試せた2つのエージェントが 12/7 から有償プレビューになり、利用のたびに Copilot Credits を消費する。既存のエージェントがポリシー無しで動けるのは60日（2/5）か Frontier ライセンスの期限までで、それより後は課金管理者が作るポリシーが要る。

**詳細**: MC1584660（12/8・New feature）による。管理は M365 管理センターの Agent 365 で行う。
- 対象: Sales Development Agent（見込み客の調査からアウトリーチ・営業担当への引き渡しまで）と Service Agent in Microsoft 365（Outlook・Teams・Office アプリから従業員が顧客対応を行う）
- 前提: テナントが Frontier に参加していること（M365 Copilot か E7 のライセンスが1つ以上）。責任者となるユーザーで Copilot Credits の従量課金が有効であること
- 既定: どちらも既定はオフで、管理者が有効にするまで利用者は使えない
- 計上先: 全インスタンスの利用は Agent Manager に積み上がり、個別の上限とポリシー共通の上限の両方に数えられる。要件は GA で変わることがある

出典:
- https://mc.merill.net/message/MC1584660

### 3. [破壊的変更+新機能] Claude Code `2.1.340` が accept edits モードの `mv` に毎回確認を求め、管理者が effort を固定できる `lockedEffortLevel` を加えた — 無人実行は許可ルールが無いと止まる

**要点**: Anthropic が 12/8 に出した Claude Code `2.1.340` で、accept edits モードは `mv` のたびに確認を求めるようになった。ヘッドレス・バックグラウンド・予定実行は `Bash(mv *)` のような許可ルールが無いと止まり、「accept edits なら無人でファイル移動まで通る」前提が崩れた。

**詳細**:
- 版の位置: `stable` `2.1.332`、`latest` `2.1.337`、`next` `2.1.341`（12/9。changelog 未掲載）。`2.1.340` はどの npm タグにも付いていない
- 管理設定: `lockedEffortLevel` で組織の effort を固定できる。`maxEffortLevel` や `forceLoginMethod` の書き間違いが警告なしで無視される不具合を直した
- ゲートウェイ: `managed.require_loaded_settings` で、組織の設定を読み込んでいない Claude Code からのリクエストを拒める。Claude Desktop が **12/17** に受け付けなくなる設定4つ（`chatTabEnabled` など）に起動時の警告を出す
- セルフホストランナー（破壊的変更）: セッションが `managed-settings.json` のクラウドプロバイダーとサインインコマンドを使い、そのクラウドの請求に乗る。不要な記載は更新前に消す必要がある
- auto mode: 安全チェックが警告した MCP サーバーのブラウザ・シミュレーター操作（Playwright のクリックなど）は、許可ルールがあっても止める
- その他: Team / Enterprise のログインが切れると保存済みの Console サインインで続けずに止まる。Windows の Bash のバックスラッシュの扱いを Git Bash に合わせた。frontmatter が 64 KB を超えるスキル等は読み込まない

出典:
- https://code.claude.com/docs/en/changelog
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://registry.npmjs.org/@anthropic-ai/claude-code

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude の M365 コネクタの書き込みツールの既定オン**（ハイライト1参照）
- **Claude Code `2.1.340`**（ハイライト3参照）
- [新機能] **Admin API / Compliance API の5機能** — Anthropic が 12/9 のリリースノートで、Enterprise 向けの管理・監査 API を広げた。
  - IP 許可リスト: Console と Enterprise の組織の IP 許可リストを Admin API で読み書きできる（ベータ）
  - Connectors API: `read:compliance_org_data` スコープの Compliance Access Key で、組織のコネクタとコネクタ申請を読める（Enterprise・ベータ）
  - 秘密度ラベル: Activity Feed と、ファイルメタデータ・チャットメッセージのエンドポイントが MIP ラベルを返す（ベータ）
  - Compliance API の Security posture はベータを終えた。セルフホストの Managed Agents は1回のリクエストで一時停止でき、Workload Authorization Grant（ベータ）でエージェントごとに OAuth トークンを取れる
  - https://platform.claude.com/docs/en/release-notes/overview
- [新機能] **Claude Enterprise の Microsoft Purview 秘密度ラベル対応** — Owner が選んだラベル付きのファイルとメールを、Claude が M365 コネクタと Office 用アドインで扱わないようにできるようになった（12/9）。
  - inference hooks のファイルチェック（ベータ）: 添付ファイルを、ラベルか内容で自社ツールが許可・拒否できる。既存の inference hooks 顧客では既定オフ
  - Compliance API: Word / Excel / PowerPoint / PDF のアップロードイベントにラベル ID が入る。すべてのラベルとアップロードを覆うわけではない
  - https://claude.com/resources/articles/microsoft-purview-sensitivity-labels
- [新機能] **Security Center の GA** — Anthropic が Claude Enterprise で、チャット・Cowork・Claude Code のセキュリティ設定を1ページで推奨値と見比べ、PDF で報告を出せるようにした（12/9）。Owner 以外もカスタムロールで閲覧でき、HIPAA 対応組織では既定オフである。認証や法令準拠を保証するものではないと明記している。https://claude.com/changelog/security-center-is-generally-available
- [新機能] **artifact の Explore ページ（ベータ）** — Team / Enterprise の利用者が、同僚の共有した artifact を探して「Make your own」で自分用に作り直せるようになった（12/9・Web とデスクトップ）。Enterprise では既定オフで、EU と UK では公開版を使えない。複製には元のファイルと保存データが含まれることがある。https://claude.com/resources/articles/explore-artifacts
- [仕様] **Centralized Management の複数 IdP 対応** — Anthropic が、GA にした Centralized Management で1社が複数の IdP を使えるようにした（12/8・GA は前日に既報）。https://claude.com/changelog/centralized-management-is-generally-available
- [動向] **Claude Code チームのレビュー選別** — Anthropic が、PR が45日ごとに倍増するなか、人がレビューすべき変更を選ぶ仕組みでマージ数を7倍超にし、revert を約3分の2減らしたと公表した（12/8）。https://claude.com/resources/articles
- [据え置き] **その他の一次** — `/news`（12/5 暗号の共同声明）、モデル退役ページ（最上位 Claude Opus 4.5、Active 16行）、Privacy Center の保持実務（最終更新 11/9）は動いていない。暗号解読の Usage Policy での禁止は前日に既報で、`/research` には 12/9 に多数エージェントの統治の論考が加わった。https://www.anthropic.com/research

### OpenAI / ChatGPT / Codex

- [破壊的変更+新機能] **Codex CLI `0.175.0`** — OpenAI が 12/9 の安定版で `codex cloud` と `codex apply` を削除し、`codex exec --cloud` に置き換えた。これらを呼ぶスクリプトは更新後に動かなくなる。
  - 代替: `codex exec --cloud` はスクリプトから Cloud タスクを実行・再開し、結果を JSON で流す
  - 非推奨: `-c` / `--config` は旧来の設定キーに限られる
  - 追加: `/diff` がワークツリー全体の変更を出す。`tui.max_conversation_width`、`/status` でのカスタムプロバイダーのレート制限表示、`plugin.json` での hooks 宣言
  - 変更一覧には Amazon Bedrock 対応や workload identity でのサインインも並ぶ（全文は未読）。pre-release は `0.177.0-alpha.2`（12/9）まで進んだ
  - https://github.com/openai/codex/releases
- [新機能] **ChatGPT の dot の専用メールアドレス** — OpenAI が 12/8、dot に専用アドレスを付けられるようにした。利用者はスレッドを転送するか CC に入れて作業を頼め、dot はメールで返信する。受信箱の接続は不要で、dot は本人からのメールと指示にだけ応える。Pro と Business に順次提供し、Enterprise はプレビュー中は既定オフで管理者が有効にする。同日に不動産仲介向けの Real Estate Agent プラグインも Free〜Business で公開した。https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [予定] **Codex CLI の `/dot`** — TestingCatalog によると、OpenAI が Codex CLI から常時稼働エージェント Dots を開く `/dot` を準備している。alpha のソースに `features.tui_dots`（既定オフ）として入っている（12/9・二次・未発表）。https://www.testingcatalog.com/openai-preparing-to-release-dots-support-for-codex-cli/
- [据え置き] **その他の一次** — API changelog（12/6 Java SDK 5.0）、deprecations（先頭は 12/15 の fine-tuning 作成停止）、Deployment Safety Hub、misalignment reports（29件）、community Announcements（12/2）は動いていない。ChatGPT の Advanced / Standard 音声の 12/11 退役は前日に既報である

### Microsoft / M365 Copilot / Copilot Studio / GitHub

- **Sales Development Agent と Service Agent の課金化**（ハイライト2参照）
- [新機能] **msagent CLI と MCP apps（プレビュー）** — 開発者が Copilot Studio のエージェントを、ターミナルだけで作成・テスト・デプロイできるようになった（12/9 の11月分月次ブログ）。
  - msagent CLI: 複数ターンのテストと評価をローカルで回せ、エージェントのソースをリポジトリにコミットして PR レビューにかけられる。NuGet では `Microsoft.Agents.Hosting.Cli`（0.2.132-beta・二次）
  - MCP apps: 接続した MCP サーバーの対話型 UI を Microsoft Copilot の会話内に表示する。中身はサンドボックスで動き、接続と認証の制御がそのまま掛かる
  - Copilot Studio のロードマップ AMA を Power Platform Community で 12/9〜16 に開く
  - https://www.microsoft.com/en-us/copilot/blog/copilot-studio/new-and-improved-mcp-apps-msagent-cli-and-other-powerful-agent-capabilities-in-microsoft-copilot-studio/
- [新機能] **Copilot / Cowork のセキュリティ・ガバナンス更新** — Microsoft が TC 4580096（12/8）で、Ignite の発表のうち次の項目を GA と案内した（既報分を除く）。
  - Cowork のツールガバナンス: 管理者が Agent 365 でプラグインとスキルの可用性・ブロック・割り当てを決められる
  - Copilot のメモリの保持と削除: Purview のデータライフサイクル管理で保持ポリシーを作れる
  - 自動ラベル付けの上限: 1日 50万ファイル（従来10万）、シミュレーション2,000万件（従来400万）
  - 2027年1月にプレビュー: SIT に一致するコンテンツをグラウンディングから外す DLP と、プロンプト添付ファイルの DLP 検査
  - https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/secure-and-govern-microsoft-copilot-and-cowork-ignite-2026/ba-p/4580096
- [予定] **Copilot の準拠版 Web 検索** — 規制業種と政府機関の管理者が、クエリをログに残さず国内で処理する Web 検索に切り替えられるようになる（同 TC 記事）。オンにするとグラウンディングは Microsoft 境界内の Web IQ インデックスだけになる。商用クラウドは CY2027 Q1、GCC / GCC High は Q2 に GA する
- [廃止] **Researcher のレポートビューアーと「Convert to」** — Researcher の利用者は、MC1584662 によると12月中旬から会話の中でレポートを読み、書き出しは「…」>「Export to」から行うようになる。Web とデスクトップが対象で12月下旬に展開を終え、モバイルは変わらない。https://mc.merill.net/message/MC1584662
- [新機能] **Cowork for GCC** — GCC の利用者が Cowork を GA で使えるようになり、Roadmap 571637 の status が 12/9 に Launched になった。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=571637
- [予定] **Teams の会議系の日程変更** — Microsoft が Teams の Copilot 関連3件の時期を更新した（12/8）。
  - MeetingAI ポリシーの分割（MC1532253）: GA が 2027年1月上旬〜中旬に延びた（従来は11月下旬〜12月上旬）。既存設定は自動で引き継がれる
  - 会議メモリーファイル（MC1429018）: 生成の開始がプレビュー 2027年2月上旬、GA 2月中旬〜下旬に1か月延びた
  - Write with Copilot（MC1584671）: 作成ボックスでの書き直し・トーン調整が12月中旬から展開され、12月下旬に終わる
  - https://mc.merill.net/message/MC1532253
- [予定] **Agent Builder のプロンプトのスケジュール** — Microsoft が MC1302906 で、定期実行プロンプトの作成機能の展開を見合わせた。再開時は別の Message Center 投稿で知らせる。https://mc.merill.net/message/MC1302906
- [料金] **教育機関向け Copilot の CSP プロモーション** — CSP で教育機関向けに M365 Copilot を新規300ライセンス以上購入すると、さらに 30% 割り引かれるようになった（Partner Center 12月）。既存顧客の純増も対象で、期限は 2027-06-30。https://learn.microsoft.com/en-us/partner-center/announcements/2026-december
- [新機能] **GitHub Copilot CLI `v1.0.124`** — GitHub が 12/9 の安定版で、Linux でも Computer Use を使えるようにした（アクセシビリティ設定をオンにする）。
  - 追加: 音声入力（`voice.language`）、OS ごとのサンドボックス規則（`sandbox.userPolicy.filesystem.platforms`）、`oauthClientId` なしのリモート MCP の `oauthScopes`
  - 管理設定: 企業の managed settings を使う長時間セッションが、1時間ごとのポリシー更新後に次のプロンプトを拒む不具合を直した
  - CLI フラグの削除と JSON 出力の形の変更は記載に無い
  - https://github.com/github/copilot-cli/releases
- [観測] **Copilot Studio 標準ハーネスのモデル表** — Learn が 12/9 に `authoring-select-agent-model` を再ビルドしたが、既定モデルと退役表は 12/5 の記録と同じで、差分は特定できなかった。`cowork-models` の再ビルドも同様である。https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-select-agent-model
- [据え置き] **その他の一次** — M365 Copilot Release Notes（December 01 バッチ7項目）、Copilot Studio What's New、課金ページ、非推奨一覧、Power Platform Blog は動いていない。`github.blog/changelog` は引き続き `blog.github.com` に転送されて読めない

### Google

- [新機能] **Gemini の業務エージェントと minis** — Google が 12/9、Workspace に Gemini agent と特化型エージェント「minis」を入れ始めた。管理者が有効にすれば Anthropic のモデルを選べ、OpenAI のモデルは 12/14 から試験提供する。Workspace の AI が Gemini 専用ではなくなった（二次・一次は未到達）。
  - 今すぐ使える: 新規にセルフサービスで契約した Business Standard / Plus。既存の Business / Enterprise は数週間かけて Plus プランから。既定では小型の Gemini モデルから自動選択する
  - minis: 個人用・チーム用のプレビューを 12/9 から10日かけて展開する。チーム用は会社のメールアドレスを持ち、グループチャット参加や下書きへの修正提案ができる。課金は従量制か上限付きサブスクリプション
  - 連携と対象外: Microsoft 365・Salesforce・Slack とも連携する。Enterprise Starter・Education・Google One は当初対象外で、規制業種向けの管理は 2027年初め
  - https://the-decoder.com/google-brings-rival-ai-models-into-its-gemini-business-agent-while-launching-minis-as-ai-teammates/
  - https://www.testingcatalog.com/google-brings-gemini-agent-and-minis-to-google-workspace/
- [新機能] **Gemini Notebook の利用状況レポート** — Google が、Admin コンソールの Gemini レポートで Gemini Notebook の利用を組織別・ユーザー別に見られるようにした（12/9）。Reports API（`gemini_in_workspace_apps`）と BigQuery のログエクスポートでも取れる。https://workspaceupdates.googleblog.com/
- [据え置き] **Gemini アプリ / API** — Gemini アプリの release notes（11/19）は動いていない。Gemini API changelog は `aistudio.google.com` に届かず確かめられない

### Cursor / xAI / その他エージェント

- [破壊的変更+新機能] **Devin Review の指摘の扱い** — Cognition が、Devin Review でフラグ水準の指摘を作らないようにした（12/8）。バグとセキュリティの指摘は必ず PR に投稿し、情報水準は Review 画面にだけ残す。指摘の投稿設定とリポジトリごとの上書き設定は削除された。https://docs.devin.ai/release-notes/overview
- [料金+新機能] **Meta Muse Ember 1.1** — Meta が小型モデル Muse Ember 1.1 を Meta Model API（`muse-ember-1.1`）で公開し、単価を下げた（12/8〜9）。
  - 料金: 100万トークンあたり入力 $0.07・出力 $0.35・キャッシュ入力 $0.002（1.0 比で入出力30%、キャッシュ50%減）。12/15 まで無料
  - 性能: Artificial Analysis Intelligence Index で 41 と、Claude Haiku 5.5（37）と GPT-6 Luna（28）を上回る
  - Google Cloud・Cloudflare でも使える
  - https://gigazine.net/news/20261209-meta-muse-ember-1-1/
- [版更新] **Orca `v1.4.300` / `v1.4.301`** — Stably AI が、ペアリングしたサーバーの WSL ホストで別のコンピューターからエージェントを起動できるようにした（12/9）。対応エージェントの追加と破壊的変更の記載は無い。https://github.com/stablyai/orca/releases
- [予定] **Grok 4.8** — xAI の Grok 4.8 は、示唆された 12/9 を過ぎても公式発表が見つからない（二次）。xAI の release notes は `docs.grok.com` に転送されて届かない
- [据え置き] **Cursor / TypeSafe / MCP ほか** — Cursor の changelog（12/7）とフォーラム（11/30）、TypeSafe AI、MCP blog（11/24）、Obsidian、Apple Developer News は動いていない。HF の登録 org に新しいリポジトリは無い

### AI 業界・市場動向

- [予定] **さくらインターネット「シンプルAI」** — さくらインターネットが、顧客システムへの AI 組み込み向けの月額課金サービスを本日提供開始する予定である。従量課金の「さくらのAI Engine」と違い予算を管理しやすく、モデルを長期に固定する方針を示した。料金の詳細は確認できていない。https://businessnetwork.jp/article/38850/2/
- [据え置き] **未決案件** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception / Reflection AI、SpaceX × Cognition などに続報は無い。MM総研・IDC Japan の新しい公表もなく、Similarweb の生成 AI シェアは10月分（Claude 11.5%）が最新のまま

## 直近の注目予定

- **2026年11月中（予定日経過）**: GitHub の cloud sandbox の課金開始（開始の一次は未確認）
- **12/9〜（展開中）**: Claude の M365 コネクタの書き込みツールが順次オン（止めるにはブロック）。Gemini の minis のプレビュー展開（約10日）
- **12/10（本日）**: さくらインターネットの「シンプルAI」提供開始（予定）
- **12/11**: OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `o3` / `o3-pro` が停止（→ `gpt-6.2-sol` / `gpt-6.1-terra` / `gpt-6-luna`）。ChatGPT の Advanced / Standard 音声モードが退役
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止。Claude Design の単体サイトが閉鎖。Gemini の業務エージェントで OpenAI モデルの試験提供開始
- **12/15**: OpenAI のセルフサービス fine-tuning ジョブの新規作成が停止。アンマネージドの開発者環境の削除が開始（MC1515303）。Google Pics の Nano Banana 3 が Scheduled Release で展開開始。Meta Muse Ember 1.1 の無料期間が終了
- **12/16**: 日本などの対象テナントで M365 のデータ保存先を選べるようになる（Partner Center 12月）。Copilot Studio のロードマップ AMA が終了
- **12月中旬**: M365 Copilot の Chat と Office のモデルの従量課金が GA（MC1557754）。Researcher のビューアーの退役と Teams の Write with Copilot の展開が開始（MC1584662・MC1584671）。Cowork の外部メール統制の一般提供が開始（MC1583195）
- **12月中（日付未公表）**: ChatGPT と Codex の利用枠が Plus・Pro・Business で1つの予算に統合（二次）
- **12/17**: Claude Desktop が `chatTabEnabled` など4つの設定を受け付けなくなる。Copilot Studio のワークフローのサービスプリンシパル認証が GA（MC1557509）。Claude projects の Team での既定オン（release notes 側の日付）
- **12/18**: Copilot から MAI-Code-1.1-Flash を廃止（→ 最新の MAI Code Flash）。Copilot Studio のワークフローの共同所有者への共有が GA（MC1575196）
- **12/23**: Codex の GPT-5.6 Sol / Terra のスレッドを自動で切り替え開始。Copilot Studio の GPT Chat Latest (Oct 2026) が延長なしで退役
- **12月下旬**: SharePoint の Agent Access Heatmap の GA 展開が完了（MC1577171）
- **12/25〜12/31**: Search の旧 Connector Analytics が退役（MC1575960）
- **12/30**: Copilot code review の課金先の既定が組織に変わる（Business / Enterprise）
- **12/31**: Claude Security の無償クレジットの対象期間が終了。Copilot の Fable 5 系の ZDR 例外が終了。MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01**: Anthropic の新しい開示期限（高・重大度30日）が、この日以降の報告に適用
- **2027-01-03**: Copilot デスクトップアプリのアプリ内ブラウズの既定オンに備える期限（MC1560922）
- **2027-01-05**: Dataverse のプラグイントレースログの3列の制限が段階適用開始（MC1577303）
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027年1月**: Teams 会議の MeetingAI ポリシーが GA（MC1532253・延期）。Purview DLP の SIT ベースのグラウンディング除外とファイル添付検査がプレビュー。Power BI の MCP サーバーエンドポイントが既定オン（MC1579699）。Anthropic が次のフロンティアモデルの事前学習を始める予定（二次）
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止（→ `gpt-6-luna`）
- **2027-01-15**: Copilot Studio の標準ハーネスで Claude Sonnet 4.6 が退役（延長あり）。Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限。アンマネージドの開発者環境が完全削除（MC1515303）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` / 旧 4o 系の音声・リアルタイムモデルが停止
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役（→ `claude-opus-5-5`）
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了（二次）
- **2027-01-31**: Power Platform 環境の保持ポリシーを設定する期限（MC1575771）。Purview の DSPM classic・DSPM for AI classic が退役（MC1481315）
- **2027-02-01**: OpenAI `gpt-5.5-cyber-preview` が停止。ChatGPT Sites の超過課金開始。Google Workspace で外部 AI エージェントの MCP 利用の強制が開始
- **2027-02-05**: Sales Development Agent と Service Agent にスペンディングポリシーが必要になる（MC1584660）。Power Apps の Test Studio でテストを作成・編集できなくなる（MC1582700）
- **2027年2月**: VS Code の Copilot から Local harness を削除。Teams の会議メモリーファイルの生成が開始（MC1429018・延期）
- **2027-02-10**: Claude Meetings の成果物の無料期間が終了。OpenAI `gpt-image-2` が停止
- **2027-02-15**: Copilot Studio の Microsoft Copilot ハーネスで Claude Opus 4.8・Opus 5・Sonnet 4.6・Sonnet 5 が退役
- **2027-02-26**: OpenAI `whisper-1` ほか転写系と `/v1/audio/translations` が停止
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に。Gems 廃止（Business / Enterprise、以降）
- **2027-03-05**: Test Studio でテストを実行できなくなる（MC1582700）
- **2027-03-08**: Fable 5.2 ローンチ特典のリセットが失効
- **2027-03-09**: M365 のデータ保存先の選択が発効（Partner Center 12月）
- **2027年第1四半期**: 商用クラウドで Copilot の準拠版 Web 検索が GA（GCC / GCC High は第2四半期）
- **2027-03-30**: MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31**: プラグイントレースログの列制限が全面適用（MC1577303）。Copilot in 30 の試用オファーと M365 E7 AI Activation Offer が終了
- **2027 春**: Siri AI 対応アプリの App Store 提出受付が開始
- **2027-04-01**: OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止。Google Workspace API の Scaled 枠の課金開始
- **2027-04-02**: Power Apps の Test Studio が提供終了（MC1582700）
- **2027-05-17**: GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍に
- **2027-06-01**: OpenAI `gpt-realtime-2` / `gpt-live-1` が停止。キャンバスアプリのモダンテーブルコントロールが使えなくなる（MC1575863）
- **2027年6月**: Purview DLP の Copilot Studio / Foundry エージェント向けが GA（Roadmap 582697・582698）
- **2027-06-30**: 教育機関向け Copilot の CSP プロモーションが終了
- **2027年上半期**: Anthropic と OpenAI が自社システムの耐量子暗号への移行を終える目標

## 改善メモ

- 新規提案: 3ソースとも無し
- 継続提案の最多: Master B-088（Gemini API changelog の URL 差し替え、37回目。B-095〜B-098 も再確認）、Copilot B-080（Cowork の Learn ページの恒久リダイレクト、41回目。B-086 に Message Center の新着の実例、B-085 に差分不明の再ビルドを追加）、industry B-048（Gemini 一次 URL、38回目。B-007 / B-023 / B-024 / B-036 を見送り候補に挙げた）
- 障害の変化: Copilot で `pnp.github.io` が復旧した（`curl` で HTTP 200）
- ソース間の差: Meta Muse Ember 1.1 を Master は `[動向]`、industry は `[料金]` とした。本サマリーは単価改定と新モデル公開の同梱として `[料金+新機能]` を採った
- ソース間の差: Gemini の業務エージェントは、Master が TestingCatalog（提供プランの範囲）、industry が The Decoder ほか（他社モデルの選択）を根拠とし、どちらも一次（`workspace.google.com` / `blog.google`）に未到達。内容は矛盾しないため1件に統合した
- ソース間の差: Devin Review の変更を Master は `[新機能]` としたが、投稿設定の削除と PR 投稿の強制を含むため本サマリーは `[破壊的変更+新機能]` とした

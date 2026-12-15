# AI News Daily Summary — 2026-12-16

## 今日のハイライト

### 1. [廃止] Claude Science の単体アプリが Pro / Max / Ultra / Team で本日 12/16 に終わる — 単体アプリの作業はその PC に残っており、自分で移さないと Claude 側に入らない

**要点**: Anthropic が Claude Science を Web とデスクトップの Claude に組み込み、単体アプリを Pro / Max / Ultra / Team では 12/16、Enterprise では 2027-01-08 で終えると公表した（12/15）。単体アプリの作業はインストールした PC かサーバーに保存されていて自動では移らない。「Claude に入れれば作業も引き継がれる」前提は成り立たず、そのマシンで移行手順を実行する必要がある。

**詳細**:
- 移し方: アプリを入れたマシンで `claude.ai/move-claude-science` を開き、プロジェクト・チャット・ファイル・プロジェクトのメモリーを移す。Pro / Max / Ultra はいつでも移せる。Team / Enterprise は管理者の許可が先に要ることがある
- 移らないもの: つないでいた研究室のマシンとクラスター。Claude 側で設定し直す
- Claude 側の機能: データベース検索、自前のクラスターでの長時間の解析と GPU ジョブ、コードつきで再現できる図。Team / Enterprise では作業を同僚に渡して続けてもらえる
- 提供: beta のまま有料プランに含まれ、料金は変わらない。Pro / Max / Ultra は `claude.ai/science` で有効にし、Team / Enterprise はオーナーが組織設定で有効にする
- 12/5 の時点では「単体アプリは終わる」とだけ書かれ、終了日は無かった

出典:
- https://claude.com/resources/articles/claude-science-easier-to-use-and-share

### 2. [料金+破壊的変更] GitHub が Copilot code review の既定の review effort を 2027-01-14 に Balanced から Adaptive へ変える — 何も設定していない組織では、PR ごとに Max（平均 $10）が選ばれうる

**要点**: GitHub が Copilot code review の Adaptive と Max、3種のスキャンを GA にした（12/15）。2027-01-14 から、どこにも effort を指定していない場合の既定が Adaptive になり、上限が許せば Max を選ぶ。レビュー費用の前提が「1回 $1.50 前後」から変わり、preview 中に保存した Max・Adaptive・スキャンの設定は preview を切っていた組織にも効くようになる。

**詳細**:
- 1回あたりの平均消費（GitHub の推定）: Lite 約 $0.25、Balanced 約 $1.50、Max 約 $10。新しい push のたびの自動レビューも毎回消費する
- Balanced のままにするには: 個人・リポジトリ・組織・Enterprise のいずれかの設定で Balanced を選んで保存する。Adaptive は上位で設定した上限の effort を超えない
- Max: 複数の提供元のモデルで独立にレビューし、結果を1つにまとめる
- 同時に GA: Secret Protection AI Scan・Dependency vulnerabilities・License compliance。いずれも既定はオフで、オンにするとクレジットを追加で使う
- 値引き: 12/15〜12/31（太平洋時間 23:59 まで）の Adaptive の自動レビューは 30% 引き。手動レビューと Lite / Balanced / Max の自動レビューは対象外
- 12/30 にはコードレビューの課金先の既定が組織に変わる（既報）

出典:
- https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/

### 3. [破壊的変更+新機能] Claude Code `2.1.347` で、`CLAUDE_CONFIG_DIR` を設定すると `~/.claude` の指示が読まれなくなり、`xargs` 経由の `rm` / `sed` は allow ルールで通らなくなる — 設定ディレクトリと権限ルールを前提にした手順を見直す必要がある

**要点**: Anthropic が Claude Code `2.1.347` の changelog を公開し、npm の `latest` も `2.1.347` に進んだ（12/15 時点は `next` だけで中身は不明だった）。設定ディレクトリの読み込み、TLS 証明書の検証、Bash の allow ルール、Agent SDK の権限判定が変わり、更新するだけで既存の手順が止まりうる。あわせて ID プロバイダーでサインインさせる管理設定が加わった。

**詳細**:
- 破壊的変更:
  - `CLAUDE_CONFIG_DIR`: 設定すると `~/.claude` の指示を読まない。残すにはその `CLAUDE.md` に `@~/.claude/CLAUDE.md` を書き、`rules` を `~/.claude/rules` へリンクする
  - TLS: CA と明示されていない、または別用途に限ったルート証明書・中間証明書を拒否する。発行し直して古いものを消す
  - `xargs`: `Bash(rm *)` や `Bash(sed *)` の allow ルールが `xargs` から動くコマンドに効かなくなる。確認を求められ、`claude -p` では拒否される
  - Agent SDK と Claude Code GitHub Actions: `$` や括弧を含む読み取り専用の Bash コマンドに、アプリの許可か `Bash` の allow ルールが要る
  - セルフホストランナー: `--nested-model-access` とサーバー管理設定を使うセッションの中から古い Claude Code を起動すると拒否される（03 のみ記載）
- 管理設定: `inferenceIdpOidc`（`ANTHROPIC_BASE_URL` と一緒に置くと `apiKeyHelper` なしで自社 IdP からサインイン）、`disableDirectMcpSkills`（Bedrock・Vertex・Foundry で MCP サーバー由来の skill を使う）、Enterprise Admin Console のサインイン期限を7日前から警告
- その他: `/eval-builder`（有料プランの beta）、home フォルダーやディスク全体を消す `rm` をスクリプト内でも拒否（macOS・Linux・WSL）、`/code-review` の「Important」ラベル廃止、Bedrock・Vertex・Foundry・ゲートウェイ経由で最初の応答待ちが5分で切れる（ベータヘッダーが1つ増え、プロキシが拒否するなら `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1`）
- npm: `stable` は `2.1.332` から `2.1.345` へ、`next` は `2.1.348` へ進んだ

出典:
- https://code.claude.com/docs/en/changelog
- https://registry.npmjs.org/@anthropic-ai/claude-code

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Science の単体アプリ終了**（ハイライト1参照）
- **Claude Code `2.1.347`**（ハイライト3参照）
- [破壊的変更] **Managed Agents の limited サンドボックスからの API 呼び出し制限** — Anthropic が 12/15、ネットワークを `limited` にした Claude Managed Agents のクラウドサンドボックスから Claude API を呼ぶと、段階的に拒否するようにし始めた。12/14 より前に受け付けていた呼び出しにもエラーが届き、「`api.anthropic.com` を許可すれば呼べる」前提は崩れた。https://platform.claude.com/docs/en/managed-agents/limited-sandbox-api-calls
  - 拒否される呼び出し: 別の Claude 組織（同じ会社の2つ目の組織も含む）のキーを使う呼び出し、サンドボックス内からのエージェント・セッション・環境・デプロイの作成と更新、vault の認証情報の保存、API でのメモリストア変更、サンドボックス内のセルフホストワーカー
  - エラーは 400・403・404 で、403 は `Access restricted by network policy. Contact IT Administrator.` を返す。マウントしたメモリストアは引き続き使える。別組織のキーをセッションの組織のキーに置き換えないよう Anthropic は警告している
  - 同日の Terraform provider の新版でも、一部の引数と属性がオブジェクトになった。文字列で設定すると `terraform plan` が止まり、文字列と比較するとエラーなしでリソースの変更・削除が起きうる
  - https://platform.claude.com/docs/en/release-notes/overview
- [廃止] **claude.ai/design の単体サイト閉鎖** — Anthropic が 12/14 に `claude.ai/design` の単体サイトを閉じ、そこでのチャットとコメントは読めなくなった。プロジェクトとデザインシステムは Artifacts ページから Claude へ移すか ZIP で落とせるが、期限は書かれておらず「閉鎖後しばらくして」消える。https://claude.com/changelog/claude-design-built-into-claude
  - Claude Design は Claude の中で Free から Enterprise まで使える。`/design-sync` は Claude にデザインシステムを公開する用途に変わり、単体サイト向けの MCP サーバーと `/design-login` は動かない
  - https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude
- [新機能] **Claude Desktop の SSH セッション GA** — Anthropic が Claude Desktop の Code タブの SSH セッションを GA にし、自分で管理するリモートマシン（Linux・macOS・Windows）で Claude Code を動かせるようにした（12/15・Pro / Max / Ultra / Team / Enterprise）。Claude Code はリモートで本人としてサインインしコマンドを実行するので、信頼できるマシンに限る前提である。https://claude.com/changelog/ssh-sessions-in-claude-desktop-are-generally-available
- [新機能] **Claude Code の MCP イベント購読** — Anthropic が Claude Code で、MCP サーバーが出すイベント（ビルドの完了など）を購読して反応させる機能を beta で出した（12/15・Pro / Max / Ultra）。ローカル端末で `2.1.345` 以降を `CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1` つきで起動する。https://claude.com/changelog/mcp-event-subscriptions-in-claude-code
- [新機能] **Salesforce in Claude GA** — Anthropic が Salesforce in Claude を Team / Enterprise で GA にし、Marketing・Revenue Cloud・B2B Commerce の skill を足した（12/15）。管理者が組織に接続し、各自が Customize > Plugins で追加して自分の Salesforce アカウントでサインインし、既存の権限の範囲で動く。https://claude.com/changelog/salesforce-in-claude-is-generally-available
- [新機能] **プロジェクト・タグ別の利用量と費用** — Anthropic が Usage and Cost Analytics API で、claude.ai のプロジェクトとプロジェクトタグごとに利用量と費用を分けて見られるようにした（Claude Enterprise の beta）。release notes の 12/10 付に後から足された項目で、Admin API のタグ付けと合わせて部門別の費用を自社の仕組みで集計できる。https://platform.claude.com/docs/en/release-notes/overview
- [新機能] **組織設定の Home とチャットのプロジェクト移動** — Anthropic が Team / Enterprise の管理者向けに組織の次の作業を1ページにまとめる Home を組織設定に加え（12/14 から展開）、Pro / Max / Ultra で自分のチャットを個人のプロジェクトへ移せるようにした（12/14・beta・移動は元に戻せない）。https://claude.com/changelog/home-in-organization-settings
  - https://claude.com/changelog/move-chats-into-projects
- [新機能] **Claude Enterprise の Auto ルーターの費用条件** — The Decoder が 12/15、Anthropic の社内テストでは Auto に切り替えても全体の支出はほぼ変わらず、既定を Sonnet か Haiku にしていた組織ではやや増える傾向があったと報じた（Auto 自体は 12/15 既報）。ゼロデータ保持・HIPAA 対応・顧客管理の暗号鍵を使う組織では Auto を使えず、ホーム画面ウィジェットは端末ごとに1日30回まで Claude を呼び出して利用上限から引かれる。https://the-decoder.com/claude-enterprise-gets-an-automatic-model-router-that-picks-between-haiku-sonnet-and-opus/
- [破壊的変更+新機能] **Plugins API の GA** — Anthropic が 12/14 に（12/15 既報） Plugins API の beta を終え、ヘッダーを付けない要求の応答で `content_scan.reason` の値がハイフンからアンダースコアに変わる（`credential-exposure` → `credential_exposure`）。https://claude.com/changelog/plugins-api-is-generally-available
- [動向] **ロシア軍への欺瞞的な勧誘作戦の摘発** — Anthropic・OpenAI・Meta が 12/15、ロシア軍へ外国人を勧誘する作戦が自社サービスを使っていたと公表した。Anthropic は9月に1アカウントを停止し、調査で少なくとも12アカウントが同じ作戦に使われ、モスクワ登録のソフトウェア会社を隠れみのにした少なくとも52人のチームが動かしていたと分かった。https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia
- [据え置き] **Anthropic の定点** — モデル退役ページ（最上位 2026-11-23 Claude Opus 4.5）と Privacy Center（2026-12-10 18:04 UTC）は動いていない。`/research` の 12/15 の3本は Economic Index のデータ公開と報告書、エージェントの規模拡大に関する Institute の論考

### GitHub Copilot

- **Copilot code review の既定 effort の変更**（ハイライト2参照）
- [新機能] **Copilot クラウドセッションの computer use** — GitHub が Copilot のクラウドセッションで computer use を使えるようにした（12/15）。Copilot がクラウドの sandbox でデスクトップアプリと組み込みブラウザを操作し、スクリーンショットと動画で結果を共有する。Copilot アプリ・VS Code・github.com・GitHub Mobile で使えるが、対象プランと課金は書かれていない。https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/
- [新機能] **Copilot のクラウド sandbox の拡張** — GitHub が Copilot のクラウド sandbox に、ファイルの閲覧とアップロード・ダウンロード、端末、ポート転送、Tailscale 接続を GA で加えた（12/15）。Copilot が作業中の環境でテストを走らせたり、社内ネットワークの資源に届かせたりできる。https://blog.github.com/changelog/2026-12-15-new-ways-to-build-and-test-with-copilot-in-the-cloud/
- [新機能] **Agent Merge のクラウド版がレビュー対応まで自動化** — GitHub が Agent Merge のクラウド版で、Copilot code review と人のレビュー、code scanning のアラートへの修正も自動で行うようにした（12/15）。リポジトリ管理者と組織オーナーは pull request policies で、全 PR に Agent Merge を既定で掛けられる。https://blog.github.com/changelog/2026-12-15-agent-merge-in-the-cloud-adds-review-fixes-and-easier-rollout-at-scale/
- [新機能] **PR の Artifacts タブ** — GitHub が PR に Artifacts タブを加え、人・アプリ・エージェントが Markdown か HTML の検証資料を添付できるようにした（12/15・public preview）。Copilot Automations はリポジトリ間のコピーとリンクでの共有ができ、この artifacts を読み書きできるようになった。https://blog.github.com/changelog/2026-12-15-pull-request-artifacts-public-preview/
  - https://blog.github.com/changelog/2026-12-15-copilot-automations-easier-sharing-and-new-tools/
- [予定] **GitHub Noodles の technical preview** — GitHub が、人とコーディングエージェントが決定事項・プロトタイプ・ホワイトボードを共有する作業場 GitHub Noodles を招待制の technical preview で出した（12/15）。https://blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/
- [版更新] **Copilot CLI `v1.0.127`** — GitHub が Copilot CLI `v1.0.127`（12/15）を出し、GPT の hosted tool search が MCP ツールを読んだあとの context 使用量の過大な見積もりを直した。手動の権限モードでは ACP セッションが読み取り専用のシェルコマンドの前にも確認するようになり、フラグの削除は無い。https://github.com/github/copilot-cli/releases

### Microsoft / M365 Copilot / Copilot Studio

- [新機能] **Copilot Cowork に Mistral Large 4** — Microsoft が Frontier Program の組織向けに、Copilot Cowork のモデル選択へ Mistral Large 4 を加えた（12/14〜）。Cowork で初めてのオープンウェイトモデルで、有効にするとデータは Mistral に渡り、DPA・Product Terms・データ所在地・SLA・Customer Copyright Commitment がどれも適用されない。既定は無効で、Auto の選択候補にも入らない。https://learn.microsoft.com/en-us/copilot/cowork/whats-new
  - 有効化: M365 管理センターの Copilot > Settings で「AI providers operating as independent processors」の Mistral AI に同意し、「Additional AI model choices (Frontier)」で有効にする（AI 管理者かグローバル管理者）
  - 前提: Copilot Credits の従量課金を構成する。GCC・GCC High・DoD とソブリンクラウドでは設定項目が出ない
  - `cowork-models` に「Open source and open weight models」節が新設された
  - https://learn.microsoft.com/en-us/copilot/cowork/cowork-models
- [仕様] **Copilot 利用状況レポートの「ライセンス済み」の数え方** — Microsoft が、M365 Copilot の利用状況レポートで「Microsoft Copilot with Graph-grounded chat」プランが有効な人だけを「ライセンス済み」と数えるように変えると告知した（MC1593018・12/15）。このプランを一部の人で切っている組織では、ライセンス済みの人数とアクティブ率が切り替え時に一度だけ下がる。展開は M365 管理センターが 12/15〜12/21、Viva Insights の Copilot Dashboard が 2027-01-15 まで。https://mc.merill.net/message/MC1593018
- [料金+予定] **SharePoint / OneDrive の Copilot のモデル選択** — Microsoft が Roadmap 582729（12/15 起票・GA January CY2027）で、Copilot Credits を有効にした組織の利用者が SharePoint と OneDrive の Copilot でモデルと推論の深さ（Light〜Max）を選べるようにすると告知した。既定の Auto はライセンスに含まれるが、特定のモデルを選んだチャットは Copilot Credits を消費する。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=582729
  - 同じバッチの 583088 AI in SharePoint（自然言語でサイト・ページ・リスト・ライブラリを作成・設定。GA February CY2027）と 579900 Sales Agent の CRM レコード操作（12月中旬プレビュー・GA June CY2027）も起票された
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?id=583088
- [新機能] **Excel の Copilot の Review edits** — Microsoft が、Excel の Copilot が加えた変更を利用者が一覧で確認し、該当セルへ移動して1件ずつか応答単位で元に戻せるようにすると告知した（MC1593033・12/15）。全世界で12月中旬から展開し、2027年1月下旬に完了する。管理者の操作は不要である。https://mc.merill.net/message/MC1593033
- [廃止] **Communication Compliance の Security Copilot 要約停止** — Microsoft が、Purview の Communication Compliance でレビュー担当者が Security Copilot のコンテキスト要約を作れないようにした（MC1593030・12/15 公開）。AI 生成の要約の来歴要件に対応するための停止で、11月下旬に始まり12月上旬に完了している。再開は Message Center で告知される。https://mc.merill.net/message/MC1593030
- [破壊的変更] **XSLT 廃止で Power Apps の旧画面が崩れる** — Microsoft が、主要ブラウザーが XSLT を外したため Power Apps の旧 Advanced Find・レポートビューアーなどが空白や崩れた表示になると告知した（MC1592704・12/15）。代替の無い機能（ダッシュボードエディター・レポートビューアー・レポートウィザード）は、レジストリで Chrome・Edge の XSLT を一時的に戻して使い、旧画面は修正されない。https://mc.merill.net/message/MC1592704
- [予定] **Teams の電話参加者への Copilot 同意確認の日程** — Microsoft が（12/6 既報）、電話（PSTN）参加者に録音・文字起こし・Copilot をまとめた1回の音声案内で同意を求める機能の展開日程を出した（MC1593027・Roadmap 582700）。全世界は2027年1月中旬〜下旬、GCC・GCC High・DoD は1月中旬〜2月中旬で、Copilot だけを使う会議にも掛かる。https://mc.merill.net/message/MC1593027
- [動向] **Partner Center の Azure AI 不正利用対策** — Microsoft が Partner Center の12月の告知で、Microsoft Foundry と Azure OpenAI を売る CSP パートナーに、新規顧客の確認強化と AI 消費の急増の監視を求めた（12/14）。規約違反や重大な不正の恐れがあると、Microsoft が対象サービスへのアクセスを制限することがあると書いている。https://learn.microsoft.com/en-us/partner-center/announcements/2026-december
- [据え置き] **Microsoft の定点** — Copilot Studio What's New（`486a58b1`）、課金ページ群、容量管理、Release Notes（December 01）、両ハーネスのモデル表、ガイダンスハブ、Purview、非推奨一覧（`629c45a9`）は前日から変わっていない。各ブログと TC の board にも Copilot の新着は無い

### OpenAI / ChatGPT / Codex

- [廃止+新機能] **ChatGPT の読み上げの旧音声が 2027-01-05 に終了** — OpenAI が 12/15、ChatGPT の読み上げ（Read Aloud）を新しい音声に切り替え始めた。旧モデルは Web の「設定 → 音声 → Read Aloud → Model」で21日間だけ選べ、2027-01-05 に旧モデルと選択肢がなくなり新モデルへ自動で移る。同日、Plus でも dot にメールアドレスを持たせてタスクを送れるようになった（Enterprise ではプレビュー中は既定オフ）。https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [観測] **OpenAI deprecations の更新** — OpenAI の deprecations の Upcoming モデル表は、12/11 に停止した `gpt-5` 系・`o3` 系など6行が Past へ移って27行になり、残りの停止日は前日と同じだった。セルフサービス fine-tuning は状態欄が「Restricted access」になり、12/15 に API とダッシュボードの Fine-tuning タブが使えなくなったと記載された。GPT-6.2 Astra の廃止告知はまだ無い。https://developers.openai.com/api/docs/deprecations
- [版更新] **Codex CLI の pre-release** — OpenAI が Codex CLI の pre-release `0.178.0-alpha.7`・`0.179.0-alpha.2`〜`alpha.4`（12/14〜12/15）を出した。本文は無く、安定版は `0.177.4` のまま。https://github.com/openai/codex/releases
- [据え置き] **OpenAI の定点** — API changelog（最上位 12/11 の5項）、community Announcements（12/14 Skydive で既報）、ChatGPT & Codex changelog（12/14）、Deployment Safety Hub（12/11）、misalignment reports（最新の First posted は 12/9）は動いていない

### Google / Gemini

- [新機能] **Mac 版 Gemini の computer use を無料ユーザーへ拡大** — Google が Mac 版 Gemini アプリの computer use を無料ユーザーにも広げた（12/15・米国・インド・日本・韓国の英語、18歳以上の個人アカウント）。専用の仮想ディスプレイで動くので自分の画面とカーソルはふさがず、使わせるアプリを選び、重要な操作は確認する。https://gemini.google/release-notes/
  - 同日の Mac 版: Apple のメール・メモ・リマインダー・カレンダー・メッセージとの連携（米国の英語）、チャットから docx / pptx / xlsx を作って横に並べて編集する機能（全世界）
  - Windows 版: Alt+G のミニチャット、ウィンドウ共有、サンドボックス内のローカルフォルダー参照（EEA・スイス・英国・ナイジェリアを除く。The Decoder）
  - https://the-decoder.com/google-opens-background-computer-use-to-free-gemini-mac-users/
- [据え置き] **Google の定点** — Gemini API の changelog・廃止ページ・料金ページの 12/15 の更新は Lyria 4 の GA と Lyria RealTime の停止だけで、音楽生成なので対象外とした。`gemini-4-argon` の転送と TTS preview の記載は変わっていない。`blog.google` の 12/15 の4本は Flow の動画エージェントと研究・調査の記事

### その他ツール・オープンウェイト

- [セキュリティ] **DeepSeek V4.1-Flash-1214 がハッキング評価で首位** — The Decoder によると、Blackbox Arena が試した20の構成のうち、DeepSeek V4.1-Flash-1214 は100課題中37課題（初回で28課題）を解いて首位だった（モデル自体は 12/15 既報）。1課題あたりの費用は $1.08 で最も安く、安全上の理由で依頼を断ったことは1度も無かった。オープンウェイトのモデルが、すぐ攻撃に使える水準に達したことを示す。https://the-decoder.com/deepseeks-newest-model-beat-rivals-on-hacking-performance-and-price/
- [仕様] **xAI の Ramp limits** — xAI が API の release notes に、モデルの利用量が急に増えたときに `429`（コード `slow_down`）を返す Ramp limits を書き加えた（December 節）。https://docs.grok.com/developers/release-notes
- [新機能] **Aqua Voice の Leaderboard** — Aqua Voice が Mac / Windows 版に、口述した語数を友人やチーム、全体で比べる Leaderboard を加えた（12/15）。PC にある Claude Code・Codex・Gemini のログを読んでコーディングエージェントのセッション時間を合計し、プロンプトは送らないという。Settings → Stats で Leaderboard を切ると集計も止まる。https://aquavoice.com/changelog
- [新機能] **Devin の red-team スキャンの失敗理由表示** — Cognition が Devin の red-team スキャンで、対象のファイアウォールやレート制限が通信を止めたときと、渡したアカウントでサインインできなかったときに理由を出すようにした（12/14）。パスワードとワンタイムコードの種はセッションの secret 参照で渡し、記録には値を残さない。https://docs.devin.ai/release-notes/overview
- [据え置き] **その他の定点** — Cursor（Grok Build）の changelog（12/7）とフォーラム（11/30）、Orca（`v1.4.310`）、DeepSeek の更新履歴（12/14）、TypeSafe AI、Meta、Cloudflare、MCP blog（11/24）、Obsidian、Simon Willison は動いていない。HF の登録 org（9 org）に新しいリポジトリは無い

### AI 業界・市場動向

- [動向] **OpenAI が企業の AI 利用格差の拡大を公表** — The Decoder によると、OpenAI は2026年に平均的な企業の AI 利用が2倍以上になった一方、上位10%の企業との差が開いたと分析した。上位10%のアクティブユーザー1人あたりの出力トークンは11月に中位企業の8.1倍（5月は4.9倍）で、企業の AI 出力に占めるエージェント（ChatGPT Work・Codex・dots）の割合は6か月で38%から76%になった。https://the-decoder.com/companies-are-using-more-ai-but-the-leaders-are-pulling-further-ahead-openai-says/
  - 一次の `openai.com` には届かなかった。8月の Enterprise Signals は「6月時点で8.3倍（1月は2.6倍）」としており、今回の「5月は4.9倍」と合わない。引用するときは版と時点を書き分ける
- [動向] **ITR の国内ソフトウェア・クラウド市場予測** — アイ・ティ・アールが、国内のソフトウェア・クラウド市場は2024年の3兆6868億円から2029年に約6兆4200億円になると予測した。成長率が最も高いのは基幹業務アプリケーション（2024〜2029年度の年平均 **16.3%**）で、ITR は AI の組み込みで SaaS の価値が高まると見ている。https://www.publickey1.jp/blog/26/202964000itr.html
- [動向] **Nvidia が中国向け AI チップ4製品の出荷を停止** — Reuters の情報筋報道を The Decoder が伝えたところでは、Nvidia が米規制に適合した中国向けの L20・RTX Pro 5000・RTX Pro 6000D などの出荷を止め、12月予定の RTX Pro 5500 と256枚構成のラック製品の計画も取りやめた。ByteDance・Alibaba・Tencent は合計300万枚超（$350億超）を発注していた。停止の理由と期間は明らかになっていない。https://the-decoder.com/nvidia-halts-shipments-of-four-us-compliant-ai-chips-to-china/
- [据え置き] **未決案件と国内事例** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition などの未決6件に続報は無い。Similarweb 11月値（Claude 13.2%・ChatGPT 55.6%）は二次報道のみのままで、国内の導入事例と JDLA にも採録対象は無かった

## 直近の注目予定

- **2026年11月中（予定日経過）** GitHub の cloud sandbox の課金開始（開始の一次は未確認）
- **12/9〜（展開中）** Claude の M365 コネクタの書き込みツールが順次オン（11/9 より前に追加した Team / Enterprise）
- **12/9 または 12/17** Claude projects が Team の対象組織で既定オン（記事は 12/9、release notes は 12/17）
- **12/15〜12/21** M365 管理センターの Copilot 利用状況レポートが新しい「ライセンス済み」の数え方に切り替わる（MC1593018）
- **12/16（本日）** **Claude Science の単体アプリが Pro / Max / Ultra / Team で終了**（`claude.ai/move-claude-science` で移す） ／ スケジュール済みプロンプトの新方式の全世界展開開始（MC1550533）
- **12月中旬** Copilot Code の GA 展開（Standard Release） ／ SharePoint の Site Builder の GA 展開開始 ／ Chat と Office のモデルの従量課金が GA ／ Excel の Copilot の Review edits の展開開始（MC1593033）
- **12/17** **Claude Desktop が `chatTabEnabled` など4つの設定を受け付けなくなる** ／ Copilot Studio ワークフローのサービスプリンシパル認証が GA
- **12/18** Copilot から MAI-Code-1.1-Flash を廃止 ／ Gemini API の TTS preview 3種の最短の停止日
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Gemini 3.8 Flash・3.6 Flash の導入価格（$0.75／$3.75）が終了し、1/1 から $1.50／$7.50 ／ Copilot の Fable 5 系の ZDR 例外が終了 ／ App Builder エージェントと vibe.powerapps.com が退役 ／ ChatGPT Business の Fast mode の Standard 消費扱いが終了 ／ Claude Security の無償クレジット期間終了 ／ Copilot code review の Adaptive 自動レビュー 30% 引きが終了（太平洋時間 23:59）
- **2027-01-01** **Power Apps Premium の2プランが月 $2 値上げ**（MC1592076） ／ Anthropic の新しい開示期限（高・重大度30日）が適用開始
- **2027-01-04** Dynamics 365 のエージェントの新しいクレジット課金の第1段階が開始
- **2027-01-05** **ChatGPT の読み上げの旧音声と選択設定が終了** ／ GitHub で新しく登録する GitHub Apps / OAuth apps は、期限つきのユーザートークンしか出せなくなる
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-08** **Claude Science の単体アプリが Enterprise で終了** ／ Bedrock で Claude Opus 4.1 が EOL ／ Claude Sonnet 4.5 が一部リージョンで public extended access に入る
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了
- **2027年1月** Anthropic が次のフロンティアモデルの事前学習を始める予定 ／ SharePoint・OneDrive の Copilot のモデル選択が GA（Roadmap 582729）
- **2027-01-10 ごろ以降** Dispatch のデータを保存する手段が消えうる
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止 ／ 環境をまたぐコメントのインポート・エクスポート終了（MC1586949）
- **2027-01-12** **Copilot の targeted organization model rules を GitHub が削除** ／ **Gemini 4 のキャッシュ書き込みが入力単価の1.25倍になる**
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ **Copilot code review の既定の review effort が Balanced から Adaptive に変わる**
- **2027-01-15** アンマネージドの開発者環境の削除（一覧）または完全削除（MC）が開始 ／ Viva の Copilot Agent Dashboard が終了（MC1166852） ／ Copilot Dashboard が新しい「ライセンス済み」の数え方に切り替わる（MC1593018） ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ Claude Code Review / Claude Ship の Enterprise クレジット請求期限
- **2027年1月中旬** Teams の電話参加者への Copilot 同意確認の展開開始（MC1593027）
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** 全世界で Cowork のブラウザー利用が既定オン
- **2027-01-22** `claude-opus-4-5` が Claude API から退役
- **2027-01-25** Power Platform 版のスケジュール済みプロンプトが退役（MC1550533）
- **2027-01-27** Bedrock で Claude Sonnet 4.5 が残りのリージョンでも public extended access に入る
- **2027-01-30** ChatGPT Classic（旧デスクトップアプリ）が終了（二次報道）
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用を強制 ／ ChatGPT Sites の超過課金開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027年2月** VS Code の Copilot から Local harness を削除 ／ AI in SharePoint が GA（Roadmap 583088）
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027年2月中旬** Teams 会議の MeetingAI ポリシーが GA（MC1532253） ／ Copilot Dashboard のインテリジェントサマリーの展開完了（MC1266912）
- **2027-02-23** Bedrock で Claude Opus 4.5 が public extended access に入る
- **2027-02-26** OpenAI `/v1/audio/translations` と `whisper-1` 系が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ Gems 廃止（Business / Enterprise・以降）
- **2027-03-08** Fable 5.2 ローンチ特典のリセットが失効
- **2027-03-15** Gemini API の `gemini-2.5-flash-image` の最短停止日
- **2027-03-30** Bedrock で Llama 3〜4 系・DeepSeek-R1 と V3.1・Gemma 3 などが EOL ／ MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31** Gemini API の `gemini-2.5-flash-native-audio-preview-12-2025` の最短停止日
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始
- **2027-05-07** Gemini API の `gemini-3.1-flash-lite` の最短停止日
- **2027-05-17** GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍になる
- **2027-06-01** OpenAI `gpt-realtime-2` / `gpt-live-1` が停止
- **2027年上半期** Anthropic と OpenAI が自社システムの耐量子暗号への移行を終える目標 ／ Anthropic の次の完全な Risk Report

## 改善メモ

- 3ソースとも新規提案・障害の変化なし（02 は継続提案 8件、最多 B-080 が47回目）
- ソース間の差: Claude Code `2.1.347` の破壊的変更の件数が 01 は4件、03 は5件（セルフホストランナーの `--nested-model-access` を含む）。日次は5件で書き、03 のみの項目にその旨を添えた
- ソース間の差: 12/15 の OpenAI fine-tuning の停止は、01 が「API とダッシュボードの Fine-tuning タブが使えなくなったと記載」、03 が「状態欄が Restricted access」と書く。矛盾ではなく同じ改訂の別の箇所とみて併記した
- ソース間の差: Mac 版 Gemini の computer use は 01 が一次（`gemini.google`）、03 が二次（The Decoder・`blog.google` 未到達）で拾った。日次は一次を主にし、03 にだけある Windows 版の更新を子行に足した

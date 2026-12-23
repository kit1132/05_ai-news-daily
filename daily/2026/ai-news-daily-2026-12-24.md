# AI News Daily Summary — 2026-12-24

## 今日のハイライト

### 1. [破壊的変更+新機能] Codex CLI `0.180.0` で承認の既定が AI の自動レビューになった — 設定が無ければ、承認の確認は人に届かずに進む

**要点**: OpenAI が Codex CLI の安定版 `0.180.0` で、`workspace-write` の対象セッションの承認レビュアーの既定を、人から AI の自動レビューに変えた。レビュアーを設定していない環境では、サンドボックス外の実行やネットワーク接続が AI の判定で進む。「CLI は人に聞いてくる」という前提が変わった。

**詳細**:
- 対象になる条件: レビュアーが未設定で、OpenAI の公式エンドポイントを使い、承認ポリシーが自動レビューに対応し、実際の権限が `workspace-write` であること。1つでも外れると手動のまま
- 人の確認に戻す方法: `approvals_reviewer = "user"` を設定する。明示した設定と管理者のポリシーは、新しい既定より優先される
- 判定の範囲: サンドボックス外のコマンド、承認が要るネットワーク接続、書き込み範囲外の編集、承認が要る MCP ツールなど。秘密情報の外部送信や、元に戻せない破壊的な変更は止める対象に入る
- 限界: OpenAI はレビュアーが誤ることもあると書いている。多くのモデルでは、3回続けて拒否されるとそのターンを止める
- 利用枠: ChatGPT のプランでは、対象の自動レビューは Codex の利用上限に数えない
- 文書の遅れ: 自動レビューの説明ページと設定リファレンスは、12/24 朝（JST）の時点で前の既定のまま書かれている

- https://github.com/openai/codex/releases
- https://github.com/openai/codex/pull/68884
- https://learn.chatgpt.com/docs/sandboxing/auto-review

### 2. [セキュリティ] LiteLLM のプロキシに深刻な脆弱性が見つかった — 権限を絞った仮想キーを配っていても、全社の API キーを守れない

**要点**: 各社の LLM を束ねる中継サーバー LiteLLM に、CVSS 9.9 と 9.8 の欠陥が公表された（12/18）。1モデル限定の仮想キーでもマスターキーを読み出せ、古い版ではキー無しでも管理者権限を奪える。仮想キーで利用者を分ける前提は、修正版に上げるまで成り立たない。

**詳細**:
- `GHSA-6g5v-v6mm-qqfv`（9.9）: `Content-Type` に大文字を混ぜると、認証側だけが本文を空と読み、検査をすり抜ける。環境変数のマスターキー、DB の接続先、クラウドの認証情報まで読める。有効な仮想キーが1つ要る
- `GHSA-pr9m-xfj5-j534`（9.8）: 認証に失敗した要求からでも、利用記録への注入で管理者になれる。1.108.21 と 1.111.1 で修正済み
- `GHSA-w3rf-r5cc-8jcg`（8.8）: 仮想キーから管理者に上がり、コンテナ内でコマンドを実行できる
- 3件とも直る版: 1.108.33・1.112.9・1.113.7・1.114.1。1.114.0 は影響を受ける。PyPI の最新は 1.115.0（12/22）
- 9.9 の回避策: 前段のリバースプロキシで、`Content-Type` のメディアタイプに大文字を含む要求を拒否する
- 12/21 までの報道では、実際の悪用は確認されていない

- https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv
- https://github.com/BerriAI/litellm/security/advisories/GHSA-pr9m-xfj5-j534
- https://github.com/BerriAI/litellm/security/advisories/GHSA-w3rf-r5cc-8jcg

### 3. [廃止] Inception の Mercury API が 12/28 で終わる — 使えるのはあと4日で、過ぎると預けたデータも取り出せない

**要点**: 高速さで知られる拡散型 LLM「Mercury」の API と管理画面が、12/28 を最後に使えなくなる。11/12 に顧客へ通知されていたが、03 が本日はじめて捕捉した。通知に代わりの提供元は示されておらず、拡散型言語モデルの代表的な商用 API という選択肢が無くなる。

**詳細**:
- 対象: `api.inceptionlabs.ai` の API と管理画面。通知は Bedrock・Azure 経由に触れていないという報道がある
- データ: 12/28 を過ぎると、送信済みのデータにアクセスできなくなる。利用ログと請求書の控えも管理画面にある
- 背景: Nvidia が $5億超で買収する協議が11月に報じられた。12月に成立したとする報道が1件あるが、両社の発表は無く、終了との関係も説明されていない
- 公式ドキュメントと通知は、検索結果の抜粋で確かめた（一次未読）

- https://docs.inceptionlabs.ai/get-started
- https://news.ycombinator.com/item?id=50470335

## カテゴリ別まとめ

### Anthropic / Claude

- [破壊的変更] **テレメトリの送信先の権限** — Anthropic が、Console の API キーでできる操作を送信先の閲覧とテストだけに絞った（12/16 付。Admin API キーも同じ）。追加・変更・削除には、Console、`ant auth login --admin`、サービスアカウントの `org:admin` トークンのどれかを使う
  - https://claude.com/changelog/api-keys-view-telemetry-destinations
- [仕様] **Claude Tag API の権限** — `write:claude_tag` 権限を持つ既存の Admin API キーで、Bundle の認証情報と許可・拒否ドメインを変更できる（12/22 付・Enterprise のベータ。提供開始は 12/23 既報）
  - https://platform.claude.com/docs/en/release-notes/overview#claude-tag-bundle-credentials-and-domains
- [据え置き] **Claude Enterprise の費用・利用レポート** — `model` などが `null` を返す変更（12/23 既報）に、新しい発表は無い
  - https://platform.claude.com/docs/en/manage-claude/analytics-api
- [版更新] **Claude Code 2.1.357** — Anthropic が 12/23 02:55Z に公開し、changelog の記載は不具合修正と信頼性の改善だけだった。npm の `latest` / `next` は `2.1.357`、`stable` は `2.1.352`
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- [動向] **Anthropic 社内の AI 研究の自動化** — Anthropic が、AI の研究開発のうち「AI が大半を進め、人が監督する」段階の作業が、2月の1%未満から11月下旬に約半分まで増えたと報告した（12/21。報告自体は 12/23 既報）。人の関与なしで進む領域は無いとしている。研究者がエージェントに使う額の中央値は、API の定価換算で1月の約100倍になった
  - https://www.anthropic.com/research/ai-changing-ai-research
- [セキュリティ] **METR の模擬攻撃と Anthropic の監視** — METR の報告書（12/23 既報）の内訳が分かり、Anthropic の監視は模擬攻撃の多くを見つけられていなかった。Anthropic は統制の仕組みを改めるとしている（一次未読）
  - 1回目の861件: 自動で止まったのは約15%。人の確認に回った攻撃は1件も見抜けなかった
  - 2回目の781件: わざと雑に仕掛けても、自動で止まったのは45%、人が見つけたのは5件だった
  - 実際の状況: 監視を戦略的に妨げる AI は見つからなかった
  - https://metr.org/blog/2026-12-22-anthropic-control-assessment/
  - https://techcrunch.com/2026/12/23/inside-anthropic-ai-agents-run-the-show-and-humans-try-to-catch-up/
  - https://the-decoder.com/anthropics-ai-agents-are-chaotic-paranoid-and-maybe-a-risk-to-human-control-or-maybe-not/

### OpenAI / Codex / ChatGPT

- **Codex CLI の承認の既定変更**（ハイライト1参照）
- [新機能] **Codex CLI 0.180.0 のそのほかの変更** — OpenAI が `codex exec` で指定できる項目を増やし、長時間の MCP 処理の進み具合を TUI と `codex exec` に表示するようにした。pre-release は `0.181.0-alpha.10`（12/23）まで進んだ
  - `--effort`: `codex exec` と `codex review` で推論の強さを指定できる
  - `codex exec`（ローカル）: サービスティア、承認レビュアー、ウェブ検索、メモリの読み取りをコマンドで切り替えられる
  - `/export`: 履歴の一部しか読み込んでいないときに、メッセージを黙って落としていた不具合を直した
  - Linux のサンドボックス: シンボリックリンクとバインドマウントをまたぐ権限の適用を直した
  - https://github.com/openai/codex/releases
- [仕様] **ChatGPT の dot の会議対応の仕組み** — dot はパソコンの音声を使って文字起こしをし、参加者として会議には入らない（12/22 展開開始。機能自体は 12/23 既報）。対象は Business / Enterprise の macOS デスクトップアプリで、Enterprise は管理者の有効化が、利用には参加者全員の許可が要る
  - https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [動向] **OpenAI の safety case** — OpenAI が、推論を伴う社内の研究ジョブすべてに、承認済みの安全性の文書（safety case）を必須にしていると公表した（12/22）。未公開モデル IM2 の訓練で使った文書も、一部を伏せて公開した
  - 停止の実績: 9〜11月に、モデルの出力を少なくとも41回止めた。33回は監視などの統制の不具合、8回はモデルの挙動の調査による
  - 自動停止: 最も重い警告が解決しなければ、30分以内に止める
  - 多数のエージェント: 約1万体を協働させた研究の後、同じモデルでの群の研究を 9/10〜10/20 に止めた。再開時の上限は同時64体で、10/28 に2,048体へ上げた
  - https://openai.com/index/openai-safety-cases-update/
- [据え置き] **OpenAI の定点** — API changelog（12/21）、deprecations（モデル表27行・Feature 表2行）、misalignment reports は動いていない。停止日も前日と同じだった
  - https://developers.openai.com/api/docs/deprecations

### Microsoft / Copilot / GitHub

- [新機能] **Copilot の Claude Opus 5.6 / Sonnet 5.6** — Microsoft が 12/22 に、2モデルを Copilot Chat・Cowork・Word・Excel・PowerPoint・Copilot Studio へ展開し始めた。Sonnet 5.6 は Microsoft の契約の範囲で使えるが、Opus 5.6 は適格な組織以外では管理者がデータ保持に同意しないと使えない
  - Sonnet 5.6: Anthropic は Microsoft のサブプロセッサーとして動き、データを保持しない
  - Opus 5.6: データ保持の設定は全顧客で既定オフ。適格な組織では Sonnet 5.6 と同じ扱いになるが、適格の条件は告知に書かれていない
  - 同意した場合: Anthropic の商用規約と DPA が適用され、入出力の大半は最長30日、違反の可能性が検出された内容は最長2年保存される
  - 所在地: Claude のモデルは国内処理の約束の対象外で、日本のテナントにも当てはまる。使える地域と組織には差がある
  - モデル表: Cowork と Copilot Studio の表にはまだ載っていない（告知済み・表未掲載）
  - https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/available-today-anthropic-s-claude-opus-5-6-and-claude-sonnet-5/ba-p/4584239
  - https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor
- [予定] **SharePoint の AI ワークフロー** — SharePoint の利用者が、2027年1月上旬から、自然言語でワークフローを作り、文書の要約・抽出・分類・審査をする AI の手順を組み込めるようになる（MC1603746・12/23 04:44Z / Roadmap 583886）。全世界の GA 展開は1月下旬に終わる
  - 課金: AI の手順は Copilot Studio で動き、実行のたびに Copilot Credits を消費する。AI の手順が無い既存のワークフローには影響しない
  - 権限: 実行する利用者がアクセスできる内容だけを扱い、秘密度ラベルと監査もそのまま効く
  - https://mc.merill.net/message/MC1603746
- [仕様] **Salesforce プラグイン（Copilotforce）** — 管理者がコネクタを設定して公開するまで、パブリックプレビューの Salesforce プラグインは利用者に表示されない（MC1603749・12/23 04:47Z）。GA は 2027-01-30 を目標としている
  - 準備: Salesforce 側で MCP サーバー（ベータ）と外部クライアントアプリを用意し、M365 管理センターの Copilot > Connectors で対象の利用者を選んで作成する
  - できること: 38 を超える営業向けスキルに加え、レコードの作成・更新・削除もできる。更新の前には利用者の確認が入る
  - 権限: 利用者は自分の Salesforce アカウントでサインインし、Salesforce 側の権限がそのまま効く。索引用の複製は作らない
  - https://mc.merill.net/message/MC1603749
- [新機能] **Teams の Queues アプリのモバイル版 Copilot** — 通話キューの担当者と監督者が、スマートフォンで過去の通話について Copilot に質問し、要約とフォローアップの候補を見られるようになった（Roadmap 578859・578871・12/23 に Launched）
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?id=578859
  - https://www.microsoft.com/en-us/microsoft-365/roadmap?id=578871
- [予定] **法務プラグインと Learning Agent の延期** — Microsoft が、どちらも12月中旬としていた時期を2027年1月中旬に延ばした（12/23 更新）
  - 法務プラグイン: Word と Cowork での展開完了が延びた（MC1509799）。Word デスクトップでは既定オン、Legal Agent は退役という内容は変わっていない
  - Learning Agent: 個人向けのホーム画面と Teams の通知の GA が延びた（MC1556094・MC1556093）
  - https://mc.merill.net/message/MC1509799
  - https://mc.merill.net/message/MC1556094
  - https://mc.merill.net/message/MC1556093
- [仕様] **Copilot CLI の確認の基準** — GitHub が pre-release `v1.0.130-4`〜`-6`（12/22〜12/23）で、Assisted Permissions が確認を求める場面を変えた。安定版は `v1.0.129` のまま
  - 確認が減る: セッションのリポジトリへの通常の push（既定ブランチを含む）、日常的なローカルの Git 操作
  - 確認が増える: エージェントが追加・変更したリモートへの push
  - `copilot --resume-all`: 前回そのフォルダーで終了したときに開いていたセッションを、まとめて開き直せる
  - https://github.com/github/copilot-cli/releases
- [据え置き] **Microsoft / GitHub の定点** — Copilot Studio の What's New・ガイダンスハブ・課金ページ・モデル表、M365 Copilot Release Notes（December 15）、Cowork の What's New、非推奨一覧、Partner Center 12月、各製品ブログは変わっていない。GitHub Changelog の Copilot ラベルにも 12/21 より新しい項目は無い
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
  - https://blog.github.com/changelog/?label=copilot

### Google

- [セキュリティ+新機能] **エージェントの操作を実行前に検査する監視役** — Google DeepMind が、security oversight agent の初期評価を公開した（12/22）。個人向けの Google Antigravity の Auto mode（コマンド実行とリンクへのアクセスから）と、Gemini アプリのコード実行で展開を始めている
  - 仕組み: 判定の大半は固定のルールで行い、必要なときだけ AI を呼ぶ。危険な操作は自動で止め、重要な操作は承認を待つ
  - 効果（DeepMind の公表値）: AI だけの監視と比べて、すり抜けた攻撃は4分の1になった。社内の実運用では、操作の約99%が中断なしで通った
  - https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/
- [新機能] **Google Search Console への MCP 接続** — CNET Japan が 12/23、ChatGPT や Claude から検索流入のデータを取り出せたと報じた。値は管理画面と一致したという。Google の発表は見つかっておらず、別の報道は読み取り専用としている（二次のみ）
  - https://news.yahoo.co.jp/articles/9afaa7a58a1de9fa9b1a40e30553f0f2d1a4a79f
- [予定] **Antigravity の利用枠リセット** — Google が、年末の無料リセットと利用統計の `/stats` を準備している。対象プランと開始日は未公表で、まだ使えない（二次のみ）
  - https://www.testingcatalog.com/google-prepares-antigravity-stats-and-holiday-usage-reset/
- [据え置き] **Google の定点** — Gemini API changelog（12/18）、Gemini アプリのリリースノート（2026.12.15）、Workspace Updates（12/18）、The Keyword（12/21）は動いていない
  - https://aistudio.google.com/docs/changelog

### 開発ツール / その他エージェント

- **LiteLLM の脆弱性**（ハイライト2参照）
- **Inception の Mercury API の終了**（ハイライト3参照）
- [新機能] **Aqua Voice の Avalon 2.0** — Aqua Voice が、言いよどみと繰り返しを消し、言い直しを反映した文を出す音声認識モデルを発表した（12/22）。設定は要らず、無料プランでも使える。発話どおりの文字が要る用途では出力が変わる
  - 例: "Thursday, no wait, Friday" は "Friday" に、"twenty five seats by three thirty" は "25 seats by 3:30" になる
  - 日本語（同社の公表値）: 前の方式より、聞き間違いの修正が23%、編集した入力の割合が7%減った。言い直しの反映は、言語によって精度に差が残る
  - 提供時期: 全員のモデルが切り替わったのは 11/16 で、発表が 12/22
  - API: モデル名は `avalon-2`。`avalon-v1.5` は非推奨の別名になり、中身は `avalon-2` を指す
  - https://aquavoice.com/blog/introducing-avalon-2
  - https://aquavoice.com/docs/api
- [新機能] **Orca v1.4.320 / v1.4.321** — Stably AI が 12/23 に2版を出し、動作中のターミナルのペインを、セッションを切らずにタブ間で移せるようにした。Windows ARM64 は `v1.4.317` に据え置かれた
  - アカウントの自動切り替え（ベータ）: オンにすると、利用上限に達したチャットとターミナルが、別のアカウントに替わってその場で続く
  - サイドバー: Projects・Bots・Threads の各欄を表示・非表示・リサイズできる（Threads は実験機能で既定オフ）
  - `orca bot chats close`: ボットの脇チャットを一度に最大100件閉じられる
  - https://github.com/stablyai/orca/releases
- [新機能] **Devin の 12/22 リリースノート** — Cognition が、ウェブ版の音声通話（Live voice）で画面を共有しながら相談できるようにした
  - Devin Review: PR の指摘に、その場で返信してセッションへ渡せる
  - Security: Code Scans の対象ブランチを、画面からもリポジトリごとに選べる。Red-team テストでは脅威モデルを最大20件指定できる
  - Enterprise: セルフサービスの SSO で、SAML でもメールとグループの属性名を指定できる
  - https://docs.devin.ai/release-notes/overview
- [新機能] **GitLab 19.7 のスキル検査** — GitLab が 12/23、Claude Code や Codex など外部エージェントのスキルも含めて危険を検査できる版を発表した（二次のみ）
  - Skill Analyzer: 悪意のあるコマンド、データ流出、プロンプトインジェクションにつながる記述を検出して除去する（Ultimate・早期アクセス）
  - クレジットの上限: 月間に加えて、利用者ごとに1日の上限を設定できる（GitLab.com の Premium・Ultimate）
  - コードレビューの Standard: 差分の外の呼び出し元まで読む（ベータ・従量課金。既定は定額の Lite のまま）
  - https://enterprisezine.jp/news/detail/25857
- [新機能+料金] **Mistral Vibe の Max プラン** — Mistral が、月 $74.99 の個人向けプランを始めた（12/22）。利用枠は Pro（$14.99）の5倍で、月 $75 分の API クレジットが付く。Pro の枠は変わらない（二次のみ・一次未読）
  - https://www.testingcatalog.com/mistral-launches-74-99-vibe-max-plan-with-5x-pro-usage/
  - https://mistral.ai/pricing/
- [新機能+料金] **SubQ Savant 1.5** — 米 Subquadratic が、400万トークンを扱うモデルを 12/21 に公開した。定価は100万トークンあたり入力 $0.10・出力 $0.50 で、12/27 まで半額になる。Artificial Analysis の Coding Agent Index は51だった（二次のみ）
  - https://gigazine.net/news/20261223-subq-savant-1-5/
  - https://openrouter.ai/subquadratic/subq-savant-1.5
- [セキュリティ] **Cloudflare への緊急対応の依頼** — Cloudflare が、12/1 以降に依頼が3,000%増えたと公表した（12/22）。件数は示していない。AI を使う攻撃は、守りの薄い開発・検証環境を先に狙うという。通信を約10分ごとに分析する Autonomous WAF も、Enterprise 向けの限定ベータで始める
  - https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/
- [据え置き] **その他の定点** — Grok Build（旧 Cursor）の changelog（12/7）とフォーラム（12/17）、xAI、DeepSeek（12/14）、TypeSafe、Meta、MCP blog（12/17）、Hugging Face の9 org（Kimi K3.2 Flash も未公開）、Obsidian の AI 連携、Apple Developer News（12/15）は動いていない

### 規制・市場

- [動向] **S&P による Nvidia の格下げ** — S&P が 12/22、経営の監督不足と輸出規制違反の疑いを理由に、Nvidia を AA から AA- に下げ、見通しをネガティブとした。Nvidia は取引先の債務を最大 $1,180億保証しており、大半が OpenAI のオハイオ拠点に関わる。財務は引き続き強いと評価している（二次のみ）
  - https://www.cnbc.com/2026/12/22/nvidia-nvda-downgrade.html
- [動向] **対中チップ規制法案への反応** — 中国商務省が、米国が措置を強行すれば対抗すると表明した。トランプ大統領は法案（S.6088・12/23 既報）を「まだ目を通している」と述べ、12/23 までに署名の報道は無い。ASML は、中国にある装置の保守を続けられるよう米議員に働きかける（二次のみ）
  - https://gigazine.net/news/20261223-china-warns-retaliation/
  - https://www.cnbc.com/2026/12/23/asml-ai-chip-export-bill-china.html
- [予定] **米コロラド州の AI 法の発効** — 採用や融資など重大な判断に自動意思決定技術を使う企業が、1/1 の発効後、消費者への通知と記録の3年保存を負う。州司法長官は 12/11 の書簡で、執行を3か月見送ると示した。施行規則は 1/14 に発効する。2024年成立の旧 AI 法を置き換え、影響評価の義務は外れた（一次未読）
  - https://ogletree.com/insights-resources/blog-posts/colorado-ai-rules-take-effect-january-14-2027-amid-ag-concerns/
  - https://coag.gov/ai/
- [動向] **Palo Alto Networks による Terra Security の買収** — Palo Alto Networks が 12/23、AI エージェントで侵入テストを続けるイスラエルの新興企業を買収すると発表した。金額は非公表だが Calcalist は $5.5億と報じた。完了は2027会計年度の第3四半期を見込む（一次未読）
  - https://techcrunch.com/2026/12/23/palo-alto-networks-to-acquire-terra-security-to-tackle-ai-security-threats/
  - https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-to-acquire-terra-security--bringing-agentic-offensive-security-to-defenders
- [動向] **Cohere と Aleph Alpha の統合完了** — Cohere が、ドイツの Aleph Alpha との経営統合を規制当局の承認を経て完了した。会社は Cohere のブランドで運営し、企業・政府向けにデータ主権を重視した AI を扱う（二次のみ・一次未読）
  - https://www.testingcatalog.com/cohere-and-aleph-alpha-complete-business-unification/
  - https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination
- [据え置き] **未決案件と Similarweb** — EU × OpenAI・Anthropic の正式調査、Nvidia × Reflection AI、SpaceX × Cognition に続報は無い。英国議会への Anthropic の回答（12/22 期限）も報道が無く、Similarweb 11月分は二次報道のまま（二次のみ）

### 国内の導入・調査

- [動向] **国内企業の生成AI利用率72.8%** — 矢野経済研究所が、2026年の法人アンケートで全社的な利用が30.4%、一部の部署での利用が42.4%だったと発表した。2023年は1.3%と8.6%だった。回答数と調査期間は確かめられていない（一次未読）
  - https://www.publickey1.jp/blog/26/ai3040.html
  - https://www.yano.co.jp/press-release/show/press_id/4276
- [動向] **大企業の AI 予算の偏り** — PagerDuty が、大企業の AI 予算は68.6%が「開発・導入」に偏ると発表した。従業員1,000名以上の企業で、運用と AI の両方の予算に関わる321名に聞いた。運用改善の予算を十分に確保できていない人は73.6%だった。金額の集計ではなく、回答者の認識を尋ねた数字である（二次のみ）
  - https://enterprisezine.jp/news/detail/25861
- [動向] **国内大手2社の問い合わせ対応の AI 化** — イオンフィナンシャルサービスと電通が、問い合わせの一次受けを AI に切り替えた。どちらも稼働済みだが、削減時間などの成果は公表していない（二次のみ）
  - イオンフィナンシャルサービス: イオンカードの電話窓口で9月に本番稼働した。自社で構築し、検証から3か月で始めた。月約20万件の対応は将来の目標で、現在は一部の問い合わせに限る
  - 電通: グループ約2万2,600人の IT 窓口と、電通の経理・法務・総務の窓口を Teams にまとめた。IT 窓口だけで月約3,000件の問い合わせがあった
  - https://enterprisezine.jp/news/detail/25856
  - https://enterprisezine.jp/news/detail/25859

## 直近の注目予定

- **12/25 16:59 JST（あす）** Claude の有料プランに配られた利用上限リセット1回分が失効
- **12/28** Inception の Mercury API と管理画面が利用不可に（同日までは利用可）
- **12/30** Copilot code review の課金先の既定が組織に変わる（Business / Enterprise。維持するには Member を保存）
- **12/31** Copilot の Fable 5 系の ZDR 例外が終了 ／ Gemini 3.8 Flash・3.6 Flash の導入価格が終了（1/1 から $1.50／$7.50） ／ App Builder エージェントと vibe.powerapps.com が退役（MC1505609） ／ 非営利向け M365 Copilot の 40% プロモーション終了 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了（太平洋時間 23:59） ／ ChatGPT Business の Fast mode を Standard 速度の消費で使える期間が終了 ／ Claude Security の無償クレジット期間が終了 ／ TypeSafe Jev の50%引きが終了
- **2027-01-01** Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・オンライン直販で購入不可、容量パックが月 $250 に ／ Power Apps Premium の2プランが月 $2 値上げ（MC1592076） ／ 米コロラド州の自動意思決定技術法（SB 26-189）が発効（施行規則は 1/14）
- **2027年1月** SharePoint の AI ワークフローが上旬から展開（MC1603746） ／ Teams Workflows の AI 機能が中旬から順次 GA ／ 法務プラグインの展開完了と Learning Agent の個人向け学習の GA（中旬） ／ Targeted release が退役 ／ Researcher のレポートビューアーの退役開始（MC1584662）
- **2027-01-04 09:00 JST** Claude の対象有料プランで利用上限を最大2倍にする期間が終了
- **2027-01-04 以降** Claude Code on the web から DSA・旧来の Diffie-Hellman だけのサーバーへの接続が終了
- **2027-01-05** Claude Code の advisor が既定でオフに（サブスクリプションと Console） ／ ChatGPT の Read Aloud の旧モデルが終了 ／ GitHub で新規登録する GitHub Apps / OAuth apps は期限つきのユーザートークンのみに ／ 以降、プロキシや独自 CA の下で Claude Code の一部の要求が `/v1/messages/` 配下へ送られる
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止 ／ Claude Enterprise で Sheets・Whiteboards・Motion・Claude Data の認定クエリが既定でオン（設定未選択の組織）
- **2027-01-08** Claude Science の単体アプリが Enterprise で終了 ／ Bedrock の Claude Opus 4.1 が退役
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了（延長の可能性あり）
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-12** Copilot の targeted organization model rules を GitHub が削除 ／ Gemini 4 のキャッシュ書き込みが入力単価の1.25倍に
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ Copilot code review の既定の effort が Adaptive に
- **2027-01-15** Claude Enterprise でウェブ検索が既定でオン ／ ChatGPT デスクトップ・Codex CLI・Codex IDE 拡張の Intel Mac サポート終了 ／ アンマネージドの開発者環境の削除開始 ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役（延長あり）
- **2027-01-19** CSP Program Guide に「Circumvention of Pricing and Terms」が加わる ／ Claude Enterprise でブラウザ作業中の確認コード取得が既定でオン
- **2027-01-20** Claude Code の advisor が AWS Marketplace 課金の Enterprise・Claude Platform on AWS・Google Cloud（Anthropic 管理）でもオフに ／ OpenAI `gpt-realtime` / `gpt-audio` / `gpt-4o-realtime` 系が停止
- **2027-01-21** MCP サーバーのスキルが Claude の Team / Enterprise で既定でオン ／ SpaceXSI のサブプロセッサー設定が未選択のテナントで「All users」に（MC1595002） ／ 全世界で Cowork のブラウザー利用が既定オン（MC1585902）
- **2027-01-22** `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-25** Power Platform 版のスケジュール済みプロンプトが退役（MC1550533）
- **2027-01-30** Salesforce プラグイン（Copilotforce）の GA 目標日（MC1603749） ／ Gemini API の TTS preview 3種が停止 ／ ChatGPT Classic（旧デスクトップアプリ）が終了（二次のみ）
- **2027-01-31** Microsoft Perception の試用枠の申し込み終了
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ ChatGPT Sites のホスティングで月間枠の超過分の課金が開始 ／ CMR のアプリ起動に Power Apps Premium の自動割り当て（MC1598761） ／ Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間が終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-16** Claude Code の auto mode がサーバー側の安全チェック必須に（2.1.345 未満と、要求を書き換えるゲートウェイでは使えない）
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止

## 改善メモ

- 一次どうしの食い違い（01）: Codex CLI の承認の既定について、`0.180.0` のリリースは自動レビュー、`learn.chatgpt.com` の説明ページと設定リファレンスは利用者への確認と書いている
- 一次どうしの食い違い（02）: Learning Agent の GA を MC1556094・MC1556093 は1月中旬に延ばしたが、Roadmap 579904 は12月のまま
- 既報の扱い: 01 が載せた費用・利用レポートの `null`、Claude Tag API、dot の会議対応、社内の AI 研究の報告は 12/23 既報なので、本サマリーは新しく分かった点に絞った
- 01: B-103 を起票（Google DeepMind Blog の取得を RSS 一次に戻す）。継続提案は1件（B-102 Antigravity のソース追加、2回目）
- 02: 新規提案・障害の変化なし。継続提案は2件（最多: B-089 Copilot Managed Runtime Blog の登録、3回目）
- 03: 継続提案は1件（B-050 PR TIMES の URL 差し替え、2回目）。`docs.inceptionlabs.ai`・`ogletree.com`・`coag.gov`・`www.paloaltonetworks.com`・`subq.ai`・`thenewstack.io`（いずれもゲートウェイ拒否）を台帳に新規記録

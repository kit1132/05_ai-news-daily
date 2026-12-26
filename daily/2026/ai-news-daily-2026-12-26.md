# AI News Daily Summary — 2026-12-26

## 今日のハイライト

### 1. [料金] Bedrock の Claude Sonnet 4.5 が、東京・大阪でも 1/8 から値上げの見込み — 「一部リージョンだけ」という本サマリーの記載は誤りだった

**要点**: Amazon Bedrock の Claude Sonnet 4.5 は、東京と大阪を含む商用31リージョンで、1/8 に延長利用の期間へ入る。AWS は、この期間は料金が上がると見込んでおくよう書いている。値上げは一部のリージョンだけという前提が崩れ、国内リージョンの利用者にも13日後から掛かりうる。

**詳細**:
- 記載の訂正: 12/13〜12/21 の注目予定に「1/8 は一部、1/27 に残り」と書いたのは誤りで、1/27 は米政府向けの2リージョンだけだった
- 延長利用（public extended access）: 退役前の3か月以上、既存の利用者だけが使える期間。料金はモデルの提供元が決める
- 新しい単価: AWS の退役表に金額は無く、公表された金額も見つかっていない
- 停止日: 商用リージョンは 2027-04-08、米政府向けは 2027-04-27
- 今の制限: 10/8 に Legacy になり、新規の顧客は使えない。既存の顧客も、15日使わないと使えなくなることがある
- Claude Opus 4.5: 同じ流れで 2027-02-23 に延長利用へ入り、2027-05-23 に停止する。Claude API での退役は 2027-01-22

- https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html

### 2. [破壊的変更+予定] Purview DLP が Cowork のプロンプト内のファイルも検査する — 秘密度ラベルの既存ポリシーは、ルールを足さないと保護に隙間ができうる

**要点**: Microsoft Purview の DLP は2027年1月中旬から、Copilot Cowork のプロンプトに添付・参照したファイルも検査する。いま検査するのは入力した文字だけである。秘密度ラベルで守っている組織は、プロンプト処理のルールにも同じラベルの条件が要り、既存のポリシーのままで済むという前提が変わる。

**詳細**: MC1606436（12/25 公開）による。機能の予定（Roadmap 580459）は 12/13 既報で、既存ポリシーへの影響と条件の中身は本日はじめて載せる。
- 時期: プレビューは1月中旬から2月上旬、GA は3月上旬。Roadmap の GA は2月から3月に変わった
- 条件: 機密情報の種類、秘密度ラベル、ラベルの無いファイルの3つ。機密情報の種類とラベルの条件は、同じルールに入れられない
- 動作: ファイルの内容を一切使わせない「Block」と、社内の情報源での回答は許す「Block web search only」から選ぶ
- 既存のラベルのポリシー: Microsoft は、更新がテナントに届いたら同じラベルの条件をプロンプト処理のルールに加え、すぐに有効にするよう求めている。何もしない場合の挙動は、詳しく書かれていない
- ライセンス: ラベル、ラベルなし、ファイルの条件には Microsoft 365 E5 が要る

- https://mc.merill.net/message/MC1606436
- https://www.microsoft.com/en-us/microsoft-365/roadmap?id=580459
- https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about

### 3. [新機能] Orca `v1.4.323` で Claude のサブエージェントの中身が見える — 止まっていた自作フックも動くようになった

**要点**: Stably AI が Orca `v1.4.323` を公開した（12/25）。Claude のチャットからサブエージェントを開き、指示・手順・回答を読める。Codex と Antigravity の一部のチャットで動いていなかった自作フックも再び動く。フックで検査や記録をしている環境では、更新の前後で挙動が変わる。

**詳細**:
- サブエージェント: ultramode では、作業中の進み具合も1つずつ追える
- フックの修正: 対象は、Orca に保存した Codex アカウントのチャットと、API キーか法人アカウントで使う Antigravity のチャット
- Windows の修正: Claude のフックが Cursor のツールを止める不具合が直った
- ワークスペースの削除: Git の状態表示に出ない編集が残っていないかを、削除の前に確かめる
- GitHub の大きな PR: 行数が表示され、一覧にあるどのファイルにもコメントできる
- ボット: ボット・グループチャット・フォルダーをピン留めできる

- https://github.com/stablyai/orca/releases/tag/v1.4.323

### 4. [新機能] PowerPoint の資料からナレーション付きの動画を作れる — 台本と音声を別に用意しなくても、スライドとノートから MP4 になる

**要点**: M365 Copilot が、PowerPoint のスライドとスピーカーノートから台本と音声を作り、ナレーション付きの MP4 を書き出せるようになる。説明動画の台本と音声は自分で用意するという前提が変わり、手元の資料から動画にできる。展開は12月下旬に始まり、1月中旬に終わる予定である。

**詳細**: MC1605705（12/24）による。
- 使い方: デスクトップ版（Windows・Mac）の「Record」タブから「Export to Video」の「Enhanced with Copilot」を選ぶ
- 前提: M365 Copilot ライセンスと Clipchamp が要り、資料は OneDrive か SharePoint に保存しておく

- https://mc.merill.net/message/MC1605705

### 5. [セキュリティ] 金融機関への5日間の AI 攻撃は、推論費が約30ドルだった — 大量のトークンを使う攻撃が、少額で続けられていた

**要点**: Microsoft が 12/23、攻撃者のサーバー数百台を分析した結果を公表した。金融機関の25ホストを狙った5日間の AI 攻撃は、約16億トークンを使っても推論費が約30ドルだった。大量のトークンを使う攻撃には相応の費用が掛かる、とは限らなくなった。

**詳細**:
- 分析の対象: 外部から見える状態になっていた攻撃者のサーバー
- 安さの理由: 入力トークンの約95%がキャッシュで処理されていた。使われたのは DeepSeek 系の2モデル
- 被害: 別の事例では、ARTEX（12/25 既報）で金融機関1社から約1,925万件が9分で持ち出されたと記録されていた
- 限界: エージェントは指示を取り違え、結果を捏造することもあった

- https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/

## カテゴリ別まとめ

### Anthropic / Claude

- **Bedrock の Claude Sonnet 4.5 の延長利用**（ハイライト1参照）
- [据え置き] **Anthropic の定点** — Claude Code（`2.1.358`。npm の `stable` は `2.1.352`）、Claude Platform のリリースノート（12/22）、モデル退役一覧、`/news`（12/21）、`/research`（12/23）、Claude の changelog（12/22）は動いていない
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
  - https://platform.claude.com/docs/en/release-notes/overview

### OpenAI / Codex / ChatGPT

- [仕様] **ChatGPT の検索の個人化** — OpenAI がヘルプの記事で、メモリーを切っても ChatGPT の検索結果は個人に合わせて変わると説明した
  - メモリーを切っても効くもの: 同じチャットの前のやり取り、カスタム指示、接続アプリの情報、位置情報
  - 個人化を外す方法: 一時チャットを開き、最初の送信前に「Unpersonalized」を選ぶ。カスタム指示とプラグインも、その会話では無効になる
  - 順位の決まり方: 関連度・新しさ・質問の意図の3つで決め、提携する検索サービスの順位も影響する
  - https://help.openai.com/en/articles/20001763-chatgpt-search-recommendation-ranking-and-personalization
  - https://the-decoder.com/openai-explains-how-your-personal-data-shapes-what-chatgpt-finds-on-the-web/
- [動向] **OpenAI 社内の AI 利用額** — OpenAI が 12/23、研究者1人の1日あたりの AI 利用額（中央値）が、10/18 から 11/24 までに44%下がったと公表した。API の定価に換算した額で、トークン量は3%増えている。効率のよいモデルへの移行が一因だという
  - 性能の伸び: 自社の総合指標 ECI は、2025年の約9ポイントに対し、2026年は22ポイント上がった。未公開の社内モデル7つを含む自社評価である
  - https://openai.com/index/research-acceleration-jagged-frontier/
- [版更新] **Codex CLI の pre-release** — OpenAI が pre-release を `0.181.0-alpha.22`（12/25）まで進めた。変更内容は書かれていない。安定版は `0.180.0`（12/23）のまま
  - https://github.com/openai/codex/releases
- [据え置き] **OpenAI の定点** — ChatGPT のリリースノート（12/23）、API changelog（12/21）、deprecations（モデル表27行・Feature 表2行）、ミスアライメント報告は動いていない
  - https://developers.openai.com/api/docs/deprecations

### Microsoft / Copilot / GitHub

- **Purview DLP の Cowork プロンプト内ファイル検査**（ハイライト2参照）
- [仕様] **Cowork のモデル表の更新** — Microsoft が、Cowork のモデル表に Claude Opus 5.6 と Sonnet 5.6 を載せた（12/25 01:03Z 改訂。提供開始は 12/24 既報）。新しいモデルを使えない利用者には、同じ系列の前のモデルが表示される
  - EU の扱い: Opus 5.6・Sonnet 5.6・Fable 5.2 は EU データ境界の外で処理される。管理者が EU 内のモデルに限ると、対象の利用者は選べない
  - データ保持: Opus 5.6 は組織によって同意が要る。Fable 5.2 は「必要」から「必要な場合がある」に変わった。保持が必要なモデルを選んでいる間は、バナーが出る
  - 高速モード: Opus 5.6 と Fable 5.2 では `Fast` も選べる
  - https://learn.microsoft.com/en-us/copilot/cowork/cowork-models
  - https://learn.microsoft.com/en-us/copilot/cowork/whats-new
- **PowerPoint からの動画生成**（ハイライト4参照）
- [予定] **Teams イベントの AI 要約ページ** — 主催者は2027年1月下旬から、イベント後に文字起こしから Event Highlights を作り、編集して公開できるようになる（MC1605704・12/24）。要約・主な話題・質疑を載せ、参加者には元のイベント詳細に代えて表示する。M365 Copilot の顧客が対象になる
  - https://mc.merill.net/message/MC1605704
- [新機能] **Copilot for JetBrains の続報** — GitHub の 12/24 の更新（12/25 既報）には、MCP と共有セッションの改善も含まれていた
  - MCP の入力要求: MCP サーバーがツールの実行中に入力を求めると、会話の中のフォームかブラウザーで答えられる
  - プロキシの除外: 独自の HTTP プロキシを使う環境で、社内の MCP サーバーなどへは直接つなぐように指定できる
  - 共有セッション: リモートアクセスで共有したセッションは IDE を再起動しても残り、別の端末で開くと再開する
  - https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/
- [版更新] **Copilot CLI の pre-release** — GitHub が pre-release を `v1.0.130-9`（12/25）まで進めた。`-7` では、長いセッションの Assisted Permissions が自動審査に使う AI クレジットを減らせるようになった。安定版は `v1.0.129` のまま
  - https://github.com/github/copilot-cli/releases
- [動向] **環境単位のコスト上限の検証** — 国内の実務者が、Copilot Studio について M365 管理センターの支出ポリシーで、従量課金の環境にクレジットの月間上限を掛けた記録を公開した（Qiita・12/25。実測値は二次のみ）
  - 上限の最小値: 環境内のエージェントが1つなら 1,000クレジット、3つなら 3,000クレジットだった
  - 初期値の注意: 対象は「すべての環境」が初期値で、特定の環境に切り替える必要があった
  - 対象外: Learn によると、AI Builder の機能（プロンプトなど）とその消費には効かない
  - https://qiita.com/Tatsuroh_Dohi/items/ecc76c256292bb382605
  - https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-studio-costs
- [動向] **タスクエージェントの消費の実測** — 同じ筆者が Microsoft Copilot ハーネスで同じ規程のレビューを3回頼むと、消費は 34.77〜119.71クレジットと3倍以上ばらついた（Qiita・12/25。実測値は二次のみ）。最も多い回では Web 検索が動いていた
  - 使わない場合: タスクエージェントに任せない指示では 48.97クレジットだった
  - 使える環境: 早期リリースサイクルの環境に限られる。筆者の検証では、地域に「アジア太平洋」を選ぶと、この設定が出なかった
  - https://qiita.com/Tatsuroh_Dohi/items/35b48d53d3e6fb1fc21f
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/task-agents-overview
- [観測] **Copilot Studio の Learn の一括再ビルド** — Microsoft が Copilot Studio の31ページを一括で作り直した（12/25 01:03Z）。控えのある1ページでは、リンクの太字が外れただけで内容は同じだった。残り30ページは控えが無く、差分を特定できない
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-understand-display
- [据え置き] **Microsoft の定点** — Copilot Studio の What's New とモデル表3本、M365 Copilot Release Notes（December 15）、非推奨一覧、Partner Center 12月、各製品ブログは変わっていない。Opus 5.6 と Sonnet 5.6 は、Copilot Studio のモデル表にはまだ載っていない。Salesforce プラグインの MC1603749 は再び更新されたが、GA 目標日と対象アプリは同じ
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new

### Google

- [動向] **日常業務の試験 MultiVerse** — Google DeepMind が、Gmail や Slack など35のサービスの模擬環境で12モデルを試し、首位の GPT-6 Astra でも成功率は約70%だった。足りない情報を利用者に聞かずに進めることが、失敗の主な原因だという（二次のみ・記事の有料部分は未読）
  - https://the-decoder.com/even-top-ai-agents-still-miss-nearly-a-third-of-everyday-tasks-new-google-deepmind-benchmark-finds/
- [据え置き] **Google の定点** — Gemini API changelog（12/18）、Gemini アプリのリリースノート（2026.12.15）、Workspace Updates（12/18）、The Keyword（12/21）、DeepMind のブログ（12/22）、Antigravity の App（`v2.43.1`）と CLI（`v1.5.30`）は動いていない
  - https://aistudio.google.com/docs/changelog
  - https://antigravity.google/docs/changelog/

### 開発ツール / オープンモデル

- **Orca `v1.4.323`**（ハイライト3参照）
- [新機能] **Tencent Hy4.1 flash の重み公開** — Tencent が、画像も読める Hy4.1 flash の重みを Hugging Face で公開した（12/24）。申請なしで取得でき、API の単価は前の版の Hy4 flash と同じ
  - 規模: 総パラメータは2,200億で、1トークンごとに動くのは約120億。容量は通常版が約440GB、INT4 版が約215GB
  - コンテキスト長: 最大 1,048,576 トークン
  - 性能: PC 操作の OSWorld 2.1 は成功率 74.9%（自社測定）で、前の版より 6.8 ポイント高い。GPT-6 Luna より高いスコアを4分の1の費用で出したとも説明している（この比較は一次未読）
  - ライセンス: 独自の Tencent Hy License。API などで第三者に提供する事業者は、売上が12か月で5,000万ドルを超えるか、製品の月間利用者が1億人を超えると、個別の許諾が要る。社内だけの利用は対象外
  - https://huggingface.co/tencent/Hy4.1-flash
  - https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
  - https://gigazine.net/news/20261225-tencent-hy4-1-flash/
- [新機能] **日本語に強い公開モデル2つ** — 国立情報学研究所と、東京科学大学・産総研のチームが、手元で動かせる新版をそれぞれ公開した（一次未読）
  - LLM-jp-4.2 8B（12/25）: 事前学習から国内で独自に開発した。平均スコアは同規模の Qwen3.5-9B を上回ったという。32B-A3B と 33B も準備中
  - GPT-OSS Swallow 20B v0.2（12/24）: gpt-oss-20b が土台で、ツールの利用を強化した。扱える文脈は64Kから128Kに増え、Apache 2.0 で商用にも使える
  - https://gigazine.net/news/20261225-llm-jp-4-2/
  - https://llmc.nii.ac.jp/topics/llm-jp-4-2-8b/
  - https://gigazine.net/news/20261225-gptoss-swallow-v02-japanese-ai/
  - https://swallow-llm.github.io/gptoss-swallow.ja.html
- [新機能] **DeepSeek の画像検索** — DeepSeek が、検索 API で画像を探せるようにした（12/25）。文章で探すほか、手元の画像に似た画像も探せる
  - 似た画像の検索: 補足の文章と、画像のどの範囲で探すかを指定できる。画像は URL か base64 で渡し、上限は 32 MiB
  - 結果: 1回に最大50件。画像のほかに、掲載ページの題名と要約が返る
  - 料金: 文章の検索と同じで、成功した要求 1,000 回あたり $0.75
  - https://api-docs.deepseek.com/updates/
  - https://api-docs.deepseek.com/guides/search/
- [予定] **Grok 4.8 のモデル変更** — Elon Musk 氏が X で、Grok 4.8 を1.8兆パラメータのループ型モデルに差し替え、クリスマスの後にベータ版を出すと予告した。もとは Grok 4.9 に使う予定のモデルで、xAI のリリースノートに Grok 4.8 の記載は無い（二次のみ・記事の本文は未読）
  - https://teslanorth.com/2026/12/25/musk-grok-4-8-1-8t-looped-beta-after-christmas/
- [据え置き] **その他の定点** — Grok Build（旧 Cursor）の changelog（12/7）とフォーラム（12/17）、xAI、Devin（12/22）、Aqua Voice（12/22）、TypeSafe、Meta、MCP blog（12/17）、Hugging Face の対象9 org（Kimi K3.2 Flash も未公開）、Obsidian（12/22）、Simon Willison（12/23）、Apple Developer News（12/23）、Cloudflare（12/23）は動いていない

### セキュリティ

- [セキュリティ] **Gemini CLI ワークフローの脆弱性** — 攻撃者は、細工した Issue を投稿するだけで、認証なしに GitHub Actions 上でコマンドを実行できる。GitHub の脆弱性データベースが 12/1 に `CVE-2026-85259`（CVSS 4.0 で 10.0）として公開していた
  - 対象: Issue を自動で仕分けるワークフローと `run-gemini-cli` の、2026-05-12 より前のもの
  - 残る危険: 自分のリポジトリにコピーした古いワークフローは、CLI を更新しても直らないと StepSecurity が指摘している（同社の記事は本文未読）
  - https://github.com/advisories/GHSA-g6vw-c6rx-j9ph
  - https://www.stepsecurity.io/blog/cve-2026-85259-gemini-cli-triage-flaw-lets-issue-authors-run-code-in-github-actions
- [セキュリティ] **GaiXer の不正アクセスの第2報** — FIXER が 12/25、GaiXer の開発環境から利用者一覧1,002件とテスト用の問い合わせデータが取得されたと公表した（第1報は 12/25 既報）。開発環境以外では、顧客データの流出も改ざんも確認されていないという（一次未読・検索結果の抜粋で確認）
  - 運用レポート: `cloud.config` の過去のレポートは設定の不備で第三者が見られる状態だった。Azure の構成や担当者のメールアドレスを含む場合がある
  - 未解明: 影響を受けた顧客の数と、一部の Azure 環境で認証情報が悪用された件との関係
  - KeepMIRAI: 12/18 からの停止が続き、再開の時期は出ていない
  - https://fixer.co.jp/news/2026/12/2026_1225_001_information/
- **金融機関への AI 攻撃の費用**（ハイライト5参照）
- [セキュリティ] **韓国の税関申告サイトの情報漏えい** — 韓国関税庁が 12/25、入国時の申告サイトから約86万人分の情報が漏れたおそれがあると発表した。AI を使った疑いのある侵入を 12/22 に検知した。日本語版もあり、訪韓した日本人が含まれる可能性がある。国籍の内訳と、AI によると判断した根拠は公表されていない（二次のみ）
  - 漏れた可能性がある項目: 氏名、生年月日、旅券番号の先頭3文字、申告内容の一部、同行家族の人数
  - https://en.sedaily.com/business/2026/12/25/korea-customs-says-ai-hack-of-traveler-declaration-site-may

### 規制・市場

- [動向] **中国の生成AI利用者数** — 中国の CNNIC が 12/23、生成AIの利用者は2026年9月時点で7億1,100万人、普及率は50.6%と発表した。初めて半数を超えた。2025年12月からは1億900万人、18.1%の増加である（二次のみ）
  - https://www.news.cn/20261223/629e2d8047bc456daab27b289d3bc0bc/c.html
- [据え置き] **対中チップ規制法案** — トランプ大統領が署名すると明言した S.6088（12/25 既報）に、署名したとの報道は見つかっていない（二次のみ）
  - https://www.nbcnews.com/business/economy/trump-sign-export-controls-bill-reservations-rcna616312
- [据え置き] **未決案件と国内事例** — EU × OpenAI・Anthropic の正式調査、Nvidia × Reflection AI、SpaceX × Cognition、Nvidia × Inception に正式発表は見つかっていない。国内でも、定量成果のある導入事例の新着は無い

### 国内の導入・調査

- [動向] **富士通の閉域向けクラウド再販** — 富士通が 12/24、ネットから切り離して使う「Google Distributed Cloud エアギャップ」のリセール契約を Google Cloud と結んだと発表した。公共・防衛など、機密情報を外部につなげない組織が対象になる。2027年内に国内運用の提供体制を整える（二次のみ）
  - https://cloud.watch.impress.co.jp/docs/news/2167792.html

## 直近の注目予定

- **12月末ごろ** xAI の Grok 4.8 のベータ版（二次のみ。日付は示されていない）
- **12/28** Inception の Mercury API と管理画面が利用不可に（同日までは利用可）
- **12/30** Copilot code review の課金先の既定が組織に変わる（Business / Enterprise。維持するには Member を保存）
- **12/31** Copilot の Fable 5 系の ZDR 例外が終了 ／ Gemini 3.8 Flash・3.6 Flash の導入価格が終了（1/1 から $1.50／$7.50） ／ App Builder エージェントと vibe.powerapps.com が退役（MC1505609） ／ 非営利向け M365 Copilot の 40% プロモーション終了 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了（太平洋時間 23:59） ／ ChatGPT Business の Fast mode を Standard 速度の消費で使える期間が終了 ／ Claude Security の無償クレジット期間が終了 ／ TypeSafe Jev の50%引きが終了
- **2027-01-01** Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・オンライン直販で購入不可、容量パックが月 $250 に ／ Power Apps Premium の2プランが月 $2 値上げ（MC1592076） ／ 米コロラド州の自動意思決定技術法（SB 26-189）が発効（施行規則は 1/14） ／ 対中チップ規制法案 S.6088 にトランプ大統領が署名か拒否を決める期限（二次のみ）
- **2027年1月** SharePoint の AI ワークフローが上旬から展開（MC1603746） ／ Purview DLP の Cowork プロンプト内ファイル検査のプレビューが中旬に開始（MC1606436） ／ Teams Workflows の AI 機能が中旬から順次 GA ／ 法務プラグインの展開完了と Learning Agent の個人向け学習の GA（中旬） ／ Teams の Event Highlights が下旬に展開（MC1605704） ／ Targeted release が退役 ／ Researcher のレポートビューアーの退役開始（MC1584662）
- **2027-01-04 09:00 JST** Claude の対象有料プランで利用上限を最大2倍にする期間が終了
- **2027-01-04 以降** Claude Code on the web から DSA・旧来の Diffie-Hellman だけのサーバーへの接続が終了
- **2027-01-05** Claude Code の advisor が既定でオフに（サブスクリプションと Console） ／ ChatGPT の Read Aloud の旧モデルが終了 ／ GitHub で新規登録する GitHub Apps / OAuth apps は期限つきのユーザートークンのみに ／ 以降、プロキシや独自 CA の下で Claude Code の一部の要求が `/v1/messages/` 配下へ送られる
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
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ 以降、Gems が廃止（Business / Enterprise）
- **2027年3月上旬** Purview DLP の Cowork プロンプト内ファイル検査が GA（MC1606436）
- **2027-04-08** Bedrock の Claude Sonnet 4.5 が商用リージョンで停止（米政府向けは 4/27）

## 改善メモ

- 記録の訂正: 12/13〜12/21 の注目予定で、Bedrock の Claude Sonnet 4.5 の延長利用を「1/8 は一部リージョン、1/27 に残り」と書いたのは誤り（ハイライト1で訂正。過去の日次は書き換えていない）
- ソース間の食い違い: Hy4.1 flash の個別許諾の条件を、03 は規模だけで「別契約が要る」と書き、01 は LICENSE をもとに第三者へ提供する事業者に限ると書いている。本文は 01 にそろえた
- ソース間の差: OpenAI の 12/23 の社内データの更新は 03 だけが載せ、01 は OpenAI のニュースを動きなし（最新 12/23）としている
- 01: 継続提案1件（B-104 OpenAI Blog と ChatGPT Release Notes の取得方法を一次へ戻す、2回目）
- 02: 継続提案1件（B-091 Claude のサブプロセッサーのページの登録、2回目）。障害の変化なし
- 03: 提案なし。`en.sedaily.com`・`www.stepsecurity.io`・`llmc.nii.ac.jp`・`www.news.cn` ほか（いずれもゲートウェイ拒否）を台帳に新規記録

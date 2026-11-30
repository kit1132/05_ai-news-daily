# AI News Daily Summary — 2026-12-01

## 今日のハイライト

### 1. [廃止+料金] OpenAI の旧画像モデル3種が API から停止し、Gemini 4 Argon・Carbon の単価が $4/$20 に倍増した — 旧画像 ID の呼び出しと導入価格で組んだ試算は、本日から前提が変わる

**要点**: 12/1 に OpenAI の画像モデル停止と Google の導入価格終了が発効した。撤回・延期の告知は無い。`gpt-image-1-mini` などを残した処理は本日からエラーになり、Gemini 4 の単価は $2/$10 から $4/$20 に上がった。

**詳細**:
- OpenAI `gpt-image-1-mini`・`gpt-image-1.5`（`gpt-image-1.5-2025-12-16` を含む）・`chatgpt-image-latest`: 廃止ページの停止日は 12/1（告知は 6/2）。移行先は `gpt-image-2.6-sunburst` か `gpt-image-2.6-flare`
- Gemini 4 Argon・Carbon: Vertex AI の料金ページでは、導入価格（グローバル・入力/出力 $2/$10、キャッシュ入力 $0.10）が「through November 30, 2026」で、12/1 からは $4/$20（キャッシュ入力 $0.20、グローバル以外は $4.40/$22）になる。導入価格は対象モデルの支出の 50% をクレジットで返す方式で、Cyber Permissive 版は対象外だった
- 同日の Microsoft 側では、PPAC のデータエクスポートがインベントリを出力しなくなり（MC1567221）、Copilot Studio のワークフローの Code ノード（Python）が GA になった（MC1561862）。どちらも既報で続報は無い

出典:
- https://developers.openai.com/api/docs/deprecations
- https://cloud.google.com/vertex-ai/generative-ai/pricing
- https://learn.microsoft.com/en-us/power-platform/important-changes-coming

### 2. [破壊的変更+新機能] Cursor が製品名を Grok Build に改め、12/7 から Slack・GitHub などでの呼び出しが `@Cursor` から `@Build` に変わる — 外部ツールから Cursor のエージェントを呼ぶ設定は 12/7 までに書き換えが要る

**要点**: SpaceX 傘下の Cursor が 11/30、AI コーディング製品を Grok Build の名前に統一すると告知した。IDE・エージェントのセッション・他社モデルの使い方は変わらないが、Slack・GitHub・Linear・Jira の `@Cursor` 運用は 12/7 から `@Build` に変える必要がある。

**詳細**:
- 呼び出し名: 12/7 から `@Cursor` の代わりに `@Build` を使う。コマンドラインや API から `agent` を呼ぶ自動化は書き換えなしで動く
- デスクトップアプリ: Agents Window を作り直し、応答性は3倍になった。VS Code の内部に依存せず、数十〜数百のエージェントを並べて管理する前提で作られている。今日から open beta で、数週間かけて広げる（日付なし）
- 共同作業と実行環境: Projects で複数メンバーが共有コンテキストのもとエージェントと作業でき、作ったものは Apps としてホストして URL で共有できる。Agents SDK はローカルとクラウド VM の computer use に対応した
- TUI: Cursor CLI は Grok Build TUI に統合される。Anthropic・Google・オープンモデルの利用、数百エージェントへの並列分割、モバイルアプリからの遠隔操作が加わる
- 移行: `/import-claude` で Claude Code の設定を取り込み、`/resume-claude` / `/resume-codex` で過去セッションを再開できる
- 料金・既存契約: 告知にも The Decoder にも記載が無い。Cursor の changelog RSS（最上位 11/6）にはまだ載っていない

出典:
- https://forum.cursor.com/t/cursor-is-now-grok-build/179623
- https://grok.com/news/cursor-is-now-grok-build
- https://the-decoder.com/spacexsi-absorbs-cursor-into-grok-build-retiring-the-brand-it-bought-for-60-billion-in-august/

### 3. [動向] Anthropic が次世代モデルの事前学習を1月まで遅らせ、新しいフロンティアモデルの一般公開を止めた — 次の上位モデルが年内に出る前提は崩れた

**要点**: Amodei CEO が 11/30 の論考で、次世代モデルの事前学習を少なくとも6週間（11月→1月）遅らせ、新しいフロンティアモデルの一般公開を止めたと書いた。既存モデルの提供と API 料金への言及は無い。

**詳細**: 論考「We Must Pace the Frontier, Part 2」の本文（`darioamodei.com`）には届かず、以下は The Decoder・Axios などの二次報道による。
- 延期の理由: モデル重みの保護と整合性の質を上げるため。事故や具体的な懸念によるものではないと明記した。1月時点で進捗が足りなければ延期を延ばす
- 人員: 事前学習・強化学習・推論の担当から100人超を整合性・セキュリティ・監視・安全策へ移した
- 14日の待機: フロンティアを進めるモデルを学習したあと、次のモデルの能力向上に使うまで14日待つ
- 立法提案: 社内での学習と利用まで含めたリスク評価の義務化、後継モデルを作るまでの60〜90日の法定待機期間などを挙げた
- 株価: CNBC は「上場後初めて $100 を超えた」と見出しで報じた（本文・終値は未確認）

出典:
- https://the-decoder.com/anthropic-pauses-frontier-model-releases-and-shifts-over-100-staff-to-safety-as-amodei-pushes-for-ai-legislation/
- https://axios.com/2026/11/30/amodei-new-essay-pacing-ai-delay

## カテゴリ別まとめ

### Anthropic / Claude

- **Anthropic の次世代モデル学習の延期**（ハイライト3参照）
- [新機能] **Claude Mythos 5.2 の AWS GovCloud 提供** — Anthropic が 11/30、Cyber Verification Program（CVP）の検証と追加の適格要件を通った米国の公共部門の組織が、Amazon Bedrock の AWS GovCloud（US）で Claude Mythos 5.2 を使えるようにした。ITAR の対象ワークロードで Mythos を使える最初のリージョンになる。GovCloud で一般提供済みの Opus 5.5 と Sonnet 5.5 も、CVP の検証を通るとサイバー関連のセーフガードが調整される
  - 申請: 組織のアカウント所有者か管理者が CVP から申し込む。「すべての申請者が対象になるわけではない」と明記している
  - 記事に書いていないこと: 料金、モデル ID、GovCloud のどのリージョンか、FedRAMP や DoD の Impact Level の認可
  - https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud
- [仕様] **Enterprise Analytics API のセッション計数** — Anthropic が Platform release notes に 11/20 付で、Chat と Cowork を統合したチャットのセッションの数え方の変更を載せた。UTC の1日のうち Claude が初めて Bash を実行するかファイルを作成・編集した時点でセッションが始まり、その日の終わりで終わる
  - 影響: `sessions.distinct_session_count`・`message_count`・`action_count`・`file_edit_count` は増減しうる。変更が届いたチャットでは、Anthropic 製以外のスキルとプラグインが Get Plugin Usage で `third-party` にまとまる
  - 展開: チャットごとに段階的に切り替わり、どちらのルールで数えたかは API から分からない。切り替え前の利用は数え直さない
  - https://platform.claude.com/docs/en/release-notes/overview#analytics-api-chat-session-counting
- [観測] **Claude Sonnet 4.5 の退役表記** — `claude-sonnet-4-5-20250929` の退役（11/30）について、industry はリリースノートが退役実施と以後のエラーを明記したと記録した。一方 Master は、本日の取得時点でも Model status 表では Deprecated のままと記録した。Active は16件で変わっていない
  - https://platform.claude.com/docs/en/about-claude/model-deprecations
- [予定] **Claude のメモリー管理** — TestingCatalog によると、Anthropic が Claude の設定に、どのアプリがメモリーを読めるかを選ぶ機能（最初は Claude Code だけで、読み取り専用も選べる）と、メモリーを Markdown ファイルの ZIP で一括書き出しする機能を用意している。どちらも未公開で、提供日は書かれていない
  - https://www.testingcatalog.com/anthropic-prepares-new-memory-controls-for-claude/
- [据え置き] **Claude Code と Anthropic の一次** — Claude Code（`2.1.332`・npm `stable` は `2.1.326`）、`/news`（11/20）、`/research`（11/25）、`support.claude.com`（11/24）、料金ページは動いていない

### 開発ツール・エージェント

- **Cursor の Grok Build への改称**（ハイライト2参照）
- [新機能] **Orca `v1.4.283` / `v1.4.284`** — Stably AI が 11/30 に Orca のデスクトップ版を2版続けて出した。デスクトップのバックグラウンド処理とメモリー使用を減らし、スマートフォンから新しいワークスペースの追加・clone・作成ができるようになった
  - `v1.4.283`: プルリクエスト画面を詰めて差分の表示幅を広げた。Antigravity の利用量チェックを Antigravity チームの指示で外した（利用者の同意を得たうえで戻すとしている）
  - `v1.4.284`: 再開を待つエージェントと保留中の更新をステータスバーの1表示にまとめた。Windows の遠隔 PowerShell の UTF-8 出力と Git Bash の実行を直した
  - https://github.com/stablyai/orca/releases
- [観測] **xAI の一次ページの移設** — xAI の release notes（`docs.x.ai/developers/release-notes`）とモデル・料金ページ（`docs.x.ai/developers/models`）が、301 で `docs.grok.com` 配下に移った。転送先はこの環境から読めず、本日は単価と新しい release notes を確認できなかった。記録上の最新モデルは grok-4.7 のまま
- [据え置き] **Cursor changelog・Devin・TypeSafe AI** — Cursor の changelog（11/6）、Devin（11/27）、TypeSafe AI（`sitemap.xml` の9件）は動いていない

### GitHub Copilot / GitHub

- [料金] **GitHub Code Quality の有効化の不具合** — GitHub が changelog（11/30）で、組織単位の Code Quality の設定がリポジトリに正しく反映されない不具合を公表した。オフにしても動き続けて課金されたり、オンなのに動かなかったりした。対象は GitHub Team と Enterprise Cloud（データレジデンシーを含む）
  - 9/24 と 9/29 に管理者の設定へ合わせ直しており、その結果オンになったリポジトリではライセンス料と Actions を含む従量課金が増えうる。返金の記載は無く、影響を受けた組織には管理者か請求先へメールを送った
  - https://github.blog/changelog/2026-11-30-github-code-quality-enablement-and-disablement-fixes
- [据え置き] **Copilot CLI と Copilot changelog** — Copilot CLI（安定版 `v1.0.117`・pre-release `v1.0.118-2`）と `github.blog/changelog` の Copilot ラベル（11/25 の code review 課金の告知）は動いていない

### OpenAI / Codex / ChatGPT

- **OpenAI の旧画像モデル3種の停止**（ハイライト1参照）
- [据え置き] **OpenAI の一次ソース** — Codex（安定版 `0.172.0`・pre-release `0.174.0-alpha.9`）、API changelog（11/24）、deprecations（最新告知 11/18）、community Announcements（11/20）、ChatGPT release notes（11/23）、ChatGPT & Codex changelog（11/24）、misalignment reports（29件）は動いていない

### Google

- **Gemini 4 Argon・Carbon の単価の倍増**（ハイライト1参照）
- [新機能] **検索サービス履歴の AI 訓練オプトアウト** — Google が 11/30、利用者が検索サービスの履歴を残したまま、今後の利用データを生成 AI モデルの訓練に使わせない設定を追加した。対象は Google 検索・マップ・ショッピングで、今後数か月で世界中に展開する。既定値と Gemini アプリへの適用は書かれていない
  - https://blog.google/products-and-platforms/products/search/search-services-history-controls/
- [予定] **Gemini サブスクリプションの他社エージェント対応** — TestingCatalog によると、Google DeepMind の Logan Kilpatrick が予告していた「他社エージェントで Gemini のサブスクリプションを使えるようにする最初の一歩」が、OpenClaw の 12/2 のイベントで発表される可能性がある。公式発表ではない
  - https://www.testingcatalog.com/google-ai-subscriptions-may-come-to-openclaw-on-december-2/
- [据え置き] **Gemini アプリ・Workspace・Gemini API** — Gemini アプリ（11/19）と Workspace Updates（11/27 の週次まとめ）は動いていない。Gemini API changelog は転送先 `aistudio.google.com` に届かず、WebSearch でも 10/27 より新しい項目は見つからない

### オープンウェイト / MCP

- [新機能] **Mistral Multimodal Embed 1B（Clipstral）** — Mistral AI が、画像・動画・多言語テキストを1つのベクトル空間に埋め込むオープンウェイトのモデル `mistralai/Mistral-Multimodal-Embed-1B` を Hugging Face で 11/30 に公開した。開発者は検索や分類の前段にローカルで使える。`private: false`・`gated: false`、ライセンスは Apache-2.0、パラメーター数は約12.4億
  - https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- [据え置き] **MCP blog・Hugging Face・Obsidian・Apple** — MCP blog（11/24）は動いていない。Hugging Face のほかの7 org に新しいリポジトリは無い。Obsidian と Apple Developer News にも AI 関連の新着は無い

### Microsoft 365 Copilot / Copilot Studio / Power Platform

- [予定] **Power Platform のプロンプトのモデル退役（明日 12/2・再告知）** — Power Platform のプロンプトで使える Anthropic・Grok・旧 GPT 系のモデルが明日退役する（MC1536101）。告知の内容に変更は無い
  - https://mc.merill.net/message/MC1536101
- [予定] **本日 12/1 発効の Microsoft 側の変更（再告知）** — Copilot in 30 の試用が、本日から新しい SKU ID（`CFQ7TTBZWGG1:0008`）でしか取引できなくなった（Partner Center 11月）。PPAC のデータエクスポートと Code ノードの GA はハイライト1に記した
- [据え置き] **Copilot Studio・M365 Copilot の一次** — Message Center には MC1568702（11/25 23:41Z）より新しい通知が出ていない。Roadmap にも 11/26 00:16Z 以降の新しいバッチは無い（総項目数 2,402。前日は 2,405）。追跡している Learn ページ31本と各ブログも前日から変わっていない
  - https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes
- [動向] **Qiita の Teams 応答なし検証** — Copilot Studio のエージェントを Teams で使ったときに「返答が来ない」原因を、チャンネル・認証・テナントの3か所で確かめた検証記事が 11/30 に投稿された
  - https://qiita.com/Sidejob/items/d8533e0786c667e4deb8

### 市場・企業

- [予定] **AWS Quick Docs / Sheets / Slides** — Publickey（12/1）によると、AWS が企業向け AI エージェント「AWS Quick」の機能として、AI 前提の文書・表計算・スライドを発表した。プレビューは Quick Docs が12月中、Quick Sheets と Quick Slides が2027年1月。ドラフト内の数値に出典を付けて人の承認を待つ。料金・提供地域・Office との互換性は記載が無い
  - https://www.publickey1.jp/blog/26/awsaiofficequick_docsquick_sheetsquick_slides.html
- [動向] **Amazon の Trainium 直販** — The Decoder（11/30）が Bloomberg を引いて、Amazon が Trainium を2027年末から外部データセンターに直販すると報じた。これまでは AWS 経由の貸し出しのみだった。Jassy CEO は、直販していれば $500億規模の事業で、2027年末に $1,000億へ倍増しうると述べた
  - https://the-decoder.com/amazon-plans-to-sell-its-trainium-ai-chips-directly-to-outside-data-centers-starting-in-late-2027/
- [据え置き] **未決案件と市場データ** — Nvidia × Inception、Nvidia × Reflection AI に続報は無い。MM総研・IDC Japan の新しい公表も無い。Similarweb の生成 AI トラフィックシェアは 10月分（Claude 11.5%）が最新のままである

## 直近の注目予定

- **12/1（本日）**: OpenAI `gpt-image-1-mini` / `gpt-image-1.5` / `chatgpt-image-latest` が停止。Gemini 4 Argon・Carbon が $4/$20 に。GitHub の使用量レポートに `user_id` 列が加わる。PPAC のデータエクスポートがインベントリを出力しなくなる（MC1567221）。Copilot Studio のワークフローの Code ノード（Python）が GA（MC1561862）。Copilot in 30 の試用は新しい SKU ID でしか取引できない。Google スライドの複数スライド作成の上限引き上げ優待が終了しうる
- **12/2**: Power Platform のプロンプトから Anthropic・Grok・旧 GPT 系のモデルが退役（MC1536101）。GitHub が公開リポジトリの `pull_request_target` を既定でブロック。OpenClaw のイベントで Google のサブスクリプションの他社エージェント対応が発表される可能性（二次）
- **12/3**: Agent ノードからのファイル生成が GA（MC1561859）
- **12月上旬**: Teams のチャネル単位の Copilot がパブリックプレビュー（MC1562277）
- **12/7**: Cursor（Grok Build）の呼び出しが `@Cursor` から `@Build` に切り替わる（Slack・GitHub・Linear・Jira）
- **12/8**: GitHub が過去1年に活動の無いリポジトリの Dependabot アラートを停止。ホステッドランナーの ARM32 ジョブのサポート終了。Dataverse のエージェントユーザーが GA（MC1560996）。M365 Copilot in Power BI が既定でオン（MC1546429）
- **12/9**: EU / EFTA / UK で Claude モデルが既定で有効になる（MC1546438）
- **12/10**: さくらインターネットの「シンプルAI」提供開始（予定）
- **12/11**: OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `o3` / `o3-pro` が停止（→ `gpt-6.1-sol` / `gpt-6.1-terra` / `gpt-6-luna`）。ChatGPT の Advanced / Standard 音声モードが退役（二次）
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止。claude.ai/design の単体サイトが閉鎖
- **12/15**: OpenAI のセルフサーブ・ファインチューニングで新規ジョブを作れなくなる（industry 記載。Master は 2027-01-06 と記載）。アンマネージドの開発者環境の削除が始まる（MC1515303）
- **12月中旬**: Chat と Office のモデルの従量課金が GA（MC1557754）。Viva Insights の GitHub Copilot 指標の既定オン（MC1523085）
- **12/17**: Copilot Studio のワークフローのサービスプリンシパル認証が GA（MC1557509）
- **12/18**: Copilot から MAI-Code-1.1-Flash を廃止
- **12/30**: Copilot code review の課金先の既定が組織に変わる（Business / Enterprise）
- **12/31**: Copilot の Fable 5 系の ZDR 例外が終了。Claude Security の無償クレジットの対象期間が終了。MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01**: Anthropic の新しい開示期限（高・重大度30日）が適用される
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` 2版が停止
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-14**: OpenAI `gpt-4o` 2版 / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15**: アンマネージドの開発者環境が完全に削除（MC1515303）。Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` / `gpt-4o-realtime` 系などが停止
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役（→ `claude-opus-5-5`）
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了（二次）
- **2027-01-31**: テナント App Catalog への app-only 書き込みに `SharePointTenantSettings.ReadWrite.All` が必須に
- **2027-02-01**: OpenAI `gpt-5.5-cyber-preview` が停止。Google Workspace で外部 AI エージェントの MCP 利用の強制が開始。ChatGPT Sites のホスティングの超過課金が開始
- **2027年2月**: VS Code の Copilot から Local harness を削除
- **2027-02-10**: OpenAI `gpt-image-2` が停止。Claude Meetings の成果物の無料期間が終了
- **2027-02-15**: Copilot Studio の Claude Opus 4.8・Opus 5・Sonnet 4.6・Sonnet 5 が退役
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に
- **2027-03-30**: MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31**: Copilot in 30 の試用オファーと M365 E7 AI Activation Offer が終了
- **2027-04-01**: OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止。Google Workspace API の Scaled 枠の課金開始
- **2027-05-17**: GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍になる

## 改善メモ

- 障害の変化: `docs.grok.com`（xAI の release notes とモデル・料金ページの 301 転送先）がゲートウェイ拒否で新規（Master・industry とも）。`darioamodei.com` もゲートウェイ拒否で新規（industry）
- 新規提案: Master が B-095、industry が B-049 として、xAI の一次 URL を `docs.grok.com` へ差し替え許可ドメインに追加する提案を起票した。同一趣旨なので許可ドメイン追加は1回の依頼で両方が解消する
- 継続提案の最多: Master B-088（Gemini API changelog の URL 差し替え、28回目）、Copilot B-080（Cowork の Learn URL の移設、33回目）、industry B-048（Gemini 一次 URL、29回目）。Master と industry の Gemini 系提案は同じ転送先問題を扱っている
- ソース間の差: Claude Sonnet 4.5 の退役を、industry はリリースノートで「実施済み」、Master は Model status 表で「Deprecated のまま」と記録した。本サマリーは両方を併記した
- ソース間の差: Cursor の改称のタグを Master は `[破壊的変更+新機能]`、industry は `[予定+動向]` とした。12/7 の `@Build` 切り替えは既存設定が壊れる初報なので、本サマリーは Master のタグを採った
- ソース間の差: OpenAI のセルフサービス fine-tuning のジョブ作成制限の日付を、industry は 12/15、Master は 2027-01-06 と記載している。要確認
- ソース間の差: Mistral Multimodal Embed を Master は採録、industry は採録を見送った（担当範囲の違いで矛盾ではない）

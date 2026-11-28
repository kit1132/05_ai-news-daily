# AI News Daily Summary — 2026-11-29

OpenAI は、Lenovo がプリインストールした ChatGPT アプリから Business を契約したワークスペースに、1席 $100 のクレジットを付けるようにした。Stably AI は Orca `v1.4.281` で、Antigravity（`agy`）のチャットとターミナルが設定で選んだアカウントを使うように直した。感謝祭の週末で、Anthropic・Google・Microsoft の一次ソースは前日から動いていない。

## 今日のハイライト

### 1. [料金] OpenAI が Lenovo のプリインストール PC から契約した ChatGPT Business に1席 $100 のクレジットを付けた — Lenovo 端末を標準にする企業は、Business 導入初期の費用の試算が変わる

**要点**: OpenAI のヘルプ記事によると、Lenovo がプリインストールした PC のアプリから ChatGPT Business を契約すると、最初の90日に買った席ごとに $100 のクレジットが付く。クレジットは60日で失効し、サブスクリプション料金には使えないため、使い道は利用量の課金に限られる。

**詳細**: OpenAI ヘルプセンターの記事「Getting ChatGPT Business credits on an eligible Lenovo PC」（6日前に更新）による（industry）。
- 新規ワークスペース: プリインストール版アプリから Business へ上げると、購入時の席と作成後90日以内の追加席に1席 $100 ずつ付く（例: 作成時2席＋追加1席で $300）。Web から直接買った分は対象外
- 既存ワークスペース: プリインストール版アプリでサインインすると、1回だけ合計 $100 が付く。新規向けの特典とは併用できない
- 使い道と期限: クレジットはワークスペースの共有残高に入り、追加日から60日以内に使う必要がある。サブスクリプション料金の支払いと API クレジットには使えない
- 対象: Lenovo がプリインストールした端末だけで、自分で入れた場合は対象外。アプリは 26.1117.31558 以降が必要。対象機種と地域はヘルプ記事に書かれていない
- Windows Latest など複数のメディアがプリインストールを「ブロートウェア」と批判しており、Lenovo はコメントしていない

出典:
- https://help.openai.com/en/articles/20001705-getting-chatgpt-business-credits-on-an-eligible-lenovo-pc
- https://wccftech.com/lenovo-preloads-chatgpt-windows-11-pcs-openai-100-per-seat-offer/

### 2. [新機能] Stably AI が Orca `v1.4.281` で、`agy` のチャットとターミナルが選んだアカウントを使うように直した — 複数アカウントを使い分けても、古い版が復元したサインインに戻らなくなった

**要点**: Stably AI が 11/28 に Orca のデスクトップ版 `v1.4.281` を出した。古い版が前のサインインを復元した場合でも、`agy` のチャットとターミナルは設定で選んだアカウントを使う。前日の `v1.4.280` で `agy` の用途を CLI とチャットに絞ったのに続き、アカウントの取り違えを塞いだ。

**詳細**: Master による。
- チャット: Droid と Kimi のセッションをチャットで再開できる。`/mcp` で、新しいチャットが送信前にどの MCP サーバーを受け取るかを一覧できる
- ソース管理: 途中で止まった rebase・merge・cherry-pick がブランチ行に出て、次の操作のボタンが付く
- App rail: Artifacts・Automations・Skills・Tasks・Plugins のページの見た目を揃えた（Settings → Experimental → App Rail で有効化）
- Bot: 反応だけが答えのときだけリアクションを返す。Integrations タブにキー接続のツールが出て、Google Calendar・Docs・Gmail が長い一覧と添付を扱いやすくなった
- スマートフォン版: セッションのタブをサイドバーへ移し、ペアリングを1タップにした。ワークスペースの検索と差分行へのコメントができる
- プラットフォーム: Mac の内蔵ブラウザで WebGL のページが開く。Windows のフリーズを直し、空白を含むパスと予約ファイル名の扱いを改めた

出典:
- https://github.com/stablyai/orca/releases

## カテゴリ別まとめ

### 開発ツール・エージェント

- **Orca `v1.4.281`**（ハイライト2参照）
- [新機能] **Devin の Bot 間連携と Review 言語** — Cognition が Devin に 11/27 付の更新を入れ、グループと共有した Bot どうしがメッセージをやり取りできるようになった。Bot のメモリーの整理は、個人メモリーではなく Bot 用のルールで行う（Master）
  - Devin Review: Devin が開く PR は、セッションを始めた人が設定したレビュー言語を使う
  - Enterprise: モデルの利用可否とセキュリティプロファイルのページが検索できる一覧になった。組織管理者は Cmd+K からオンボーディングをやり直せる
  - マシン設定: 標準構成が「Auto」として出る。`macos-*` / `linux-*` / `windows-*` のラベルを個別のプラットフォームとして選べる
  - https://docs.devin.ai/release-notes/overview
- [予定] **Sakana AI の推論モデル「Namazu Small」** — Sakana AI が 11/25 に、NVIDIA の Nemotron 3 Nano をもとにした 30B の推論モデルを発表した。25ベンチマークの平均は 60.1 で、Nemotron 3 Super（120B）の 56.2 を上回るという。BrowseComp は 73.5 対 36.1 と差が大きく、SimpleQA Verified は 6.8 対 18.1 で劣る。顧客が管理するインフラでの運用を想定し、オンプレミス提供の詳細は12月上旬〜中旬に出す予定である。API・料金・ライセンスは未公表で、値は `sakana.ai` に届かず複数の報道で一致したものである（industry）
  - https://sakana.ai/namazu-small/
- [据え置き] **Cursor・xAI・TypeSafe AI・MCP・Hugging Face・Obsidian・Apple** — Cursor の changelog（11/6）とフォーラム（10/12）、xAI（11/19・grok-4.7）、TypeSafe AI（9件）、MCP blog（11/24）、Obsidian（1.15.1）、Apple Developer News（11/18）は動いていない。Hugging Face の8 org にも新しいリポジトリは無い（Master・industry）

### GitHub Copilot / GitHub

- [版更新] **Copilot CLI の pre-release `v1.0.118-0`〜`-2`** — GitHub が 11/27〜11/28 に Copilot CLI の pre-release を3つ出した。安定版は `v1.0.117`（11/27）のままである（Master）
  - 組織のカスタムエージェント: `--model` を指定しなければ、設定したモデルが使えるときはそれを使う
  - sandbox: `/sandbox policy` が、管理設定から入るものを含めて信頼する追加の CA 証明書のパスを表示する。`readwritePaths` で書き込みを許したリポジトリでも、git の設定とフックは読み取り専用のまま
  - その他: `/logout` 後に別の認証情報で自動サインインしなくなった。`copilot mcp enable` / `disable` を同時に実行しても他の MCP サーバーの変更を上書きしない
  - https://github.com/github/copilot-cli/releases
- [据え置き] **github.blog の Copilot ラベル** — GitHub の changelog は 11/25 の code review 課金の告知が最上位のままで、新しい記事は無い（Master・industry）
  - https://github.blog/changelog/label/copilot/

### Anthropic / Claude

- [動向] **英国下院が METR 報告書の全文を要求** — The Decoder（11/28）によると、英国下院ビジネス・貿易委員会の Liam Byrne 委員長が 11/27 付の書簡で、黒塗りなしの全文と削除の理由を 12/4 までに出すよう Anthropic に求めた。METR が 11/5 に公表した報告書は、Anthropic の AI 研究開発が1.3〜3倍に加速するリスクを扱い、METR は最も情報量の多い証拠の大半を公開前に Anthropic が削除したと述べている。Anthropic の説明は記事に無い（industry）
  - https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence/
- [据え置き] **Anthropic の一次** — Claude Code（`2.1.332`・npm `stable` は `2.1.326`）、Platform release notes（11/23 付6項目）、モデル退役一覧（最新告知 11/23 Opus 4.5）、`/news`（11/20）、`/research`（11/25）、`claude.com/resources/articles`（11/24）、`support.claude.com`（11/24）は動いていない（Master・industry）

### OpenAI / Codex / ChatGPT

- **Lenovo PC 経由の ChatGPT Business クレジット**（ハイライト1参照）
- [据え置き] **OpenAI の一次** — Codex（安定版 `0.172.0`・pre-release `0.174.0-alpha.9`）、API changelog（11/24）、deprecations（最新告知 11/18）、community Announcements（11/20）、`openai.com/news`（11/24）、ChatGPT release notes（11/23）、ChatGPT & Codex changelog（11/24）、Deployment Safety Hub（11/23）、misalignment reports（First posted 最新 11/18・29件）は動いていない。廃止ページに撤回・延期の告知も無い（Master・industry）

### Google

- [動向] **Simon Willison の「コードで描く画像」の検証** — Simon Willison が 11/28 に、Google AI Studio の Gemini 4 Neon に SVG でポスターを描かせ、図・UI・ゲーム素材などは画像生成モデルより SVG のほうが向いていると書いた。文字を直接直せて Inkscape などで編集できる一方、AI Studio は SVG を描画しないため、モデルは見た目の崩れに自分で気づけず追加の指示で直した。写実的な画像は従来どおり画像生成モデルの領分としている（Master）
  - https://simonwillison.net/tags/ai.atom
- [据え置き] **Gemini アプリ・The Keyword・Workspace Updates** — Gemini アプリ（11/19）、The Keyword の AI カテゴリ（11/24）、Workspace Updates（11/27 の週次まとめ）は動いていない。Gemini API changelog は転送先 `aistudio.google.com` に届かないままである（Master）

### Microsoft 365 Copilot / Copilot Studio / Power Platform

- [観測] **Roadmap の総項目数が12件減少** — Microsoft 365 Roadmap の総項目数が前日の 2,420 から 2,408 に減った。最終 `modified` は 11/26 00:16Z のままで新しいバッチは無く、前日の一覧が残っていないため、どの項目が外れたかは特定できない（Copilot）
  - https://www.microsoft.com/releasecommunications/api/v2/m365/rss
- [据え置き] **Message Center・Learn・ブログ** — Message Center は 11/25 23:41Z の MC1568702 より新しい通知が無い。追跡している Learn ページ30本（Copilot Studio の What's New・課金・ハーネス・モデル表、M365 Copilot Release Notes、Cowork、Partner Center 11月、Purview、非推奨一覧ほか）は `git_commit_id` が1本も動いていない。Copilot・Power Platform・Tech Community の各ブログにも新しい記事は無く、Partner Center の12月ページはまだ 404 である（Copilot）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new

### 市場・企業

- [動向] **OSS の保守担当者は PR の約25%を低品質な AI 生成物とみる** — Linux Foundation の LF Research が 10/20 に公表した調査で、生成 AI によってコード作成時間が平均52%、レビュー関連の時間が44%短縮されたとした。大規模プロジェクトでは低品質 PR の割合が31%に上る。回答者は234人（2026年4〜6月・スポンサー Red Hat）で、数値は自己申告と推定である。一次には届かず、Phoronix・DevOps.com などの報道で数値の一致を確認した（industry）
  - https://www.linuxfoundation.org/press/new-lf-research-survey-shows-generative-ai-cuts-open-source-coding-time-in-half-but-25-of-incoming-pull-requests-are-considered-ai-slop
- [据え置き] **Nvidia × Inception、Nvidia × Reflection AI** — 2件の買収協議に続報はない。MM総研・IDC Japan・Similarweb（11月分）の新しい公表も見つからなかった（industry）

## 直近の注目予定

- **11/29（本日）**: OpenAI が Daybreak Blue のセッションデータの学習利用を始める（二次）
- **11月下旬**: Copilot ライセンスの無い利用者の検索画面が新しくなる（MC1562275）。Copilot Code のローカル Sandbox が既定でオンになる（MC1519871）。Copilot のタスクバー固定の通知の展開が始まる（MC1567263）
- **11月中**: GitHub の cloud sandbox の課金が始まる（日付は明記なし）
- **11/30（明日）**: `claude-sonnet-4-5-20250929` が退役し、Opus 4.8 の fast mode が削除される。OpenAI の `/v1/prompts`・Evals・Agent Builder が停止する。Power Automate デザイナーの Copilot と Copilot Studio の Mistral Medium 3.5 が退役する。GPT-5.6 Sol の期間限定価格と Gemini 4 Argon・Carbon の導入価格が終わる。この日以降の Claude Code で managed マーケットプレイスの自動更新が既定でオンになる
- **12/1**: Copilot in 30 の試用は新しい SKU ID（`CFQ7TTBZWGG1:0008`）でしか取引できなくなる。GitHub の使用量レポートに `user_id` 列が加わる。PPAC のデータエクスポートがインベントリを出力しなくなる（MC1567221）。OpenAI `gpt-image-1-mini` / `gpt-image-1.5` / `chatgpt-image-latest` が停止する。Gemini 4 Argon・Carbon の単価が $4/$20 に倍増する。Copilot Studio のワークフローの Code ノードが GA になる
- **12/2**: GitHub が公開リポジトリの `pull_request_target` を既定でブロックする。Power Platform のプロンプトから Anthropic・Grok・旧 GPT 系が退役する（MC1536101）
- **12/3**: Agent ノードからのファイル生成が GA になる（MC1561859）
- **12/4**: 英国下院の委員会が Anthropic に求めた METR 報告書の全文の提出期限
- **12月上旬**: Teams のチャネル単位の Copilot がパブリックプレビューに入る（MC1562277）。Mac の PowerPoint の Copilot のプラグインの展開が終わる（MC1556095）
- **12月上旬〜中旬**: Sakana AI が Namazu Small のオンプレミス提供の詳細を出す予定
- **12/8**: GitHub が活動の無いリポジトリの Dependabot アラートを停止し、ARM32 ジョブのサポートを終える。Dataverse のエージェントユーザーが GA、M365 Copilot in Power BI が既定でオンになる
- **12/9**: EU / EFTA / UK で Claude モデルが既定で有効になる（MC1546438）
- **12/10**: さくらインターネットの「シンプルAI」の提供が始まる
- **12/11**: OpenAI `gpt-5` 系 / `o3` / `o3-pro` が停止する。ChatGPT の Advanced / Standard 音声モードが退役する（二次）
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 が廃止される。claude.ai/design の単体サイトが閉鎖する
- **12/15**: OpenAI のセルフサーブ・ファインチューニングで新規ジョブを作れなくなる（2027-01-06 から前倒し）。アンマネージドの開発者環境の削除が始まる（MC1515303）
- **12月中旬**: Copilot デスクトップアプリと Edge の同期が展開される（MC1562269）。Chat と Office のモデルの従量課金が GA になる（MC1557754）。Viva Insights の GitHub Copilot 指標の既定オンが始まる（MC1523085）。Copilot の回答の出典付きコピーの展開が始まる（MC1568700）
- **12月中**: ChatGPT と Codex の利用枠が Plus・Pro・Business で1つの予算に統合される（二次）
- **12/17**: Copilot Studio のワークフローのサービスプリンシパル認証が GA になる（MC1557509）
- **12/18**: Copilot から MAI-Code-1.1-Flash が廃止される
- **12/30**: Copilot code review の課金先の既定が組織に変わる（Business / Enterprise。維持するには Member を保存）
- **12/31**: Copilot の Fable 5 系の ZDR 例外が終わる（以後は EFS が必要）。Claude Security の無償クレジットの対象期間が終わる。MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01**: Anthropic の新しい開示期限（高・重大度30日）が、この日以降の報告に適用される
- **2027-01-03**: Copilot デスクトップアプリのアプリ内ブラウズの既定オンに備える期限（MC1560922）
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止する
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止する
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止する
- **2027-01-15**: アンマネージドの開発者環境が完全に削除される。Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限
- **2027年1月中旬**: 旧来の Teams 保持ポリシーが Copilot の対話に効かなくなる（MC1481313）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` 系が停止する
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役する
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了する（二次）
- **2027-01-31**: テナント App Catalog への app-only 書き込みに `SharePointTenantSettings.ReadWrite.All` が必須になる
- **2027-02-01**: Google Workspace で外部 AI エージェントの MCP 利用の強制が始まる（REST の直接呼び出し不可）。ChatGPT Sites で月間枠を超えた分の課金が始まる。OpenAI `gpt-5.5-cyber-preview` が停止する
- **2027年2月**: VS Code の Copilot から Local harness が削除される
- **2027-02-10**: OpenAI `gpt-image-2` が停止する。Claude Meetings の成果物の無料期間が終わる
- **2027-02-15**: Copilot Studio の Claude Opus 4.8・Opus 5・Sonnet 4.6・Sonnet 5 が退役する
- **2027-02-26**: OpenAI `/v1/audio/translations` が停止する
- **2027年2月末**: Clipchamp のプロンプトからの動画作成が新しい体験に置き換わる（MC1566260）
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍になる。Gems が廃止される（Business / Enterprise・この日以降）
- **2027-03-08**: Fable 5.2 ローンチ特典のリセット（Max / Ultra / premium 席）が失効する
- **2027-03-30**: MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31**: Copilot in 30 の試用オファーと M365 E7 AI Activation Offer が終わる
- **2027年春**: Siri AI 対応アプリの App Store 提出受付が始まる
- **2027-04-01**: Google Workspace の AI エージェント向け利用枠の課金が始まる（標準枠超過のプロジェクトは指定しないと上限が戻る）。OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止する
- **2027-05-17**: GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍になる
- **2027-09-15**: Dataverse for Teams 環境の削除が始まる（MC1515294）

## 改善メモ

- Master: 新規提案・障害の変化なし。継続提案の最多は B-088（Gemini API changelog の URL 差し替え、26回目）
- Copilot: 新規提案・障害の変化なし。継続提案 6件（最多: B-080 Cowork の Learn URL の移設、31回目）
- industry: 障害の変化として `sakana.ai`・`www.linuxfoundation.org` のゲートウェイ拒否を新規に確認した（WebSearch の報道で代替）。`help.openai.com` は curl で本文を取得できた。継続提案 7件（最多: B-048 Gemini 一次 URL、27回目）。見送り候補 B-036
- ソース間の差: Master の注目スケジュールは、OpenAI のファインチューニングの新規ジョブ作成の制限を 2027-01-06 のまま載せている（3日連続）。industry は 2026-12-15 への前倒しを廃止ページで確認しており、本サマリーは 12/15 を採った
- ソース間の差: Copilot の Roadmap 総項目数の12件減少は、前日の項目一覧が保存されていないため外れた項目を特定できない。B-085（Learn ページ本文の保存）と同じく、比較元を残さない記録方式による
